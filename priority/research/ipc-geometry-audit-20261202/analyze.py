"""Quantify IPC geometry holds without replacing source geometry or activating scores."""
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
import sys

import pyproj
import shapely
from shapely import make_valid
from shapely.geometry import shape
from shapely.ops import transform, unary_union
from shapely.validation import explain_validity

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def analyze(source_path, output):
    config = json.loads((HERE / 'contract.json').read_text())
    assert digest(source_path) == config['source_sha256']
    for name, expected in config['inputs'].items():
        assert digest(ROOT / name) == expected, name
    source = json.loads(source_path.read_text())
    assert source['properties']['analysis_id'] == config['analysis_id']
    decision_dir = ROOT / 'priority/research/food-insecurity-approval-20261127'
    with (decision_dir / 'classes.csv').open() as stream:
        classes = {int(r['native_ipc_acute_area_phase']): r for r in csv.DictReader(stream)}
    assert set(classes) == set(range(1, 6))
    assert all(r['interpretation_status'] == 'approved' for r in classes.values())
    assert classes[5]['critical_phase_5'] == 'true'
    baseline = json.loads((ROOT / config['previous_inspection']).read_text())
    baseline_areas = {r['area_id']: r for r in baseline['areas']}
    boundary = json.loads((ROOT / config['boundary']).read_text())
    aoi = unary_union([shape(f['geometry']) for f in boundary['features']])
    project = pyproj.Transformer.from_crs(4326, 6933, always_xy=True).transform
    area = lambda g: transform(project, g).area / 1e6
    groups = defaultdict(list)
    for index, feature in enumerate(source['features']):
        p = feature['properties']
        assert p['country'] == 'HT' and p['condition'] == 'A'
        assert p['from_date'] == config['from_date'] and p['thru_date'] == config['thru_date']
        groups[p['area_id']].append((index, feature))
    assert set(groups) == set(baseline_areas)
    native_valid, candidates, repairs, points, rows = [], [], [], [], []
    for area_id, group in sorted(groups.items()):
        properties = group[0][1]['properties']
        identity_fields = ['area_name', 'phase', 'population', 'phase3_plus_population',
                           'from_date', 'thru_date', 'confidence_level', 'hfa_value', 'risk_of_famine']
        identity_fields += [f'phase{i}_population' for i in range(1, 6)]
        assert all(all(f['properties'][k] == properties[k] for k in identity_fields) for _, f in group)
        assert properties['population'] == baseline_areas[area_id]['population']
        assert properties['phase'] == baseline_areas[area_id]['native_phase']
        classification = classes[properties['phase']]
        polygon_count = invalid_count = 0
        for index, feature in group:
            geom = shape(feature['geometry'])
            item = {'area_id': area_id, 'name': properties['area_name'], 'phase': properties['phase'], 'feature_index': index}
            if geom.geom_type == 'Point':
                points.append((item, geom))
                continue
            assert geom.geom_type in ('Polygon', 'MultiPolygon') and not geom.is_empty
            polygon_count += 1
            if geom.is_valid:
                native_valid.append((item, geom))
                candidates.append((item, geom))
                continue
            invalid_count += 1
            linework = make_valid(geom, method='linework', keep_collapsed=True)
            structure = make_valid(geom, method='structure', keep_collapsed=True)
            assert linework.is_valid and structure.is_valid
            assert linework.geom_type in ('Polygon', 'MultiPolygon')
            assert structure.geom_type in ('Polygon', 'MultiPolygon')
            repairs.append({**item, 'invalid_reason': explain_validity(geom),
                'native_signed_ring_area_km2_not_valid_coverage': area(geom),
                'linework_area_km2': area(linework), 'structure_area_km2': area(structure),
                'method_symmetric_difference_km2': area(linework.symmetric_difference(structure)),
                'method_topologically_equal': linework.equals(structure),
                'linework_parts': len(linework.geoms) if hasattr(linework, 'geoms') else 1,
                'linework_wkb_sha256': hashlib.sha256(linework.wkb).hexdigest(),
                'structure_wkb_sha256': hashlib.sha256(structure.wkb).hexdigest(),
                'repair_adopted': False})
            candidates.append((item, linework))
        status = 'point_only' if not polygon_count else 'invalid_polygon' if invalid_count else 'valid_polygon_pending_partition_review'
        rows.append({
            **{k: properties[k] for k in identity_fields}, 'area_id': area_id,
            'source_feature_indices': [index for index, _ in group],
            'native_label': classification['native_label'],
            'approved_phase_crosswalk_label': classification['display_class'],
            'critical_phase_5': classification['critical_phase_5'] == 'true',
            'geometry_status': status, 'spatial_score': None,
            'spatial_score_status': 'not_released_geometry_review',
        })

    def overlap_report(polygons):
        pairs, conflicts = [], []
        clips = [(p, g.intersection(aoi)) for p, g in polygons]
        for i, (left, a) in enumerate(clips):
            for right, b in clips[i + 1:]:
                overlap = a.intersection(b)
                amount = area(overlap)
                if amount <= 0:
                    continue
                different = left['phase'] != right['phase']
                pairs.append({'left': left, 'right': right, 'overlap_km2': amount,
                              'different_native_phase': different})
                if different:
                    conflicts.append(overlap)
        union = unary_union([g for _, g in clips])
        conflict = unary_union(conflicts)
        return {'polygon_count': len(polygons), 'coverage_km2': area(union),
                'coverage_percent': 100 * area(union) / area(aoi),
                'uncovered_km2': area(aoi.difference(union)),
                'sum_minus_union_km2': sum(area(g) for _, g in clips) - area(union),
                'cross_phase_overlap_union_km2': area(conflict),
                'pairs': pairs}

    point_checks = []
    for identity, point in points:
        containers = [{**p, 'same_native_phase': identity['phase'] == p['phase']}
                      for p, g in candidates if g.covers(point)]
        point_checks.append({**identity, 'within_lsib': aoi.covers(point),
                             'candidate_polygon_containers': containers,
                             'point_is_not_footprint': True})
    result = {
        'analysis_id': config['analysis_id'], 'runtime_ready': False, 'repair_adopted': False,
        'period': [config['from_date'], config['thru_date']],
        'feature_count': len(source['features']), 'unique_areas': len(rows),
        'deduplicated_population': sum(r['population'] for r in rows),
        'deduplicated_phase3_plus_population': sum(r['phase3_plus_population'] for r in rows),
        'geometry_status_counts': dict(Counter(r['geometry_status'] for r in rows)),
        'point_only_population': sum(r['population'] for r in rows if r['geometry_status'] == 'point_only'),
        'phase_counts': dict(Counter(r['phase'] for r in rows)), 'areas': rows,
        'repair_diagnostics': repairs, 'native_valid_polygons_only': overlap_report(native_valid),
        'candidate_repaired_polygons': overlap_report(candidates),
        'point_location_checks': point_checks,
        'point_features_inside_different_phase_polygon': sum(any(not p['same_native_phase'] for p in r['candidate_polygon_containers']) for r in point_checks),
        'versions': {'shapely': shapely.__version__, 'geos': shapely.geos_version_string, 'pyproj': pyproj.__version__},
    }
    assert result['deduplicated_population'] == baseline['population_deduplicated']
    assert result['deduplicated_phase3_plus_population'] == baseline['phase3_plus_population_deduplicated']
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('areas', 'repair_diagnostics', 'point_location_checks', 'native_valid_polygons_only', 'candidate_repaired_polygons')}, indent=2))
    for key in ('native_valid_polygons_only', 'candidate_repaired_polygons'):
        print(key, {k: v for k, v in result[key].items() if k != 'pairs'})


if __name__ == '__main__':
    analyze(Path(sys.argv[1]), Path(sys.argv[2]))

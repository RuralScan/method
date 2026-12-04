"""Inspect pinned GSAP Haiti values/geometries; no runtime binding is created."""
import argparse
from collections import Counter
import hashlib
import io
import json
from pathlib import Path
import sys
import zipfile

import openpyxl
import shapefile
from pyproj import CRS, Transformer
from shapely.geometry import shape
from shapely.ops import transform, unary_union

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'priority'))
from context_rules import resolve, preview


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workbook', type=Path)
    parser.add_argument('geometry_zip', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    config = json.loads((HERE / 'contract.json').read_text())
    boundary_path = ROOT / config['boundary']['path']
    for path, expected in [(args.workbook, config['workbook']['sha256']),
                           (args.geometry_zip, config['geometry']['sha256']),
                           (boundary_path, config['boundary']['sha256'])]:
        if sha(path) != expected:
            raise ValueError(f'Input hash mismatch: {path}')
    for rel, expected in config['review_config_hashes'].items():
        if sha(ROOT / rel) != expected:
            raise ValueError(f'Review configuration changed: {rel}')
    rule = resolve(config['variable'], config['country'], vintage=config['income_vintage'], root=ROOT)
    if rule['runtime_ready'] or rule['classification_id'] != config['expected_classification']:
        raise ValueError('Unexpected classification or runtime state')
    wb = openpyxl.load_workbook(args.workbook, read_only=True, data_only=True)
    table = wb[config['workbook']['sheet']].iter_rows(values_only=True)
    header = next(table)
    rows = []
    for number, values in enumerate(table, 2):
        row = dict(zip(header, values))
        if row['code'] == config['country']:
            row['workbook_row'] = number
            rows.append(row)
    wb.close()
    value_map = {r['geo_code']: r for r in rows}
    if len(rows) != len(value_map) or not rows:
        raise ValueError('Missing or duplicate poverty records')
    boundary = unary_union([shape(f['geometry']) for f in json.loads(boundary_path.read_text())['features']])
    area_transform = Transformer.from_crs(4326, config['area_crs'], always_xy=True).transform
    # Overlay in native WGS84, then project each resulting geometry for area.
    # Transforming the source vertices before overlay creates invalid rings;
    # do not silently repair or snap the original survey geometry.
    area = lambda g: transform(area_transform, g).area / 1e6
    records, geometries = [], []
    with zipfile.ZipFile(args.geometry_zip) as archive:
        if archive.testzip() is not None:
            raise ValueError('ZIP CRC failure')
        stem = config['geometry']['stem']
        crs_wkt = archive.read(stem + '.prj').decode()
        if not CRS.from_wkt(crs_wkt).equals(CRS.from_epsg(4326), ignore_axis_order=True):
            raise ValueError('Unexpected source CRS')
        reader = shapefile.Reader(**{ext: io.BytesIO(archive.read(stem + '.' + ext)) for ext in ('shp', 'shx', 'dbf')})
        total_shapes = len(reader)
        # Read only ASCII country codes globally. The package has no CPG and
        # unrelated names contain non-UTF-8 bytes; do not guess their encoding.
        for identity in reader.iterRecords(fields=['code']):
            if identity[0] != config['country']:
                continue
            geo = reader.record(identity.oid).as_dict()
            row = value_map.get(geo['geo_code'])
            if row is None:
                raise ValueError('Unmatched source geography')
            geom = shape(reader.shape(identity.oid).__geo_interface__)
            if geom.is_empty or not geom.is_valid:
                raise ValueError('Invalid/empty geography; manual review required')
            geometries.append(geom)
            native = row[config['workbook']['field']]
            if native is None or not 0 <= native <= 1:
                raise ValueError('Missing/invalid Haiti poverty value')
            pct = native * rule['binding']['scale'] + rule['binding']['offset']
            records.append({
                'source': row, 'geometry_attributes': geo, 'geometry_record_index': identity.oid,
                'name_exact_match': row['sample'] == geo['geo_name'],
                'poverty_percent': pct, 'provisional_class': preview(rule, pct, unit=rule['unit']),
                'geometry_area_km2': area(geom), 'within_boundary_km2': area(geom.intersection(boundary)),
            })
    ids = [r['geometry_attributes']['geo_code'] for r in records]
    if len(ids) != len(set(ids)) or set(ids) != set(value_map):
        raise ValueError('Join is not one-to-one and complete')
    combined = unary_union(geometries)
    overlap = sum(area(g) for g in geometries) - area(combined)
    result = {
        'country': config['country'], 'classification_id': rule['classification_id'],
        'income_group': rule['context_value'], 'income_vintage': rule['context_vintage'],
        'cutoffs_percent': rule['cuts'], 'status': 'provisional_diagnostic', 'runtime_ready': False,
        'source_archive_records': total_shapes, 'exact_join_count': len(records),
        'source_crs_wkt': crs_wkt, 'geometry_valid_count': len(geometries),
        'name_exact_match_count': sum(r['name_exact_match'] for r in records),
        'class_counts': dict(sorted(Counter(r['provisional_class'] for r in records).items())),
        'survey_years': sorted({r['baseyear'] for r in rows}),
        'lineup_years': sorted({r['lineupyear'] for r in rows}),
        'survey_lineup_gaps': sorted({r['vintage_gap'] for r in rows}),
        'boundary_area_km2': area(boundary), 'source_union_area_km2': area(combined),
        'covered_boundary_km2': area(combined.intersection(boundary)),
        'covered_boundary_percent': 100 * area(combined.intersection(boundary)) / area(boundary),
        'outside_boundary_km2': area(combined.difference(boundary)),
        'uncovered_boundary_km2': area(boundary.difference(combined)),
        'sum_minus_union_area_km2': overlap,
        'records': sorted(records, key=lambda r: r['source']['geo_code']),
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('records', 'source_crs_wkt')}, indent=2))


if __name__ == '__main__':
    main()

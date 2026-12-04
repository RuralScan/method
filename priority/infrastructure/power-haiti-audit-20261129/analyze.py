"""Inspect a pinned OSM power snapshot; never infer network completeness or exposure."""
import collections
import hashlib
import json
import sys
from pathlib import Path
from pyproj import Geod
from shapely import normalize
from shapely.geometry import LineString, shape
from shapely.ops import unary_union
from shapely.strtree import STRtree


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def lines(g):
    if g.geom_type == 'LineString':
        return [g]
    return [p for child in getattr(g, 'geoms', []) for p in lines(child)]


def km(g):
    return sum(GEOD.geometry_length(p) for p in lines(g)) / 1000


GEOD = Geod(ellps='WGS84')
source_path, boundary_path, departments_path, output_path = map(Path, sys.argv[1:])
folder = Path(__file__).resolve().parent
config = json.loads((folder/'config.json').read_text())
pins = json.loads((folder/'inputs.json').read_text())
for path, key in ((source_path, 'power'), (boundary_path, 'boundary'), (departments_path, 'departments')):
    assert sha(path) == pins['sha256'][key], f'Input differs: {key}'
source = json.loads(source_path.read_text())
assert not source.get('remark'), 'Overpass returned an error remark'
boundary = unary_union([shape(f['geometry']) for f in json.loads(boundary_path.read_text())['features']])
departments = {f['properties'][config['department_name_field']]: shape(f['geometry']) for f in json.loads(departments_path.read_text())['features']}
assert boundary.is_valid and all(g.is_valid for g in departments.values())
assert len(departments) == pins['department_count']
national = unary_union(list(departments.values()))
records, review = [], []
counts = collections.Counter({k: 0 for k in ('source_records', 'missing_or_short_geometry', 'empty_or_invalid_geometry', 'nonsimple_source_geometry', 'outside_or_touch_only_pinned_boundary', 'haiti_positive_length_records')})
source_classes = collections.Counter()
classes = {k: {'records': 0, 'mapped_line_km': 0.0} for k in config['power_classes']}
attrs = {k: collections.Counter() for k in config['attribute_fields']}
missing = collections.Counter({k: 0 for k in config['attribute_fields']})
dep = {k: {'intersecting_way_count': 0, 'mapped_line_km': 0.0} for k in sorted(departments)}
national_length = 0.0
national_count = 0
ids = collections.Counter()
exact = collections.defaultdict(list)
for element in source['elements']:
    counts['source_records'] += 1
    assert element['type'] == 'way'
    tags = element.get('tags', {})
    kind = tags.get('power')
    assert kind in classes
    source_classes[kind] += 1
    key = f"way/{element['id']}"
    ids[key] += 1
    coords = [(p['lon'], p['lat']) for p in element.get('geometry', [])]
    if len(coords) < 2:
        counts['missing_or_short_geometry'] += 1
        review.append({'id': key, 'reason': 'missing_or_short_geometry'})
        continue
    geom = LineString(coords)
    if geom.is_empty or not geom.is_valid:
        counts['empty_or_invalid_geometry'] += 1
        review.append({'id': key, 'reason': 'empty_or_invalid_geometry'})
        continue
    if not geom.is_simple:
        counts['nonsimple_source_geometry'] += 1
        review.append({'id': key, 'reason': 'nonsimple_source_geometry'})
    nlen = km(geom.intersection(national))
    national_length += nlen
    national_count += nlen > 0
    clipped = geom.intersection(boundary)
    length = km(clipped)
    if length <= 0:
        counts['outside_or_touch_only_pinned_boundary'] += 1
        continue
    counts['haiti_positive_length_records'] += 1
    classes[kind]['records'] += 1
    classes[kind]['mapped_line_km'] += length
    for field in config['attribute_fields']:
        value = str(tags.get(field, '')).strip()
        attrs[field][value] += 1
        missing[field] += not value
    flags = {k: v for k, v in tags.items() if k in config['review_tag_keys'] or any(k.startswith(p) for p in config['lifecycle_prefixes'])}
    if flags:
        review.append({'id': key, 'reason': 'conflicting_or_lifecycle_tags_need_review', 'tags': flags})
    for name, dgeom in departments.items():
        dlen = km(clipped.intersection(dgeom))
        if dlen > 0:
            dep[name]['intersecting_way_count'] += 1
            dep[name]['mapped_line_km'] += dlen
    exact[normalize(clipped).wkb_hex].append(key)
    records.append({'id': key, 'geometry': clipped, 'length': length, 'tags': tags})
# Geometry overlap means a review candidate, not proof of duplicate circuits.
geoms = [r['geometry'] for r in records]
tree = STRtree(geoms)
overlap = []
topologically_equal = []
for i, geom in enumerate(geoms):
    for j in sorted(int(v) for v in tree.query(geom)):
        if j <= i:
            continue
        shared = geom.intersection(geoms[j])
        shared_length = km(shared)
        if shared_length > 0:
            pair = {'ids': [records[i]['id'], records[j]['id']], 'shared_line_km': shared_length}
            overlap.append(pair)
            if geom.equals(geoms[j]):
                topologically_equal.append(pair['ids'])
all_length = sum(r['length'] for r in records)
covered_length = sum(km(r['geometry'].intersection(national)) for r in records)
union_length = km(unary_union(geoms))
result = {
    'input_sha256': pins['sha256'], 'config_sha256': sha(folder/'config.json'),
    'source_timestamp_utc': source['osm3s']['timestamp_osm_base'],
    'area_selector_timestamp_utc': source['osm3s'].get('timestamp_areas_base'),
    'runtime_ready': False, 'automatic_merge': False, 'exposure_computed': False,
    'national_completeness_established': False, 'geometry_repaired': False,
    'counts': dict(sorted(counts.items())), 'source_classes': dict(sorted(source_classes.items())),
    'haiti_classes': classes, 'haiti_mapped_line_km': all_length,
    'repeated_source_ids': {k: v for k, v in ids.items() if v > 1},
    'exact_normalized_geometry_groups': [v for v in exact.values() if len(v) > 1],
    'topologically_equal_pairs': topologically_equal,
    'positive_length_overlap_pairs': overlap,
    'geometric_union_length_km': union_length,
    'sum_minus_union_length_km': all_length - union_length,
    'missing_attribute_counts': dict(missing),
    'native_attribute_histograms': {k: dict(sorted(v.items())) for k, v in attrs.items()},
    'department_intersections': dep,
    'department_covered_mapped_line_km': covered_length,
    'department_unmatched_mapped_line_km': all_length - covered_length,
    'department_sum_minus_covered_length_km': sum(v['mapped_line_km'] for v in dep.values()) - covered_length,
    'national_boundary_comparison': {'positive_length_records': national_count, 'mapped_line_km': national_length},
    'review_flags': review,
    'method': 'Geodesic WGS84 length of native line geometry clipped to pinned boundary; no snapping, buffering, merging or repair. Department counts may repeat ways crossing boundaries. Union length is a geometry diagnostic, not unique circuits.'
}
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(json.dumps(result, indent=2, ensure_ascii=False)+'\n')
print(json.dumps({k: result[k] for k in ('counts', 'haiti_classes', 'haiti_mapped_line_km', 'missing_attribute_counts', 'national_boundary_comparison', 'review_flags')}, indent=2))

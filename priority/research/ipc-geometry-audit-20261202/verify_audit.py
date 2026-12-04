"""Offline consistency checks for the bounded IPC geometry diagnostic."""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
for name, expected in json.loads((HERE / 'manifest.json').read_text()).items():
    assert sha(HERE / name) == expected, name
contract = json.loads((HERE / 'contract.json').read_text())
for name, expected in contract['inputs'].items():
    assert sha(ROOT / name) == expected, name
data = json.loads((HERE / 'inspection.json').read_text())
with (ROOT / 'priority/research/food-insecurity-approval-20261127/classes.csv').open() as stream:
    classes = {int(r['native_ipc_acute_area_phase']): r for r in csv.DictReader(stream)}
assert data['runtime_ready'] is False and data['repair_adopted'] is False
assert len(data['areas']) == len({r['area_id'] for r in data['areas']}) == data['unique_areas'] == 30
assert sum(len(r['source_feature_indices']) for r in data['areas']) == data['feature_count'] == 35
assert sum(r['population'] for r in data['areas']) == data['deduplicated_population']
assert sum(r['phase3_plus_population'] for r in data['areas']) == data['deduplicated_phase3_plus_population']
assert dict(Counter(r['geometry_status'] for r in data['areas'])) == data['geometry_status_counts']
for row in data['areas']:
    rule = classes[row['phase']]
    assert row['approved_phase_crosswalk_label'] == rule['display_class']
    assert row['critical_phase_5'] == (rule['critical_phase_5'] == 'true')
    assert row['spatial_score'] is None
    assert [row['from_date'], row['thru_date']] == data['period']
assert classes[5]['critical_phase_5'] == 'true' and classes[5]['ordinal_code'] == '3'
for result in (data['native_valid_polygons_only'], data['candidate_repaired_polygons']):
    conflict_sum = sum(p['overlap_km2'] for p in result['pairs'] if p['different_native_phase'])
    assert 0 < result['cross_phase_overlap_union_km2'] <= conflict_sum + 1e-6
    assert all(p['different_native_phase'] == (p['left']['phase'] != p['right']['phase']) for p in result['pairs'])
assert all(r['repair_adopted'] is False and r['method_topologically_equal'] for r in data['repair_diagnostics'])
assert len(data['point_location_checks']) == 13
print('PASS: pinned inputs, 30-area deduplication, approved class/flag records, overlap diagnostics; repairs and spatial release remain held.')

"""Check pinned diagnostic outputs offline; does not activate analytical rules."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'priority'))
from context_rules import resolve, preview

sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
for name, expected in json.loads((HERE / 'manifest.json').read_text()).items():
    assert sha(HERE / name) == expected, name
config = json.loads((HERE / 'contract.json').read_text())
for name, expected in config['review_config_hashes'].items():
    assert sha(ROOT / name) == expected, name
assert sha(ROOT / config['boundary']['path']) == config['boundary']['sha256']
data = json.loads((HERE / 'inspection.json').read_text())
rule = resolve(config['variable'], config['country'], vintage=config['income_vintage'], root=ROOT)
assert data['runtime_ready'] is False and rule['runtime_ready'] is False
assert data['classification_id'] == rule['classification_id']
assert data['cutoffs_percent'] == rule['cuts']
assert data['class_counts'] == dict(Counter(r['provisional_class'] for r in data['records']))
assert len(data['records']) == data['exact_join_count'] == data['geometry_valid_count'] == 10
assert len({r['source']['geo_code'] for r in data['records']}) == 10
for row in data['records']:
    source = row['source']
    assert source['geo_code'] == row['geometry_attributes']['geo_code']
    assert source['sample'] == row['geometry_attributes']['geo_name']
    assert source['baseyear'] == 2012 and source['lineupyear'] == 2024
    assert source['vintage_gap'] == source['lineupyear'] - source['baseyear']
    assert row['poverty_percent'] == source[config['workbook']['field']] * rule['binding']['scale'] + rule['binding']['offset']
    assert row['provisional_class'] == preview(rule, row['poverty_percent'], unit=rule['unit'])
# Numerical area bookkeeping, not an analytical inclusion threshold.
assert abs(data['covered_boundary_km2'] + data['uncovered_boundary_km2'] - data['boundary_area_km2']) < 0.01
assert abs(data['covered_boundary_km2'] + data['outside_boundary_km2'] - data['source_union_area_km2']) < 0.01
assert 0 < data['covered_boundary_percent'] < 100
print('PASS: audit hashes, ten exact joins, source periods, contextual classifications and area reconciliation; runtime remains false.')

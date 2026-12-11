"""Validate the closed pilot against its contract and frozen source audits, offline."""
import copy
import hashlib
import json
import math
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

ROOT = Path(__file__).resolve().parents[2]
P = ROOT / 'priority/infrastructure/artibonite-pilot-20261211'

def read(name):
    return json.loads((P / name).read_text())

schema = json.loads((ROOT / 'data-model/infrastructure-exposure.schema.json').read_text())
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)
pilot = read('pilot.json')
validator.validate(pilot)
for name, metadata in read('provenance.json').items():
    assert hashlib.sha256((P / name).read_bytes()).hexdigest() == metadata['archived_sha256'], name
raw = read('electrical-wb25.json')
review = {r['osm_id']: r for r in read('electrical-review.json')}
records = {r['record_id']: r for r in pilot['electrical_records']}
assert len(records) == len(pilot['electrical_records']) == len(raw['records']) == len(review) == 18
for r in raw['records']:
    n = records[r['id']]
    assert n['flags'] == r['flags']
    assert n['positive_depth_overlap'] == r['positive_depth_overlap']
    assert n['blank_overlap'] == r['has_blank_overlap']
    assert n['depth_m'] == r['point_depth_or_polygon_max_positive_depth_m']
    assert n['area_by_class_m2'] == r['area_by_class_m2']
    assert n['reporting_group'] == r['reporting_group']
    assert n['parent_record_ids'] == r['parents'] and n['child_record_ids'] == r['children']
    assert n['identity_review_status'] == review[r['id']]['review_status']
    assert n['review_note'] == review[r['id']]['review_note']
    assert not n['position_verified'] and not n['operation_verified'] and not n['capacity_verified']
    if n['positive_depth_overlap']:
        assert n['depth_m'] > 0 and n['deepest_positive_band'] is not None
    else:
        assert n['depth_m'] is None and n['deepest_positive_band'] is None
    for parent in n['parent_record_ids']:
        assert n['record_id'] in records[parent]['child_record_ids']
    for child in n['child_record_ids']:
        assert n['record_id'] in records[child]['parent_record_ids']
assert sum(r['positive_depth_overlap'] for r in records.values() if r['reporting_group'] == 'site') == 5
assert sum(r['positive_depth_overlap'] for r in records.values() if r['reporting_group'] == 'component_or_generator_record') == 4
assert sum(r['positive_depth_overlap'] for r in records.values() if r['reporting_group'] == 'held_identity_record') == 1
assert sum(r['blank_overlap'] and not r['positive_depth_overlap'] for r in records.values()) == 8
assert sum(r['blank_overlap'] and r['positive_depth_overlap'] for r in records.values()) == 1
assert not any(r['valid_zero_overlap'] for r in records.values())
assert raw['verification']['checked_records'] == 18
assert max(x.get('max_area_difference_m2', 0) for x in raw['verification']['checks']) < 0.001
assert pilot['hazard']['return_period_years'] == 25 and pilot['hazard']['source'] == 'World Bank Haiti'
assert pilot['scope']['boundary_sha256'] == read('power-wb.json')['department_sha256']
keys = [(r['asset_type'], r['reporting_group']) for r in pilot['summaries']]
assert len(keys) == len(set(keys)) == 12
for s in pilot['summaries']:
    assert math.isclose(s['positive_quantity'] + s['blank_only_quantity'], s['mapped_quantity'], abs_tol=1e-7)
    if s['positive_with_blank_quantity'] is not None:
        assert s['positive_with_blank_quantity'] <= s['positive_quantity']
    if s['reporting_group'] == 'separate_inventory':
        g = read('ground-assets-wb.json')['scenarios']['RP25']['assets'][s['asset_type']]
        assert s['mapped_quantity'] == g['mapped_records'] and s['positive_quantity'] == g['positive_depth_records']
        assert s['blank_only_quantity'] == g['outside_mapped_flood_footprint_records']
        assert s['positive_with_blank_quantity'] == g['positive_depth_with_portions_outside_mapped_footprint']
    elif s['reporting_group'] == 'route':
        p = read('power-wb.json')
        assert s['unit'] == 'km' and s['mapped_quantity'] == p['mapped_inventory_km']
        assert s['positive_quantity'] == p['scenarios']['RP25']['positive_depth_km']
    else:
        rr = [r for r in records.values() if r['asset_type'] == s['asset_type'] and r['reporting_group'] == s['reporting_group']]
        assert s['mapped_quantity'] == len(rr)
        assert s['positive_quantity'] == sum(r['positive_depth_overlap'] for r in rr)
        assert s['blank_only_quantity'] == sum(not r['positive_depth_overlap'] and r['blank_overlap'] for r in rr)
# Contract must fail closed: no hidden scoring, zero-filled unknown denominator, or invented band.
for mutate in (
    lambda p: p['priority'].update(score=0),
    lambda p: p['summaries'][0].update(assessed_domain_exposure_pct=0),
    lambda p: p['electrical_records'][0].update(deepest_positive_band='dry'),
    lambda p: p.update(runtime_activated=True),
):
    bad = copy.deepcopy(pilot)
    mutate(bad)
    try:
        validator.validate(bad)
    except ValidationError:
        pass
    else:
        raise AssertionError('Unsafe pilot state passed contract validation')
print('PASS: closed infrastructure pilot schema, 10 archive hashes, 18 record reviews, 12 source-derived summaries, hierarchy, coverage and four fail-closed cases.')

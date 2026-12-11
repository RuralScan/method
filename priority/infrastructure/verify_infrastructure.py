"""Check frozen Haiti infrastructure provenance and reporting invariants offline."""
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
folder = ROOT / 'roads-haiti-audit-20261127'
manifest = json.loads((folder/'manifest.json').read_text())
for name, expected in manifest.items():
    assert hashlib.sha256((folder/name).read_bytes()).hexdigest() == expected, name
for script in folder.glob('*.py'):
    compile(script.read_text(), str(script), 'exec')
result = json.loads((folder/'inspection.json').read_text())
boundary = ROOT.parent/'research/haiti-diagnostic-inputs-20261126/boundary.json'
assert result['boundary_sha256'] == hashlib.sha256(boundary.read_bytes()).hexdigest()
assert result['osm_acquisition_sha256'] == manifest['acquisition.json']
assert result['national_zip_sha256'] == json.loads((folder/'inputs.json').read_text())['national_zip_sha256']
assert result['runtime_ready'] is False
assert result['hazard_overlay_performed'] is False
assert result['opportunity_space_overlay_performed'] is False
for source in ('osm', 'cnigs'):
    data = result[source]
    counts = data['counts']
    groups = data['haiti_classes']
    records = counts['haiti_positive_length_records']
    assert records == sum(group['records'] for group in groups.values())
    assert 0 < records <= counts['source_records']
    assert all(math.isfinite(group['mapped_line_km']) and group['mapped_line_km'] >= 0 for group in groups.values())
    assert abs(sum(group['mapped_line_km'] for group in groups.values()) - data['all_classes_mapped_line_km']) < 1e-5
    assert data['haiti_distinct_nonblank_ids'] + data['haiti_extra_records_sharing_nonblank_id'] + data['haiti_blank_id_records'] == records
    assert all(0 <= count <= records for count in data['haiti_blank_attribute_counts'].values())
    assert counts.get('exact_duplicate_clipped_geometry_records', 0) <= records
    assert data['geometry_repaired'] is False and data['deduplication_applied'] is False
assert result['cnigs']['class_field'] == 'type_tronc'
assert result['cnigs']['id_field'] == 'OBJECTID'
assert result['cnigs']['haiti_blank_attribute_counts']['cod_tronc'] == result['cnigs']['counts']['haiti_positive_length_records']
print(f'PASS: {len(manifest)} road-audit hashes, source/boundary pins, class/length/identity totals; no exposure or runtime activation.')

folder = ROOT / 'facilities-haiti-audit-20261127'
manifest = json.loads((folder/'manifest.json').read_text())
for name, expected in manifest.items():
    assert hashlib.sha256((folder/name).read_bytes()).hexdigest() == expected, name
for script in folder.glob('*.py'):
    compile(script.read_text(), str(script), 'exec')
result = json.loads((folder/'inspection.json').read_text())
review = json.loads((folder/'review_summary.json').read_text())
assert result['input_sha256']['boundary.json'] == hashlib.sha256(boundary.read_bytes()).hexdigest()
assert result['input_sha256']['config.json'] == manifest['config.json']
assert result['input_sha256']['departments.geojson'] == json.loads((folder/'departments-acquisition.json').read_text())['sha256']
assert result['runtime_ready'] is False and result['automatic_merge'] is False and result['exposure_computed'] is False
assert result['department_features'] == 10
for source, data in result['sources'].items():
    inside = data['states'].get('in_haiti', 0)
    assert sum(data['states'].values()) == data['records']
    assert sum(data['classes_in_haiti'].values()) == inside
    assert sum(sum(v.values()) for v in data['department_class_counts'].values()) == inside
    assert sum(data['classes_in_national_boundary'].values()) == data['inside_national_department_union']
    assert sum(data['national_department_counts'].values()) == data['inside_national_department_union']
    assert inside + data['inside_national_but_outside_pinned'] - data['inside_pinned_but_outside_national'] == data['inside_national_department_union']
    groups = data['exact_geometry_groups_in_haiti']
    assert sum(len(g)-1 for g in groups) == data['exact_geometry_excess_in_haiti']
    assert all(len(g) > 1 and len(set(g)) == len(g) for g in groups)
    assert len({key for g in groups for key in g}) == sum(len(g) for g in groups)
assert sum(result['osm_point_polygon_by_theme_name'].values()) == result['osm_point_polygon_pairs']
assert sum(result['osm_polygon_overlap_by_theme_name'].values()) == result['osm_polygon_overlap_pairs']
assert review['decision'] == 'unresolved_candidates_not_deleted'
assert len(review['same_name_point_polygon_pairs']) == sum(v for k,v in result['osm_point_polygon_by_theme_name'].items() if k.endswith('same_normalized_name'))
assert review['point_polygon_pair_counts'] == result['osm_point_polygon_by_theme_name']
assert review['polygon_overlap_pair_counts'] == result['osm_polygon_overlap_by_theme_name']
assert result['paho_department_mismatch_count'] <= result['sources']['paho']['states']['in_haiti']
print(f'PASS: {len(manifest)} facility-audit hashes, both boundary counts, source/class totals and unresolved duplicate flags; no automatic merge or exposure.')

folder = ROOT / 'power-haiti-audit-20261129'
manifest = json.loads((folder/'manifest.json').read_text())
for name, expected in manifest.items():
    assert hashlib.sha256((folder/name).read_bytes()).hexdigest() == expected, name
compile((folder/'analyze.py').read_text(), str(folder/'analyze.py'), 'exec')
result = json.loads((folder/'inspection.json').read_text())
pins = json.loads((folder/'inputs.json').read_text())
assert result['input_sha256'] == pins['sha256']
assert pins['sha256']['boundary'] == hashlib.sha256(boundary.read_bytes()).hexdigest()
assert result['config_sha256'] == manifest['config.json']
for flag in ('runtime_ready', 'automatic_merge', 'exposure_computed', 'national_completeness_established', 'geometry_repaired'):
    assert result[flag] is False
counts = result['counts']
assert counts['source_records'] == sum(result['source_classes'].values())
assert counts['source_records'] == sum(counts[k] for k in ('missing_or_short_geometry', 'empty_or_invalid_geometry', 'outside_or_touch_only_pinned_boundary', 'haiti_positive_length_records'))
assert counts['haiti_positive_length_records'] == sum(x['records'] for x in result['haiti_classes'].values())
assert abs(result['haiti_mapped_line_km'] - sum(x['mapped_line_km'] for x in result['haiti_classes'].values())) < 1e-8
assert len(result['department_intersections']) == pins['department_count']
assert abs(result['department_covered_mapped_line_km'] + result['department_unmatched_mapped_line_km'] - result['haiti_mapped_line_km']) < 1e-8
assert abs(sum(x['mapped_line_km'] for x in result['department_intersections'].values()) - result['department_covered_mapped_line_km'] - result['department_sum_minus_covered_length_km']) < 1e-8
for field, values in result['native_attribute_histograms'].items():
    assert sum(values.values()) == counts['haiti_positive_length_records']
    assert result['missing_attribute_counts'][field] == values.get('', 0)
assert result['geometric_union_length_km'] <= result['haiti_mapped_line_km'] + 1e-8
assert all(len(set(pair['ids'])) == 2 and math.isfinite(pair['shared_line_km']) and pair['shared_line_km'] > 0 for pair in result['positive_length_overlap_pairs'])
assert all(math.isfinite(x['mapped_line_km']) and x['mapped_line_km'] >= 0 for x in result['department_intersections'].values())
print(f'PASS: {len(manifest)} power-audit hashes, source/configuration pins, attribute/length totals and unresolved flags; no merge, completeness or exposure claim.')

folder = ROOT / 'buildings-haiti-audit-20261201'
manifest = json.loads((folder/'manifest.json').read_text())
for name, expected in manifest.items():
    assert hashlib.sha256((folder/name).read_bytes()).hexdigest() == expected, name
for script in folder.glob('*.py'):
    compile(script.read_text(), str(script), 'exec')
result = json.loads((folder/'inspection.json').read_text())
pins = json.loads((folder/'inputs.json').read_text())
acquisition = json.loads((folder/'jeremie-acquisition.json').read_text())
receipt = json.loads((folder/'archive-receipt.json').read_text())
presence = json.loads((folder/'department_presence.json').read_text())
status = json.loads((folder/'query-status.json').read_text())
assert pins['boundary_sha256'] == hashlib.sha256(boundary.read_bytes()).hexdigest()
assert result['config_sha256'] == manifest['config.json']
assert result['input_sha256']['google_jeremie.geojson'] == acquisition['sha256'] == pins['google_jeremie_sha256']
assert result['historical_zip_sha256'] == pins['historical_zip_sha256']
assert result['review_queue_sha256'] == receipt['member_sha256']['analysis/review_queue.json']
for key, expected in result['input_sha256'].items():
    assert receipt['member_sha256'][key] == expected
assert receipt['zip_crc_and_member_hashes_verified'] is True
assert len(presence) == len({x['department'] for x in presence}) == 10
assert all(x['sample_count'] == 1 and x['at_least_one_footprint'] is True for x in presence)
assert status['national_count'] == 'held_read_timeout'
assert status['national_duplicate_geometry_check'] == 'not_completed'
assert status['automatic_fallback_to_zero'] is False
assert result['runtime_ready'] is False and result['automatic_merge'] is False and result['accuracy_validation'] is False
assert sum(acquisition['pages']) == acquisition['features'] == result['sources']['google']['counts']['source_records']
for source, data in result['sources'].items():
    assert data['counts']['source_records'] == sum(v for k, v in data['counts'].items() if k != 'source_records')
    assert math.isfinite(data['sum_clipped_footprint_m2']) and data['sum_clipped_footprint_m2'] > 0
    assert all(len(group) > 1 for group in data['exact_normalized_geometry_groups'])
g = result['sources']['google']
assert 0 <= g['passes_tile_precision_threshold'] <= g['confidence_passing_display_cutoff'] <= g['counts']['positive_area_records']
for data in result['cross_source_overlap'].values():
    assert 0 <= data['google_with_any_historical_overlap'] <= data['google_records']
    assert 0 <= data['historical_with_any_google_overlap'] <= data['historical_records']
    assert data['positive_overlap_pairs'] >= max(data['google_with_any_historical_overlap'], data['historical_with_any_google_overlap'])
assert result['cross_source_overlap']['tile_precision_threshold']['google_records'] == g['passes_tile_precision_threshold']
print(f'PASS: {len(manifest)} building-audit hashes, 18-page acquisition, 10 bounded presence checks, local geometry/overlap totals and explicit national-query holds.')

folder = ROOT / 'buildings-national-audit-20261202'
manifest = json.loads((folder/'manifest.json').read_text())
for name, expected in manifest.items():
    assert hashlib.sha256((folder/name).read_bytes()).hexdigest() == expected, name
for script in folder.glob('*.py'):
    compile(script.read_text(), str(script), 'exec')
result = json.loads((folder/'inspection.json').read_text())
inputs = json.loads((folder/'inputs.json').read_text())
source = json.loads((folder/'acquisition.json').read_text())
receipt = json.loads((folder/'archive-receipt.json').read_text())
routes = json.loads((folder/'route_comparison.json').read_text())
verification = json.loads((folder/'verification.json').read_text())
container = json.loads((folder/'container.json').read_text())
assert source['sha256'] == result['input_sha256']['archive'] == inputs['source_archive_sha256']
assert source['bytes'] == 239168926
assert result['config_sha256'] == routes['config_sha256'] == manifest['config.json']
assert result['input_sha256']['boundary'] == hashlib.sha256(boundary.read_bytes()).hexdigest()
assert result['source_features'] == container['info']['hti_buildings']['features']
assert result['source_empty_geometry'] + result['source_invalid_nonempty_geometry'] == len(result['invalid_or_empty_ids'])
assert 0 <= result['pinned_haiti_positive_area_records'] <= result['source_features']
assert result['pinned_haiti_positive_area_records'] + result['national_only_records'] - result['pinned_only_records'] == result['national_union_positive_area_records']
for field, total in [('records', 'pinned_haiti_positive_area_records'), ('confidence_passing_display_cutoff', 'pinned_haiti_confidence_passing_display_cutoff'), ('passing_tile_precision_threshold', 'pinned_haiti_passing_tile_precision_threshold')]:
    assert sum(x[field] for x in result['department_counts'].values()) == result[total]
assert sum(x['centroid_records'] for x in result['tile_statistics'].values()) == result['pinned_haiti_positive_area_records']
assert sum(x['passing'] for x in result['tile_statistics'].values()) == result['pinned_haiti_passing_tile_precision_threshold']
assert result['source_exact_duplicate_excess_records'] == sum(len(x)-1 for x in result['source_exact_normalized_geometry_groups'])
assert 0 <= result['pinned_haiti_passing_tile_precision_threshold'] <= result['pinned_haiti_confidence_passing_display_cutoff'] <= result['pinned_haiti_positive_area_records']
assert result['overlap_queue_sha256'] == receipt['member_sha256']['analysis/overlap_pairs.jsonl']
assert routes['candidate_queue_sha256'] == receipt['member_sha256']['analysis/route_candidate_pairs.json']
assert result['jeremie_subset_sha256'] == routes['input_sha256']['hdx']
assert routes['hdx_records'] == result['jeremie_positive_area_records']
assert routes['single_best_candidates'] + routes['gee_without_positive_overlap'] + routes['gee_tied_best_candidates'] == routes['gee_records']
assert routes['mutual_unique_best_candidates']['count'] <= min(routes['gee_records'], routes['hdx_records'])
assert routes['accepted_identity_join'] is False
for flag in ('runtime_ready', 'automatic_merge', 'inventory_completeness_established', 'hazard_exposure_computed'):
    assert result[flag] is False
assert verification['full_inventory_replay_exact'] and verification['national_overlap_queue_replay_exact'] and verification['cross_route_replay_exact']
assert receipt['zip_crc_and_member_hashes_verified'] is True
print(f'PASS: {len(manifest)} national-building hashes, full source/department/threshold totals, source-route comparison and exact replay receipts; no automatic source swap or merge.')

# Additive closed-pilot output contract; never activates runtime or priority scoring.
import runpy
runpy.run_path(str(ROOT / 'verify_pilot.py'), run_name='__main__')

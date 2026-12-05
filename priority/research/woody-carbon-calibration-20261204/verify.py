"""Independently check retained histogram, weighted boundaries and Haiti results."""
import collections
import csv
from decimal import Decimal
import hashlib
import json
from pathlib import Path

from calibrate import classify

ROOT = Path(__file__).resolve().parent


def main():
    manifest = json.loads((ROOT / 'manifest.json').read_text())
    for name, expected in manifest.items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name
    config = json.loads((ROOT / 'config.json').read_text())
    summary = json.loads((ROOT / 'summary.json').read_text())
    assert summary['source_md5'] == config['source_md5']
    assert summary['source_bytes'] == config['source_bytes']
    assert summary['config_sha256'] == hashlib.sha256((ROOT / 'config.json').read_bytes()).hexdigest()
    with (ROOT / 'reference_histogram.csv').open(newline='') as f:
        histogram = list(csv.DictReader(f))
    with (ROOT / 'proposed_classes.csv').open(newline='') as f:
        classes = list(csv.DictReader(f))
    assert sum(int(r['n_cells']) for r in histogram) == summary['grid_counts']['positive_loss_cells_any_valid_flag']
    assert summary['grid_counts']['valid_numeric_cells'] + summary['grid_counts']['invalid_cells'] == summary['grid_counts']['all_grid_cells']
    assert sum(summary['valid_numeric_quality_counts'].values()) == summary['grid_counts']['valid_numeric_cells']
    multiplier = Decimal(str(config['carbon_fraction']))
    for row in histogram:
        assert int(row['n_cells']) > 0 and Decimal(row['area_km2']) > 0
        assert Decimal(row['loss_tC_ha']) == Decimal(row['loss_Mg_dry_matter_ha']) * multiplier
    configurations = {'primary': config['eligible_quality_flags'], **config['sensitivity_quality_flags']}
    for name, flags in configurations.items():
        bins = collections.defaultdict(Decimal)
        n = 0
        for row in histogram:
            if int(row['quality_flag']) in flags:
                bins[int(row['loss_Mg_dry_matter_ha'])] += Decimal(row['area_km2'])
                n += int(row['n_cells'])
        total = sum(bins.values())
        cuts = []
        for p in config['quantile_probabilities']:
            numerator, denominator = map(Decimal, p.split('/'))
            target = total * numerator / denominator
            cumulative = Decimal(0)
            for magnitude, area in sorted(bins.items()):
                previous = cumulative
                cumulative += area
                if cumulative >= target:
                    assert previous < target <= cumulative
                    cuts.append(magnitude)
                    break
        result = summary['reference_and_sensitivity'][name]
        assert cuts == result['cutoffs_Mg_dry_matter_ha']
        assert n == result['n_positive']
        assert [float(Decimal(x) * multiplier) for x in cuts] == result['cutoffs_tC_ha']
        assert sum(v['n'] for v in result['classes'].values()) == n
    approval = json.loads((ROOT / 'approval-20261204.json').read_text())
    assert approval['classification_status'] == 'approved' and approval['runtime_ready'] is False
    assert approval['soil_woody_combination'] == 'not_approved'
    assert approval['cutoffs_tC_ha'] == summary['reference_and_sensitivity']['primary']['cutoffs_tC_ha']
    assert approval['eligible_quality_flags'] == config['eligible_quality_flags']
    assert approval['carbon_fraction'] == config['carbon_fraction']
    assert approval['calibration_config_sha256'] == summary['config_sha256']
    assert approval['historical_proposal_sha256'] == hashlib.sha256((ROOT / 'proposed_classes.csv').read_bytes()).hexdigest()
    with (ROOT / 'approved_classes.csv').open(newline='') as f:
        approved = list(csv.DictReader(f))
    expected = [dict(row, status=('approved_interpretation_2026-12-04'
                if row['classification'] in {'low', 'medium', 'high'} else row['status'])) for row in classes]
    assert approved == expected  # Acceptance changes status, never the calibrated boundaries.
    cuts = summary['reference_and_sensitivity']['primary']['cutoffs_Mg_dry_matter_ha']
    assert Decimal(classes[0]['upper_inclusive_tC_ha']) == Decimal(cuts[0]) * multiplier
    assert Decimal(classes[1]['lower_exclusive_tC_ha']) == Decimal(cuts[0]) * multiplier
    assert Decimal(classes[1]['upper_inclusive_tC_ha']) == Decimal(cuts[1]) * multiplier
    assert Decimal(classes[2]['lower_exclusive_tC_ha']) == Decimal(cuts[1]) * multiplier
    assert classify(-cuts[0], 1, 1, cuts) == 'low'
    assert classify(-(cuts[0]+1), 1, 2, cuts) == 'medium'
    assert classify(-cuts[1], 1, 2, cuts) == 'medium'
    assert classify(-(cuts[1]+1), 1, 1, cuts) == 'high'
    assert classify(0, 0, 0, cuts) == 'not_assessed_zero_or_background'
    assert classify(1, 1, 4, cuts) == 'no_modelled_net_decline'
    assert classify(-1, 1, 3, cuts) == 'not_assessed_unreliable_change'
    assert classify(0, 1, 2, cuts) == 'not_assessed_sign_quality_mismatch'
    assert classify(-32768, 1, 1, cuts) == 'not_assessed_invalid'
    with (ROOT / 'haiti_samples.csv').open(newline='') as f:
        haiti = list(csv.DictReader(f))
    for row in haiti:
        assert classify(*[int(row[k]) for k in ['nc_diff','nc_diff_sd','nc_diff_qf']], cuts) == row['classification']
    unique = {(r['row'], r['col']): r for r in haiti}
    observed = dict(collections.Counter(r['classification'] for r in unique.values()))
    assert observed == summary['haiti_diagnostic']['classes_unique_cells']
    for field, old in [('nc_diff','DIFF'), ('nc_diff_sd','DIFF_SD'), ('nc_diff_qf','DIFF_QF')]:
        assert sum(int(r[field]) != int(r[old]) for r in haiti) == summary['haiti_diagnostic']['geotiff_comparison'][field[3:]]['mismatch_locations']
    for script in ROOT.glob('*.py'):
        compile(script.read_text(), str(script), 'exec')
    print('PASS: retained hashes; source/config pins; independent Decimal-weighted CDF; carbon conversion; exact boundaries; approval scope and unchanged cuts; quality/missing/zero handling; Haiti classifications and format comparison.')


if __name__ == '__main__':
    main()

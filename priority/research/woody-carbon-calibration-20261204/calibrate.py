"""Reproduce proposed woody-carbon classes from the checksum-pinned global raster.

This research audit does not activate schema/runtime rules. All analytical choices
are read from config.json. Source values are retained as integer dry-biomass change.
"""
import argparse
import collections
import csv
from fractions import Fraction
import hashlib
import json
from pathlib import Path

import netCDF4
import numpy as np

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / 'config.json').read_text())


def file_hash(path, algorithm):
    h = hashlib.new(algorithm)
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def valid_arrays(d, sd, flag):
    return ((d >= CONFIG['diff_valid_range'][0]) &
            (d <= CONFIG['diff_valid_range'][1]) &
            (sd >= CONFIG['sd_valid_range'][0]) &
            (sd <= CONFIG['sd_valid_range'][1]) &
            np.isin(flag, CONFIG['quality_valid_values']))


def weighted_cuts(area):
    """First observed magnitude reaching each target cumulative area."""
    cumulative = np.cumsum(area, dtype=np.float64)
    assert cumulative[-1] > 0
    return [int(np.searchsorted(cumulative, float(Fraction(p)) * cumulative[-1], side='left'))
            for p in CONFIG['quantile_probabilities']]


def carbon(dry_mass):
    return float(Fraction(int(dry_mass)) * Fraction(str(CONFIG['carbon_fraction'])))


def classify(d, sd, flag, cuts):
    if not bool(valid_arrays(np.array(d), np.array(sd), np.array(flag))):
        return 'not_assessed_invalid'
    if flag in CONFIG['eligible_quality_flags'] and d < 0:
        loss = -d
        return 'low' if loss <= cuts[0] else 'medium' if loss <= cuts[1] else 'high'
    if flag in CONFIG['zero_stock_flags'] and d == 0:
        return 'not_assessed_zero_or_background'
    if flag in CONFIG['gain_flags'] and d >= 0:
        return 'no_modelled_net_decline'
    if flag in CONFIG['unreliable_flags']:
        return 'not_assessed_unreliable_change'
    return 'not_assessed_sign_quality_mismatch'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--haiti', type=Path, default=ROOT.parent / 'woody-carbon-classification-20261204/haiti_tiff_samples.csv')
    args = parser.parse_args()
    assert args.source.stat().st_size == CONFIG['source_bytes'], 'Incomplete source file'
    md5 = file_hash(args.source, 'md5')
    assert md5 == CONFIG['source_md5'], 'Source does not match pinned producer checksum'
    args.out.mkdir(exist_ok=True, parents=True)
    size = -CONFIG['diff_valid_range'][0] + 1
    count_hist = np.zeros((max(CONFIG['quality_valid_values']) + 1, size), dtype=np.int64)
    area_hist = np.zeros((max(CONFIG['quality_valid_values']) + 1, size), dtype=np.float64)
    flag_counts = collections.Counter()
    totals = collections.Counter()
    max_loss = 0
    with netCDF4.Dataset(args.source) as ds:
        ds.set_auto_maskandscale(False)
        assert ds.product_version == CONFIG['source_product_version']
        assert ds.id == CONFIG['source_filename']
        assert str(CONFIG['period_start']) in ds.title and str(CONFIG['period_end']) in ds.title
        for key in ['diff', 'diff_sd', 'diff_qf']:
            assert int(ds[key]._FillValue) == CONFIG['missing_value']
            assert 'scale_factor' not in ds[key].ncattrs()
            assert 'add_offset' not in ds[key].ncattrs()
        assert float(ds['diff'].valid_min) == CONFIG['diff_valid_range'][0]
        assert float(ds['diff'].valid_max) == CONFIG['diff_valid_range'][1]
        assert float(ds['diff_sd'].valid_min) == CONFIG['sd_valid_range'][0]
        assert float(ds['diff_sd'].valid_max) == CONFIG['sd_valid_range'][1]
        assert ds['diff'].units == ds['diff_sd'].units == 'Mg/ha'
        lat = np.asarray(ds['lat'][:], dtype=np.float64)
        lon = np.asarray(ds['lon'][:], dtype=np.float64)
        lat_bounds = np.asarray(ds['lat_bnds'][:], dtype=np.float64)
        lon_bounds = np.asarray(ds['lon_bnds'][:], dtype=np.float64)
        step = CONFIG['grid_degrees']
        assert np.allclose(np.diff(lat), -step) and np.allclose(np.diff(lon), step)
        assert np.allclose(np.abs(lon_bounds[:, 1] - lon_bounds[:, 0]), step)
        assert np.allclose(np.mean(lat_bounds, axis=1), lat)
        assert np.allclose(np.mean(lon_bounds, axis=1), lon)
        area_by_row = (CONFIG['earth_radius_m'] ** 2 * np.radians(step) *
                       np.abs(np.diff(np.sin(np.radians(lat_bounds)), axis=1)[:, 0]) / 1e6)
        assert np.all(area_by_row > 0)
        shape = ds['diff'].shape
        assert shape == (1, len(lat), len(lon))
        rows_per_read = CONFIG['block_rows']
        for start in range(0, len(lat), rows_per_read):
            end = min(start + rows_per_read, len(lat))
            d = np.asarray(ds['diff'][0, start:end, :])
            sd = np.asarray(ds['diff_sd'][0, start:end, :])
            qf = np.asarray(ds['diff_qf'][0, start:end, :])
            valid = valid_arrays(d, sd, qf)
            totals['all_grid_cells'] += d.size
            totals['valid_numeric_cells'] += int(valid.sum())
            totals['invalid_cells'] += int((~valid).sum())
            positive = valid & (d < 0)
            totals['positive_loss_cells_any_valid_flag'] += int(positive.sum())
            for flag in CONFIG['quality_valid_values']:
                flag_counts[str(flag)] += int((valid & (qf == flag)).sum())
                rr, cc = np.nonzero(positive & (qf == flag))
                magnitudes = -d[rr, cc].astype(np.int32)
                if not len(magnitudes):
                    continue
                max_loss = max(max_loss, int(magnitudes.max()))
                count_hist[flag] += np.bincount(magnitudes, minlength=size)
                area_hist[flag] += np.bincount(magnitudes, weights=area_by_row[start + rr], minlength=size)
            if start % (rows_per_read * 10) == 0:
                print('rows', end, '/', len(lat), flush=True)

        configs = {'primary': CONFIG['eligible_quality_flags'], **CONFIG['sensitivity_quality_flags']}
        results = {}
        for name, flags in configs.items():
            count = count_hist[flags].sum(axis=0)
            area = area_hist[flags].sum(axis=0)
            cuts = weighted_cuts(area)
            assert 0 < cuts[0] < cuts[1]
            intervals = {'low': (1, cuts[0] + 1), 'medium': (cuts[0] + 1, cuts[1] + 1), 'high': (cuts[1] + 1, size)}
            results[name] = {'quality_flags': flags, 'n_positive': int(count.sum()), 'area_km2': float(area.sum()),
                             'cutoffs_Mg_dry_matter_ha': cuts, 'cutoffs_tC_ha': [carbon(x) for x in cuts],
                             'classes': {label: {'n': int(count[a:b].sum()), 'area_km2': float(area[a:b].sum())}
                                         for label, (a, b) in intervals.items()}}
        # A diagnostic comparison to equal-pixel weighting; never used as primary cuts.
        primary_count = count_hist[CONFIG['eligible_quality_flags']].sum(axis=0)
        results['primary_equal_pixel_weighting'] = {'cutoffs_Mg_dry_matter_ha': weighted_cuts(primary_count)}
        cuts = results['primary']['cutoffs_Mg_dry_matter_ha']

        with args.haiti.open(newline='') as f:
            haiti = list(csv.DictReader(f))
        rr = np.array([int(r['row']) for r in haiti]); cc = np.array([int(r['col']) for r in haiti])
        # Verify recorded row/column mapping independently against this file's grid.
        expected_r = np.floor((lat[0] + step / 2 - np.array([float(r['latitude']) for r in haiti])) / step).astype(int)
        expected_c = np.floor((np.array([float(r['longitude']) for r in haiti]) - (lon[0] - step / 2)) / step).astype(int)
        assert np.array_equal(rr, expected_r) and np.array_equal(cc, expected_c)
        r0, r1 = int(rr.min()), int(rr.max()) + 1
        c0, c1 = int(cc.min()), int(cc.max()) + 1
        data = {key: np.asarray(ds[key][0, r0:r1, c0:c1])[rr-r0, cc-c0] for key in ['diff', 'diff_sd', 'diff_qf']}
        comparison = {}
        for key, old_key in [('diff', 'DIFF'), ('diff_sd', 'DIFF_SD'), ('diff_qf', 'DIFF_QF')]:
            old = np.array([int(r[old_key]) for r in haiti])
            comparison[key] = {'mismatch_locations': int((data[key] != old).sum()),
                               'maximum_absolute_difference': int(np.abs(data[key].astype(np.int32)-old).max())}
        saved = []
        for i, r in enumerate(haiti):
            d, sd, qf = (int(data[k][i]) for k in ['diff', 'diff_sd', 'diff_qf'])
            saved.append({**r, 'nc_diff': d, 'nc_diff_sd': sd, 'nc_diff_qf': qf,
                          'loss_tC_ha': carbon(-d) if CONFIG['diff_valid_range'][0] <= d <= CONFIG['diff_valid_range'][1] else '',
                          'classification': classify(d, sd, qf, cuts)})
        unique = {(r['row'], r['col']): r for r in saved}
        haiti_summary = {'n_locations': len(saved), 'unique_cells': len(unique),
                         'quality_flags_unique_cells': dict(collections.Counter(str(r['nc_diff_qf']) for r in unique.values())),
                         'classes_locations': dict(collections.Counter(r['classification'] for r in saved)),
                         'classes_unique_cells': dict(collections.Counter(r['classification'] for r in unique.values())),
                         'geotiff_comparison': comparison, 'comparison_sample_sha256': file_hash(args.haiti, 'sha256'),
                         'warning': 'Equal land-cover-stratum diagnostic; not national area percentages or validation.'}
        metadata = {'product_version': ds.product_version, 'id': ds.id, 'title': ds.title, 'history': ds.history,
                    'shape': list(shape), 'lat_edges': [float(lat[0]), float(lat[-1])],
                    'lon_edges': [float(lon[0]), float(lon[-1])],
                    'chunking': {k: ds[k].chunking() for k in ['diff', 'diff_sd', 'diff_qf']}}

    with (args.out / 'reference_histogram.csv').open('w', newline='') as f:
        w = csv.writer(f); w.writerow(['quality_flag', 'loss_Mg_dry_matter_ha', 'loss_tC_ha', 'n_cells', 'area_km2'])
        for flag in CONFIG['quality_valid_values']:
            for loss in np.flatnonzero(count_hist[flag]):
                w.writerow([flag, int(loss), carbon(loss), int(count_hist[flag, loss]), float(area_hist[flag, loss])])
    with (args.out / 'haiti_samples.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(saved[0])); w.writeheader(); w.writerows(saved)
    with (args.out / 'proposed_classes.csv').open('w', newline='') as f:
        w = csv.writer(f); w.writerow(['component', 'classification', 'lower_exclusive_tC_ha', 'upper_inclusive_tC_ha', 'eligibility', 'status'])
        w.writerow(['woody_aboveground_2010_2020_1km', 'low', 0, carbon(cuts[0]), 'valid positive loss; quality flag 1 or 2', 'proposed'])
        w.writerow(['woody_aboveground_2010_2020_1km', 'medium', carbon(cuts[0]), carbon(cuts[1]), 'valid positive loss; quality flag 1 or 2', 'proposed'])
        w.writerow(['woody_aboveground_2010_2020_1km', 'high', carbon(cuts[1]), '', 'valid positive loss; quality flag 1 or 2', 'proposed'])
        w.writerow(['woody_aboveground_2010_2020_1km', 'none_very_little', '', '', 'No justified cutoff', 'not_established'])
    summary = {'status': 'proposed_numeric_calibration_not_approved', 'runtime_ready': False,
               'source_md5': md5, 'source_sha256': file_hash(args.source, 'sha256'),
               'source_bytes': args.source.stat().st_size, 'config_sha256': file_hash(ROOT / 'config.json', 'sha256'),
               'metadata': metadata, 'grid_counts': dict(totals), 'valid_numeric_quality_counts': dict(flag_counts),
               'reference_and_sensitivity': results, 'maximum_positive_dry_loss': max_loss, 'haiti_diagnostic': haiti_summary,
               'meaning': 'Relative magnitude of modelled woody aboveground decline; producer quality retained independently; no field validation or confidence guarantee.'}
    (args.out / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps({'primary': results['primary'], 'sensitivity': results, 'haiti': haiti_summary}, indent=2))


if __name__ == '__main__':
    main()

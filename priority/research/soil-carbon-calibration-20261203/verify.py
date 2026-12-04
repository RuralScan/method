"""Verify recorded calibration evidence offline; no scientific acceptance implied."""
from pathlib import Path
import collections
import csv
from fractions import Fraction
import gzip
import hashlib
import json
import math
import random
import statistics

from analyze import label, valid

ROOT = Path(__file__).resolve().parent


def main():
    manifest = json.loads((ROOT / 'manifest.json').read_text())
    for name, expected in manifest.items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name
    config = json.loads((ROOT / 'config.json').read_text())
    summary = json.loads((ROOT / 'summary.json').read_text())
    headers = [json.loads((ROOT / name).read_text())
               for name in ['native_header.json', 'end_native_header.json']]
    for header in headers:
        assert header['scales'] == [config['density_raw_scale']]
        assert header['offsets'] == [0.0]
        assert header['nodata'] == config['native_nodata']
    assert headers[0]['transform'] == headers[1]['transform']
    conversion = (Fraction(str(config['density_raw_scale'])) *
                  Fraction(config['depth_cm'][1] - config['depth_cm'][0], 100) * 10)
    assert conversion == Fraction(str(config['raw_to_stock_multiplier']))

    rows = []
    for name in ['reference', 'replicate']:
        settings = json.loads((ROOT / name / 'sampling.json').read_text())
        rng = random.Random(settings['seed'])
        sinlo, sinhi = [math.sin(math.radians(v)) for v in settings['latitude_range']]
        with gzip.open(ROOT / name / 'samples.csv.gz', 'rt', newline='') as handle:
            sample = list(csv.DictReader(handle))
        assert len(sample) == settings['count']
        assert [int(r['id']) for r in sample] == list(range(settings['count']))
        for row in sample:
            lon = rng.uniform(*settings['longitude_range'])
            lat = math.degrees(math.asin(rng.uniform(sinlo, sinhi)))
            assert float(row['longitude']) == lon
            # asin/sin implementations differ across macOS/Linux libm builds.
            # 1e-10 degrees is about 0.011 mm: far below native grid precision.
            # Manifest hashes above still enforce the exact retained sample bytes.
            assert math.isclose(float(row['latitude']), lat, rel_tol=0, abs_tol=1e-10)
            for key in ['start_raw', 'end_raw', 'cover_2021']:
                row[key] = float(row[key]) if row[key] else float('nan')
        rows.extend(sample)
    eligible = [r for r in rows if valid(r) and
                r['cover_2021'] in config['worldcover_eligible_classes']]
    differences = [r['start_raw'] - r['end_raw'] for r in eligible]
    positive = [d for d in differences if d > 0]
    assert len(rows) == summary['drawn_n']
    assert len(eligible) == summary['eligible_n']
    assert len(positive) == summary['positive_n']
    assert all(v.is_integer() for r in eligible for v in [r['start_raw'], r['end_raw']])
    # Independent standard-library implementation of the inclusive terciles.
    expected = statistics.quantiles(positive, n=3, method='inclusive')
    for raw, stored in zip(expected, summary['cutoffs_tC_ha']):
        assert math.isclose(raw * float(conversion), stored, rel_tol=0, abs_tol=1e-12)
    rawcuts = [Fraction(v) for v in summary['cutoffs_raw_difference']]
    assert label(rawcuts[0], rawcuts) == 'low'
    assert label(rawcuts[0] + 1, rawcuts) == 'medium'
    assert label(rawcuts[1], rawcuts) == 'medium'
    assert label(rawcuts[1] + 1, rawcuts) == 'high'
    assert label(0, rawcuts) == label(-1, rawcuts) == 'no_modelled_net_decline'
    assert not valid({'start_raw': config['native_nodata'], 'end_raw': 10})
    assert not valid({'start_raw': 10, 'end_raw': config['missing_sentinel']})
    assert not valid({'start_raw': float('nan'), 'end_raw': 10})
    assert dict(collections.Counter(label(d, rawcuts) for d in differences)) == summary['counts']
    with (ROOT / 'positive_reference.csv').open(newline='') as handle:
        retained = list(csv.DictReader(handle))
    assert len(retained) == len(positive)
    assert sorted(float(r['loss_tC_ha']) for r in retained) == sorted(
        float(Fraction(d) * conversion) for d in positive)
    for script in ROOT.glob('*.py'):
        compile(script.read_text(), str(script), 'exec')
    print(f'PASS: {len(manifest)} hashes; 100,000 reproducible area-uniform draws; '
          'native units/grid; reference exclusions; independent quantiles; '
          'ties, zero/gain and missing-value guards. See approval-20261204.json for subsequent acceptance.')


if __name__ == '__main__':
    main()

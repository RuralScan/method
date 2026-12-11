"""Project pinned non-executable review worksheets; never create T4 candidates."""
import csv
import hashlib
import json
import math
from pathlib import Path


def payload():
    folder = Path(__file__).resolve().parents[1] / 'review-inputs/forest-restoration-2026-12-11'
    manifest = json.loads((folder / 'manifest.json').read_text())
    tables = {}
    for name, record in manifest['files'].items():
        data = (folder / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != record['sha256']:
            raise ValueError('Forest review input differs from its recorded source hash')
        tables[name] = list(csv.DictReader(data.decode().splitlines()))
    records = tables['proposed-overrides.csv']
    for row in records:
        for key in ('activate', 'nbs_ids', 'scope', 'replaces', 'relationship', 'evidence_ids', 'source_refs'):
            row[key] = json.loads(row[key])
        if row['format'] != 'ruralscan.override-review.v1' or row['status'] != 'pending' or row['activate'] is not False or row['replaces']:
            raise ValueError('Only pending, inactive, non-replacing forest reviews can be published')
        row['curves'] = []
        if row['review_kind'] == 'cold_component':
            # Illustration of the worksheet convention, not runtime evaluation.
            for node in row['relationship']['score']['children']:
                lo, hi = (0, node['x80'] * 1.5)
                xs = sorted({lo + (hi-lo)*i/100 for i in range(101)} | {node['x20'], node['x80']})
                def membership(x):
                    if node['kind'] == 'log_logistic':
                        if x == 0:
                            return 0
                        z = (math.log(x)-math.log(node['x20'])) / math.log(node['x80']/node['x20'])
                    else:
                        z = (x-node['x20'])/(node['x80']-node['x20'])
                    return 1/(1+math.exp(-2*math.log(4)*(z-.5)))
                row['curves'].append(dict(node, points=[[x,membership(x)] for x in xs]))
        elif row['relationship']['score'] is not None:
            raise ValueError('Uncalibrated moisture and ecosystem reviews cannot acquire scores')
    return dict(manifest, records=records, sources=tables['evidence-audit.csv'])

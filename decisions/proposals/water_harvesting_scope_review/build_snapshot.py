"""Verify proposal coverage and inventory current records without changing registers."""

import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
METHOD = HERE.parents[2]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def revision(root):
    return subprocess.check_output(['git', '-C', str(root), 'rev-parse', 'HEAD'], text=True).strip()


def table(path):
    with path.open(newline='', encoding='utf-8') as stream:
        return list(csv.DictReader(stream))


def build(evidence):
    fam_path = METHOD / 'data-model/configuration/FAM_family_registry.csv'
    ev_fam = evidence / 'registers/schema/registers/FAM_family_registry.csv'
    crosswalk = HERE / 'subpractice_crosswalk.csv'
    queue_path = evidence / 'publication/review-queue.json'
    families = [r for r in table(fam_path) if r['nbs_id'] == 'water_harvesting_conservation'
                or r['subpractice_id'] == 'homegardens']
    current = {r['subpractice_id']: r for r in families}
    proposed = table(crosswalk)
    assert len(proposed) == len(current) == len({r['subpractice_id'] for r in proposed})
    assert {r['subpractice_id'] for r in proposed} == current.keys()
    adopted = {r['subpractice_id']: r for r in table(ev_fam)}
    for row in proposed:
        original = current[row['subpractice_id']]
        assert row['current_family'] == original['suitability_family_id']
        assert row['current_spatial_product'] == original['spatial_product_type']
        assert original == adopted[row['subpractice_id']], 'Method/evidence definitions differ'
    queue = json.loads(queue_path.read_bytes())
    inventory = {}
    for family in sorted({r['current_family'] for r in proposed}):
        practice = 'agroforestry' if family.startswith('agroforestry__') else 'water_harvesting_conservation'
        records = [r for r in queue['registers']['EV_evidence_register']
                   if r['nbs_id'] == practice and r.get('suitability_family_id') == family]
        inventory[family] = {
            'findings_including_history': len(records),
            'dropped_findings': sum(r.get('review_state') == 'dropped' for r in records),
            'roles_including_history': dict(sorted(Counter(r['use_role'] for r in records).items())),
            'analytical_rows_in_published_queue': {
                name: sum(r.get('suitability_family_id') == family for r in rows)
                for name, rows in sorted(queue['recipes'][practice].items())
            },
        }
    return {
        'status': 'proposal_only_no_migration',
        'method_input_revision': revision(METHOD),
        'evidence_input_revision': revision(evidence),
        'inputs_sha256': {'method_FAM': sha(fam_path), 'evidence_FAM': sha(ev_fam),
                         'review_queue': sha(queue_path), 'crosswalk': sha(crosswalk)},
        'crosswalk_rows': len(proposed),
        'inventory': inventory,
        'interpretation': 'Historical inventory, not admitted practice counts, target coverage, search completion or new scientific approval.',
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--evidence-repo', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    args.out.write_text(json.dumps(build(args.evidence_repo.resolve()), indent=2) + '\n')
    print('Crosswalk complete; source registers unchanged.')

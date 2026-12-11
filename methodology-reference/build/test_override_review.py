"""Check publication against the pinned specialist records and evaluator."""
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import unittest

import override_review


class OverrideReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo = Path(os.environ['RURALSCAN_OVERRIDE_EVIDENCE'])
        cls.pin = re.search(r'^OVERRIDE_REVIEW_REV = "([0-9a-f]{40})"', Path(__file__).with_name('core.py').read_text(), re.M)[1]
        cls.model = override_review.payload(cls.repo, cls.pin)

    def test_candidates_are_exact_pending_source_records(self):
        self.assertEqual(len(self.model['records']), 5)
        for item in self.model['records']:
            candidate = item['candidate']
            source = override_review.blob(self.repo, self.pin, f"suitability/overrides/candidates/{candidate['id']}.json")
            self.assertEqual(candidate, json.loads(source))
            self.assertEqual(item['sha256'], hashlib.sha256(source).hexdigest())
            self.assertEqual(candidate['status'], 'pending')
            self.assertIs(candidate['activate'], False)
        self.assertIs(self.model['activate'], False)
        self.assertEqual(self.model['runtime_integration'], 'not_established_by_candidate')

    def test_register_status_does_not_rewrite_candidate_admission_statement(self):
        status = self.model['source_status']['tree_climate_berdugo2020']
        self.assertTrue(status['registered'])
        self.assertEqual(status['extraction_status'], 'pending')
        self.assertEqual(status['finding_count'], 0)
        refs = [ref for item in self.model['records'] for ref in item['candidate']['evidence_refs']
                if ref['source_id'] == 'tree_climate_berdugo2020']
        self.assertTrue(refs)
        self.assertTrue(all('PR117_pending' in ref['admission_status'] for ref in refs))
        mangrove = self.model['source_status']['candidate_worthington_mangrove_restoration_2024_v1']
        self.assertFalse(mangrove['registered'])
        self.assertEqual(mangrove['finding_count'], 0)

    def test_curves_preserve_declared_twenty_and_eighty_percent_anchors(self):
        curves = [c for r in self.model['records'] for c in r['curves']]
        self.assertTrue(curves)
        for curve in curves:
            points = dict(curve['points'])
            self.assertAlmostEqual(points[curve['x20']], .2)
            self.assertAlmostEqual(points[curve['x80']], .8)
            self.assertTrue(all(0 <= y <= 1 for x, y in curve['points']))

    def test_reference_examples_do_not_invent_eligible_hectares(self):
        examples = {e['id']: e['result'] for e in self.model['examples']}
        climate = examples['fmnr-dan-saga']
        self.assertEqual(climate['state'], 'climate_pass_host_or_legal_unresolved')
        self.assertGreater(climate['score'], 0)
        self.assertIsNone(climate['area_ha'])
        mangrove = examples['mangrove-partial-unit']
        self.assertEqual(mangrove['score'], .6)
        self.assertIsNone(mangrove['area_ha'])
        self.assertEqual((mangrove['area_lower_ha'], mangrove['area_upper_ha']), (0,100))

    def test_append_only_catalogue_and_forest_convention_are_included(self):
        self.assertEqual(len(self.model['catalogues']), 2)
        self.assertTrue(any('/catalogues/forest-restoration-2026-12-11/' in c['url'] for c in self.model['catalogues']))
        forest = next(r for r in self.model['records'] if r['candidate']['id'] == self.model['forest_review']['candidate_id'])
        moisture = next(c for c in forest['curves'] if c['input'] == 'ai')
        for x, y in moisture['points']:
            self.assertAlmostEqual(y, x*x/(x*x+.01))
        example = next(e for e in self.model['examples'] if e['id'] == 'forest-native-dry-woodland')
        self.assertEqual(example['result']['state'], 'climate_pass_host_or_legal_unresolved')
        self.assertIsNone(example['result']['area_ha'])
        self.assertAlmostEqual(example['result']['score'], .5)
        self.assertEqual(len(self.model['forest_review']['choices']), 4)
        self.assertIn('Not merged at preparation', self.model['registration_review']['prepared_status'])
        for source in self.model['registration_review']['source_ids']:
            self.assertFalse(self.model['source_status'][source]['registered'])

    def test_different_revision_cannot_be_published(self):
        with self.assertRaisesRegex(ValueError, 'differs from the review pin'):
            override_review.payload(self.repo, '0' * 40)

    def test_official_validator_rejects_activation(self):
        from t4_synthesis import profiles
        candidate = copy.deepcopy(self.model['records'][0]['candidate'])
        candidate['activate'] = True
        with self.assertRaises((ValueError, AssertionError)):
            profiles.validate_candidate(candidate)


if __name__ == '__main__':
    unittest.main()

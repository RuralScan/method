import unittest
from display_captions import audit, number_displays, number_site


class CaptionTests(unittest.TestCase):
    def test_authored_and_generated_tables_and_figures(self):
        source = '<h2>Candidate evidence</h2><table><tr><th>Situation</th><th>Action</th></tr></table><table><caption>Reported costs <a href="source">and source</a></caption></table><figure><svg></svg><figcaption>Evidence to accepted mapping.</figcaption></figure>'
        rendered = number_displays(source, 'Synthesis', '3')
        self.assertIn('<caption>Table 3.1. Candidate evidence: Situation, Action</caption>', rendered)
        self.assertIn('<caption>Table 3.2. Reported costs <a href="source">and source</a></caption>', rendered)
        self.assertIn('<figcaption>Figure 3.1. Evidence to accepted mapping.</figcaption>', rendered)
        self.assertEqual(audit(rendered, '3'), [])
        self.assertEqual(number_displays(rendered, 'Synthesis', '3'), rendered)

    def test_missing_or_duplicate_captions_fail_audit(self):
        for html in ['<table></table>', '<table><caption>Table 1.</caption></table>', '<figure><figcaption>Caption without number</figcaption></figure>', '<table><caption>Table 1. First</caption><caption>Table 1. Second</caption></table>']:
            self.assertTrue(audit(html, '3'))
        with self.assertRaisesRegex(ValueError, 'Figure without'):
            number_displays('<figure><svg></svg></figure>', 'Method', '2')

    def test_sequences_restart_per_page_and_preserve_source_numbers(self):
        self.assertIn('Table 6.1. Source Table 4', number_displays('<table><caption>Source Table 4</caption></table>', 'Sources', '6'))
        self.assertIn('Table 3.10.1.', number_displays('<table><tr><th>Unit</th></tr></table>', 'Costs', '3.10'))

    def test_chapter_scope_wrong_section_and_skipped_numbers(self):
        source = '<figure><figcaption>Figure 9. Old label.</figcaption></figure>'
        rendered = number_displays(source, 'Chapter', '3.7')
        self.assertIn('Figure 3.7.1.', rendered)
        self.assertEqual(audit(rendered, '3.7'), [])
        self.assertTrue(audit(rendered, '2.7'))
        self.assertTrue(audit(rendered.replace('3.7.1.', '3.7.2.'), '3.7'))

    def test_shared_detail_scopes_are_unique_and_rebuild_is_idempotent(self):
        pages = {name: '<main data-caption-scope="6"><table><caption>Records</caption></table></main>' for name in ['b.html', 'a.html']}
        pages['chapter.html'] = '<main data-caption-scope="3.2"><figure><figcaption>Search</figcaption></figure></main>'
        number_site(pages)
        self.assertIn('Table 6.1.', pages['a.html'])
        self.assertIn('Table 6.2.', pages['b.html'])
        self.assertIn('Figure 3.2.1.', pages['chapter.html'])
        for html in pages.values():
            self.assertEqual(audit(html), [])
        first = dict(pages)
        number_site(pages)
        self.assertEqual(pages, first)

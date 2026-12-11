"""Check rendered connections, capture provenance and section-based captions."""
import hashlib
import json
from pathlib import Path
import re
import sys
from html.parser import HTMLParser

from display_captions import audit
from visual_method import MODULE_SCREENS, CHAPTER_SCREENS


class Document(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.links = []
        self.images = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'a':
            self.links.append(attrs)
        elif tag == 'img':
            self.images.append(attrs)


def check(site):
    method = (site / 'method.html').read_text()
    doc = Document(method)
    for module, screen in MODULE_SCREENS.items():
        links = [x for x in doc.links if x.get('aria-label', '').startswith('Visual method for ' + module + ':')]
        assert len(links) == 1 and links[0]['href'].endswith('/' + screen), module
        assert any(x.get('aria-label', '').startswith(module + ':') and x['href'].startswith('ch-') for x in doc.links), module
    manifest = json.loads((site / 'assets/visual-method/sources.json').read_text())
    images = [x for x in doc.images if x.get('src', '').startswith('assets/visual-method/')]
    assert len(images) == len(manifest['screens']) == 7
    for image, record in zip(images, manifest['screens'], strict=True):
        assert image['src'].endswith(record['file'])
        assert image.get('alt') and image.get('loading') == 'lazy'
        assert hashlib.sha256((site / image['src']).read_bytes()).hexdigest() == record['sha256']
        assert any(x['href'] == record['url'] for x in doc.links)
    for slug, (image, screen, name, note) in CHAPTER_SCREENS.items():
        chapter = (site / ('ch-' + slug + '.html')).read_text()
        assert 'assets/visual-method/' + image + '.jpg' in chapter
        assert screen in chapter and 'id="visual-method-screen"' in chapter
    for record in manifest['chapter_screens']:
        assert hashlib.sha256((site / 'assets/visual-method' / record['file']).read_bytes()).hexdigest() == record['sha256']
    m1 = (site / 'ch-m1-suitability.html').read_text()
    m3 = (site / 'ch-m3-characterisation.html').read_text()
    assert '2.4</span> M1: How suitability is calculated' in m1
    assert '2.5</span> M3: Opportunity space and infrastructure exposure' in m3
    assert 'infrastructure-exposure.jpg' in m3 and 'World Bank' in m3 and 'RP25' in m3
    evidence = (site / 'evidence-methods.html').read_text()
    assert 'Figure 3.1.' in evidence
    assert 'A reviewed finding' not in evidence
    assert 'Proposed T4 overrides enter here.' in evidence
    assert 'Accepted rule package → country application' in evidence
    last_step = evidence.split('Validate and package', 1)[1].split('</ol>', 1)[0]
    assert 'class="ehand"' not in last_step
    model = (site / 'data-model.html').read_text()
    assert model.count('class="definition-edge"') == 2
    assert 'not a foreign key or automatic rating rule' in model
    assert 'AI agent proposes' in model and 'Human reviews and accepts' in model
    assert 'pending override catalogue activates nothing' in model
    assert 'Figure 4.1.' in model and 'Figure 4.2.' in model
    labels = set()
    for page in site.glob('*.html'):
        html = page.read_text()
        assert not audit(html), (page.name, audit(html))
        for label in re.findall(r'<(?:caption|figcaption)>((?:Table|Figure) [\d.]+) ', html):
            assert label not in labels, (page.name, label)
            labels.add(label)
    assert 'Table 2.3.1.' in (site / 'ch-m0-setup.html').read_text()
    assert 'class="wrap footer-layout"' in method
    editions = (site / 'editions.html').read_text()
    sidebar = editions.split('aria-label="Section contents"', 1)[1].split('</nav>', 1)[0]
    assert 'ch-system-setup.html' not in sidebar and '7.4</span> Glossary' in sidebar
    assert 'v0.32.0 · 11 Dec 2026 · change notes' in editions
    team = Document((site / 'help.html').read_text())
    portraits = [i for i in team.images if i.get('src', '').startswith('assets/team/')]
    assert len(portraits) == 10
    for i in portraits:
        assert i.get('alt') and (site / i['src']).is_file()
    profile = (site / 'practice-agroforestry.html').read_text()
    refs = re.findall(r'<sup class="source-ref"><a href="#(source-\d+)"', profile)
    assert refs and all(f'id="{ref}"' in profile for ref in refs)
    assert '<caption>Table 6.1.' in (site / 'evidence-base.html').read_text()
    for name in ['evidence-base.html', 'evidence-counts.html', 'sources.html', 'searches.html']:
        assert 'src="live-coverage.js"' in (site / name).read_text()
    print('PASS: eight module/screen pairs, seven verified captures, explicit acceptance gates, BANDS links, unique section captions and compact footer markup')


if __name__ == '__main__':
    check(Path(sys.argv[1]))

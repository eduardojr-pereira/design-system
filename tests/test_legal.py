"""Responsibility: Verify institutional legal document metadata and the shared reading shell.
Boundaries: No legal approval, live external requests, browser acceptance or deployment.
"""
import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copyfile
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from institutional import institutional_data, legal_context
from presentation import ROOT, environment, head_resources, validate_bindings
from routing import Document
from validation import read_json


class LegalTests(unittest.TestCase):
    def test_bilingual_shell_and_routes(self):
        brand = read_json(ROOT / 'config/brand.json')
        navigation = read_json(ROOT / 'config/navigation.json')
        for name, page in institutional_data(ROOT)['legal'].items():
            with self.subTest(page=name):
                local = {'en': {}, 'pt-BR': {}}
                def add(key, value):
                    for locale in local:
                        local[locale][key] = value[locale]
                    return key
                title = add('content.page.title', page['title'])
                sections = []
                for i, section in enumerate(page['sections']):
                    prefix = f'content.section.{i}.'
                    sections.append({'id': section['id'], 'label': add(prefix+'title', section['title']),
                                     'paragraphs': [add(prefix+f'paragraph.{j}', value) for j, value in enumerate(section['paragraphs'])]})
                context = legal_context(page, local, brand)
                env = environment(local)
                env.globals['cv_download'] = {}
                head = head_resources('../shared/', local, legal=True)
                html = env.get_template('templates/legal.html').render(
                    brand=brand, navigation=navigation, title_key=title, sections=sections,
                    legal_page=context, build_year=2026, head=head, favicon_src='../shared/assets/logos/favicon.png',
                    webclip_src='../shared/assets/logos/webclip.png', logo_src='../shared/assets/logos/logo_initials.png',
                    landing_href='../index.html', privacy_href='privacy.html', terms_href='terms.html')
                validate_bindings(html, local)
                doc = Document(html)
                self.assertEqual(len(sections), 9)
                self.assertEqual(html.count('<h1 '), 1)
                self.assertEqual(html.count('class="ui-legal__section"'), 9)
                self.assertEqual(html.count('data-motion="mask-line" data-scroll-trigger="repeat"'), len(sections))
                self.assertNotIn('data-ui-scroll-root', html)
                self.assertNotIn('ui-legal__contents', html)
                menu = html.split('class="ui-header__links"', 1)[1].split('</nav>', 1)[0]
                self.assertEqual(menu.count('class="ui-header__section-number"'), len(sections))
                for section in sections:
                    self.assertIn('href="#'+section['id']+'"', menu)
                self.assertNotIn('data-motion', menu)
                self.assertLess(html.index('class="ui-header__back"'), html.index('data-ui-header-menu'))
                self.assertIn('data-ui-header', html)
                self.assertIn('data-ui-footer', html)
                self.assertIn('© 2026 ' + brand['name'], html)
                links = {value for _, _, value in doc.links}
                for section in sections:
                    self.assertIn(section['id'], doc.ids)
                    self.assertIn('#'+section['id'], links)
                    for key in [section['label'], *section['paragraphs']]:
                        self.assertTrue(local['en'][key])
                        self.assertTrue(local['pt-BR'][key])
                self.assertIn('mailto:'+brand['email'], links)
                self.assertIn('../shared/styles/legal.css', links)
                for resource in ('styles/report_sections.css',
                                 'styles/plotly.css', 'scripts/plotly.js'):
                    self.assertNotIn(resource, str(head))
                    self.assertNotIn(resource, str(head_resources('../shared/', local, landing=True, landing_charts=False)))
                    self.assertIn(resource, str(head_resources('../shared/', local)))
                for resource in ('styles/plotly.css', 'scripts/plotly.js'):
                    self.assertIn(resource, str(head_resources('../shared/', local, landing=True, landing_charts=True)))
                self.assertNotIn('styles/legal.css', str(head_resources('../shared/', local)))
                self.assertIn('privacy.html', links)
                self.assertIn('terms.html', links)
                if name == 'terms':
                    for anchor in ('mit', 'cc-by-nc-4-0', 'brand-identity', 'third-party-notices'):
                        self.assertIn(brand['brand_assets']+'/blob/main/LICENSE.md#'+anchor, links)
                        self.assertIn(brand['brand_assets']+'/blob/main/LICENSE.pt-BR.md#'+anchor, links)

    def test_reject_invalid_legal_metadata(self):
        data = institutional_data(ROOT)
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root/'config').mkdir()
            for name in ('LICENSE.md', 'LICENSE.pt-BR.md'):
                copyfile(ROOT/name, root/name)
            copyfile(ROOT/'config/brand.json', root/'config/brand.json')
            target = root/'config/institutional.json'
            for mode in ('date', 'section', 'url', 'anchor'):
                with self.subTest(mode=mode):
                    candidate = json.loads(json.dumps(data))
                    page = candidate['legal']['privacy']
                    if mode == 'date':
                        page['updated'] = '2026-02-31'
                    elif mode == 'section':
                        page['references']['unknown'] = page['references']['hosting']
                    elif mode == 'url':
                        page['references']['hosting'][0]['url'] = 'javascript:alert(1)'
                    else:
                        candidate['legal']['terms']['references']['ownership'][0]['license_anchor'] = 'missing'
                    target.write_text(json.dumps(candidate), encoding='utf-8')
                    with self.assertRaises(ValueError):
                        institutional_data(root)

    def test_legal_https_syntax(self):
        data = institutional_data(ROOT)
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root/'config').mkdir()
            for name in ('LICENSE.md', 'LICENSE.pt-BR.md', 'config/brand.json'):
                copyfile(ROOT/name, root/name)
            link = data['legal']['privacy']['references']['hosting'][0]
            target = root/'config/institutional.json'
            link['url'] = 'https://example.invalid/a%20b?x=1#section'
            target.write_text(json.dumps(data), encoding='utf-8')
            self.assertEqual(institutional_data(root)['legal'], data['legal'])
            for url in ('https://bad host/path', 'https://example.invalid/\x7f', 'https://example.invalid/\\path',
                        'https://example.invalid:bad', 'https://example.invalid:65536', 'https://@example.invalid', 'https://user:pass@example.invalid'):
                link['url'] = url
                target.write_text(json.dumps(data), encoding='utf-8')
                with self.subTest(url=url), self.assertRaises(ValueError):
                    institutional_data(root)

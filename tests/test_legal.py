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


def assert_legal_return(html, expected_href):
    """Check the actual parent/child structure of the shared navigation."""
    from html.parser import HTMLParser
    from xml.etree.ElementTree import Element

    class HeaderTree(HTMLParser):
        void = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
                'link', 'meta', 'param', 'source', 'track', 'wbr'}

        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.headers = []
            self.stack = []

        def start(self, tag, attrs, empty=False):
            attrs = {key: value or '' for key, value in attrs}
            if not self.stack:
                if tag != 'header' or 'data-ui-header' not in attrs:
                    return
                node = Element(tag, attrs)
                self.headers.append(node)
            else:
                node = Element(tag, attrs)
                self.stack[-1].append(node)
            if not empty and tag not in self.void:
                self.stack.append(node)

        def handle_starttag(self, tag, attrs):
            self.start(tag, attrs)

        def handle_startendtag(self, tag, attrs):
            self.start(tag, attrs, empty=True)

        def handle_endtag(self, tag):
            if self.stack and tag not in self.void:
                assert self.stack[-1].tag == tag, ('Unexpected header closing tag', tag)
                self.stack.pop()

    def has_class(node, name):
        return name in node.get('class', '').split()

    parser = HeaderTree()
    parser.feed(html)
    parser.close()
    assert len(parser.headers) == 1 and not parser.stack, 'Expected one complete header'
    header = parser.headers[0]
    menus = [node for node in header.iter() if 'data-ui-header-menu' in node.attrib]
    assert len(menus) == 1 and menus[0].tag == 'details', 'Expected one navigation disclosure'
    panels = [node for node in menus[0] if has_class(node, 'ui-dropdown__panel')]
    assert len(panels) == 1, 'Expected one direct menu panel'
    panel = panels[0]
    returns = [node for node in header.iter() if has_class(node, 'ui-header__back')]
    assert len(returns) == 1, 'Expected one return group'
    back = returns[0]
    assert len(panel) >= 2 and panel[-1] is back, 'Return must be the final direct menu group'
    assert has_class(panel[-2], 'ui-header__github'), 'GitHub group must precede the return'
    assert len(list(panel[-2].iter('a'))) == 3, 'Expected three GitHub links'
    assert len(back) == 2 and back[0].tag == 'hr' and has_class(back[0], 'ui-dropdown__divider'), 'Expected divider immediately before return'
    links = list(back.iter('a'))
    assert len(links) == 1 and back[1] is links[0], 'Expected one direct return link'
    assert links[0].get('href') == expected_href, ('Unexpected return destination', links[0].get('href'))
    assert has_class(links[0], 'ui-return--horizontal'), 'Expected shared horizontal return motion'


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
                portfolio_id = next(item['id'] for item in navigation['sections'] if item.get('role') == 'portfolio')
                assert_legal_return(html, '../index.html#' + portfolio_id)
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
                        self.assertIn(brand['brand_assets']+'/blob/main/LICENSE.md#'+anchor+'-pt-br', links)
                self.assertFalse(any('/blob/main/LICENSE.pt-BR.md' in link for link in links))

    def test_reject_invalid_legal_metadata(self):
        data = institutional_data(ROOT)
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root/'config').mkdir()
            copyfile(ROOT/'LICENSE.md', root/'LICENSE.md')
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

    def test_canonical_license_and_compatibility_anchors(self):
        text = (ROOT/'LICENSE.md').read_text(encoding='utf-8')
        bridge = (ROOT/'LICENSE.pt-BR.md').read_text(encoding='utf-8')
        for anchor in ('scope', 'mit', 'cc-by-nc-4-0', 'brand-identity',
                       'sil-ofl-1-1', 'scientific-colour-maps', 'third-party-notices'):
            with self.subTest(anchor=anchor):
                self.assertEqual(text.count(f'<a id="{anchor}"></a>'), 1)
                self.assertEqual(text.count(f'<a id="{anchor}-pt-br"></a>'), 1)
                self.assertEqual(bridge.count(f'<a id="{anchor}"></a>'), 1)
                self.assertIn(f'(./LICENSE.md#{anchor}-pt-br)', bridge)
        for notice in ('Permission is hereby granted, free of charge, to any person obtaining a copy\n'
                       'of this software', 'SIL OPEN FONT LICENSE Version 1.1',
                       'Copyright © 2021 Design Barn Inc.'):
            self.assertEqual(text.count(notice), 1)
            self.assertNotIn(notice, bridge)

    def test_reject_missing_localized_license_anchor(self):
        data = institutional_data(ROOT)
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root/'config').mkdir()
            copyfile(ROOT/'config/brand.json', root/'config/brand.json')
            (root/'config/institutional.json').write_text(json.dumps(data), encoding='utf-8')
            license_text = (ROOT/'LICENSE.md').read_text(encoding='utf-8')
            for anchor in ('mit', 'mit-pt-br'):
                with self.subTest(anchor=anchor):
                    (root/'LICENSE.md').write_text(
                        license_text.replace(f'<a id="{anchor}"></a>', ''), encoding='utf-8')
                    with self.assertRaisesRegex(ValueError, 'Unknown license anchor'):
                        institutional_data(root)

    def test_legal_https_syntax(self):
        data = institutional_data(ROOT)
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root/'config').mkdir()
            for name in ('LICENSE.md', 'config/brand.json'):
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

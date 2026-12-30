"""Responsibility: Exercise declarative page builds, validation and deterministic isolated artifacts.
Boundaries: Synthetic content only; no final design, real project migration, browser acceptance or deployment.
"""
import copy
import json
import sys
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from builder import build, render
from presentation import ROOT, dictionaries, environment, register_message, validate_dictionary
from validation import read_json


def bilingual(en, pt=None):
    return {'en': en, 'pt-BR': pt or en}


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')


def registry_entry(source_path, featured_order=None, *, published=True):
    """Provide one synthetic entry; production identities are explicitly authored."""
    return {'id': source_path.rsplit('/', 1)[-1], 'source_path': source_path,
            'published': published,
            'featured_order': featured_order, 'route': source_path + '/reports/index.html',
            'primary_domain_id': None, 'secondary_domain_ids': []}


def fixture(source):
    """Construct a synthetic catalog and technical-only plan, never actual legal content."""
    ident = 'learning_labs/demo'
    project = source / ident
    project.mkdir(parents=True)
    (project / 'README.md').write_text('Fixture only', encoding='utf-8')
    (project / 'README.pt-BR.md').write_text('Apenas teste', encoding='utf-8')
    (project / 'unpublished.csv').write_text('not,published', encoding='utf-8')
    write_json(source / 'config/registry.json', {'schema_version': 4, 'legal': {'privacy': 'legal/privacy.html', 'terms': 'legal/terms.html'}, 'topics': [], 'domains': [], 'projects': [registry_entry(ident)]})
    report_fixture(source, ident)
    def section(id, title):
        return {'id': id, 'title': title, 'paragraphs': [bilingual('Test <text>', 'Teste <texto>')]}
    nav = read_json(ROOT / 'config/navigation.json')
    def page(route, kind, title, sections, project=None):
        return {'route': route, 'kind': kind, 'project': project, 'title': title, 'sections': sections}
    return {'schema_version': 1, 'legal': {'privacy': 'legal/fixture-one.html', 'terms': 'legal/fixture-two.html'}, 'pages': [
        page('index.html', 'landing', bilingual('Fixture landing', 'Página de teste'), [section(n['id'], None) for n in nav['sections']]),
        page('reports/demo/index.html', 'report', None, [], 'demo'),
        page('legal/fixture-one.html', 'plain', bilingual('Fixture only'), [section('example', bilingual('Fixture only'))]),
        page('legal/fixture-two.html', 'plain', bilingual('Fixture only'), [section('example', bilingual('Fixture only'))])]}


def report_fixture(source, ident):
    """Create a synthetic project using the current report contract."""
    project = source / ident
    namespace = ident.split('/')[-1]
    prefix = 'content.' + namespace + '.metadata.'
    title = bilingual('Fixture report', 'Relatório de teste')
    description = bilingual('Test <text>', 'Teste <texto>')
    meta = {'schema_version': 5, 'translation_namespace': namespace,
            'title': prefix+'title', 'subtitle': None, 'description': prefix+'description',
            'topic_ids': [], 'technologies': ['python'],
            'documentation': {'en': 'README.md', 'pt-BR': 'README.pt-BR.md'}, 'notebooks': []}
    filename = 'LICENSE.md'
    if not (source/filename).exists():
        (source/filename).write_text('synthetic fixture', encoding='utf-8')
    meta['sections'] = [{'id': 'overview', 'label': prefix+'overview', 'title': prefix+'title', 'description': None}]
    meta['report'] = {'files': [], 'charts': [], 'badges': []}
    write_json(project / 'translations.json', {lang: {prefix+'title': title[lang], prefix+'description': description[lang], prefix+'overview': bilingual('Overview','Visão geral')[lang]} for lang in ('en','pt-BR')})
    (project / 'content').mkdir(exist_ok=True)
    (project / 'content/project_content.html').write_text("""{# Responsibility: Compose the technical specimen.
Boundaries: No preferences, analytics or publication. #}
{% import 'components/web/report_sections.html' as r %}
{% import 'components/web/localization.html' as t %}
{% macro content(sections, report) %}{% call r.section(sections['overview'],1) %}<p{{ t.binding(report.description) }}>{{ t.value(report.description) }}</p>{% endcall %}{% endmacro %}""", encoding='utf-8')
    write_json(project / 'project.json', meta)
    return meta


def inventory(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob('*') if p.is_file()}


class BuilderTests(unittest.TestCase):
    def test_duplicate_navigation_ids(self):
        from builder import prepare
        from unittest.mock import patch
        navigation = read_json(ROOT / 'config/navigation.json')
        with TemporaryDirectory() as tmp:
            source = Path(tmp)
            plan = fixture(source)
            prepare(source, plan)
            navigation['sections'].append(navigation['sections'][0])
            def read(path):
                return navigation if path.name == 'navigation.json' else read_json(path)
            with patch('builder.read_json', side_effect=read), self.assertRaisesRegex(ValueError, 'Duplicate navigation ID'):
                prepare(source, plan)

    def test_landing_signature_and_outline_contract(self):
        from landing import landing_context
        data = read_json(ROOT / 'config/institutional.json')
        shared = dictionaries()
        def render_landing(candidate, messages):
            return landing_context(candidate, 'shared/', {'en': {}, 'pt-BR': {}}, {}, {}, [], {}, {},
                                   domains=[], shared_messages=messages)['landing']
        self.assertEqual(render_landing(data, shared)['copy']['hero.one']['text'], shared['en']['shared.brand.tagline'].split(' · ')[0].lower())
        for invalid in ('Economics · Data Science', 'Economics ·  · Business Intelligence', None):
            messages = copy.deepcopy(shared)
            messages['en']['shared.brand.tagline'] = invalid
            with self.subTest(signature=invalid), self.assertRaisesRegex(ValueError, '[Ss]ignature'):
                render_landing(data, messages)
        for extra in (False, True):
            candidate = copy.deepcopy(data)
            if extra:
                candidate['outlines']['EXTRA'] = next(iter(candidate['outlines'].values()))
            else:
                candidate['outlines'].pop(next(iter(candidate['outlines'])))
            with self.subTest(extra=extra), self.assertRaisesRegex(ValueError, 'CTA outline labels'):
                render_landing(candidate, shared)

    def test_page_title_rejected_at_message_registration(self):
        from builder import prepare
        with TemporaryDirectory() as tmp:
            source = Path(tmp)
            plan = fixture(source)
            for page_index in (0, 2):
                original = plan['pages'][page_index]['title']
                for invalid in (None, {'en': 'Title'}, {'en': 'Title', 'pt-BR': ' '},
                                {'en': 42, 'pt-BR': 'Title'}, {'en': 'Title', 'pt-BR': 'Title', 'es': 'Title'}):
                    with self.subTest(page=page_index, title=invalid), self.assertRaisesRegex(ValueError, 'content.page.title'):
                        plan['pages'][page_index]['title'] = invalid
                        prepare(source, plan)
                plan['pages'][page_index]['title'] = original

    def test_dictionary_validation_and_composition(self):
        shared = {'en': {'shared.a': 'A'}, 'pt-BR': {'shared.a': 'A'}}
        local = {'en': {'content.b': 'B {n}'}, 'pt-BR': {'content.b': 'B {n}'}}
        original = copy.deepcopy((shared, local))
        self.assertIsNone(validate_dictionary(local, 'content.'))
        result = dictionaries(local, shared=shared)
        self.assertEqual(list(result['en']), ['shared.a', 'content.b'])
        self.assertEqual((shared, local), original)
        result['en']['content.b'] = 'Changed'
        self.assertEqual((shared, local), original)
        for invalid in (
            {'en': {}, 'pt-BR': {'content.b': 'B'}},
            {'en': {'shared.a': 'A'}, 'pt-BR': {'shared.a': 'A'}},
            {'en': {'content.b': 'B {n}'}, 'pt-BR': {'content.b': 'B'}},
            {'en': {'content.b': {'one': '{n}', 'other': 'B'}},
             'pt-BR': {'content.b': {'one': '{n}', 'other': '{n}'}}},
        ):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                validate_dictionary(invalid, 'content.')

    def test_generated_registration_is_atomic(self):
        key = 'content.generated'
        for lang in ('en', 'pt-BR'):
            local = {'en': {}, 'pt-BR': {}}
            local[lang][key] = 'Existing'
            before = copy.deepcopy(local)
            with self.assertRaisesRegex(ValueError, 'Duplicate generated translation'):
                register_message(local, key, bilingual('New', 'Novo'))
            self.assertEqual(local, before)
        local = {'en': {}, 'pt-BR': {}}
        for invalid_key, value in ((key, {'en': 'New'}), (key, bilingual('New {n}', 'Novo')),
                                   ('shared.generated', bilingual('New', 'Novo'))):
            with self.subTest(key=invalid_key), self.assertRaises(ValueError):
                register_message(local, invalid_key, value)
            self.assertEqual(local, {'en': {}, 'pt-BR': {}})
        self.assertEqual(register_message(local, key, bilingual('New', 'Novo')), key)
        self.assertEqual(local, {'en': {key: 'New'}, 'pt-BR': {key: 'Novo'}})

    def setUp(self):
        self.temp = TemporaryDirectory(prefix='ui-builder-test-', dir=Path.home() / 'Downloads')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / 'source'
        self.plan = fixture(self.source)
        self.output = self.root / 'output'

    def test_build_and_reproducibility(self):
        original = inventory(self.source)
        pages, resources = build(self.source, self.plan, self.output, build_date=date(2026, 12, 31))
        self.assertEqual(pages, 4)
        files = inventory(self.output)
        self.assertEqual(len(files), 5 + resources)
        self.assertIn('.nojekyll', files)
        self.assertNotIn('unpublished.csv', '\n'.join(files))
        self.assertNotIn('project.json', '\n'.join(files))
        self.assertEqual(inventory(self.source), original)
        build(self.source, self.plan, self.root / 'second', build_date=date(2026, 12, 31))
        self.assertEqual(files, inventory(self.root / 'second'))

    def test_reference_date_changes_only_copyright(self):
        before = render(self.source, self.plan, build_date=date(2026, 12, 31))
        after = render(self.source, self.plan, build_date=date(2027, 1, 1))
        self.assertEqual(before.keys(), after.keys())
        for route, html in before.items():
            with self.subTest(route=route):
                self.assertEqual(after[route], html.replace('<small>© 2026 ', '<small>© 2027 '))
        self.assertIn('<small>© 2027 ', after['index.html'])
        self.assertIn('<small>© 2027 ', after['reports/demo/index.html'])
        with self.assertRaises(ValueError):
            render(self.source, self.plan, build_date='2027-01-01')

    def test_localized_href_binding(self):
        macro = environment().get_template('components/web/localization.html').module.href_binding
        self.assertEqual(str(macro('/en?a=1&b=2', '/pt?x="y"')),
                         ' data-ui-href-en="/en?a=1&amp;b=2" data-ui-href-pt-br="/pt?x=&#34;y&#34;"')
        self.assertEqual(str(macro('/en', '')), ' data-ui-href-en="/en" data-ui-href-pt-br=""')

    def test_real_shell_links_and_escaped_text(self):
        pages = render(self.source, self.plan)
        report = pages['reports/demo/index.html']
        self.assertIn('../../index.html#home', report)
        self.assertIn('../../index.html#all-projects', report)
        self.assertIn('../../legal/fixture-one.html', report)
        self.assertIn('../../shared/styles/foundations.css', report)
        self.assertIn('Test &lt;text&gt;', report)
        self.assertIn('Relatório de teste', report)
        self.assertEqual(report.count('id="ui-config"'), 1)
        self.assertIn('href="#top"', report)

    def test_complete_site_requires_landing_and_reports(self):
        from builder import prepare
        with self.assertRaisesRegex(ValueError, 'actual landing content'):
            prepare(self.source, self.plan, complete_site=True)
        self.plan['landing_content'] = True
        for item in self.plan['pages']:
            if item['kind'] != 'report':
                item.update(title=None, sections=[])
        report = self.plan['pages'].pop(1)
        with self.assertRaisesRegex(ValueError, 'report for every published project'):
            prepare(self.source, self.plan, complete_site=True)
        self.plan['pages'].insert(1, report)
        with self.assertRaisesRegex(ValueError, 'canonical report routes'):
            prepare(self.source, self.plan, complete_site=True)
        report['route'] = 'learning_labs/demo/reports/index.html'
        with self.assertRaisesRegex(ValueError, 'legal routes'):
            prepare(self.source, self.plan, complete_site=True)
        self.plan['legal'] = {'privacy': 'legal/privacy.html', 'terms': 'legal/terms.html'}
        self.plan['pages'][2]['route'] = self.plan['legal']['privacy']
        self.plan['pages'][3]['route'] = self.plan['legal']['terms']
        report['sections'] = [{'id': 'legacy'}]
        with self.assertRaisesRegex(ValueError, 'sections belong to project metadata'):
            prepare(self.source, self.plan, complete_site=True)
        report['sections'] = []
        prepare(self.source, self.plan, complete_site=True)

    def test_reject_route_collision_during_prepare(self):
        from builder import prepare
        self.plan['pages'][2]['route'] = 'conflict.html'
        self.plan['pages'][3]['route'] = 'conflict.html/terms.html'
        self.plan['legal'] = {'privacy': 'conflict.html', 'terms': 'conflict.html/terms.html'}
        with self.assertRaisesRegex(ValueError, 'collision'):
            prepare(self.source, self.plan)
        self.assertFalse(self.output.exists())

    def test_shell_image_paths_match_resource_selection(self):
        from resources import shell_images
        from routing import resource_base
        asset = read_json(ROOT / 'config/brand.json')['asset_root']
        pages = render(self.source, self.plan)
        route = 'reports/demo/index.html'
        for name in shell_images(asset).values():
            self.assertIn(resource_base(route) + name, pages[route])

    def test_reject_missing_legal_destination(self):
        self.plan['legal']['terms'] = 'absent.html'
        self.reject()

    def test_reject_unregistered_report(self):
        self.plan['pages'][1]['project'] = 'learning_labs/absent'
        self.reject()

    def test_reject_missing_landing_fragment(self):
        self.plan['pages'][0]['sections'].pop()
        self.reject()

    def test_reject_duplicate_page(self):
        self.plan['pages'].append(copy.deepcopy(self.plan['pages'][0]))
        self.reject()

    def test_reject_incomplete_locale(self):
        self.plan['pages'][2]['sections'][0]['title'] = {'en': 'Only English'}
        self.reject()

    def test_no_overwrite_or_source_output(self):
        self.output.mkdir()
        marker = self.output / 'keep.txt'
        marker.write_text('keep', encoding='utf-8')
        with self.assertRaises(ValueError):
            build(self.source, self.plan, self.output)
        self.assertEqual(marker.read_text(), 'keep')
        with self.assertRaises(ValueError):
            build(self.source, self.plan, self.source / 'output')
        self.assertFalse((self.source / 'output').exists())

    def reject(self):
        with self.assertRaises(ValueError):
            build(self.source, self.plan, self.output)
        self.assertFalse(self.output.exists())



class LandingGradientTests(unittest.TestCase):
    def test_palette_contrast_throughout_catalog_gradient(self):
        import re
        foundations = (ROOT / 'styles/foundations.css').read_text()
        landing = (ROOT / 'styles/landing.css').read_text()
        interactive = (ROOT / 'styles/interactive.css').read_text()
        self.assertIn('background:var(--ui-color-marquee-bg)', interactive)
        self.assertIn('linear-gradient(to bottom,var(--ui-color-bg),var(--ui-color-marquee-bg))', landing)
        self.assertIn('color-mix(in srgb,var(--ui-color-bg) var(--ui-catalog-backing-strength),transparent)', landing)
        self.assertIn(':root[data-theme="light"] .ui-landing-catalog [data-ui-search-query]::placeholder { opacity:1; }', landing)
        self.assertIn('gap:0;', landing)
        self.assertIn('grid-area:2 / 1 / 3 / 2;', landing)
        self.assertIn('[data-ui-catalog-view="list"] .ui-catalog__grid:has(> [data-ui-project]:not([hidden])) { padding-block:var(--ui-space-2); }', landing)
        stops = re.findall(r'--ui-catalog-backing-strength:(\d+)%', landing)
        self.assertEqual(len(stops), 2)
        themes = foundations.split(':root[data-theme="light"] {', 1)
        def palette(css):
            return {name: tuple(int(value[i:i+2], 16)/255 for i in (0,2,4))
                    for name,value in re.findall(r'--ui-color-([\w-]+):\s*#([0-9a-fA-F]{6});', css)}
        def mix(a, b, opacity):
            return tuple(x*opacity+y*(1-opacity) for x,y in zip(a,b))
        def luminance(rgb):
            return sum(weight*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)
                       for weight,x in zip((.2126,.7152,.0722),rgb))
        def contrast(a,b):
            lo,hi=sorted((luminance(a),luminance(b)))
            return (hi+.05)/(lo+.05)
        dark=palette(themes[0])
        for name, colors, strength in [('dark',dark,int(stops[0])/100),
                                       ('light',{**dark,**palette(themes[1])},int(stops[1])/100)]:
            worst=100
            for step in range(101):
                gradient=mix(colors['marquee-bg'],colors['bg'],step/100)
                backing=mix(colors['bg'],gradient,strength)
                for region in (backing, colors['bg'], colors['surface']):
                    for foreground in ('text','muted','caption','accent','link-hover'):
                        with self.subTest(theme=name,position=step,foreground=foreground):
                            ratio=contrast(colors[foreground],region)
                            self.assertGreaterEqual(ratio,4.5)
                            worst=min(worst,ratio)
                    self.assertGreaterEqual(contrast(colors['focus'],region),3)
                placeholder=mix(colors['muted'],colors['bg'],1 if name=='light' else .85)
                self.assertGreaterEqual(contrast(placeholder,colors['bg']),4.5)
            print(f'{name}: minimum text contrast {worst:.2f}:1 (101 gradient positions and card surface)')

if __name__ == '__main__':
    unittest.main()

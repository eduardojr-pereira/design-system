"""Responsibility: Test the generic consumer contract with analytical, interactive and independent fixtures.
Boundaries: Synthetic data only; no real report migration, model execution, or deployment.
"""
import re
from html import escape
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from builder import build
from presentation import ROOT
from test_builder import fixture, inventory, bilingual, write_json, report_fixture, registry_entry
from validation import read_json

TEMPLATE = '''{# Responsibility: Compose fixture content.
Boundaries: No shell or preferences. #}
{% import 'components/web/report_sections.html' as r %}
{% import 'components/web/plotly.html' as p %}
{% import 'components/web/badges.html' as b %}
{% import 'components/web/localization.html' as t %}
{% import 'components/web/navigation.html' as n %}
{% macro content(sections, report) %}
{% call r.section(sections['overview'],1) %}
<p{{ t.binding(report.description) }}>{{ t.value(report.description) }}</p>
{% for technology in report.technologies %}<code>{{ technology.label }}</code>{% endfor %}
{{ n.text_link(message('shared.project.documentation'),report.links.documentation.en,false,report.links.documentation['pt-BR']) }}
{% for chart in report.charts.values() %}{{ p.prepared_chart(chart) }}{% endfor %}
{% for file in report.artifacts %}<a href="{{ file.href }}" download>{{ file.name }}</a>{% endfor %}
{% if 'content/app.js' in report.files %}<div data-fixture-app data-words="{{ report.files['content/words.json'] }}"><button type="button" id="play"{{ t.binding(message('content.play')) }}>{{ t.value(message('content.play')) }}</button><output id="result"></output></div>{% endif %}
{% endcall %}
{% endmacro %}'''
APP = '''/* Responsibility: Exercise consumer-only game behavior.\nBoundaries: No global preferences or shell. */
(() => {const app=document.querySelector('[data-fixture-app]'); const button=app.querySelector('button'); button.addEventListener('click',async()=>{const words=await fetch(app.dataset.words).then(r=>r.json()); app.querySelector('output').textContent=words[0];});})();'''


def upgrade(source, ident, profile='plain'):
    project = source / ident
    meta = report_fixture(source, ident)
    prefix = 'content.' + meta['translation_namespace'] + '.'
    local = {lang: {prefix+'play': 'Play' if lang == 'en' else 'Jogar', prefix+'chart': 'Observations' if lang == 'en' else 'Observações', prefix+'fallback': 'Chart unavailable' if lang == 'en' else 'Gráfico indisponível'} for lang in ('en','pt-BR')}
    editorial = read_json(project/'translations.json')
    for lang in local:
        editorial[lang].update(local[lang])
    write_json(project/'translations.json', editorial)
    (project/'content').mkdir(exist_ok=True)
    (project/'content/project_content.html').write_text(TEMPLATE.replace('content.play',prefix+'play'), encoding='utf-8')
    if profile == 'analytical':
        (project/'outputs').mkdir(exist_ok=True)
        (project/'outputs/table.csv').write_text('x,y\n1,2\n2,3\n')
        (project/'outputs/private.csv').write_text('private,fixture')
        meta['report']['files'].append({'path': 'outputs/table.csv', 'role': 'artifact', 'label': None})
        for lang, name in [('en','Observations'),('pt-BR','Observações')]:
            path = project/'outputs/figures'/('pt-BR/line.json' if lang == 'pt-BR' else 'line.json')
            write_json(path, {'data':[{'type':'scatter','x':[1,2],'y':[2,3]}], 'layout':{'title':{'text':name},'paper_bgcolor':'rgba(0,0,0,0)','plot_bgcolor':'rgba(0,0,0,0)'}})
            path.with_suffix('.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="400" height="340"/>')
        meta['report']['charts'].append({'id':'line-chart','path':'outputs/figures/line.json','label':prefix+'chart','fallback':prefix+'fallback'})
    elif profile == 'app':
        (project/'content/app.js').write_text(APP, encoding='utf-8')
        (project/'content/app.css').write_text('/* Responsibility: Fixture app.\nBoundaries: No global styles. */\n[data-fixture-app] {display: grid;}')
        write_json(project/'content/words.json', ['fixture'])
        meta['report']['files'] += [{'path':'content/'+name,'role':role,'label':None} for name, role in [('app.js','script'),('app.css','style'),('words.json','asset')]]
    write_json(project/'project.json', meta)
    return meta


class ReportContentTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory(prefix='ui-report-test-', dir=Path.home()/'Downloads')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root/'source'
        self.plan = fixture(self.source)
        self.ident = 'learning_labs/demo'
        self.project = self.source/self.ident
        self.meta = upgrade(self.source, self.ident, 'analytical')
        self.plan['pages'][1]['sections'] = []
        self.output = self.root/'output'

    def save(self):
        write_json(self.project/'project.json', self.meta)

    def reject(self, regex):
        self.save()
        with self.assertRaisesRegex(ValueError, regex):
            build(self.source, self.plan, self.output)
        self.assertFalse(self.output.exists())

    def test_prepared_hero_and_localized_paragraph(self):
        from presentation import environment, validate_bindings
        local = {lang: {'content.fixture.text': value} for lang, value in
                 (('en', 'Example <text>'), ('pt-BR', 'Exemplo <texto>'))}
        env = environment(local)
        message = env.globals['message']('content.fixture.text')
        report = dict(primary_domain_label=message, licenses=[], intro_title=message,
                      intro_subtitle=None, description=message, technologies=[],
                      links={'notebooks': [{'href': '/notebook', 'label': 'Notebook'}], 'documentation': {'en': '/en', 'pt-BR': '/pt'}})
        hero = dict(category=message, licenses=[], title=message, subtitle=None,
                    description=message, business_context=message, objectives=[message],
                    notebooks=[{'href': '/notebook', 'label': 'Notebook'}], documentation_href='/en', documentation_href_pt='/pt', technologies=[])
        module = env.get_template('components/web/hero_projects.html').module
        for navigable in (True, False):
            section = {'fragment': 'fixture-intro', 'navigable': navigable}
            rendered = module.report_hero(report, section, message, [message])
            self.assertEqual(rendered, module.hero_projects(hero, section['fragment'], navigable))
            validate_bindings(rendered, local)
        editorial = env.get_template('components/web/editorial.html').module
        original = env.from_string('{% import "components/web/localization.html" as t %}<p{{ t.binding(ref) }}>{{ t.value(ref) }}</p>').render(ref=message)
        self.assertEqual(editorial.paragraph(message), original)
        self.assertIn('&lt;text&gt;', original)
        validate_bindings(original, local)

    def test_three_consumers_one_builder(self):
        registry = read_json(self.source/'config/registry.json')
        for ident, profile in [('selected_projects/interactive_example','app'), ('independent_experiments/third_example','plain')]:
            project = self.source/ident
            project.mkdir(parents=True)
            for name in ('README.md','README.pt-BR.md'):
                (project/name).write_text('fixture')
            upgrade(self.source, ident, profile)
            registry['projects'].append(registry_entry(ident))
            self.plan['pages'].append({'route':ident+'/reports/index.html','kind':'report','project':registry_entry(ident)['id'],'title':None,'sections':[]})
        write_json(self.source/'config/registry.json', registry)
        original = inventory(self.source)
        build(self.source, self.plan, self.output)
        paths = inventory(self.output)
        analytic = paths['reports/demo/index.html'].decode()
        app = paths['selected_projects/interactive_example/reports/index.html'].decode()
        plain = paths['independent_experiments/third_example/reports/index.html'].decode()
        self.assertIn('data-ui-plotly-spec', analytic)
        self.assertNotIn('data-ui-artifact-explorer', analytic)
        self.assertIn('download>table.csv</a>', analytic)
        self.assertIn('data-ui-href-pt-br="https://github.com/eduardojr-pereira/data-science-portfolio/blob/main/learning_labs/demo/README.pt-BR.md"', analytic)
        self.assertIn('data-words="../content/words.json"', app)
        self.assertIn('src="../content/app.js"', app)
        self.assertIn('href="../content/app.css"', app)
        self.assertNotIn('plotly.min.js', app+plain)
        self.assertNotIn('content/app.js', analytic+plain)
        self.assertEqual(sum(p.endswith('plotly.min.js') for p in paths),1)
        self.assertEqual(sum(p.endswith('/python.svg') for p in paths),0)
        for path in (self.ident+'/outputs/table.csv','selected_projects/interactive_example/content/words.json'):
            self.assertEqual(paths[path],original[path])
        for name in ('private.csv','unpublished.csv','project.json','translations.json','project_content.html','line.json'):
            self.assertFalse(any(p.endswith('/'+name) for p in paths), name)
        self.assertEqual(inventory(self.source),original)
        build(self.source,self.plan,self.root/'second')
        self.assertEqual(paths,inventory(self.root/'second'))

    def test_public_media_is_independent_of_source_path(self):
        route = 'selected_projects/demo/reports/index.html'
        self.plan['pages'][1]['route'] = route

        original = inventory(self.source)
        build(self.source, self.plan, self.output)
        paths = inventory(self.output)

        source_path = self.ident + '/outputs/table.csv'
        public_path = 'selected_projects/demo/outputs/table.csv'

        self.assertEqual(paths[public_path], original[source_path])
        self.assertNotIn(source_path, paths)
        self.assertIn(route, paths)
        self.assertIn(
            'learning_labs/demo/README',
            paths[route].decode(),
        )
        self.assertEqual(inventory(self.source), original)

    def test_three_featured_namespaces(self):
        # Real canonical landing composition, synthetic analytical consumers only.
        registry=read_json(self.source/'config/registry.json')
        for ident in ('selected_projects/second_example','independent_experiments/third_example'):
            project=self.source/ident
            project.mkdir(parents=True)
            for name in ('README.md','README.pt-BR.md'):
                (project/name).write_text('fixture')
            upgrade(self.source,ident,'analytical')
            registry['projects'].append(registry_entry(ident))
            self.plan['pages'].append({'route':ident+'/reports/index.html','kind':'report','project':registry_entry(ident)['id'],'title':None,'sections':[]})
        for order, entry in enumerate(reversed(registry['projects']), 1):
            entry['featured_order'] = order
            ident=entry['source_path']
            project=self.source/ident
            meta=read_json(project/'project.json')
            prefix='content.'+meta['translation_namespace']+'.'
            metric_key = prefix+'metric.fixture_value'
            meta['report']['metrics'] = {metric_key: {'format':'number','decimals':0,'operation':'value',
                'operands':[{'file':'outputs/table.csv','match':{'x':'1'},'column':'y'}]}}
            meta['showcase']={'chart':'line-chart'}
            write_json(project/'project.json',meta)
        write_json(self.source/'config/registry.json',registry)
        self.plan['landing_content']=True
        old_legal=self.plan['legal']
        self.plan['legal']={'privacy':'legal/privacy.html','terms':'legal/terms.html'}
        for item in self.plan['pages']:
            if item['kind']=='report':
                item.update(route=next(entry['route'] for entry in registry['projects'] if entry['id'] == item['project']),title=None,sections=[])
            else:
                for key,route in old_legal.items():
                    if item['route']==route: item['route']=self.plan['legal'][key]
                item.update(title=None,sections=[])
        pages,_=build(self.source,self.plan,self.output,complete_site=True)
        self.assertEqual(pages,6)
        html=(self.output/'index.html').read_text(encoding='utf-8')
        about = html.split('id="about"', 1)[1].split('</section>', 1)[0]
        self.assertIn('class="ui-marquee__mask" aria-hidden="true"', html)
        self.assertIn('data-ui-marquee-link', html)
        self.assertNotIn('marquee-contact-ring', html)
        self.assertNotIn('content.landing.marquee.ring', html)
        self.assertIn('data-ui-disclosure-required', about)
        panels = re.findall(r'<details\b[^>]*>', about)
        records = read_json(ROOT / 'config/institutional.json')['about']
        self.assertEqual(len(records), 4)
        self.assertEqual(len(panels), len(records))
        sections = re.findall(r'<details\b[^>]*>(.*?)</details>', about, re.S)
        self.assertEqual(len(sections), len(records))
        for index, (record, section) in enumerate(zip(records, sections)):
            self.assertFalse({'title', 'detail'} & record.keys())
            self.assertNotRegex(section, r'<(?:h3|small)\b')
            self.assertEqual(section.count('class="ui-landing-about__credential"'), 0 if index else 2)
            self.assertEqual(section.count('ui-landing-about__credential--certification'), 0 if index else 1)
            if not index:
                certification = record['credentials'][2]
                self.assertEqual(set(certification), {'eyebrow','degree','href'})
                self.assertEqual(certification['eyebrow'], {'en':'professional certification','pt-BR':'certificação profissional'})
                self.assertEqual(certification['degree'], dict.fromkeys(('en','pt-BR'),'Microsoft Azure AI-900'))
                linked = section.split('ui-landing-about__credential--certification', 1)[1].split('</div>', 1)[0]
                self.assertIn(f'href="{escape(certification["href"], quote=True)}"', linked)
                self.assertIn('Microsoft Azure AI-900</a>', linked)
                self.assertNotRegex(linked, r'<(?:p|strong)\b')
            self.assertEqual(section.count('class="ui-landing-about__background"'), int(index > 0))
            self.assertEqual(section.count('class="ui-landing-about__identifier"'), 1)
            for field in (record['label'], record['eyebrow'], *record['body']):
                self.assertEqual(set(field), {'en', 'pt-BR'})
                self.assertTrue(all(value.strip() for value in field.values()))
        kb = read_json(ROOT / 'config/brand.json')['knowledge_base']
        self.assertIn(f'href="{kb}"', sections[-1])
        self.assertTrue(all('name="landing-about"' in tag for tag in panels))
        self.assertEqual([i for i, tag in enumerate(panels) if re.search(r'\sopen(?=[\s=>])', tag)], [0])
        for namespace in ('demo','second_example','third_example'):
            self.assertIn('content.'+namespace+'.chart',html)
        self.assertEqual(html.count('data-ui-feature-figure'),3)
        orbit = html.split('class="ui-landing-hero__orbit"', 1)[1].split('</div>', 1)[0]
        self.assertIn('href="#selected-works"', orbit)
        for ident in ('demo','second_example','third_example'):
            self.assertIn('content.landing.project.'+ident+'.title', html)
        self.assertNotIn('content.landing.project.0.title', html)
        self.assertIn('class="ui-catalog__area" hidden', html)
        self.assertNotIn('data-ui-filter="collection"', html)
        self.assertNotIn('data-collection=', html)
        mounts = [html.index(f'src="{route}/outputs/figures/line.svg"') for route in ('independent_experiments/third_example','selected_projects/second_example','learning_labs/demo')]
        self.assertEqual(mounts, sorted(mounts))
        card_start = html.index('id="all-projects"')
        cards = [html.index(f'href="{route}"', card_start) for route in ('learning_labs/demo/reports/index.html', 'selected_projects/second_example/reports/index.html', 'independent_experiments/third_example/reports/index.html')]
        self.assertEqual(cards, sorted(cards))

        # Null feature order excludes projects without removing them from the catalog.
        registry['projects'][0]['featured_order'] = None
        registry['projects'][1]['featured_order'] = None
        write_json(self.source/'config/registry.json', registry)
        mixed = self.root/'mixed'
        build(self.source, self.plan, mixed, complete_site=True)
        html = (mixed/'index.html').read_text(encoding='utf-8')
        self.assertEqual(html.count('data-ui-feature-figure'), 1)
        self.assertIn('src="independent_experiments/third_example/outputs/figures/line.svg"', html)
        self.assertNotIn('src="learning_labs/demo/outputs/figures/line.svg"', html)
        self.assertNotIn('src="selected_projects/second_example/outputs/figures/line.svg"', html)
        self.assertEqual(html.count('data-ui-project '), 3)
        self.assertNotIn('data-collection=', html)

    def test_featured_project_requires_showcase(self):
        registry = read_json(self.source/'config/registry.json')
        registry['projects'][0]['featured_order'] = 1
        write_json(self.source/'config/registry.json', registry)
        self.reject('Featured project requires v5 showcase metadata')

    def test_derived_plan_excludes_unpublished_projects(self):
        registry = read_json(self.source/'config/registry.json')
        registry['projects'].append(registry_entry('independent_experiments/private_draft', published=False))
        registry['topics'].append({'id':'unused_topic','label':bilingual('Unused topic','Tema não utilizado')})
        write_json(self.source/'config/registry.json', registry)
        pages, _ = build(self.source, None, self.output, complete_site=True)
        self.assertEqual(pages, 4)
        files = inventory(self.output)
        self.assertIn('learning_labs/demo/reports/index.html', files)
        self.assertNotIn('private_draft', '\n'.join(files))
        self.assertNotIn('private_draft', files['index.html'].decode())
        self.assertNotIn('unused_topic', files['index.html'].decode())
        html = files['index.html'].decode()
        self.assertNotIn('data-ui-carousel-track', html)
        section = html.split('id="selected-works"', 1)[1].split('</section>', 1)[0]
        self.assertIn('Coming soon', section)
        self.assertIn('id="landing-selected-title"', section)
        orbit = html.split('class="ui-landing-hero__orbit"', 1)[1].split('</div>', 1)[0]
        self.assertIn('href="#all-projects"', orbit)
        self.assertIn('Em breve', html)

    def test_plain_report_needs_no_runtime(self):
        upgrade(self.source,self.ident)
        build(self.source,self.plan,self.output)
        self.assertFalse((self.output/'shared/assets/vendor/plotly/plotly.min.js').exists())

    def test_metadata_is_sole_section_source(self):
        self.plan['pages'][1]['sections']=[{'id':'other'}]
        self.reject('sections belong to project metadata')

    def test_optional_section_description_preserves_render(self):
        from builder import render
        from catalog import load_projects
        from jsonschema import Draft202012Validator
        schema = read_json(Path(__file__).resolve().parents[1] / 'schemas/project.schema.json')
        validator = Draft202012Validator(schema)
        section = self.meta['sections'][0]
        validator.validate(self.meta)
        before = load_projects(self.source)
        pages = render(self.source, self.plan)
        del section['description']
        self.save()
        validator.validate(self.meta)
        self.assertEqual(before, load_projects(self.source))
        self.assertEqual(pages, render(self.source, self.plan))
        section['description'] = self.meta['description']
        self.save()
        validator.validate(self.meta)
        record = load_projects(self.source)[0]
        self.assertEqual(record['sections'][0]['description'], record['description'])
        self.assertIn('content.section.overview.description', render(self.source, self.plan)['reports/demo/index.html'])

    def test_optional_section_description_rejects_invalid_fields(self):
        from catalog import load_projects
        from jsonschema import Draft202012Validator
        schema = read_json(Path(__file__).resolve().parents[1] / 'schemas/project.schema.json')
        validator = Draft202012Validator(schema)
        section = self.meta['sections'][0]
        for field in ('id', 'label'):
            with self.subTest(field=field):
                original = section.pop(field)
                self.save()
                self.assertFalse(validator.is_valid(self.meta))
                with self.assertRaises(ValueError):
                    load_projects(self.source)
                section[field] = original
        for value in (False, {'en': 'inline', 'pt-BR': 'inline'}, 'content.other.description', 'content.demo.missing'):
            with self.subTest(value=value):
                section['description'] = value
                self.save()
                with self.assertRaises(ValueError):
                    load_projects(self.source)
        section.pop('description')
        section['unknown'] = True
        self.save()
        self.assertFalse(validator.is_valid(self.meta))
        with self.assertRaises(ValueError):
            load_projects(self.source)

    def test_optional_section_title_preserves_render(self):
        from builder import render
        from catalog import load_projects
        from jsonschema import Draft202012Validator
        schema = read_json(Path(__file__).resolve().parents[1] / 'schemas/project.schema.json')
        validator = Draft202012Validator(schema)
        section = self.meta['sections'][0]
        distinct_title = section['title']
        section['title'] = section['label']
        self.save()
        before = load_projects(self.source)
        pages = render(self.source, self.plan)
        del section['title']
        self.save()
        validator.validate(self.meta)
        self.assertEqual(before, load_projects(self.source))
        self.assertEqual(pages, render(self.source, self.plan))
        section['title'] = distinct_title
        self.save()
        record = load_projects(self.source)[0]
        self.assertNotEqual(record['sections'][0]['title'], record['sections'][0]['label'])
        section['title'] = None
        self.save()
        validator.validate(self.meta)
        record = load_projects(self.source)[0]
        self.assertEqual(record['sections'][0]['title'], record['name'])
        self.assertNotEqual(record['sections'][0]['title'], record['sections'][0]['label'])

    def test_optional_section_title_rejects_invalid_overrides(self):
        from catalog import load_projects
        from jsonschema import Draft202012Validator
        schema = read_json(Path(__file__).resolve().parents[1] / 'schemas/project.schema.json')
        validator = Draft202012Validator(schema)
        section = self.meta['sections'][0]
        second = {'id': 'results', 'label': section['label']}
        self.meta['sections'].append(second)
        self.save()
        validator.validate(self.meta)
        record = load_projects(self.source)[0]
        self.assertEqual(record['sections'][1]['title'], record['sections'][1]['label'])
        for value in (None, False, '', {'en': 'inline', 'pt-BR': 'inline'}, 'content.other.title', 'content.demo.missing'):
            with self.subTest(value=value):
                second['title'] = value
                self.save()
                with self.assertRaises(ValueError):
                    load_projects(self.source)
        del second['title']
        second['unknown'] = True
        self.save()
        self.assertFalse(validator.is_valid(self.meta))
        with self.assertRaises(ValueError):
            load_projects(self.source)

    def test_sections_order(self):
        self.meta['sections'].append({'id':'missing','label':self.meta['sections'][0]['label'],'title':self.meta['title'],'description':None})
        self.reject('navigation order')

    def test_editorial_references_resolve_from_single_dictionary(self):
        from catalog import load_projects
        translations = read_json(self.project/'translations.json')
        for lang in translations:
            translations[lang][self.meta['title']] = 'Updated fixture title'
        write_json(self.project/'translations.json', translations)
        record = load_projects(self.source)[0]
        self.assertEqual(record['title']['en'], 'Updated fixture title')
        self.assertEqual(record['name']['pt-BR'], 'Updated fixture title')
        self.assertEqual(record['sections'][0]['title']['en'], 'Updated fixture title')
        build(self.source, self.plan, self.output)
        self.assertIn('Updated fixture title', (self.output/'reports/demo/index.html').read_text())

    def test_invalid_editorial_reference(self):
        for value, error in (('content.other.title', 'outside project namespace'),
                             ('content.demo.missing', 'complete message'),
                             (bilingual('Inline copy'), 'outside project namespace')):
            with self.subTest(value=value):
                self.meta['title'] = value
                self.reject(error)

    def test_reject_editorial_message_with_arguments(self):
        translations = read_json(self.project/'translations.json')
        for lang in translations:
            translations[lang][self.meta['description']] = 'Value {count}'
        write_json(self.project/'translations.json', translations)
        self.reject('complete message')

    def test_semantic_sections_and_navigation_subset(self):
        self.meta['sections'].insert(0, {'id':'extra_details',
            'label':self.meta['sections'][0]['label'], 'title':self.meta['title'],
            'description':None, 'navigable':False})
        self.save()
        template = TEMPLATE.replace("{% call r.section(sections['overview'],1) %}",
            "{% for section in sections.values() %}{% call r.section(section,1) %}{% if section.id == 'overview' %}")
        template = template.replace('{% endcall %}\n{% endmacro %}', '{% endif %}{% endcall %}{% endfor %}\n{% endmacro %}')
        (self.project/'content/project_content.html').write_text(template,encoding='utf-8')
        build(self.source,self.plan,self.output)
        html=(self.output/'reports/demo/index.html').read_text(encoding='utf-8')
        self.assertLess(html.index('id="extra-details"'),html.index('id="overview"'))
        self.assertIn('id="extra-details" aria-labelledby=',html)
        self.assertNotIn('href="#extra-details"',html)
        self.assertIn('id="overview" data-ui-section',html)
        self.assertIn('href="#overview"',html)
        for key in ('content.section.overview.title','content.section.extra_details.title'):
            self.assertIn(key,html)
        self.meta['sections'].reverse()
        self.meta['sections'][0]['navigable']=False
        self.save()
        output=self.root/'reordered'
        build(self.source,self.plan,output)
        html=(output/'reports/demo/index.html').read_text(encoding='utf-8')
        self.assertLess(html.index('id="overview"'),html.index('id="extra-details"'))
        self.assertNotIn('href="#overview"',html)
        self.assertNotIn('href="#extra-details"',html)
        self.assertIn('content.section.overview.title',html)

    def test_invalid_navigation_selection(self):
        self.meta['sections'][0]['navigable']='false'
        self.reject('Invalid section navigation selection')

    def test_invalid_semantic_section_id(self):
        original = self.meta['sections'][0]['id']
        for ident in ('extra-details', 'extra__details', 'ExtraDetails', 'extra_', 'top'):
            with self.subTest(ident=ident):
                self.meta['sections'][0]['id'] = ident
                self.reject('Invalid/duplicate project section ID')
        self.meta['sections'][0]['id'] = original

    def test_duplicate_semantic_section_id(self):
        self.meta['sections'].append(dict(self.meta['sections'][0]))
        self.reject('Invalid/duplicate project section ID')

    def test_non_navigable_section_still_requires_content(self):
        self.meta['sections'].append({**self.meta['sections'][0],'id':'missing','navigable':False})
        self.reject('declared content or navigation order')

    def test_metric_reference_uses_canonical_definition(self):
        from catalog import load_projects
        from project_evidence import ProjectEvidence
        key = 'content.demo.metric.fixture_value'
        self.meta['report']['metrics'] = {key: {'format':'number','decimals':0,'operation':'value',
            'operands':[{'file':'outputs/table.csv','match':{'x':'1'},'column':'y'}]}}
        self.save()
        evidence = ProjectEvidence(self.source, load_projects(self.source)[0])
        first = evidence.metric_value(key)
        self.assertEqual(first, {'en':'2','pt-BR':'2'})
        self.assertIs(first, evidence.metric_value(key))
        for invalid in ('content.other.metric.fixture_value', 'content.demo.metric.absent', []):
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, 'Unknown declared metric'):
                evidence.metric_value(invalid)
        build(self.source,self.plan,self.output)
        self.assertIn(key, (self.output/'reports/demo/index.html').read_text(encoding='utf-8'))

    def test_chart_json_artifact_case_guard(self):
        from builder import prepare
        for suffix in ('json', 'JSON'):
            path = f'outputs/figures/private.{suffix}'
            self.meta['report']['files'] = [{'path': path, 'role': 'artifact', 'label': None}]
            self.save()
            with self.subTest(suffix=suffix), self.assertRaisesRegex(ValueError, 'Native chart inputs are build-only'):
                prepare(self.source, self.plan)

    def test_csv_metric_header_guard(self):
        from builder import prepare
        key = 'content.demo.metric.fixture_value'
        self.meta['report']['metrics'] = {key: {'format':'number','decimals':0,'operation':'value',
            'operands':[{'file':'outputs/table.csv','match':{'x':'1'},'column':'y'}]}}
        self.save()
        path = self.project/'outputs/table.csv'
        for header in ('x,y,y', 'x,y,', 'x,y,   '):
            path.write_text(header + '\n1,2,3\n', encoding='utf-8')
            with self.subTest(header=header), self.assertRaisesRegex(ValueError, 'Invalid CSV metric headers'):
                prepare(self.source, self.plan)
        path.write_text('x,y\n1,2\n', encoding='utf-8')
        pages, *_ = prepare(self.source, self.plan)
        self.assertEqual(pages['reports/demo/index.html'][1]['en'][key], '2')

    def test_internal_evidence_resolves_metrics_without_publication(self):
        from builder import prepare
        key = 'content.demo.metric.fixture_value'
        json_key = 'content.demo.metric.json_value'
        self.meta['report']['files'][0]['role'] = 'evidence'
        write_json(self.project/'outputs/metric.json', {'value': 3})
        self.meta['report']['files'].append({'path':'outputs/metric.json','role':'evidence','label':None})
        self.meta['report']['metrics'] = {
            key: {'format':'number','decimals':0,'operation':'value',
                  'operands':[{'file':'outputs/table.csv','match':{'x':'1'},'column':'y'}]},
            json_key: {'format':'number','decimals':0,'operation':'value',
                       'operands':[{'file':'outputs/metric.json','keys':['value'],'divisor':1}]},
        }
        self.save()
        pages, _, _, _, reports, *_ = prepare(self.source, self.plan)
        report = reports['reports/demo/index.html']
        self.assertEqual(report['files'], {})
        self.assertEqual(report['context']['files'], {})
        self.assertEqual(report['context']['artifacts'], [])
        for lang in ('en','pt-BR'):
            self.assertEqual(pages['reports/demo/index.html'][1][lang][key], '2')
            self.assertEqual(pages['reports/demo/index.html'][1][lang][json_key], '3')

    def test_invalid_internal_evidence_declarations(self):
        from builder import prepare
        invalid = [
            ({'path':'content/metric.json','role':'evidence','label':None}, 'outside its authorized directory'),
            ({'path':'outputs/table.png','role':'evidence','label':None}, 'Duplicate or unsupported'),
            ({'path':'outputs/missing.csv','role':'evidence','label':None}, 'Missing/unsafe'),
            ({'path':'outputs/table.csv','role':'evidence','label':'content.demo.chart'}, 'Only artifacts have file labels'),
        ]
        for item, regex in invalid:
            with self.subTest(item=item):
                self.meta['report']['files'] = [item]
                self.save()
                with self.assertRaisesRegex(ValueError, regex):
                    prepare(self.source, self.plan)
        self.meta['report']['files'] = [
            {'path':'outputs/table.csv','role':role,'label':None}
            for role in ('evidence','artifact')]
        self.save()
        with self.assertRaisesRegex(ValueError, 'Duplicate or unsupported'):
            prepare(self.source, self.plan)

    def test_optional_file_label_preserves_prepared_report(self):
        from builder import prepare
        from jsonschema import Draft202012Validator
        schema = read_json(Path(__file__).resolve().parents[1] / 'schemas/project.schema.json')
        validator = Draft202012Validator(schema)
        item = self.meta['report']['files'][0]
        item.update(title='content.demo.chart', type='shared.artifacts.tables')
        write_json(self.project/'outputs/metric.json', {'value': 3})
        self.meta['report']['files'].append({'path':'outputs/metric.json','role':'evidence','label':None})
        (self.project/'content/extra.css').write_text('/* fixture */')
        self.meta['report']['files'].append({'path':'content/extra.css','role':'style','label':None})
        self.save()
        validator.validate(self.meta)
        before = prepare(self.source, self.plan)
        for entry in self.meta['report']['files']:
            del entry['label']
        self.save()
        validator.validate(self.meta)
        after = prepare(self.source, self.plan)
        self.assertEqual(before[:6], after[:6])
        item['label'] = 'content.demo.fallback'
        self.save()
        _, _, _, _, reports, *_ = prepare(self.source, self.plan)
        self.assertEqual(reports['reports/demo/index.html']['context']['artifacts'][0]['label']['key'], 'content.demo.fallback')

    def test_optional_file_label_does_not_relax_other_fields(self):
        from builder import prepare
        from jsonschema import Draft202012Validator
        schema = read_json(Path(__file__).resolve().parents[1] / 'schemas/project.schema.json')
        validator = Draft202012Validator(schema)
        for item in (
            {'path':'outputs/table.csv'},
            {'role':'artifact'},
            {'path':'outputs/table.csv','role':'artifact','title':'content.demo.chart'},
            {'path':'outputs/table.csv','role':'artifact','category':'content.demo.chart'},
            {'path':'outputs/table.csv','role':'artifact','unknown':True},
        ):
            with self.subTest(item=item):
                self.meta['report']['files'] = [item]
                self.save()
                self.assertFalse(validator.is_valid(self.meta))
                with self.assertRaisesRegex(ValueError, 'Invalid report file fields'):
                    prepare(self.source, self.plan)

    def test_optional_artifact_category(self):
        from builder import prepare
        from presentation import environment
        item = self.meta['report']['files'][0]
        item.update(title='content.demo.chart', type='shared.artifacts.tables')
        self.save()
        pages, _, _, _, reports, *_ = prepare(self.source, self.plan)
        artifacts = reports['reports/demo/index.html']['context']['artifacts']
        self.assertEqual(artifacts[0]['type']['key'], 'shared.artifacts.tables')
        self.assertNotIn('category', artifacts[0])
        item['category'] = 'content.demo.chart'
        self.save()
        _, _, _, _, reports, *_ = prepare(self.source, self.plan)
        artifact = reports['reports/demo/index.html']['context']['artifacts'][0]
        self.assertEqual(artifact['category']['key'], 'content.demo.chart')

    def test_reject_invalid_optional_artifact_category(self):
        from builder import prepare
        item = self.meta['report']['files'][0]
        for fields, regex in [
            ({'category':'content.demo.chart'}, 'Invalid report file fields'),
            ({'title':'content.demo.chart','type':'shared.artifacts.tables','category':None}, 'Artifact display fields require message keys'),
            ({'title':'content.demo.chart','type':'shared.artifacts.tables','role':'evidence'}, 'Display metadata is exclusive to artifacts'),
        ]:
            with self.subTest(fields=fields):
                self.meta['report']['files'][0] = dict(item, **fields)
                self.save()
                with self.assertRaisesRegex(ValueError, regex):
                    prepare(self.source, self.plan)

    def test_metric_cannot_read_undeclared_evidence(self):
        from builder import prepare
        self.meta['report']['files'] = []
        self.meta['report']['metrics'] = {'content.demo.metric.fixture_value': {
            'format':'number','decimals':0,'operation':'value',
            'operands':[{'file':'outputs/table.csv','match':{'x':'1'},'column':'y'}]}}
        self.save()
        with self.assertRaisesRegex(ValueError, 'Metric must reference a declared output source'):
            prepare(self.source, self.plan)

    def test_unknown_showcase_chart(self):
        self.meta['showcase'] = {'chart':'absent'}
        self.reject('Unknown declared showcase chart')

    def test_reject_inline_showcase_data(self):
        self.meta['showcase'] = {'chart':'line-chart','extra':[]}
        self.reject('showcase')

    def test_metric_translation_collision(self):
        self.meta['report']['metrics'] = {'content.demo.chart': {'format':'number','decimals':0,'operation':'value',
            'operands':[{'file':'outputs/table.csv','match':{'x':'1'},'column':'y'}]}}
        self.reject('Report metric collides')

    def test_invalid_metric_identity(self):
        self.meta['report']['metrics'] = {'content.demo.metric.bad-key': {'format':'number','decimals':0,'operation':'value',
            'operands':[{'file':'outputs/table.csv','match':{'x':'1'},'column':'y'}]}}
        self.reject('Invalid metric key')

    def test_no_inline_script(self):
        (self.project/'content/project_content.html').write_text(TEMPLATE.replace('{% endcall %}','<script>alert(1)</script>{% endcall %}'))
        self.reject('Only canonical inert')

    def test_no_shell(self):
        (self.project/'content/project_content.html').write_text(TEMPLATE.replace('{% endcall %}','<main></main>{% endcall %}'))
        self.reject('document shell')

    def test_chart_fallback_default_preserves_render(self):
        from builder import render
        from jsonschema import Draft202012Validator
        schema = read_json(Path(__file__).resolve().parents[1] / 'schemas/project.schema.json')
        validator = Draft202012Validator(schema)
        report = self.meta['report']
        chart = report['charts'][0]
        pages = render(self.source, self.plan)
        report['chart_fallback'] = chart.pop('fallback')
        self.save()
        validator.validate(self.meta)
        self.assertEqual(pages, render(self.source, self.plan))
        chart['fallback'] = 'content.demo.chart'
        self.save()
        validator.validate(self.meta)
        override = render(self.source, self.plan)
        self.assertNotEqual(pages, override)
        del report['chart_fallback']
        self.save()
        self.assertEqual(override, render(self.source, self.plan))
        chart['fallback'] = None
        self.save()
        explicit_null = render(self.source, self.plan)
        report['chart_fallback'] = 'content.demo.fallback'
        self.save()
        validator.validate(self.meta)
        self.assertEqual(explicit_null, render(self.source, self.plan))

    def test_chart_fallback_default_rejects_invalid_declarations(self):
        from catalog import load_projects
        from project_evidence import ProjectEvidence
        from jsonschema import Draft202012Validator
        schema = read_json(Path(__file__).resolve().parents[1] / 'schemas/project.schema.json')
        validator = Draft202012Validator(schema)
        report = self.meta['report']
        chart = report['charts'][0]
        original = chart.pop('fallback')
        self.save()
        self.assertFalse(validator.is_valid(self.meta))
        with self.assertRaisesRegex(ValueError, 'Missing chart fallback'):
            ProjectEvidence(self.source, load_projects(self.source)[0])
        chart['fallback'] = original
        for invalid in (None, False, '', 'content.other.fallback', 'content.demo.missing'):
            with self.subTest(invalid=invalid):
                report['chart_fallback'] = invalid
                self.save()
                if invalid is None or invalid is False or invalid == '':
                    self.assertFalse(validator.is_valid(self.meta))
                with self.assertRaises(ValueError):
                    ProjectEvidence(self.source, load_projects(self.source)[0])
        report['chart_fallback'] = original
        del chart['fallback']
        chart['unknown'] = True
        self.save()
        self.assertFalse(validator.is_valid(self.meta))
        with self.assertRaisesRegex(ValueError, 'Invalid fields: report chart'):
            ProjectEvidence(self.source, load_projects(self.source)[0])

    def test_chart_must_be_used(self):
        (self.project/'content/project_content.html').write_text(TEMPLATE.replace('{{ p.prepared_chart(chart) }}',''))
        self.reject('exactly one mount')

    def test_duplicate_mount(self):
        (self.project/'content/project_content.html').write_text(TEMPLATE.replace('{{ p.prepared_chart(chart) }}','{{ p.prepared_chart(chart) }}{{ p.prepared_chart(chart) }}'))
        self.reject('duplicate HTML id')

    def test_missing_translation(self):
        local=read_json(self.project/'translations.json');del local['pt-BR']['content.demo.chart']
        write_json(self.project/'translations.json',local)
        self.reject('Translation keys')

    def test_metadata_translation_collision(self):
        local=read_json(self.project/'translations.json')
        for entries in local.values(): entries['content.page.title']='Other'
        write_json(self.project/'translations.json',local)
        self.reject('collides')

    def test_unapproved_artifact(self):
        self.meta['report']['files'][0]['path']='datasets/private.csv'
        self.reject('outside its authorized directory')

    def test_duplicate_file(self):
        self.meta['report']['files']*=2
        self.reject('Duplicate or unsupported')

    def test_traversal(self):
        self.meta['report']['files'][0]['path']='outputs/../unpublished.csv'
        self.reject('Unsafe artifact path')

    def test_symlink(self):
        (self.project/'outputs/table.csv').unlink()
        (self.project/'outputs/table.csv').symlink_to(self.project/'unpublished.csv')
        self.reject('Symlink')

    def test_missing_file(self):
        (self.project/'outputs/table.csv').unlink()
        self.reject('Missing/unsafe')

    def test_chart_spec_cannot_be_published(self):
        self.meta['report']['files'].append({'path':'outputs/figures/line.json','role':'artifact','label':None})
        self.reject('build-only')

    def test_license_links_use_consolidated_bilingual_document(self):
        self.meta['report']['badges']=[]
        self.save()
        self.assertTrue((self.source/'LICENSE.md').is_file())
        self.assertFalse((self.source/'LICENSE-CONTENT.md').exists())
        (self.project/'content/project_content.html').write_text(TEMPLATE.replace('{% for technology in report.technologies %}<code>{{ technology.label }}</code>{% endfor %}','{{ b.badges(report.licenses) }}'),encoding='utf-8')
        build(self.source,self.plan,self.output)
        html=(self.output/'reports/demo/index.html').read_text(encoding='utf-8')
        base = 'https://github.com/eduardojr-pereira/design-system/blob/main/'
        for section in ('mit', 'cc-by-nc-4-0'):
            en = base + 'LICENSE.md#' + section
            pt = base + 'LICENSE.md#' + section + '-pt-br'
            self.assertIn(f'href="{en}" target="_blank" rel="noopener noreferrer"', html)
            self.assertIn(f'data-ui-href-en="{en}" data-ui-href-pt-br="{pt}"', html)
        self.assertNotIn('/blob/main/LICENSE.pt-BR.md', html)
        self.assertTrue((self.output/'shared/LICENSE.md').is_file())
        self.assertFalse((self.output/'shared/LICENSE.pt-BR.md').exists())

    def test_license_exception_is_explicit(self):
        self.meta['report']['license_exceptions']={'cc_by_nc_4_0':'Fixture has no covered editorial material'}
        self.save()
        (self.project/'content/project_content.html').write_text(TEMPLATE.replace('{% for technology in report.technologies %}<code>{{ technology.label }}</code>{% endfor %}','{{ b.badges(report.licenses) }}'),encoding='utf-8')
        build(self.source,self.plan,self.output)
        html=(self.output/'reports/demo/index.html').read_text(encoding='utf-8')
        self.assertIn('/blob/main/LICENSE.md#mit',html)
        self.assertIn('/blob/main/LICENSE.md#mit-pt-br',html)
        self.assertNotIn('/blob/main/LICENSE.md#cc-by-nc-4-0',html)
        self.assertNotIn('/blob/main/LICENSE.md#cc-by-nc-4-0-pt-br',html)

    def test_conflicting_license_exception(self):
        self.meta['report']['license_exceptions']={'mit':'Fixture exception'}
        self.meta['report']['badges']=['mit']
        self.reject('Excluded general license')

    def test_generic_translation_rejected(self):
        local=read_json(self.project/'translations.json')
        for entries in local.values(): entries['content.title']='Generic'
        write_json(self.project/'translations.json',local)
        self.reject('reserved or foreign namespace')

    def test_foreign_translation_rejected(self):
        local=read_json(self.project/'translations.json')
        for entries in local.values(): entries['content.other.title']='Foreign'
        write_json(self.project/'translations.json',local)
        self.reject('reserved or foreign namespace')

    def test_duplicate_namespace_rejected(self):
        registry=read_json(self.source/'config/registry.json')
        ident='independent_experiments/other'
        project=self.source/ident
        project.mkdir(parents=True)
        for name in ('README.md','README.pt-BR.md'):
            (project/name).write_text('fixture')
        write_json(project/'project.json',self.meta)
        registry['projects'].append(registry_entry(ident))
        write_json(self.source/'config/registry.json',registry)
        self.reject('duplicate project translation namespace')

    def test_missing_declared_license_file(self):
        (self.source/'LICENSE.md').unlink()
        self.reject('Missing/unsafe file: LICENSE.md')

    def test_unknown_badge(self):
        self.meta['report']['badges']=['java']
        self.reject('Unknown catalog entry')

    def test_technology_cannot_be_graphical_badge(self):
        self.meta['report']['badges']=['python']
        self.reject('Report graphical badges must be licenses')

    def test_undeclared_link(self):
        (self.project/'content/project_content.html').write_text(TEMPLATE.replace('{% endcall %}','<a href="missing.csv">Missing</a>{% endcall %}'))
        self.reject('Missing local destination')


if __name__ == '__main__':
    unittest.main()

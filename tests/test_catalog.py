"""Responsibility: Verify registry and project metadata validation on isolated fixtures.
Boundaries: No browser testing, production project edits, rendering or publication.
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from catalog import load_projects, load_registry
from test_builder import report_fixture


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=Path.home() / 'Downloads')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.path = 'selected_projects/example'
        self.project = self.root / self.path
        self.project.mkdir(parents=True)
        (self.root / 'config').mkdir()
        for name in ('README.md', 'README.pt-BR.md', 'analysis.ipynb'):
            (self.project / name).write_text('fixture', encoding='utf-8')
        self.registry = {'schema_version': 4, 'legal': {'privacy': 'legal/privacy.html', 'terms': 'legal/terms.html'}, 'topics': [{'id':'analytics','label':{'en':'Analytics','pt-BR':'Análise'}}], 'domains': [{'id':'analytics','label':{'en':'Analytics','pt-BR':'Análise'}}, {'id':'forecasting','label':{'en':'Forecasting','pt-BR':'Previsão'}}], 'projects': [{'id': 'example', 'source_path': self.path, 'published': True, 'featured_order': None, 'route': self.path + '/reports/index.html', 'primary_domain_id': None, 'secondary_domain_ids': []}]}
        self.metadata = report_fixture(self.root, self.path)
        self.metadata.update(topic_ids=['analytics'], notebooks=['analysis.ipynb'])

    def write(self):
        (self.root / 'config/registry.json').write_text(json.dumps(self.registry), encoding='utf-8')
        (self.project / 'project.json').write_text(json.dumps(self.metadata), encoding='utf-8')

    def reject(self):
        self.write()
        with self.assertRaises(ValueError):
            load_projects(self.root)

    def test_landing_card_editorial(self):
        from jsonschema import Draft202012Validator
        validator = Draft202012Validator(json.loads((Path(__file__).resolve().parents[1] / 'schemas/registry.schema.json').read_text()))
        entry = self.registry['projects'][0]
        card = {'title':{'en':'Card','pt-BR':'Card'},'subtitle':{'en':'One sentence','pt-BR':'Uma frase'}}
        entry['landing_card'] = card
        self.write()
        self.assertTrue(validator.is_valid(self.registry))
        record = load_projects(self.root)[0]
        self.assertEqual(record['landing_card'], card)
        self.assertEqual(record['name'], {'en': 'Fixture report', 'pt-BR': 'Relatório de teste'})
        for invalid in (None, {}, {'title':card['title']}, {**card,'extra':True}, {**card,'subtitle':{'en':'','pt-BR':'Uma frase'}}):
            entry['landing_card'] = invalid
            self.assertFalse(validator.is_valid(self.registry))
            self.reject()

    def test_valid(self):
        self.write()
        self.assertEqual(load_projects(self.root)[0]['source_path'], self.path)

    def test_route_default_preserves_registry_plan_and_records(self):
        from builder import derive_plan
        from jsonschema import Draft202012Validator
        validator = Draft202012Validator(json.loads((Path(__file__).resolve().parents[1] / 'schemas/registry.schema.json').read_text()))
        self.write()
        original = load_registry(self.root)
        records = load_projects(self.root)
        entry = self.registry['projects'][0]
        del entry['route']
        self.write()
        self.assertTrue(validator.is_valid(self.registry))
        derived = load_registry(self.root)
        self.assertEqual(original, derived)
        self.assertEqual(derive_plan(original), derive_plan(derived))
        self.assertEqual(records, load_projects(self.root))
        entry.update(id='stable_id', primary_domain_id='analytics')
        self.write()
        self.assertEqual(load_registry(self.root)['projects'][0]['route'], self.path + '/reports/index.html')
        entry['route'] = 'historical/example/reports/index.html'
        self.write()
        self.assertEqual(load_projects(self.root)[0]['route'], entry['route'])

    def test_route_default_rejects_invalid_overrides(self):
        from jsonschema import Draft202012Validator
        validator = Draft202012Validator(json.loads((Path(__file__).resolve().parents[1] / 'schemas/registry.schema.json').read_text()))
        entry = self.registry['projects'][0]
        for value in (None, '', '../reports/index.html', 'shared/example/reports/index.html', 'example/report.html', 'https://example.com/reports/index.html'):
            with self.subTest(value=value):
                entry['route'] = value
                self.reject()
                if value != 'shared/example/reports/index.html':
                    self.assertFalse(validator.is_valid(self.registry))
        del entry['route']
        entry['source_path'] = 'shared/example'
        self.reject()

    def test_route_default_rejects_collisions_including_drafts(self):
        entry = self.registry['projects'][0]
        del entry['route']
        route = self.path + '/reports/index.html'
        other = dict(entry, id='draft', source_path='learning_labs/draft', published=False, route=route)
        self.registry['projects'].append(other)
        self.reject()
        self.registry['projects'].pop()
        self.registry['legal']['privacy'] = route
        self.reject()

    def test_documentation_default_preserves_links(self):
        from jsonschema import Draft202012Validator
        from routing import project_source_links
        from test_builder import report_fixture
        self.write()
        self.metadata = report_fixture(self.root, self.path)
        validator = Draft202012Validator(json.loads((Path(__file__).resolve().parents[1] / 'schemas/project.schema.json').read_text()))
        original = load_projects(self.root)[0]
        del self.metadata['documentation']
        self.write()
        self.assertTrue(validator.is_valid(self.metadata))
        derived = load_projects(self.root)[0]
        self.assertEqual(original, derived)
        self.assertEqual(project_source_links('https://example.com/repo', original),
                         project_source_links('https://example.com/repo', derived))
        for name in ('guide.md', 'guide.pt-BR.md'):
            (self.project / name).write_text('fixture', encoding='utf-8')
        self.metadata['documentation'] = {'en': 'guide.md', 'pt-BR': 'guide.pt-BR.md'}
        self.write()
        self.assertTrue(validator.is_valid(self.metadata))
        record = load_projects(self.root)[0]
        self.assertEqual(record['documentation'], self.metadata['documentation'])
        self.assertTrue(project_source_links('https://example.com/repo', record)['documentation']['pt-BR'].endswith('/guide.pt-BR.md'))

    def test_documentation_default_rejects_invalid_paths(self):
        from jsonschema import Draft202012Validator
        from test_builder import report_fixture
        self.write()
        self.metadata = report_fixture(self.root, self.path)
        validator = Draft202012Validator(json.loads((Path(__file__).resolve().parents[1] / 'schemas/project.schema.json').read_text()))
        for value in (None, {}, {'en': 'README.md'}, {'en': 'README.md', 'pt-BR': ''}, {'en': 'README.md', 'pt-BR': 'README.pt-BR.md', 'fr': 'README.md'}):
            with self.subTest(value=value):
                self.metadata['documentation'] = value
                self.assertFalse(validator.is_valid(self.metadata))
                self.reject()
        for target in ('../README.md', 'missing.md', 'analysis.ipynb'):
            with self.subTest(target=target):
                self.metadata['documentation'] = {'en': target, 'pt-BR': 'README.pt-BR.md'}
                self.reject()
        del self.metadata['documentation']
        (self.project / 'README.pt-BR.md').unlink()
        self.reject()
        (self.project / 'README.pt-BR.md').symlink_to(self.project / 'README.md')
        self.reject()

    def test_optional_project_fields_preserve_records_and_links(self):
        from jsonschema import Draft202012Validator
        from routing import project_source_links
        from test_builder import report_fixture
        self.write()
        self.metadata = report_fixture(self.root, self.path)
        validator = Draft202012Validator(json.loads((Path(__file__).resolve().parents[1] / 'schemas/project.schema.json').read_text()))
        original = load_projects(self.root)[0]
        self.assertIsNone(original['subtitle'])
        self.assertEqual(original['notebooks'], [])
        for field in ('subtitle', 'notebooks'):
            del self.metadata[field]
        self.write()
        self.assertTrue(validator.is_valid(self.metadata))
        derived = load_projects(self.root)[0]
        self.assertEqual(original, derived)
        self.assertEqual(project_source_links('https://example.com/repo', original),
                         project_source_links('https://example.com/repo', derived))
        translations_path = self.project / 'translations.json'
        translations = json.loads(translations_path.read_text())
        key = 'content.example.metadata.subtitle'
        for lang, value in (('en', 'Subtitle'), ('pt-BR', 'Subtítulo')):
            translations[lang][key] = value
        translations_path.write_text(json.dumps(translations), encoding='utf-8')
        self.metadata.update(subtitle=key, notebooks=['analysis.ipynb'])
        self.write()
        self.assertTrue(validator.is_valid(self.metadata))
        record = load_projects(self.root)[0]
        self.assertEqual(record['name']['en'], original['name']['en'] + ' — Subtitle')
        self.assertEqual(record['name']['pt-BR'], original['name']['pt-BR'] + ' — Subtítulo')
        self.assertTrue(project_source_links('https://example.com/repo', record)['notebooks'][0]['href'].endswith('/analysis.ipynb'))

    def test_optional_project_fields_preserve_strict_controls(self):
        from jsonschema import Draft202012Validator
        from test_builder import report_fixture
        self.write()
        self.metadata = report_fixture(self.root, self.path)
        validator = Draft202012Validator(json.loads((Path(__file__).resolve().parents[1] / 'schemas/project.schema.json').read_text()))
        for field, value, structural in (
            ('subtitle', False, True), ('subtitle', '', True),
            ('subtitle', 'content.example.metadata.missing', False),
            ('notebooks', False, True), ('notebooks', None, True), ('notebooks', '', True),
            ('notebooks', 'analysis.ipynb', True), ('notebooks', [None], True),
            ('notebooks', ['analysis.ipynb', 'analysis.ipynb'], True),
            ('notebooks', ['missing.ipynb'], False), ('notebooks', ['../outside.ipynb'], True),
            ('notebooks', ['README.md'], True), ('notebooks', ['/analysis.ipynb'], True),
            ('notebooks', ['a//b.ipynb'], True), ('notebooks', ['a/./b.ipynb'], True),
            ('notebooks', ['a\\b.ipynb'], True), ('notebooks', ['a?b.ipynb'], True),
        ):
            with self.subTest(field=field, value=value):
                self.metadata[field] = value
                if structural:
                    self.assertFalse(validator.is_valid(self.metadata))
                self.reject()
                self.metadata[field] = [] if field == 'notebooks' else None
        (self.project / 'link.ipynb').symlink_to(self.project / 'analysis.ipynb')
        self.metadata['notebooks'] = ['link.ipynb']
        self.reject()
        self.metadata['notebooks'] = []
        for field in ('title', 'description', 'topic_ids', 'technologies', 'report', 'sections', 'translation_namespace'):
            with self.subTest(required=field):
                value = self.metadata.pop(field)
                self.assertFalse(validator.is_valid(self.metadata))
                self.reject()
                self.metadata[field] = value

    def test_plural_notebooks_preserve_order_and_reject_singular(self):
        from jsonschema import Draft202012Validator
        from routing import project_source_links
        validator = Draft202012Validator(json.loads((Path(__file__).resolve().parents[1] / 'schemas/project.schema.json').read_text()))
        nested = self.project / 'nested'
        nested.mkdir()
        (nested / 'second.ipynb').write_text('fixture', encoding='utf-8')
        self.metadata['notebooks'] = ['nested/second.ipynb', 'analysis.ipynb']
        self.write()
        validator.validate(self.metadata)
        record = load_projects(self.root)[0]
        self.assertEqual(record['notebooks'], self.metadata['notebooks'])
        links = project_source_links('https://example.com/repo', record)['notebooks']
        self.assertEqual([link['label'] for link in links], self.metadata['notebooks'])
        self.assertTrue(links[0]['href'].endswith('/nested/second.ipynb'))
        self.assertTrue(links[1]['href'].endswith('/analysis.ipynb'))
        self.metadata['notebook'] = 'analysis.ipynb'
        self.assertFalse(validator.is_valid(self.metadata))
        self.reject()
        del self.metadata['notebook']
        self.metadata['schema_version'] = 3
        self.assertFalse(validator.is_valid(self.metadata))
        self.reject()

    def test_legacy_project_schema_rejected(self):
        from jsonschema import Draft202012Validator
        validator = Draft202012Validator(json.loads((Path(__file__).resolve().parents[1] / 'schemas/project.schema.json').read_text()))
        self.metadata = {'schema_version': 1, 'name': {'en':'Title','pt-BR':'Título'},
            'description': {'en':'Description','pt-BR':'Descrição'}, 'topic_ids': ['analytics'],
            'technologies': ['python'], 'documentation': {'en':'README.md','pt-BR':'README.pt-BR.md'},
            'notebook': 'analysis.ipynb'}
        self.assertFalse(validator.is_valid(self.metadata))
        self.reject()

    def test_duplicate_project(self):
        self.registry['projects'] *= 2
        self.reject()

    def test_invalid_path(self):
        self.registry['projects'][0]['source_path'] = '../outside'
        self.reject()

    def test_editorial_empty_strings_rejected_at_resolution(self):
        path = self.project / 'translations.json'
        original = json.loads(path.read_text())
        for field in ('title', 'description', 'subtitle'):
            for locale in ('en', 'pt-BR'):
                for invalid in ('', '   '):
                    with self.subTest(field=field, locale=locale, invalid=invalid):
                        translations = json.loads(json.dumps(original))
                        if field == 'subtitle':
                            self.metadata[field] = 'content.example.metadata.subtitle'
                            for lang in ('en', 'pt-BR'):
                                translations[lang][self.metadata[field]] = 'Subtitle'
                        else:
                            self.metadata['subtitle'] = None
                        translations[locale][self.metadata[field]] = invalid
                        path.write_text(json.dumps(translations), encoding='utf-8')
                        self.reject()
        self.metadata['subtitle'] = None
        path.write_text(json.dumps(original), encoding='utf-8')
        self.write()
        self.assertEqual(load_projects(self.root)[0]['name']['en'], 'Fixture report')

    def test_missing_locale(self):
        path = self.project / 'translations.json'
        translations = json.loads(path.read_text())
        del translations['pt-BR'][self.metadata['description']]
        path.write_text(json.dumps(translations), encoding='utf-8')
        self.reject()

    def test_bad_technology(self):
        self.metadata['technologies'] = ['unknown_technology']
        self.reject()

    def test_missing_artifact(self):
        self.metadata['notebooks'] = ['missing.ipynb']
        self.reject()

    def test_escape_artifact(self):
        self.metadata['documentation']['en'] = '../README.md'
        self.reject()

    def test_symlink(self):
        (self.project / 'alias.md').symlink_to(self.project / 'README.md')
        self.metadata['documentation']['en'] = 'alias.md'
        self.reject()

    def test_duplicate_json_key(self):
        self.write()
        (self.root / 'config/registry.json').write_text('{"schema_version":4,"schema_version":4,"projects":[]}', encoding='utf-8')
        with self.assertRaises(ValueError):
            load_projects(self.root)

    def test_invalid_schema(self):
        self.metadata['schema_version'] = True
        self.reject()

    def test_duplicate_technology(self):
        self.metadata['technologies'] = ['python','python']
        self.reject()

    def test_independent_identity_domain_and_location(self):
        entry = self.registry['projects'][0]
        entry.update(id='stable_id', primary_domain_id='analytics', route='historical/example/reports/index.html')
        self.write()
        record = load_projects(self.root)[0]
        self.assertEqual(record['id'], 'stable_id')
        self.assertEqual(record['source_path'], self.path)
        self.assertEqual(record['primary_domain_id'], 'analytics')
        self.assertEqual(record['primary_domain_label'], {'en': 'Analytics', 'pt-BR': 'Análise'})
        self.assertEqual(record['route'], 'historical/example/reports/index.html')

    def test_invalid_featured_orders(self):
        for value in (True, False, 0, -1, 1.5, '1'):
            with self.subTest(value=value):
                self.registry['projects'][0]['featured_order'] = value
                self.reject()

    def test_draft_cannot_be_featured(self):
        self.registry['projects'][0].update(published=False, featured_order=1)
        self.reject()

    def test_duplicate_identity_source_route_and_feature_order(self):
        entry = self.registry['projects'][0]
        other = dict(entry, id='other', source_path='learning_labs/other', route='learning_labs/other/reports/index.html', published=False)
        for field in ('id', 'source_path', 'route'):
            with self.subTest(field=field):
                self.registry['projects'] = [entry, dict(other, **{field: entry[field]})]
                self.reject()
        self.registry['projects'] = [dict(entry, featured_order=2), dict(other, published=True, featured_order=2)]
        self.reject()

    def test_draft_without_metadata_is_excluded(self):
        self.registry['projects'].append(dict(self.registry['projects'][0], id='future', source_path='learning_labs/future', route='learning_labs/future/reports/index.html', published=False))
        self.write()
        self.assertEqual([record['id'] for record in load_projects(self.root)], ['example'])

    def test_reject_retired_collection_fields_and_registry_v3(self):
        from copy import deepcopy
        from jsonschema import Draft202012Validator
        validator = Draft202012Validator(json.loads((Path(__file__).resolve().parents[1] / 'schemas/registry.schema.json').read_text()))
        valid = deepcopy(self.registry)
        for kind in ('legacy_version', 'collections', 'collection_id'):
            self.registry = deepcopy(valid)
            with self.subTest(kind=kind):
                if kind == 'legacy_version':
                    self.registry['schema_version'] = 3
                elif kind == 'collections':
                    self.registry['collections'] = []
                else:
                    self.registry['projects'][0]['collection_id'] = 'learning'
                self.assertFalse(validator.is_valid(self.registry))
                self.reject()

    def test_primary_domain_label_never_inferred_from_secondary(self):
        entry = self.registry['projects'][0]
        entry.update(primary_domain_id=None, secondary_domain_ids=['forecasting'])
        self.write()
        record = load_projects(self.root)[0]
        self.assertIsNone(record['primary_domain_label'])
        self.assertEqual(record['domains'], [self.registry['domains'][1]])

    def test_topics_resolve_from_registry(self):
        self.write()
        record = load_projects(self.root)[0]
        self.assertEqual(record['topic_ids'], ['analytics'])
        self.assertEqual(record['topics'], self.registry['topics'])
        self.registry['topics'][0]['label']['en'] = 'Updated analytics'
        self.write()
        self.assertEqual(load_projects(self.root)[0]['topics'][0]['label']['en'], 'Updated analytics')

    def test_invalid_topic_references(self):
        for value in (['unknown'], ['analytics', 'analytics'], [True], 'analytics'):
            with self.subTest(value=value):
                self.metadata['topic_ids'] = value
                self.reject()

    def test_invalid_topic_descriptors(self):
        from copy import deepcopy
        original = deepcopy(self.registry['topics'])
        for case in ('duplicate', 'missing_locale', 'invalid_id'):
            with self.subTest(case=case):
                self.registry['topics'] = deepcopy(original)
                if case == 'duplicate':
                    self.registry['topics'].append(deepcopy(original[0]))
                elif case == 'missing_locale':
                    del self.registry['topics'][0]['label']['pt-BR']
                else:
                    self.registry['topics'][0]['id'] = 'Invalid Topic'
                self.reject()

    def test_registry_optional_metadata_preserves_records(self):
        from builder import derive_plan
        from jsonschema import Draft202012Validator
        validator = Draft202012Validator(json.loads((Path(__file__).resolve().parents[1] / 'schemas/registry.schema.json').read_text()))
        self.write()
        original = load_registry(self.root)
        records = load_projects(self.root)
        entry = self.registry['projects'][0]
        for field in ('featured_order', 'primary_domain_id', 'secondary_domain_ids'):
            del entry[field]
        self.write()
        self.assertTrue(validator.is_valid(self.registry))
        self.assertEqual(original, load_registry(self.root))
        self.assertEqual(derive_plan(original), derive_plan(load_registry(self.root)))
        self.assertEqual(records, load_projects(self.root))
        entry.update(primary_domain_id='analytics', secondary_domain_ids=['forecasting'])
        self.write()
        self.assertEqual(load_projects(self.root)[0]['domains'], self.registry['domains'])
        self.assertIsNone(load_projects(self.root)[0]['featured_order'])

    def test_registry_optional_metadata_preserves_strict_controls(self):
        from jsonschema import Draft202012Validator
        validator = Draft202012Validator(json.loads((Path(__file__).resolve().parents[1] / 'schemas/registry.schema.json').read_text()))
        entry = self.registry['projects'][0]
        for field in ('featured_order', 'primary_domain_id', 'secondary_domain_ids'):
            del entry[field]
        entry['published'] = False
        self.write()
        self.assertTrue(validator.is_valid(self.registry))
        self.assertEqual(load_projects(self.root), [])
        for field, value in (('featured_order', 1), ('primary_domain_id', True), ('secondary_domain_ids', None), ('unexpected', 1)):
            with self.subTest(field=field):
                entry[field] = value
                self.assertFalse(validator.is_valid(self.registry))
                self.reject()
                del entry[field]
        del entry['published']
        self.assertFalse(validator.is_valid(self.registry))
        self.reject()

    def test_professional_domain_references(self):
        entry = self.registry['projects'][0]
        entry.update(primary_domain_id='analytics', secondary_domain_ids=['forecasting'])
        self.write()
        record = load_projects(self.root)[0]
        self.assertEqual(record['primary_domain_id'], 'analytics')
        self.assertEqual(record['secondary_domain_ids'], ['forecasting'])
        self.assertEqual(record['domains'], self.registry['domains'])
        self.assertEqual(record['topic_ids'], ['analytics'])
        entry.update(primary_domain_id=None, secondary_domain_ids=[])
        self.write()
        self.assertEqual(load_projects(self.root)[0]['domains'], [])

    def test_invalid_professional_domains(self):
        entry = self.registry['projects'][0]
        for primary, secondary in (('unknown', []), (True, []), ('analytics', ['analytics']),
                                   (None, ['unknown']), (None, ['forecasting','forecasting']),
                                   (None, [True]), (None, 'forecasting')):
            with self.subTest(primary=primary, secondary=secondary):
                entry.update(primary_domain_id=primary, secondary_domain_ids=secondary)
                self.reject()

    def test_invalid_domain_descriptors(self):
        from copy import deepcopy
        original = deepcopy(self.registry['domains'])
        for case in ('duplicate', 'missing_locale', 'invalid_id'):
            with self.subTest(case=case):
                self.registry['domains'] = deepcopy(original)
                if case == 'duplicate':
                    self.registry['domains'].append(deepcopy(original[0]))
                elif case == 'missing_locale':
                    del self.registry['domains'][0]['label']['pt-BR']
                else:
                    self.registry['domains'][0]['id'] = 'Invalid Domain'
                self.reject()

    def test_unknown_field(self):
        self.metadata['unknown_field'] = 'unapproved.html'
        self.reject()


if __name__ == '__main__':
    unittest.main()

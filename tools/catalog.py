"""Responsibility: Load and validate the portfolio registry and per-project metadata.
Boundaries: No page rendering, publication, asset copying, analytical execution or UI preference state.
"""
import re
from pathlib import Path
from badge_catalog import load_catalog, technology_ids
from presentation import validate_dictionary, static_message

from routing import page_path, validate_page_routes
from validation import fields, local_file, localized, read_json, require

SLUG = re.compile(r'[a-z0-9]+(?:_[a-z0-9]+)*\Z')


def resolve_editorial(data, translations):
    """Resolve static project-owned references; keep authored strings in one dictionary."""
    prefix = 'content.' + data['translation_namespace'] + '.'
    validate_dictionary(translations, 'content.')
    require(all(key.startswith(prefix) and len(key) > len(prefix) for key in translations['en']),
            'Project translation collides with reserved or foreign namespace')

    def resolve(key):
        require(isinstance(key, str) and key.startswith(prefix), 'Editorial reference outside project namespace')
        static_message(translations, key)
        value = {lang: translations[lang][key] for lang in ('en', 'pt-BR')}
        localized(value, key)
        return value

    data['title'] = resolve(data['title'])
    data['subtitle'] = resolve(data['subtitle']) if data['subtitle'] is not None else None
    data['description'] = resolve(data['description'])
    data['name'] = {lang: data['title'][lang] + (' — ' + data['subtitle'][lang] if data['subtitle'] else '')
                    for lang in ('en', 'pt-BR')}
    return resolve


def load_registry(source):
    """Validate every declared identity, route and source, including draft entries."""
    root = Path(source).resolve(strict=True)
    registry = read_json(local_file(root, 'config/registry.json'))
    fields(registry, {'schema_version', 'legal', 'collections', 'topics', 'domains', 'projects'}, 'registry')
    require(type(registry['schema_version']) is int and registry['schema_version'] == 3,
            'Unsupported registry schema')
    fields(registry['legal'], {'privacy', 'terms'}, 'legal routes')
    legal_routes = [page_path(value) for value in registry['legal'].values()]
    require(isinstance(registry['projects'], list), 'Projects must be an ordered list')
    require(isinstance(registry['collections'], list) and registry['collections'],
            'Collections must be an ordered nonempty list')
    collections = set()
    for collection in registry['collections']:
        fields(collection, {'id', 'label', 'filter_label'}, 'collection')
        ident = collection['id']
        require(isinstance(ident, str) and SLUG.fullmatch(ident) and ident != 'all' and ident not in collections,
                'Invalid or duplicate collection ID')
        localized(collection['label'], ident + '/label')
        localized(collection['filter_label'], ident + '/filter_label')
        collections.add(ident)
    require(isinstance(registry['topics'], list), 'Topics must be an ordered list')
    topic_ids = set()
    for topic in registry['topics']:
        fields(topic, {'id', 'label'}, 'topic descriptor')
        ident = topic['id']
        require(isinstance(ident, str) and SLUG.fullmatch(ident) and ident not in topic_ids,
                'Invalid or duplicate topic ID')
        localized(topic['label'], ident + '/label')
        topic_ids.add(ident)
    require(isinstance(registry['domains'], list), 'Domains must be an ordered list')
    domain_ids = set()
    for domain in registry['domains']:
        fields(domain, {'id', 'label'}, 'domain descriptor')
        ident = domain['id']
        require(isinstance(ident, str) and SLUG.fullmatch(ident) and ident not in domain_ids,
                'Invalid or duplicate domain ID')
        localized(domain['label'], ident + '/label')
        domain_ids.add(ident)
    ids, sources, feature_orders = set(), set(), set()
    routes = ['index.html', *legal_routes]
    for entry in registry['projects']:
        require(isinstance(entry, dict), 'Invalid registry entry')
        fields(entry, {'id', 'source_path', 'collection_id', 'published'}, 'registry entry',
               optional={'route', 'featured_order', 'primary_domain_id', 'secondary_domain_ids', 'landing_card'})
        if 'landing_card' in entry:
            fields(entry['landing_card'], {'title', 'subtitle'}, 'landing card')
            for field in ('title', 'subtitle'):
                localized(entry['landing_card'][field], 'landing card '+field)
        entry.setdefault('featured_order', None)
        entry.setdefault('primary_domain_id', None)
        entry.setdefault('secondary_domain_ids', [])
        primary = entry['primary_domain_id']
        secondary = entry['secondary_domain_ids']
        require(primary is None or (isinstance(primary, str) and primary in domain_ids),
                'Unknown or invalid primary domain')
        require(isinstance(secondary, list) and all(isinstance(item, str) and item in domain_ids for item in secondary),
                'Unknown or invalid secondary domain')
        require(len(secondary) == len(set(secondary)) and primary not in secondary,
                'Duplicate project domain')
        ident, source_path = entry['id'], entry['source_path']
        require(isinstance(ident, str) and SLUG.fullmatch(ident) and ident not in ids,
                'Invalid or duplicate project ID')
        require(isinstance(source_path, str) and all(SLUG.fullmatch(part) for part in source_path.split('/')),
                'Invalid project source path')
        require(source_path not in sources, 'Duplicate project source path')
        require(all(not source_path.startswith(other + '/') and not other.startswith(source_path + '/') for other in sources),
                'Overlapping project source paths')
        cursor = root
        for part in source_path.split('/'):
            cursor = cursor / part
            require(not cursor.is_symlink(), 'Symlink is not allowed in a project source path')
            require(not cursor.exists() or cursor.is_dir(), 'Project source path must be a directory')
        require(isinstance(entry['collection_id'], str) and entry['collection_id'] in collections,
                'Unknown project collection')
        require(type(entry['published']) is bool, 'Invalid publication selection')
        order = entry['featured_order']
        if order is not None:
            require(type(order) is int and order > 0 and order not in feature_orders,
                    'Invalid or duplicate featured order')
            require(entry['published'], 'Unpublished project cannot be featured')
            feature_orders.add(order)
        route = page_path(entry.get('route', source_path + '/reports/index.html'))
        require(route.endswith('/reports/index.html'), 'Invalid canonical report route')
        entry['route'] = route
        ids.add(ident)
        sources.add(source_path)
        routes.append(route)
    validate_page_routes(routes)
    return registry


def load_projects(source, badge_data=None, *, registry=None):
    """Load published project metadata in registry order; never discover projects."""
    root = Path(source).resolve(strict=True)
    registry = load_registry(root) if registry is None else registry
    badge_data = load_catalog() if badge_data is None else badge_data
    collection_labels = {item['id']: item['label'] for item in registry['collections']}
    topics = {item['id']: item for item in registry['topics']}
    domains = {item['id']: item for item in registry['domains']}
    records, namespaces = [], set()
    for entry in registry['projects']:
        if not entry['published']:
            continue
        path = entry['source_path']
        meta_file = local_file(root, path + '/project.json')
        data = read_json(meta_file)
        base_fields = {'schema_version','description','topic_ids','technologies','notebook'}
        require(isinstance(data, dict) and type(data.get('schema_version')) is int and data['schema_version'] in (1, 3), f'Unsupported project schema: {path}')
        if data['schema_version'] == 3:
            fields(data, (base_fields - {'notebook'}) | {'title', 'sections', 'report', 'translation_namespace'}, path,
                   optional={'showcase', 'documentation', 'subtitle', 'notebook'})
            data.setdefault('documentation', {'en': 'README.md', 'pt-BR': 'README.pt-BR.md'})
            data.setdefault('subtitle', None)
            data.setdefault('notebook', None)
        else:
            fields(data, base_fields | {'name', 'documentation'}, path)
        if 'showcase' in data:
            fields(data['showcase'], {'frames', 'metrics'}, 'project showcase')
        if data['schema_version'] == 3:
            namespace = data['translation_namespace']
            require(isinstance(namespace, str) and SLUG.fullmatch(namespace) and namespace not in {'page', 'section', 'project', 'landing'} and namespace not in namespaces, 'Invalid, reserved or duplicate project translation namespace')
            namespaces.add(namespace)
            translations = read_json(local_file(meta_file.parent, 'translations.json'))
            resolve = resolve_editorial(data, translations)
            data['translations'] = translations
            require(isinstance(data['sections'], list) and data['sections'], 'Report sections required')
            section_ids = set()
            for index, section in enumerate(data['sections']):
                require(isinstance(section, dict), 'Invalid project section')
                fields(section, {'id', 'label'}, 'project section',
                       optional={'title', 'description', 'navigable'})
                ident = section['id']
                require(isinstance(ident, str) and re.fullmatch(r'[a-z][a-z0-9]*(?:_[a-z0-9]+)*', ident) and ident != 'top' and ident not in section_ids, 'Invalid/duplicate project section ID')
                section_ids.add(ident)
                section['navigable'] = section.get('navigable', True)
                require(type(section['navigable']) is bool, 'Invalid section navigation selection')
                section['label'] = resolve(section['label'])
                if 'title' not in section:
                    section['title'] = dict(section['label'])
                elif section['title'] is None:
                    require(index == 0, 'Only the first section may derive its title from the project name')
                    section['title'] = data['name']
                else:
                    section['title'] = resolve(section['title'])
                description = section.get('description')
                section['description'] = resolve(description) if description is not None else None
        for key in ('name', 'description'):
            localized(data[key], path + '/' + key)
        topic_ids = data['topic_ids']
        require(isinstance(topic_ids, list) and all(isinstance(ident, str) and ident in topics for ident in topic_ids),
                f'Unknown or invalid topic reference: {path}')
        require(len(topic_ids) == len(set(topic_ids)), f'Duplicate project topic: {path}')
        project_topics = [topics[ident] for ident in topic_ids]
        ids = data['technologies']
        require(isinstance(ids, list) and all(isinstance(i, str) for i in ids), f'Invalid technologies: {path}')
        require(len(ids) == len(set(ids)), f'Duplicate technologies: {path}')
        ordered = technology_ids(ids, badge_data)
        localized(data['documentation'], path + '/documentation')
        for target in data['documentation'].values():
            require(target.endswith('.md'), f'Invalid documentation extension: {target}')
            local_file(meta_file.parent, target)
        if data['notebook'] is not None:
            require(isinstance(data['notebook'], str) and data['notebook'].endswith('.ipynb'), f'Invalid notebook: {path}')
            local_file(meta_file.parent, data['notebook'])
        if entry['featured_order'] is not None:
            require(data['schema_version'] == 3 and 'showcase' in data,
                    'Featured project requires v3 showcase metadata')
            for field in ('frames', 'metrics'):
                require(isinstance(data['showcase'][field], list) and data['showcase'][field],
                        f'Featured project requires nonempty {field}')
        records.append({**data, **entry, 'collection_label': collection_labels[entry['collection_id']], 'topics': project_topics, 'domains': [domains[ident] for ident in [entry['primary_domain_id'], *entry['secondary_domain_ids']] if ident is not None], 'technologies': ordered})
    return records

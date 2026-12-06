"""Responsibility: Orchestrate validated declarative pages, canonical templates and isolated static output.
Boundaries: No UI behavior, analytical execution, implicit project publication, Git operations or deployment.
"""
import argparse
import re
import shutil
import tempfile
from pathlib import Path
from catalog import load_projects, load_registry
from landing import landing_data, landing_context, badge_paths
from institutional import institutional_cv_paths, legal_context
from badge_catalog import load_catalog
from project_evidence import ProjectEvidence
from validation import fields, local_file, localized, read_json, require
from presentation import open_graph_metadata, DEPENDENCIES, dictionaries, environment, head_resources, validate_bindings
from routing import page_path, relative_href, resource_base, validate_links, validate_page_routes
from resources import open_graph_image, resource_paths, copy_resources, shell_images, PLOTLY_RUNTIME
from report_content import prepare_report, render_report

ROOT = Path(__file__).resolve().parents[1]


def derive_plan(registry):
    """Project the single authorial registry into an internal publication plan."""
    def page(route, kind, project=None):
        return {'route': route, 'kind': kind, 'project': project, 'title': None, 'sections': []}

    legal = dict(registry['legal'])
    pages = [page('index.html', 'landing'), page(legal['privacy'], 'plain'), page(legal['terms'], 'plain')]
    pages.extend(page(entry['route'], 'report', entry['id']) for entry in registry['projects'] if entry['published'])
    return {'schema_version': 1, 'landing_content': True, 'legal': legal, 'pages': pages}


def prepare(source, plan=None, *, complete_site=False, shared=None, palettes=None, registry=None):
    shared = dictionaries() if shared is None else shared
    catalog = load_catalog()
    palettes = read_json(ROOT / 'config/colormaps.json')['palettes'] if palettes is None else palettes
    registry = load_registry(source) if registry is None else registry
    plan = derive_plan(registry) if plan is None else plan
    records = {r['id']: r for r in load_projects(source, catalog, registry=registry)}
    evidence = {}
    def inputs(record):
        ident = record['id']
        if ident not in evidence:
            evidence[ident] = ProjectEvidence(source, record, shared=shared, palettes=palettes)
        return evidence[ident]
    brand = read_json(ROOT / 'config/brand.json')
    navigation = read_json(ROOT / 'config/navigation.json')
    fields(plan, {'schema_version', 'legal', 'pages'} | ({'landing_content'} if 'landing_content' in plan else set()), 'build plan')
    landing = landing_data(plan)
    require(type(plan['schema_version']) is int and plan['schema_version'] == 1, 'Unsupported build plan')
    fields(plan['legal'], {'privacy', 'terms'}, 'legal')
    legal = {k: page_path(v) for k, v in plan['legal'].items()}
    require(legal['privacy'] != legal['terms'], 'Distinct legal routes required')
    require(isinstance(plan['pages'], list) and plan['pages'], 'No declared pages')
    pages, report_projects, reports = {}, set(), {}
    nav = {item['id']: item['label'] for item in navigation['sections']}
    for item in plan['pages']:
        fields(item, {'route', 'kind', 'project', 'title', 'sections'}, 'page')
        route = page_path(item['route'])
        kind = item['kind']
        require(route not in pages and kind in ('landing', 'report', 'plain'), 'Duplicate route or invalid kind')
        require((route == 'index.html') == (kind == 'landing'), 'Landing must be index.html')
        project = item['project']
        # The publication plan selects routes, not institutional editorial copy.
        if landing is not None and (kind == 'landing' or route in legal.values()):
            require(item['title'] is None and item['sections'] == [], 'Institutional content belongs to EP Brand')
            if kind == 'landing':
                content = {'title': landing['page_title'], 'sections': [
                    {'id': ident, 'title': None, 'paragraphs': []} for ident in nav]}
            else:
                require(kind == 'plain', 'Legal destination must be a plain page')
                content = landing['legal'][next(key for key, value in legal.items() if value == route)]
            item = {**item, **content}
        if kind == 'report':
            require(isinstance(project, str) and project in records and project not in report_projects, 'Invalid or duplicate report project')
            require(item['title'] is None, 'Report title belongs to project metadata')
            report_projects.add(project)
            title = records[project]['name']
        else:
            require(project is None, 'Only reports have a project')
            title = item['title']
            localized(title, 'page title')
        local = {'en': {}, 'pt-BR': {}}
        def add(key, value):
            localized(value, key)
            for lang in local:
                local[lang][key] = value[lang]
            return key
        title_key = add('content.page.title', title)
        if kind == 'report' and records[project]['schema_version'] == 3:
            require(item['sections'] == [], 'Real report sections belong to project metadata, not the site plan')
            record = records[project]
            add('content.page.description', record['description'])
            sections = []
            for section in record['sections']:
                prefix = 'content.section.' + section['id'] + '.'
                sections.append({'id': section['id'], 'fragment': section['id'].replace('_', '-'),
                                 'navigable': section['navigable'],
                                 'label': add(prefix+'label', section['label']),
                                 'title': add(prefix+'title', section['title']),
                                 'description': add(prefix+'description', section['description']) if section['description'] is not None else None})
            reports[route] = prepare_report(source, record, route, local, sections, brand, catalog, inputs(record))
            pages[route] = (kind, local, title_key, sections)
            continue
        require(isinstance(item['sections'], list) and item['sections'], 'No declared sections')
        sections, ids = [], []
        for i, section in enumerate(item['sections']):
            fields(section, {'id', 'title', 'paragraphs'}, 'section')
            ident = section['id']
            require(isinstance(ident, str) and re.fullmatch(r'[a-z][a-z0-9_-]*', ident) and ident != 'top' and ident not in ids, 'Invalid/duplicate section id')
            ids.append(ident)
            if kind == 'landing':
                require(ident in nav and section['title'] is None, 'Landing section labels belong to navigation')
                label = nav[ident]
            else:
                label = add(f'content.section.{i}.title', section['title'])
            require(isinstance(section['paragraphs'], list), 'Paragraphs must be a list')
            paragraphs = [add(f'content.section.{i}.paragraph.{j}', value) for j, value in enumerate(section['paragraphs'])]
            sections.append({'id': ident, 'label': label, 'paragraphs': paragraphs})
        if kind == 'landing':
            require(ids == list(nav), 'Landing sections must match canonical order and IDs')
        pages[route] = (kind, local, title_key, sections)
    validate_page_routes(pages)
    require('index.html' in pages, 'Missing landing')
    for route in legal.values():
        require(route in pages and pages[route][0] == 'plain', 'Legal destination must be a declared plain page')
    if complete_site:
        require(landing is not None, 'Complete site requires actual landing content')
        require(report_projects == set(records), 'Complete site requires a report for every published project')
        for item in plan['pages']:
            if item['kind'] == 'report':
                require(item['route'] == records[item['project']]['route'], 'Complete site must preserve canonical report routes')
        require(legal == {'privacy': 'legal/privacy.html', 'terms': 'legal/terms.html'}, 'Complete site must preserve legal routes')
        require(len(reports) == len(report_projects), 'Complete site requires real report content for every project')
    if landing is not None:
        for record in records.values():
            if record['featured_order'] is not None and record['id'] in report_projects:
                inputs(record)
    return pages, brand, navigation, legal, reports, landing, records, catalog, evidence


def _render(source, plan=None, *, complete_site=False):
    registry = load_registry(source)
    plan = derive_plan(registry) if plan is None else plan
    shared = dictionaries()
    palettes = read_json(ROOT / 'config/colormaps.json')['palettes']
    pages, brand, navigation, legal, reports, landing, records, catalog, evidence = prepare(source, plan, complete_site=complete_site, shared=shared, palettes=palettes, registry=registry)
    report_routes = {item['project']: item['route'] for item in plan['pages'] if item['kind'] == 'report'}
    selected_records = [record for ident, record in records.items() if ident in report_routes]
    rendered = {}
    og_images = set()
    project_by_route = {route: project for project, route in report_routes.items()}
    landing_plotly = False
    cv_paths = institutional_cv_paths(ROOT, landing) if landing is not None else {}
    for route, (kind, local, title_key, sections) in pages.items():
        base = resource_base(route)
        extra = landing_context(landing, base, local, brand, report_routes, selected_records, catalog, evidence, collections=registry['collections'], domains=registry['domains'], shared_messages=shared) if kind == 'landing' else {}
        if kind == 'landing' and landing is not None:
            landing_plotly = any(p['frames'] for p in extra['landing']['selected'])
            extra['landing_plotly_href'] = base + PLOTLY_RUNTIME if landing_plotly else None
        is_legal = landing is not None and route in legal.values()
        if is_legal:
            page = landing['legal'][next(key for key, value in legal.items() if value == route)]
            extra = {'legal_page': legal_context(page, local, brand)}
        messages = dictionaries(local, shared=shared)
        env = environment(local, messages=messages)
        env.globals['cv_download'] = {locale: base + path for locale, path in cv_paths.items()}
        if route in reports:
            report = reports[route]
            extra = {'report_content': render_report(env, report), 'report_scripts': report['scripts'],
                     'report_styles': report['styles'], 'report_plotly_href': base + PLOTLY_RUNTIME if report['context']['charts'] else None}
        social = None
        if complete_site:
            project = project_by_route.get(route)
            image = open_graph_image(brand, kind, project)
            if project is not None:
                description = records[project]['description']['en']
                if project in brand['open_graph']['project_images']:
                    description += ' Cover artwork is illustrative.'
            elif is_legal:
                description = page['subtitle']['en']
            elif kind == 'landing':
                description = brand['open_graph']['landing_description']
            else:
                description = messages['en'][title_key]
            social = open_graph_metadata(
                brand, route, messages['en'][title_key],
                description, image
            )
            og_images.add(image)
        template = 'legal' if is_legal else 'base' if kind == 'plain' else kind
        html = env.get_template('templates/' + template + '.html').render(
            brand=brand, navigation=navigation, title_key=title_key, sections=sections, open_graph=social, **extra,
            head=head_resources(base, local, messages=messages, asset_root=brand['asset_root'], landing=kind == 'landing' and landing is not None, legal=is_legal),
            **{key: base + path for key, path in shell_images(brand['asset_root']).items()},
            landing_href=relative_href(route, 'index.html'),
            privacy_href=relative_href(route, legal['privacy']), terms_href=relative_href(route, legal['terms']),
            report_sections=[{'label': s['label'], 'href': '#' + s.get('fragment', s['id'])} for s in sections if s.get('navigable', True)])
        validate_bindings(html, local, messages=messages)
        rendered[route] = html
    return rendered, reports, {'landing': landing is not None, 'plotly': landing_plotly, 'badges': badge_paths(selected_records,catalog) if landing is not None else [], 'brand_data': brand, 'institutional': landing, 'cv_paths': cv_paths, 'badge_data': catalog, 'open_graph': sorted(og_images)}


def render(source, plan=None, *, complete_site=False):
    return _render(source, plan, complete_site=complete_site)[0]


def build(source, plan, output, *, complete_site=False):
    source = Path(source).resolve(strict=True)
    requested = Path(output)
    if requested.exists() or requested.is_symlink():
        raise ValueError('Output must not exist; never overwrite an existing artifact')
    output = requested.resolve()
    for protected in (source, ROOT.resolve()):
        require(not output.is_relative_to(protected) and not protected.is_relative_to(output), 'Output must be isolated from source and brand')
    require(output.parent.is_dir(), 'Output parent must exist')
    pages, reports, landing = _render(source, plan, complete_site=complete_site)
    media = {}
    for report in reports.values():
        for destination, source_path in report['files'].items():
            require(destination not in media,
                    f'Duplicate consumer media destination: {destination}')
            media[destination] = source_path
    badges = landing['badges']
    report_badges = sorted(set().union(*(r['badges'] for r in reports.values())))
    plotly_runtime = landing['plotly'] or any(r['context']['charts'] for r in reports.values())
    resource_inputs = {key: landing[key] for key in ('brand_data', 'institutional', 'cv_paths', 'badge_data')}
    resource_inputs['ui_data'] = DEPENDENCIES
    resource_inputs['open_graph'] = landing['open_graph']
    paths = resource_paths(plotly_runtime=plotly_runtime, landing=landing['landing'], badges=badges, report_badges=report_badges, **resource_inputs)
    site_base = landing['brand_data']['website'] if complete_site else None
    shared_paths = {'shared/' + name for name in paths}
    require(not set(media).intersection(pages),
            'Consumer media collides with a page')
    require(not set(media).intersection(shared_paths),
            'Consumer media collides with a shared resource')
    destinations = set(pages) | shared_paths | set(media) | {'.nojekyll'}
    for destination in destinations:
        parts = destination.split('/')
        for index in range(1, len(parts)):
            parent = '/'.join(parts[:index])
            require(parent not in destinations,
                    f'Artifact file/directory collision: {destination}')
    validate_links(pages, shared_paths | set(media), site_base=site_base)
    stage = Path(tempfile.mkdtemp(prefix='.ui-build-', dir=output.parent))
    try:
        copy_resources(stage, paths=paths, plotly_runtime=plotly_runtime, landing=landing['landing'], badges=badges, report_badges=report_badges, **resource_inputs)
        for destination, source_path in sorted(media.items()):
            target = stage / destination
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('xb') as stream:
                stream.write(local_file(source, source_path).read_bytes())
        for name, html in pages.items():
            target = stage / name
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('x', encoding='utf-8', newline='\n') as file:
                file.write(html)
        (stage / '.nojekyll').touch(exist_ok=False)
        require(not output.exists() and not output.is_symlink(), 'Output appeared during build')
        stage.rename(output)
    finally:
        if stage.exists():
            shutil.rmtree(stage)
    return len(pages), len(paths) + len(media)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--complete-site', action='store_true', help='Require complete structural route coverage; not release authorization')
    args = parser.parse_args()
    pages, resources = build(args.source, None, args.output, complete_site=args.complete_site)
    print(f'Build validated: {pages} pages, {resources} resource files, no deployment')


if __name__ == '__main__':
    main()

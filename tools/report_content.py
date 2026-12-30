"""Responsibility: Prepare trusted project report content and publishable files using shared declared project evidence for the canonical report shell.
Boundaries: No analysis, model training, game logic, shared UI implementation, Git operations or deployment.
"""
import json
from html.parser import HTMLParser
from pathlib import Path

from badge_catalog import active_entry
from presentation import dictionaries, static_message, register_message
from routing import (
    Document, path_name, relative_href, resource_base,
    project_source_links, report_public_root,
)
from validation import local_file, require

_FILE_TYPES = {
    'artifact': {'.png', '.jpg', '.jpeg', '.svg', '.csv', '.json', '.txt', '.pdf', '.xlsx'},
    'evidence': {'.csv', '.json'},
    'asset': {'.png', '.jpg', '.jpeg', '.webp', '.svg', '.gif', '.mp4', '.json', '.csv', '.txt'},
    'script': {'.js'},
    'style': {'.css'},
}


def prepare_report_sections(record, local):
    """Prepare the report-specific localized section descriptors in metadata order."""
    register_message(local, 'content.page.description', record['description'])
    sections = []
    for section in record['sections']:
        prefix = 'content.section.' + section['id'] + '.'
        sections.append({'id': section['id'], 'fragment': section['id'].replace('_', '-'),
                         'navigable': section['navigable'],
                         'label': register_message(local, prefix+'label', section['label']),
                         'title': register_message(local, prefix+'title', section['title']),
                         'description': register_message(local, prefix+'description', section['description']) if section['description'] is not None else None})
    return sections


def prepare_report(source, record, route, local, sections, brand, catalog, evidence):
    """Load only explicitly declared files. Templates and chart inputs stay private to the build."""
    root = Path(source) / record['source_path']
    public_root = report_public_root(route, record['source_path'])
    meta = record['report']
    evidence.merge(local)
    display_title, display_subtitle = (record['title'], record['subtitle'])
    intro_messages = {'content.project.intro.title': display_title}
    if record['primary_domain_label'] is not None:
        intro_messages['content.page.primary_domain'] = record['primary_domain_label']
    if display_subtitle:
        intro_messages['content.project.intro.subtitle'] = display_subtitle

    for key, values in intro_messages.items():
        register_message(local, key, values, collision='Project introduction translation collision')

    evidence.bind_report_metrics(local)
    messages = dictionaries(local, shared=evidence.shared)

    def message(key):
        return {'key': key, 'text': static_message(messages, key)}

    template = local_file(root, 'content/project_content.html').read_text(encoding='utf-8')
    files, media, seen = {}, {}, set()
    artifacts, scripts, styles, badge_files = [], [], [], set()
    for item in meta['files']:
        base_fields = {'path', 'role'}
        display_fields = {'title', 'type'}
        require(isinstance(item, dict) and set(item) - {'label'} in (base_fields, base_fields | display_fields, base_fields | display_fields | {'category'}), 'Invalid report file fields')
        require(not (display_fields & set(item)) or item['role'] == 'artifact', 'Display metadata is exclusive to artifacts')
        path, role = path_name(item['path']), item['role']
        require(isinstance(role, str) and role in _FILE_TYPES, 'Unknown report file role')
        require(path not in seen and Path(path).suffix.lower() in _FILE_TYPES[role], 'Duplicate or unsupported report file')
        seen.add(path)
        require(path.startswith('outputs/') if role in ('artifact', 'evidence') else path.startswith('content/'), 'Report file outside its authorized directory')
        require(not path.startswith(('content/charts/', 'outputs/figures/')) or not path.lower().endswith('.json'), 'Native chart inputs are build-only')
        source_file = local_file(root, path)
        label = item.get('label')
        require(label is None or role == 'artifact', 'Only artifacts have file labels')
        if role == 'evidence':
            require(Path(path).suffix in _FILE_TYPES[role], 'Evidence extension must be lowercase')
            continue
        destination = public_root + '/' + path
        media[destination] = source_file.relative_to(Path(source)).as_posix()
        files[path] = relative_href(route, destination)
        if role == 'artifact':
            preview = {'name': source_file.name, 'format': source_file.suffix[1:].upper(), 'label': message(label) if label is not None else None}
            preview['href'] = files[path]
            preview['path'] = path
            if display_fields <= set(item):
                for key in ('title', 'type', 'category'):
                    if key in item:
                        require(isinstance(item[key], str) and bool(item[key].strip()), 'Artifact display fields require message keys')
                        preview[key] = message(item[key])
            artifacts.append(preview)
        elif role == 'script':
            scripts.append(files[path])
        elif role == 'style':
            styles.append(files[path])
    charts = {ident: evidence.chart(ident, local, messages=messages) for ident in evidence.charts}
    base = resource_base(route)
    badges = {}
    require(all(isinstance(i, str) for i in meta['badges']), 'Invalid report badge ID')
    require(len(meta['badges']) == len(set(meta['badges'])), 'Duplicate report badge ID')
    license_sections = {'mit': 'mit', 'cc_by_nc_4_0': 'cc-by-nc-4-0'}
    exceptions = meta.get('license_exceptions', {})
    require(isinstance(exceptions, dict) and set(exceptions) <= set(license_sections)
            and all(isinstance(reason, str) and reason.strip() for reason in exceptions.values()), 'Invalid general license exceptions')
    require(not set(exceptions) & set(meta['badges']), 'Excluded general license explicitly declared')
    inherited = [ident for ident in license_sections if ident not in exceptions]
    for ident in dict.fromkeys(record['technologies'] + meta['badges'] + inherited):
        entry = active_entry(ident, catalog)
        require(ident not in meta['badges'] or entry['category'] == 'licenses', 'Report graphical badges must be licenses')
        badges[ident] = {'label': entry['label']}
        if entry['category'] == 'licenses':
            badge_files.add(entry['path'])
            badges[ident]['src'] = base + entry['path']
        if ident in license_sections:
            # Independently distributed portfolio code retains its local MIT notice.
            if ident == 'mit':
                local_file(Path(source), 'LICENSE.md')
            license_base = brand['brand_assets'].rstrip('/') + '/blob/main/'
            section = license_sections[ident]
            badges[ident]['href'] = license_base + 'LICENSE.md#' + section
            badges[ident]['href_pt'] = license_base + 'LICENSE.md#' + section + '-pt-br'
    context = {'title': message('content.page.title'), 'description': message('content.page.description'),
               'primary_domain_label': message('content.page.primary_domain') if record['primary_domain_label'] is not None else None,
               'intro_title': message('content.project.intro.title'),
               'intro_subtitle': message('content.project.intro.subtitle') if display_subtitle else None,
               'files': files, 'artifacts': artifacts, 'charts': charts, 'badges': badges,
               'technologies': [badges[i] for i in record['technologies']],
               'licenses': [badges[i] for i in inherited],
               'links': {**project_source_links(brand['portfolio'], record), 'knowledge_base': brand['knowledge_base'].rstrip('/')}}
    return {'template': template, 'context': context, 'sections': sections, 'scripts': scripts,
            'styles': styles, 'files': media, 'badges': badge_files}


class _ContentCheck(HTMLParser):
    """Check the output contract, not the safety of untrusted templates."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.section_ids, self.sections, self.mounts, self.specs = [], [], [], []
        self.spec = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        require(tag not in {'html', 'head', 'body', 'main', 'style', 'link', 'meta', 'title', 'footer'}, 'Report content must not redefine the document shell or head resources')
        require(not any(k == 'style' or k.startswith('on') for k in a), 'Inline styles and event handlers are not report content')
        if tag == 'section' and a.get('id'):
            self.section_ids.append(a['id'])
        if 'data-ui-section' in a:
            require(tag == 'section' and a.get('id'), 'Report section requires an ID')
            self.sections.append(a['id'])
        if 'data-ui-plotly' in a:
            require(a.get('id'), 'Report chart mount requires an ID')
            self.mounts.append(a['id'])
        if tag == 'script':
            require(set(a) == {'type', 'data-ui-plotly-spec'} and a['type'] == 'application/json', 'Only canonical inert chart specifications are allowed in report content')
            self.spec = []

    def handle_data(self, data):
        if self.spec is not None:
            self.spec.append(data)

    def handle_endtag(self, tag):
        if tag == 'script' and self.spec is not None:
            self.specs.append(json.loads(''.join(self.spec)))
            self.spec = None

    handle_startendtag = handle_starttag


def render_report(env, report):
    """Render one trusted Jinja macro, with no project discovery or Python imports."""
    module = env.from_string(report['template']).make_module()
    macro = getattr(module, 'content', None)
    require(not str(module).strip() and callable(macro) and getattr(macro, 'arguments', ()) == ('sections', 'report'), 'Report template must define the content(sections, report) macro')
    sections = {section['id']: section for section in report['sections']}
    content = macro(sections, report['context'])
    Document(content)  # Canonical static HTML validation, including duplicate IDs.
    check = _ContentCheck()
    check.feed(content)
    check.close()
    require(check.spec is None, 'Unclosed report chart specification')
    fragments = [section['fragment'] for section in sections.values()]
    require(len(fragments) == len(set(fragments)), 'Duplicate public section fragment')
    require([ident for ident in check.section_ids if ident in fragments] == fragments,
            'Rendered report sections differ from declared content or navigation order')
    require(check.sections == [section['fragment'] for section in sections.values() if section['navigable']],
            'Rendered report sections differ from declared navigation order')
    charts = report['context']['charts']
    require(sorted(check.mounts) == sorted(charts), 'Each declared chart needs exactly one mount')
    expected = [json.loads(str(chart['payload']).split('>', 1)[1].rsplit('</script>', 1)[0]) for chart in charts.values()]
    require(len(check.specs) == len(expected) and all(check.specs.count(spec) == 1 for spec in expected), 'Each chart needs its canonical specification exactly once')
    return content

"""Responsibility: Load canonical institutional page content and validate declared institutional media.
Boundaries: No project evidence, catalog discovery, template rendering, runtime state or publication.
"""
import re
from hashlib import sha256
from pathlib import PurePosixPath
from datetime import date
from urllib.parse import urlsplit
from validation import fields, read_json, require, local_file, localized


def institutional_data(root):
    data = read_json(local_file(root, 'config/institutional.json'))
    fields(data, {'schema_version', 'copy', 'about', 'media', 'outlines', 'page_title', 'legal', 'cv', 'contact'}, 'institutional content')
    require(type(data['schema_version']) is int and data['schema_version'] == 1, 'Unsupported institutional content')
    fields(data['legal'], {'privacy', 'terms'}, 'institutional legal content')
    for page in data['legal'].values():
        fields(page, {'title', 'subtitle', 'updated', 'sections', 'references'}, 'institutional legal page')
        localized(page['subtitle'], 'legal subtitle')
        updated = page['updated']
        require(isinstance(updated, str) and date.fromisoformat(updated).isoformat() == updated, 'Invalid legal revision date')
        require(isinstance(page['sections'], list) and page['sections'], 'Missing legal sections')
        ids = {section['id'] for section in page['sections']}
        require(isinstance(page['references'], dict) and set(page['references']).issubset(ids), 'Unknown legal reference section')
        for links in page['references'].values():
            require(isinstance(links, list) and links, 'Missing legal references')
            for link in links:
                fields(link, {'label', 'url'} if 'url' in link else {'label', 'license_anchor'}, 'legal reference')
                localized(link['label'], 'legal reference label')
                if 'url' in link:
                    url = link['url']
                    require(isinstance(url, str) and not any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in url) and '\\' not in url, 'Invalid legal reference URL')
                    target = urlsplit(url)
                    require(target.scheme == 'https' and target.hostname and target.username is None and target.password is None
                            and not target.netloc.endswith(':') and (target.port is None or 0 < target.port <= 65535), 'Unsafe legal reference URL')
                else:
                    anchor = link['license_anchor']
                    require(isinstance(anchor, str) and anchor.isascii() and anchor.replace('-', '').isalnum(), 'Invalid license anchor')
                    for filename in ('LICENSE.md', 'LICENSE.pt-BR.md'):
                        require(f'<a id="{anchor}">' in local_file(root, filename).read_text(encoding='utf-8'), 'Unknown license anchor')
    contact = data['contact']
    fields(contact, {'ready', 'endpoint', 'site_key', 'origin', 'limits'}, 'contact transport')
    require(type(contact['ready']) is bool, 'Invalid contact release state')
    website = urlsplit(read_json(local_file(root, 'config/brand.json'))['website'])
    require(contact['origin'] == f'https://{website.netloc}' and website.scheme == 'https', 'Invalid contact origin')
    endpoint = urlsplit(contact['endpoint'])
    require(endpoint.scheme == 'https' and endpoint.hostname and endpoint.hostname.endswith('.workers.dev') and endpoint.netloc == endpoint.hostname and endpoint.path == '/contact' and not endpoint.query and not endpoint.fragment and contact['endpoint'] == endpoint.geturl(), 'Invalid contact endpoint')
    fields(contact['limits'], {'name', 'email', 'subject', 'message'}, 'contact limits')
    require(all(type(n) is int and 0 < n <= 4000 for n in contact['limits'].values()), 'Invalid contact field limit')
    require(isinstance(contact['site_key'], str) and re.fullmatch(r'[A-Za-z0-9_-]{20,100}', contact['site_key']) is not None, 'Invalid contact site key')
    return data


def media_entries(root):
    return read_json(local_file(root, 'assets/media_provenance.json'))['assets']


def verify_media(entries, name, raw, label):
    entry = entries.get(name)
    require(isinstance(entry, dict) and entry.get('sha256') == sha256(raw).hexdigest(),
            f'{label} provenance mismatch')


def institutional_media_paths(root, data):
    media = data['media']
    fields(media, {'portrait', 'video', 'poster', 'contact_base', 'contact_lit', 'about_journey', 'about_approach', 'about_knowledge', 'ufv_crest', 'puc_crest_light', 'puc_crest_dark'}, 'institutional media')
    entries = media_entries(root)
    for key, path in media.items():
        require(isinstance(path, str), 'Invalid institutional media path')
        category = 'assets/videos/' if key == 'video' else 'assets/logos/academic/' if 'crest' in key else 'assets/images/'
        suffixes = {'.mp4'} if key == 'video' else {'.png', '.jpg', '.webp'}
        require(path.startswith(category) and len(PurePosixPath(path).parts) == len(PurePosixPath(category).parts) + 1 and PurePosixPath(path).suffix in suffixes, 'Unsafe institutional media')
        raw = local_file(root, path).read_bytes()
        verify_media(entries, path, raw, 'Institutional media')
    require(len(set(media.values())) == len(media), 'Duplicate institutional media')
    return sorted(media.values())


def institutional_cv_paths(root, data):
    """Validate both files; return publishable paths only after explicit release."""
    cv = data['cv']
    fields(cv, {'ready', 'files'}, 'institutional CV')
    require(type(cv['ready']) is bool, 'Invalid CV release state')
    fields(cv['files'], {'en', 'pt-BR'}, 'localized CV files')
    require(all(isinstance(path, str) for path in cv['files'].values()), 'Invalid CV path')
    require(len(set(cv['files'].values())) == 2, 'Duplicate CV paths')
    for path in cv['files'].values():
        parts = PurePosixPath(path).parts
        require(len(parts) == 3 and parts[:2] == ('assets', 'cv') and path == '/'.join(parts) and PurePosixPath(path).suffix == '.pdf', 'Unsafe CV path')
        content = local_file(root, path).read_bytes()
        require(content.startswith(b'%PDF-') and content.rstrip().endswith(b'%%EOF'), 'Invalid CV PDF')
        require(not cv['ready'] or b'CV_PLACEHOLDER' not in content, 'Provisional CV cannot be published')
    return dict(cv['files']) if cv['ready'] else {}


def legal_context(page, local, brand):
    """Project approved institutional legal metadata into canonical page bindings."""
    # Media validation stays independent of the presentation engine.
    from presentation import register_message

    def bind(key, value):
        return register_message(local, 'content.legal.' + key, value,
                                collision='Duplicate legal binding')

    references = {}
    for section_id, links in page['references'].items():
        references[section_id] = []
        for index, link in enumerate(links):
            label = bind(f'reference.{section_id}.{index}', link['label'])
            if 'url' in link:
                href, href_pt = link['url'], None
            else:
                prefix = brand['brand_assets'].rstrip('/') + '/blob/main/'
                anchor = '#' + link['license_anchor']
                href = prefix + 'LICENSE.md' + anchor
                href_pt = prefix + 'LICENSE.pt-BR.md' + anchor
            references[section_id].append({'label': label, 'href': href, 'href_pt': href_pt})
    return {'subtitle': bind('subtitle', page['subtitle']), 'updated': page['updated'],
            'references': references}

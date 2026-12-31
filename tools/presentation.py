"""Responsibility: Validate shared/local translations and bindings, prepare bilingual search metadata, page configuration and ordered head resources.
Boundaries: No page composition, runtime preference, asset copying or component-specific logic.
"""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit
from html.parser import HTMLParser
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup, escape
from validation import LOCALES, localized, read_json, require

ROOT = Path(__file__).resolve().parents[1]
DEPENDENCIES = read_json(ROOT / 'config/ui.json')


MESSAGE_ARGS = re.compile(r'(?<!%)\{(\w+)\}')


def static_message(messages, key):
    """Resolve a message valid in both locales and requiring no runtime arguments."""
    if not isinstance(key,str) or any(not isinstance(messages[lang].get(key),str) or MESSAGE_ARGS.search(messages[lang][key]) for lang in LOCALES):
        raise ValueError(f'Static binding requires a complete message: {key}')
    return messages['en'][key]


def inert_json(data):
    """Encode inert script data; never permit literal HTML terminators or NaN."""
    return json.dumps(data,ensure_ascii=False,allow_nan=False,separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')

def validate_dictionary(source, prefix):
    """Validate locale parity, key ownership and message arguments without composing."""
    if (not isinstance(source, dict) or set(source) != set(LOCALES)
            or not all(isinstance(source[locale], dict) for locale in LOCALES)
            or set(source['en']) != set(source['pt-BR'])):
        raise ValueError('Translation keys and supported locales must match')
    for key in source['en']:
        if not isinstance(key, str) or not key.startswith(prefix) or not re.fullmatch(r'[a-zA-Z0-9_.-]+', key):
            raise ValueError(f'Invalid translation key: {key}')
        def fields(value):
            if isinstance(value, str) and value.strip():
                return set(MESSAGE_ARGS.findall(value))
            if isinstance(value, dict) and set(value) == {'one', 'other'} and all(isinstance(v,str) for v in value.values()):
                if fields(value['one']) != fields(value['other']):
                    raise ValueError(f'Plural arguments differ: {key}')
                return fields(value['one'])
            raise ValueError(f'Invalid translation: {key}')
        en, pt = (source[locale][key] for locale in LOCALES)
        if type(en) is not type(pt) or fields(en) != fields(pt):
            raise ValueError(f'Translation arguments differ: {key}')


def register_message(local, key, value, *, collision='Duplicate generated translation'):
    """Register a bilingual generated string only after checking both locales."""
    localized(value, key)
    require(isinstance(key, str), f'Invalid translation key: {key}')
    require(isinstance(local, dict) and set(local) == set(LOCALES)
            and all(isinstance(local[lang], dict) for lang in LOCALES),
            'Translation keys and supported locales must match')
    require(all(key not in local[lang] for lang in LOCALES), f'{collision}: {key}')
    validate_dictionary({lang: {key: value[lang]} for lang in LOCALES}, 'content.')
    for lang in LOCALES:
        local[lang][key] = value[lang]
    return key


def dictionaries(local=None, *, shared=None):
    """Validate both sources and compose a fresh page dictionary in canonical order."""
    shared = read_json(ROOT / 'config/translations.json') if shared is None else shared
    local = local if local is not None else {locale: {} for locale in LOCALES}
    validate_dictionary(shared, 'shared.')
    validate_dictionary(local, 'content.')
    return {locale: {**shared[locale], **local[locale]} for locale in LOCALES}

def environment(local=None, *, messages=None):
    data = dictionaries(local) if messages is None else messages
    env = Environment(loader=FileSystemLoader(ROOT), autoescape=select_autoescape(['html'], default_for_string=True))
    def message(key):
        return {'key': key, 'text': static_message(data,key)}
    def search_text(refs):
        parts = []
        for ref in refs:
            if isinstance(ref, dict):
                key = ref.get('key')
                static_message(data, key)
                parts.extend(data[locale][key] for locale in LOCALES)
            elif ref is not None:
                parts.append(str(ref))
        return ' '.join(dict.fromkeys(parts))
    env.globals.update(message=message, search_text=search_text)
    return env


def validate_bindings(html, local=None, *, messages=None):
    """Reject missing/invalid static binding keys before publishing generated HTML."""
    messages = dictionaries(local) if messages is None else messages
    targets = {'text', 'aria-label', 'placeholder', 'alt', 'title'}
    class Validator(HTMLParser):
        def handle_starttag(self, tag, attrs):
            for name, key in attrs:
                if not name.startswith('data-i18n-'):
                    continue
                target = name.removeprefix('data-i18n-')
                if target not in targets or not key or key not in messages['en']:
                    raise ValueError(f'Invalid translation binding: {name}={key}')
                static_message(messages,key)
        handle_startendtag = handle_starttag
    validator = Validator()
    validator.feed(str(html))
    validator.close()


def page_config(asset_base, local=None, *, messages=None):
    """Embed one configuration before synchronous head scripts. Escape script terminators."""
    data = {'translations': dictionaries(local) if messages is None else messages, 'assetBase': asset_base, 'lottie': DEPENDENCIES['lottie'], 'plotly': DEPENDENCIES['plotly']}
    payload = inert_json(data)
    return Markup('<script type="application/json" id="ui-config">' + payload + '</script>')


def open_graph_metadata(brand, route, title, description, image):
    """Resolve English sharing metadata independently of runtime locale."""
    if not all(isinstance(value, str) and value.strip()
               for value in (title, description, image)):
        raise ValueError('Incomplete Open Graph metadata')
    website = brand['website']
    return {
        'title': title,
        'description': description,
        'url': website + ('' if route == 'index.html' else route),
        'image': website + 'shared/' + image,
        'image_alt': title + ' — illustrative cover artwork',
        'site_name': brand['name'],
    }


def head_resources(resource_base, local=None, scripts=True, *, messages=None, asset_root=None, landing=False, legal=False):
    """Resolve canonical resources at one base; the builder owns that base."""
    base = resource_base.rstrip('/') + '/'
    if asset_root is None:
        asset_root = read_json(ROOT / 'config/brand.json')['asset_root']
    tags = [page_config(base + asset_root + '/', local, messages=messages)] if scripts else []
    if scripts:
        tags.extend(Markup('<script src="{}"></script>').format(escape(base + name)) for name in DEPENDENCIES['head_scripts'])
    conditional = {'styles': [], 'defer_scripts': []}
    for enabled, name in ((landing, 'landing'), (legal, 'legal')):
        if enabled:
            for kind in conditional:
                conditional[kind].extend(DEPENDENCIES['conditional'][name][kind])
    omitted = set()
    if landing or legal:
        omitted.add('styles/report_sections.css')
    if legal or landing:
        omitted.update(('styles/plotly.css', 'scripts/plotly.js'))
    tags.extend(Markup('<link rel="stylesheet" href="{}">').format(escape(base + name)) for name in DEPENDENCIES['styles'] + conditional['styles'] if name not in omitted)
    if scripts:
        tags.extend(Markup('<script defer src="{}"></script>').format(escape(base + name)) for name in DEPENDENCIES['defer_scripts'] + conditional['defer_scripts'] if name not in omitted)
    return Markup('\n').join(tags)


# Plotly 4.1.1 creates an empty stylesheet before CSSOM insertRule and a
# fixed MapLibre stylesheet. Hashes cover their exact initial text, not
# arbitrary inline styles. Re-audit whenever the vendored runtime changes.
PLOTLY_STYLE_HASHES = (
    "'sha256-47DEQpj8HBSa+/TImW+5JCeuQeRkm5NMpJWZG3hSuFU='",
    "'sha256-ji27qzEtxXZW+7dun6UwjHXJ18e6WAin1VvNtkzIE/o='",
)


def content_security_policy(*, charts=(), contact=None):
    """Build a document-specific CSP from canonical, validated consumers."""
    self_source = "'self'"
    none = "'none'"
    script, connect, frame = [self_source], [self_source], [none]
    style_elements = [self_source]
    style_attributes = [none]
    images = [self_source]
    if charts:
        style_elements.extend(PLOTLY_STYLE_HASHES)
        # Heatmap rendering uses inline SVG styles and data images. The
        # latter support rendering; SVG-to-PNG export reads a blob image.
        if any('heatmap' in chart['trace_types'] for chart in charts):
            style_attributes = ["'unsafe-inline'"]
        images.extend(('data:', 'blob:'))
    if contact and contact['ready']:
        # institutional_data has already validated the HTTPS endpoint.
        endpoint = urlsplit(contact['endpoint'])
        challenge = 'https://challenges.cloudflare.com'
        script.append(challenge)
        frame = [challenge]
        connect.append(f'{endpoint.scheme}://{endpoint.netloc}')
    directives = {
        'default-src': [none], 'script-src': script,
        'style-src': [self_source], 'style-src-elem': style_elements,
        'style-src-attr': style_attributes, 'img-src': images,
        'font-src': [self_source], 'media-src': [self_source],
        'connect-src': connect, 'frame-src': frame, 'worker-src': [none],
        'object-src': [none], 'base-uri': [none], 'form-action': [none],
    }
    return '; '.join(' '.join((name, *sources)) for name, sources in directives.items())

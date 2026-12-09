"""Responsibility: Provide shared browser fixtures, font/dependency validation, error tracking, architectural checks and suite orchestration.
Boundaries: No production rendering logic.
"""
import json
import os
import sys
import mimetypes
import shutil
from pathlib import Path
from urllib.parse import urlparse, unquote
from weakref import WeakKeyDictionary

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from presentation import environment, head_resources, DEPENDENCIES, dictionaries, validate_bindings
ENV = environment()
FONT_PATHS = ('assets/fonts/manrope/Manrope.ttf', 'assets/fonts/inter/Inter.ttf')
ORIGIN = 'http://127.0.0.1:18765'
_BROWSER_ERRORS = WeakKeyDictionary()


def launch_browser(playwright):
    executable = os.getenv('UI_TEST_BROWSER') or shutil.which('chromium') or shutil.which('google-chrome')
    return playwright.chromium.launch(headless=True, **({'executable_path': executable} if executable else {}))


def new_page(browser, *, locale="en-US", **options):
    """Explicit fixture locale; startup tests may request a different browser language."""
    page = browser.new_page(locale=locale, **options)
    errors = _BROWSER_ERRORS.setdefault(browser, [])
    page.on('pageerror', lambda error: errors.append(str(error)))
    return page


def close_browser(browser):
    """Fail on errors throughout every fixture, including pages already closed."""
    try:
        assert not _BROWSER_ERRORS.get(browser), _BROWSER_ERRORS.get(browser)
    finally:
        browser.close()


def header_geometry(header):
    """Shared compact/expanded shell contract, including the mobile return row."""
    return header.evaluate("h=>{\n    const r=h.getBoundingClientRect(), get=sel=>h.querySelector(sel)?.getBoundingClientRect();\n    const logo=get('.ui-header__logo img'), controls=get('.ui-header__controls'), back=h.querySelector('.ui-header__back'), b=back?.getBoundingClientRect();\n    const twoRows=!!back&&matchMedia('(max-width:47.999rem)').matches;\n    const rects=[...h.querySelectorAll('.ui-header__logo,.ui-header__nav,.ui-header__controls,.ui-header__compact,.ui-header__github,.ui-header__back')].filter(e=>e.getClientRects().length).map(e=>e.getBoundingClientRect());\n    const first=[...h.querySelectorAll('.ui-header__logo,.ui-header__nav,.ui-header__controls,.ui-header__compact,.ui-header__github')].filter(e=>e.getClientRects().length).map(e=>e.getBoundingClientRect());\n    const center=q=>(q.top+q.bottom)/2;\n    const aligned=first.every(q=>Math.abs(center(q)-center(controls))<=2) && (!b || (twoRows ? b.top>=controls.bottom-1 && Math.abs(b.right-controls.right)<=2 && back.parentElement.matches('.ui-header__entry') : Math.abs(center(b)-center(controls))<=2 && back.parentElement.matches('.ui-header__nav')));\n    const fullLabel=!back || (back.querySelector('.ui-return__clip').getBoundingClientRect().width>32 && back.querySelector('.ui-return__current').getBoundingClientRect().width<=back.querySelector('.ui-return__clip').getBoundingClientRect().width+1);\n    return {height:h.offsetHeight,logo:logo.width,aligned,fullLabel,contained:rects.every(q=>q.left>=r.left-1&&q.right<=r.right+1&&q.top>=r.top-1&&q.bottom<=r.bottom+1),overflow:document.documentElement.scrollWidth>innerWidth+1};\n}")


def load_page(page, body, theme='dark', *, css='', scripts=True, local=None, lottie=False, title='Fixture', title_key=None):
    """Serve a same-origin browser fixture from actual canonical files, without a live network."""
    missing = [name for name in FONT_PATHS if not (ROOT / name).is_file()]
    if missing:
        raise AssertionError(f'Missing canonical fonts: {missing}')
    page.emulate_media(color_scheme=theme)
    page.unroute(ORIGIN + '/**')
    head = head_resources('/',local,scripts)
    from html import escape
    title_attr = f' data-i18n-text="{escape(title_key)}"' if title_key else ''
    document = f'<!doctype html><html lang="en" data-theme="{theme}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title{title_attr}>{escape(title)}</title>{head}<style>{css}</style></head><body>{body}</body></html>'
    validate_bindings(document, local)
    def serve(route):
        path = unquote(urlparse(route.request.url).path).lstrip('/')
        if path == 'fixture':
            route.fulfill(status=200,content_type='text/html',body=document); return
        if path == 'assets/' + DEPENDENCIES['lottie']['runtime'] and not lottie:
            route.fulfill(status=404,body='Runtime intentionally unavailable (fallback test)'); return
        file = (ROOT / path).resolve()
        if not file.is_relative_to(ROOT) or not file.is_file():
            route.fulfill(status=404,body='Not found'); return
        route.fulfill(status=200,content_type=mimetypes.guess_type(file.name)[0] or 'application/octet-stream',body=file.read_bytes())
    page.route(ORIGIN+'/**',serve)
    # Without deferred scripts, DOMContentLoaded can precede CSS registration.
    # Wait for the actual stylesheet resources before requesting the canonical faces.
    page.goto(ORIGIN+'/fixture',wait_until='load')
    assert page.evaluate('''async () => {
          await Promise.all([document.fonts.load('400 16px Inter'), document.fonts.load('600 20px Manrope')]);
          await document.fonts.ready;
          return ['Inter','Manrope'].every(name => [...document.fonts].some(font => font.family === name && font.status === 'loaded'));
        }'''), 'Canonical fonts did not load'
    assert not _BROWSER_ERRORS.get(page.context.browser), _BROWSER_ERRORS.get(page.context.browser)


def validate_test_environment():
    """Verify exact declared Python package versions before full regression."""
    from importlib.metadata import version, PackageNotFoundError
    import re
    pins = {}
    for filename in ('requirements.txt', 'requirements_test.txt'):
        for raw in (ROOT / filename).read_text(encoding='utf-8').splitlines():
            line = raw.strip()
            if not line or line.startswith('#') or (filename == 'requirements_test.txt' and line == '-r requirements.txt'):
                continue
            match = re.fullmatch(r'([A-Za-z0-9_-]+)==([A-Za-z0-9.]+)', line)
            if not match:
                raise RuntimeError(f'Unsupported test dependency declaration: {line}')
            name, expected = match.groups()
            key = name.lower().replace('_', '-')
            if key in pins:
                raise RuntimeError(f'Duplicate dependency: {name}')
            pins[key] = expected
            try:
                actual = version(name)
            except PackageNotFoundError as error:
                raise RuntimeError(f'Missing test dependency: {name}=={expected}') from error
            if actual != expected:
                raise RuntimeError(f'Test dependency mismatch: {name}: {actual} != {expected}')
    print(f'PASS: {len(pins)} pinned build/test packages', flush=True)


def validate_contract():
    """Reject stale references, duplicate manifest entries and parallel implementations."""
    import re
    # Require explicit ownership and boundaries in every first-party source header.
    for folder, suffix, delimiters in [
        ('styles', '.css', ('/*', '*/')), ('scripts', '.js', ('/*', '*/')),
        ('components/web', '.html', ('{#', '#}')), ('templates', '.html', ('{#', '#}')),
        ('tools', '.py', ('"""', '"""')), ('tests', '.py', ('"""', '"""')),
    ]:
        for path in (ROOT / folder).rglob('*' + suffix):
            source = path.read_text(encoding='utf-8').lstrip()
            start, end = delimiters
            assert source.startswith(start), f'Missing responsibility header: {path}'
            header, separator, _ = source[len(start):].partition(end)
            assert separator, f'Unclosed responsibility header: {path}'
            for field in ('Responsibility', 'Boundaries'):
                matches = re.findall(r'^\s*\*?\s*' + field + r':[^\S\n]*(\S.*)$', header, re.M)
                assert len(matches) == 1, f'Missing or duplicate {field}: {path}'
    dependencies = sum((DEPENDENCIES[key] for key in ('styles', 'head_scripts', 'defer_scripts')), [])
    dependencies += sum((paths for group in DEPENDENCIES['conditional'].values() for paths in group.values()), [])
    assert len(dependencies) == len(set(dependencies)), 'Duplicate dependencies'
    actual = {str(p.relative_to(ROOT)) for folder, suffix in [('styles', '.css'), ('scripts', '.js')] for p in (ROOT / folder).rglob('*' + suffix)}
    assert set(dependencies) == actual, 'Manifest and implementation files differ'
    assert not (ROOT / 'styles' / ('motion-' + 'tokens.css')).exists(), 'Obsolete motion file'
    for name in dependencies + [str(p.relative_to(ROOT)) for p in (ROOT / 'components/web').rglob('*.html')]:
        source = (ROOT / name).read_text()
        assert re.match(r'\s*(?:/\*|\{#)[\s*]*Responsibility:',source), name
        assert not re.search(r'\b(?:ep[-:]|EP(?:Motion|Navigation|Actions)|dataset\.ep[A-Z])', source), name
        if name.endswith('.html'):
            assert not re.search(r'<(?:style|script)\b|\sstyle=', source, re.I), name
    assert '--ui-color-ink:' in (ROOT / 'styles/foundations.css').read_text()
    assert '--ui-color-ink:' not in (ROOT / 'styles/buttons.css').read_text()
    assert '--ui-distance-text:' in (ROOT / 'styles/motion.css').read_text()
    assert '--ui-distance-text:' not in (ROOT / 'styles/links.css').read_text()
    dictionaries()
    # No legacy local translation adapters or independent language/theme preference.
    for path in (ROOT / 'scripts').glob('*.js'):
        source = path.read_text()
        assert not re.search(r'\b(?:setLabel|setOrbitLabel|setSendLabels|connectChecks)\b',source),path.name
        if path.name not in {'theme.js','i18n.js'}:
            assert 'localStorage' not in source, path.name
        if path.name != 'i18n.js':
            assert not re.search(r'navigator\.languages?',source),path.name
    for path in (ROOT / 'styles').glob('*.css'):
        if path.name != 'motion.css':
            assert 'data-ui-smooth-scroll' not in path.read_text(),path.name
    for path in [*(ROOT/'tests').glob('*.py'),*(ROOT/'tools').glob('*.py')]:
        assert path.read_text().lstrip().startswith('\"\"\"Responsibility:'), path.name
    for name in ('navigation','buttons','interactive'):
        source = (ROOT / 'components/web' / (name + '.html')).read_text()
        assert not re.search(r'data-(?:singular|plural|play|pause)=',source),name
    assert all((ROOT/'assets'/path).is_file() for spec in DEPENDENCIES['lottie']['animations'].values() for path in ([spec['file']] if 'file' in spec else spec['variants'].values()))
    # Header and Footer are consumers, not preference or animation loaders.
    for name in ('header','animated_icons'):
        source = (ROOT/'scripts'/f'{name}.js').read_text()
        assert not re.search(r'\b(?:fetch|loadAnimation|document\.documentElement\.lang)\b',source),name
        css = (ROOT/'styles'/f'{name}.css').read_text()
        assert '@keyframes' not in css and not re.search(r'--ui-color-[\w-]+\s*:',css),name
    brand = json.loads((ROOT/'config/brand.json').read_text())
    nav = json.loads((ROOT/'config/navigation.json').read_text())
    labels = dictionaries()['en']
    assert len({item['id'] for item in nav['sections']}) == len(nav['sections'])
    assert sorted(item['role'] for item in nav['sections'] if 'role' in item) == ['about','home','portfolio']
    assert [item['brand_key'] for item in nav['social']] == ['linkedin','github','email','discord']
    assert 'legacy_website' not in brand
    for item in nav['sections']+nav['github']+nav['resources']+nav['social']:
        if 'brand_key' in item: assert item['brand_key'] in brand,item
        if 'animation' in item: assert item['animation'] in DEPENDENCIES['lottie']['animations'],item
        if item['label'].startswith('shared.'): assert item['label'] in labels,item
        if 'description' in item: assert item['description'] in labels,item
        if 'notice' in item: assert item['notice'] in labels,item
    import hashlib
    lottie = DEPENDENCIES['lottie']
    data=(ROOT/'assets'/lottie['runtime']).read_bytes()
    assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==lottie['source_files']['build/player/lottie.min.js']
    # Reconstruct the exact pinned upstream notice without storing a duplicate.
    for filename in (lottie['license'], 'LICENSE.pt-BR.md'):
        license_text = (ROOT/filename).read_text(encoding='utf-8')
        section = license_text.split('<a id="mit"></a>', 1)[1].split('<a id=', 1)[0]
        assert 'Copyright (c) 2015 Bodymovin' in section, filename
        body = re.search(r'```text\n(Permission is hereby granted,[\s\S]*?)\n```', section)
        assert body, filename
        data = ('The MIT License (MIT)\n\nCopyright (c) 2015 Bodymovin\n\n' + body[1]).encode('utf-8')
        assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==lottie['source_files']['LICENSE.md'],filename
    assert (ROOT/'assets'/DEPENDENCIES['plotly']['locale']).is_file(), 'Missing canonical Plotly locale'
    assert json.loads((ROOT/'assets'/DEPENDENCIES['plotly']['locale']).read_text())['name']=='pt-BR'
    for path in (ROOT/'components/web').rglob('*.html'):
        text=path.read_text()
        if path.name!='assets.html': assert not re.search(r'data-(?:light|dark|en|pt-br)-src=',text),path.name
        if path.name!='report_sections.html': assert 'data-ui-artifact-query' not in text,path.name
    for folder,ext in [('scripts','js'),('components/web','html'),('styles','css')]:
        path=ROOT/folder/f'disclosure.{ext}'
        assert not re.search(r'shared\.artifacts\.|data-ui-artifact-|ui-file-search',path.read_text()),path.name
    css=(ROOT/'styles/report_sections.css').read_text()
    contextual = re.search(r'\.ui-artifact-controls \.ui-search-control\s*\{([^}]+)\}', css)
    if contextual:
        properties = {entry.split(':', 1)[0].strip() for entry in contextual[1].split(';') if entry.strip()}
        assert properties <= {'flex', 'min-width', 'justify-content', 'margin'}, 'Artifact search may only own contextual layout'
        css = css[:contextual.start()] + css[contextual.end():]
    # Report-specific disclosure composition is allowed; reusable state and search remain canonical.
    report_selectors = {
        '.ui-conclusion-columns .ui-indexed-item > summary',
        '.ui-conclusion-columns .ui-indexed-item:is([open],:hover:where(:root[data-ui-hover] *)) .ui-indexed-item__number',
        '.ui-conclusion-columns .ui-indexed-item__body',
        '.ui-conclusion-columns .ui-indexed-item__label',
        '.ui-conclusion-columns .ui-indexed-item__number',
        '.ui-report-section > .ui-section-heading + .ui-indexed-list,\n.ui-report-section > .ui-section-heading + .ui-conclusion-columns > .ui-indexed-list',
    }
    without_comments = re.sub(r'/\*[\s\S]*?\*/', '', css)
    found = set()
    for match in re.finditer(r'([^{}]+)\{', without_comments):
        selector = match[1].strip()
        if re.search(r'\.ui-(?:indexed-|toggle-art|search-control|file-search)', selector):
            assert selector in report_selectors, f'Unowned disclosure styling: {selector}'
            found.add(selector)
    assert found == report_selectors, 'Missing report disclosure composition'
    disclosure_css = (ROOT/'styles/disclosure.css').read_text()
    assert not re.search(r'\.ui-(?:conclusion-columns|report-section)', disclosure_css)
    assert 'localeModule' not in (ROOT/'tools/plotly_presentation.py').read_text()
    assert 'localeModule' not in (ROOT/'scripts/plotly.js').read_text()
    assert DEPENDENCIES['defer_scripts'].index('scripts/assets.js') < DEPENDENCIES['defer_scripts'].index('scripts/plotly.js')
    print('PASS: canonical dependencies, responsibility headers, neutral names and token ownership', flush=True)


if __name__ == '__main__':
    import argparse
    import subprocess
    parser = argparse.ArgumentParser(description='Run canonical component and optional integrated Contact suites.')
    parser.add_argument('--contact-site', type=Path, help='Existing isolated complete-site build for Contact layout checks')
    args = parser.parse_args()
    if args.contact_site is not None and not (args.contact_site / 'index.html').is_file():
        parser.error('--contact-site must contain the built index.html')
    validate_test_environment()
    validate_contract()
    for path in sorted((ROOT / 'tests').glob('test_*.py')):
        print(f'=== {path.name} ===', flush=True)
        if path.name == 'test_contact_layout.py':
            if args.contact_site is None:
                print('SKIP: integrated Contact layout requires --contact-site', flush=True)
                continue
            command = [sys.executable, '-B', str(path), str(args.contact_site.resolve())]
        elif path.name in {'test_cv.py', 'test_legal.py'}:
            command = [sys.executable, '-B', '-m', 'unittest', 'discover', '-s', 'tests', '-p', path.name]
        else:
            command = [sys.executable, '-B', str(path)]
        subprocess.run(command, cwd=ROOT, check=True)
    node = shutil.which('node')
    if node:
        for path in sorted((ROOT / 'tests').glob('test_contact_*.cjs')):
            print(f'=== {path.name} ===', flush=True)
            subprocess.run([node, str(path)], cwd=ROOT, check=True)
    else:
        print('SKIP: Contact runtime/backend mocks require an existing Node.js executable', flush=True)
    print('PASS: executed component suites; see explicit skips above', flush=True)

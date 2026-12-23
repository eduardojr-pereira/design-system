"""Responsibility: Test the catalog, static SVG assets and canonical badge markup.
Boundaries: No asset generation or publication.
"""
from collections import Counter
from support import environment, load_page, launch_browser, new_page, close_browser
from badge_catalog import ROOT, load_catalog, technology_ids, active_entry
import re
from xml.etree import ElementTree as ET
from presentation import validate_bindings
from playwright.sync_api import sync_playwright

CAT=load_catalog()
LOCAL={'en':{'content.method':'Time-series CV'},'pt-BR':{'content.method':'Validação cruzada em séries temporais'}}

def contrast(bg, fg):
    def luminance(s):
        assert re.fullmatch(r'#[0-9A-Fa-f]{6}',s), f'Invalid color: {s}'
        channels = [int(s[i:i+2],16)/255 for i in (1,3,5)]
        return sum(w*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for w,v in zip((.2126,.7152,.0722), channels))
    a,b=sorted((luminance(bg),luminance(fg)))
    return (b+.05)/(a+.05)

INSTITUTIONAL = {
    'contributions/issues_open.svg': ('Issues', 'Open', '#245B78'),
    'contributions/prs_welcome.svg': ('PRs', 'Welcome', '#245B78'),
    'security/codeql_enabled.svg': ('CodeQL', 'Enabled', '#594568'),
    'security/dependabot_enabled.svg': ('Dependabot', 'Enabled', '#594568'),
    'security/private_reporting_enabled.svg': ('Private Reporting', 'Enabled', '#594568'),
}

def institutional_svg_checks():
    ns = '{http://www.w3.org/2000/svg}'
    enabled_widths = set()

    for name, (left, right, color) in INSTITUTIONAL.items():
        p = ROOT / 'assets/badges' / name
        svg = ET.parse(p).getroot()

        assert svg.tag == ns+'svg', p
        assert svg.get('role') == 'img', p
        assert svg.get('height') == '24', p

        width = int(svg.get('width'))
        assert width > 0, p
        assert svg.get('viewBox') == f'0 0 {width} 24', p
        assert svg.findtext(ns+'title') == svg.get('aria-label'), p

        clip = svg.find(ns+'defs/'+ns+'clipPath/'+ns+'rect')
        assert clip.attrib == {
            'width': str(width), 'height': '24', 'rx': '3'
        }, p

        panels = svg.find(ns+'g')
        assert panels.get('clip-path') == 'url(#badge)', p
        rects = panels.findall(ns+'rect')
        assert len(rects) == 2, p

        split = int(rects[0].get('width'))
        remainder = int(rects[1].get('width'))

        assert split > 0 and remainder > 0, p
        assert split + remainder == width, p
        assert rects[1].get('x') == str(split), p
        assert [r.get('fill') for r in rects] == ['#FFFFFF', color], p
        assert all(r.get('height') == '24' for r in rects), p

        group = panels.find(ns+'g')
        assert group.get('font-family') == 'Verdana,DejaVu Sans,sans-serif', p
        assert group.get('font-size') == '11', p
        assert group.get('font-weight') == '500', p
        assert group.get('text-anchor') == 'middle', p

        texts = group.findall(ns+'text')
        assert [t.text for t in texts] == [left, right], p
        assert [t.get('fill') for t in texts] == [color, '#FFFFFF'], p
        assert all(t.get('y') == '16' for t in texts), p

        assert float(texts[0].get('x')) == split / 2, p
        assert float(texts[1].get('x')) == split + remainder / 2, p

        assert all(
            contrast(r.get('fill'), t.get('fill')) >= 4.5
            for r, t in zip(rects, texts)
        ), p

        outline = svg.find(ns+'rect')
        assert outline.attrib == {
            'x': '0.5', 'y': '0.5',
            'width': str(width-1), 'height': '23',
            'rx': '2.5', 'fill': 'none', 'stroke': '#41464D'
        }, p

        for element in svg.iter():
            assert element.tag.split('}')[-1] in {
                'svg', 'title', 'defs', 'clipPath',
                'rect', 'g', 'text'
            }, p
            assert not any(
                k.split('}')[-1] == 'href' or k.startswith('on')
                for k in element.attrib
            ), p

        if right == 'Enabled':
            enabled_widths.add(remainder)

    assert len(enabled_widths) == 1
    print('PASS: five institutional SVGs, geometry, palette, contrast and labels', flush=True)

def static_svg_checks():
    ns = '{http://www.w3.org/2000/svg}'
    licenses = [e for e in CAT['entries'] if e['category'] == 'licenses']
    expected = {e['path'] for e in licenses}
    institutional = {'assets/badges/'+name for name in INSTITUTIONAL}
    actual = {p.relative_to(ROOT).as_posix() for p in (ROOT/'assets/badges').rglob('*.svg')}
    assert expected | institutional == actual
    for e in licenses:
        p = ROOT/e['path']
        svg = ET.parse(p).getroot()
        assert svg.tag == ns+'svg' and svg.get('role') == 'img', p
        if e['category'] == 'licenses':
            assert (svg.get('width'), svg.get('height'), svg.get('viewBox')) == ('232','24','0 0 232 24'), p
            assert svg.findtext(ns+'title') == svg.get('aria-label'), p
            clip = svg.find(ns+'defs/'+ns+'clipPath/'+ns+'rect')
            assert clip.attrib == {'width':'232','height':'24','rx':'3'}, p
            panels = svg.find(ns+'g')
            assert panels.get('clip-path') == 'url(#badge)', p
            rects = panels.findall(ns+'rect')
            assert [r.attrib for r in rects] == [{'width':'116','height':'24','fill':'#FFFFFF'}, {'x':'116','width':'116','height':'24','fill':'#000000'}], p
            group = panels.find(ns+'g')
            assert group.get('font-size')=='11' and group.get('font-weight')=='500' and group.get('text-anchor')=='middle', p
            texts = group.findall(ns+'text')
            label = {'mit':'Code License','cc_by_nc_4_0':'Content License','cc_by_4_0_data':'Data License','cc_by_sa_4_0_data':'Data License'}[e['id']]
            assert [t.text for t in texts]==[label,e['label']], p
            assert [t.get('x') for t in texts]==['58','174'] and all(t.get('y')=='16' for t in texts), p
            assert [t.get('fill') for t in texts]==['#000000','#FFFFFF'], p
            assert all(contrast(r.get('fill'),t.get('fill'))==21 for r,t in zip(rects,texts)), p
            outline=svg.find(ns+'rect')
            assert outline.attrib=={'x':'0.5','y':'0.5','width':'231','height':'23','rx':'2.5','fill':'none','stroke':'#41464D'}, p
            assert not svg.findall('.//'+ns+'image') and not svg.findall('.//'+ns+'style'), p
            continue
    assert len(expected) == 4
    assert all('path' not in e for e in CAT['entries'] if e['category'] == 'technologies')
    print('PASS: four monochrome licenses, catalog paths, geometry, labels and contrast',flush=True)

def catalog_checks():
    from unittest.mock import patch
    with patch('badge_catalog.load_catalog', side_effect=AssertionError('Unexpected default reload')):
        assert technology_ids([], {'entries': []}) == []
        for lookup in (lambda: technology_ids(['python'], {'entries': []}), lambda: active_entry('python', {'entries': []})):
            try: lookup()
            except ValueError: pass
            else: raise AssertionError('Empty catalog resolved a technology')
        for lookup in (lambda: technology_ids([], {}), lambda: active_entry('python', {})):
            try: lookup()
            except KeyError: pass
            else: raise AssertionError('Malformed empty catalog accepted')
    entries=CAT['entries']; counts=Counter(e['category'] for e in entries)
    assert counts['technologies']==40 and counts['licenses']==4 and counts.get('status',0)==0,counts
    assert set(counts)=={'technologies','licenses'}
    assert all('legacy_only' not in e for e in entries)
    assert technology_ids(['surprise','python','pyspark','apache_spark','python'])==['surprise','python','pyspark','apache_spark']
    for ident in ('partial_en','passed_pt_br','pending_en','time_series_cv_en','data_analytics_en','java','adobe_after_effects','adobe_photoshop','adobe_premiere_pro','visual_studio_code'):
        try: active_entry(ident)
        except ValueError: pass
        else: raise AssertionError(ident)
    try: technology_ids(['java'])
    except ValueError: pass
    else: raise AssertionError('Retired Java technology accepted')
    assert contrast('#ffffff','#000000')==21
    print(f'PASS: catalog IDs, retired graphical categories rejected, distinct Spark identities and stable technology order ({dict(counts)})',flush=True)
    assert active_entry('python')['label']=='Python' and 'path' not in active_entry('python')
    static_svg_checks()
    institutional_svg_checks()

FIXTURE='''{% import 'components/web/badges.html' as b %}
{{ b.badges([{'src':'/'+code.path,'label':'MIT','href':'/license/'},{'src':'/'+content.path,'label':content.label}]) }}
{{ b.method_badges([message('content.method')]) }}'''

def typography_checks(browser):
    # Inline canonical SVGs, independent of fixture routing; inspect actual text bounds.
    page = browser.new_page()
    try:
        paths = [ROOT / e['path'] for e in CAT['entries'] if e['category']=='licenses']
        paths += [ROOT/'assets/badges'/name for name in INSTITUTIONAL]
        page.set_content('<html><body>' + ''.join(p.read_text() for p in paths) + '</body></html>')
        for theme in ('light','dark'):
            page.emulate_media(color_scheme=theme)
            errors = page.evaluate("""() => [...document.querySelectorAll('svg')].flatMap(svg => {
              const w = svg.viewBox.baseVal.width;
              const split = Number(svg.querySelector('g[clip-path] > rect').getAttribute('width'));
              return [...svg.querySelectorAll('text')].filter((t,i) => {
                const b=t.getBBox(), l=i===0?0:split, r=i===0?split:w;
                return b.x<l || b.x+b.width>r+0.01;
              }).map(t => t.textContent);
            })""")
            assert not errors, (theme, errors)
        assert page.locator('svg image').count()==0
        print('PASS: all retained SVG labels fit in both color schemes; no embedded artwork',flush=True)
    finally:
        page.close()

def browser_checks():
    markup=environment(LOCAL).from_string(FIXTURE).render(code=active_entry('mit'),content=active_entry('cc_by_nc_4_0'))
    validate_bindings(markup,LOCAL)
    with sync_playwright() as pw:
        browser=launch_browser(pw)
        try:
            typography_checks(browser)
            page=new_page(browser,viewport={'width':360,'height':740});load_page(page,markup,'dark',local=LOCAL)
            tag=page.locator('.ui-method-badge');assert tag.inner_text()=='Time-series CV'
            badge=page.locator('.ui-badge-link')
            assert badge.get_attribute('href')=='/license/'
            badge.focus()
            assert badge.evaluate('e=>{const s=getComputedStyle(e);return s.outlineWidth==="2px"&&s.outlineStyle==="solid"&&s.outlineOffset==="4px"}')
            assert page.locator('.ui-badges img').count()==2
            assert page.locator('.ui-badges img[src*="/badges/licenses/"]').count()==2
            page.wait_for_function("[...document.querySelectorAll('.ui-badges img')].every(e=>e.complete && e.naturalWidth>0)")
            assert page.locator('.ui-method-badges img,.ui-method-badges a').count()==0
            page.evaluate("UI.i18n.set('pt-BR')");assert tag.inner_text()=='Validação cruzada em séries temporais'
            before=tag.evaluate('e=>getComputedStyle(e).color');page.evaluate("UI.theme.set('light')");assert tag.evaluate('e=>getComputedStyle(e).color')!=before
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
            print('PASS: linked SVG, informational HTML methods, shared language/theme and narrow layout',flush=True);page.close()
        finally: close_browser(browser)
if __name__=='__main__':
    catalog_checks();browser_checks()

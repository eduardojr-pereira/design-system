"""Responsibility: Exercise built analytical and interactive consumer pages in a real browser.
Boundaries: Synthetic fixtures and optional existing complete-site validation; no analysis, network service or deployment.
"""
import argparse
import mimetypes
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlparse

from playwright.sync_api import sync_playwright
from support import launch_browser, ORIGIN
from test_builder import fixture, write_json, registry_entry, technical_metadata
from test_report_content import upgrade
from builder import build
from catalog import load_projects, load_registry
from validation import read_json


def main():
    with TemporaryDirectory(prefix='ui-report-browser-', dir=Path.home()/'Downloads') as folder:
        root = Path(folder)
        source, output = root/'source', root/'artifact'
        plan = fixture(source)
        ident = 'learning_labs/demo'
        upgrade(source, ident, 'analytical')
        plan['pages'][1]['sections'] = []
        app_ident = 'selected_projects/interactive_example'
        app = source/app_ident
        app.mkdir(parents=True)
        for name in ('README.md','README.pt-BR.md'):
            (app/name).write_text('fixture')
        original = technical_metadata()
        write_json(app/'project.json',original)
        app_meta = upgrade(source,app_ident,'app')
        app_meta['sections'][0]['navigable'] = False
        write_json(app/'project.json',app_meta)
        registry = read_json(source/'config/registry.json')
        registry['projects'].append(registry_entry(app_ident))
        write_json(source/'config/registry.json',registry)
        plan['pages'].append({'route':app_ident+'/reports/index.html','kind':'report','project':registry_entry(app_ident)['id'],'title':None,'sections':[]})
        build(source,plan,output)
        origin=ORIGIN
        def serve(route):
            url=route.request.url
            if not url.startswith(origin+'/'):
                route.abort(); return
            file=(output/unquote(urlparse(url).path).lstrip('/')).resolve()
            if not file.is_relative_to(output) or not file.is_file():
                route.fulfill(status=404,body='Not found'); return
            route.fulfill(status=200,content_type=mimetypes.guess_type(file.name)[0] or 'application/octet-stream',body=file.read_bytes())
        with sync_playwright() as playwright:
            browser=launch_browser(playwright)
            try:
                for viewport in ({'width':1280,'height':800},{'width':390,'height':844}):
                    page=browser.new_page(locale='en-US',viewport=viewport,color_scheme='dark')
                    errors=[];bad=[]
                    page.on('pageerror',lambda error:errors.append(str(error)))
                    page.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
                    page.on('response',lambda response:bad.append(response.url) if response.status>=400 else None)
                    page.route('**/*',serve)
                    page.goto(origin+'/reports/demo/index.html',wait_until='load')
                    page.locator('#line-chart[data-ui-plotly-ready]').wait_for(timeout=30000)
                    assert page.locator('#line-chart').evaluate('(n)=>Array.from(n.data[0].y)')==[2,3]
                    page.evaluate("UI.i18n.set('pt-BR'); UI.theme.set('light')")
                    page.wait_for_function("document.querySelector('#line-chart').closest('[data-ui-plotly-container]').querySelector('h2,h3,h4,h5,h6').textContent.trim() === 'Observações'")
                    assert page.locator('#line-chart').get_attribute('aria-label') == 'Observações'
                    assert not page.locator('#line-chart').evaluate("n=>n.layout.title?.text")
                    assert page.locator('html').evaluate("n=>n.hasAttribute('data-ui-smooth-scroll')")
                    assert page.locator('#line-chart').evaluate("n=>n.closest('[data-ui-plotly-container]').dataset.scrollTrigger==='repeat'&&!n.hasAttribute('data-motion')")
                    page.wait_for_function("document.documentElement.dataset.theme === 'light'")
                    assert page.locator('#line-chart').evaluate('(n)=>Array.from(n.data[0].y)')==[2,3]
                    assert page.locator('[data-ui-artifact-explorer]').count()==1
                    assert page.locator('a[download]').count()==1
                    assert page.locator('a[download]').evaluate('a=>fetch(a.href).then(r=>r.text())')=='x,y\n1,2\n2,3\n'
                    page.goto(origin+'/'+app_ident+'/reports/index.html',wait_until='load')
                    assert page.locator('#overview').is_visible()
                    assert page.locator('#overview[data-ui-section]').count()==0
                    assert not page.locator('.ui-header__compact').is_visible()
                    assert page.locator('.ui-header__back a').is_visible()
                    assert page.locator('#play').inner_text()=='Jogar'
                    assert page.evaluate('typeof window.Plotly')=='undefined'
                    page.locator('#play').click()
                    page.wait_for_function("document.querySelector('#result').textContent === 'fixture'")
                    page.evaluate("UI.i18n.set('en'); UI.theme.set('dark')")
                    assert page.locator('#play').inner_text()=='Play'
                    assert page.locator('#result').inner_text()=='fixture'
                    assert not errors and not bad,(errors,bad)
                    page.close()
                    print(f"PASS: built report + application (intercepted same-origin requests), locale/theme, chart data, authorized download and app state at {viewport['width']} px",flush=True)
            finally:
                browser.close()


def validate_existing_site(site, report_route, selected_count=None, *,
                           expected_chart_count=None, check_shared=True,
                           legal_routes=('legal/terms.html', 'legal/privacy.html')):
    """Verify an isolated built site against its own immutable chart payloads."""
    site = site.resolve()
    report = (site / report_route).resolve()
    assert report.is_relative_to(site) and report.is_file()
    origin = ORIGIN
    def serve(route):
        url = route.request.url
        if not url.startswith(origin + '/'):
            route.abort(); return
        file = (site / unquote(urlparse(url).path).lstrip('/')).resolve()
        if not file.is_relative_to(site) or not file.is_file():
            route.fulfill(status=404, body='Not found'); return
        route.fulfill(status=200, content_type=mimetypes.guess_type(file.name)[0] or 'application/octet-stream', body=file.read_bytes())

    with sync_playwright() as playwright:
        browser = launch_browser(playwright)
        try:
            page = browser.new_page(viewport={'width':390,'height':844}, reduced_motion='reduce', locale='en-US')
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.on('console', lambda msg: errors.append(msg.text) if msg.type=='error' and msg.text.startswith('UI Plotly:') else None)
            page.route('**/*', serve)
            page.goto(origin + '/' + report_route, wait_until='load')
            mounts = page.locator('[data-ui-plotly-editorial]')
            count = mounts.count()
            if expected_chart_count is None:
                assert count > 0
            else:
                assert count == expected_chart_count, (report_route, count, expected_chart_count)
            page.wait_for_function('n=>document.querySelectorAll("[data-ui-plotly-editorial][data-ui-plotly-ready]").length===n',arg=count,timeout=60000)
            assert page.evaluate("""()=>document.documentElement.hasAttribute('data-ui-smooth-scroll') && Array.from(document.querySelectorAll('[data-ui-plotly-editorial]')).every(g=>g.closest('[data-ui-plotly-container]').dataset.scrollTrigger==='repeat' && !g.hasAttribute('data-motion'))""")
            assert page.evaluate("""()=>[...document.querySelectorAll('.ui-report-section [data-motion]')].every(e=>!e.parentElement.closest('[data-motion]'))""")
            assert page.evaluate("""()=>[...document.querySelectorAll('.ui-report-section [data-motion]')].every(e=>getComputedStyle(e).opacity==='1')""")
            page.evaluate("""()=>{window.chartState=Array.from(document.querySelectorAll('[data-ui-plotly-editorial]')).map(g=>({node:g,data:JSON.stringify(g.data.map(t=>[t.x,t.y,t.z,t.error_x?.array,t.error_y?.array,t.visible]))}));window.originalSpecs=Array.from(document.querySelectorAll('script[data-ui-plotly-spec]')).map(e=>e.textContent);}""")
            widths = [320,390,650,1280]
            header_heights = {}
            def header_height(compact=None):
                page.evaluate("async()=>{await document.fonts.ready;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}")
                header=page.locator('[data-ui-header]')
                if compact is not None:
                    assert (header.get_attribute('data-ui-compact') is not None)==compact
                assert header.evaluate("""h=>{const r=h.getBoundingClientRect();const boxes=[...h.querySelectorAll('.ui-header__logo,.ui-header__controls,.ui-header__compact,.ui-header__github,.ui-header__back')].filter(e=>e.getClientRects().length).map(e=>e.getBoundingClientRect());return boxes.every(b=>b.left>=r.left-1&&b.right<=r.right+1)&&boxes.every(b=>Math.abs((b.top+b.bottom)/2-(r.top+r.bottom)/2)<=2);}""")
                return header.evaluate('h=>h.offsetHeight')
            for theme in ['dark','light']:
                for locale in ['en','pt-BR']:
                    page.evaluate('([t,l])=>{UI.theme.set(t);UI.i18n.set(l);return UI.plotly.refresh()}',[theme,locale])
                    for width in widths:
                        page.set_viewport_size({'width':width,'height':844})
                        page.evaluate('async()=>{await document.fonts.ready;await UI.plotly.refresh()}')
                        page.wait_for_function("""()=>[...document.querySelectorAll('[data-ui-plotly-editorial]')].every(g=>Math.abs(g._fullLayout.width-g.clientWidth)<=1)""",timeout=30000)
                        geometry=page.evaluate("""()=>[...document.querySelectorAll('[data-ui-plotly-editorial]')].map(g=>({id:g.id,width:g.clientWidth,overflow:g.parentElement.scrollWidth-g.parentElement.clientWidth,plot:g._fullLayout._size.w,height:g._fullLayout._size.h}))""")
                        assert all(x['overflow']<=1 and x['plot']>=100 and x['height']>=100 for x in geometry),(theme,locale,width,geometry)
                        assert page.evaluate("""()=>chartState.every(({node,data})=>node.isConnected&&JSON.stringify(node.data.map(t=>[t.x,t.y,t.z,t.error_x?.array,t.error_y?.array,t.visible]))===data)&&JSON.stringify(Array.from(document.querySelectorAll('script[data-ui-plotly-spec]')).map(e=>e.textContent))===JSON.stringify(originalSpecs)""")
                        header_heights[(theme,locale,width)] = header_height(True)
                        assert page.evaluate("""()=>[...document.querySelectorAll('[data-ui-plotly-editorial]')].every(g=>{const box=g.getBoundingClientRect();return [...g.querySelectorAll('.cbbg,.rangeselector,.updatemenu-header-group')].every(e=>{const r=e.getBoundingClientRect();return r.width===0||(r.left>=box.left-2&&r.right<=box.right+2&&r.top>=box.top-2&&r.bottom<=box.bottom+2);});})"""), (theme,locale,width,'Native control/scale clipped')
                        print(f'PASS: {count} real report charts, {width}px, {locale}, {theme}',flush=True)
            if count:
                # Editorial wrappers rearm; the scientific graph mounts/data remain intact.
                page.emulate_media(reduced_motion='no-preference')
                page.wait_for_function("document.documentElement.dataset.uiMotion==='active'")
                wrapper=page.locator('.ui-plotly--editorial').last
                wrapper.scroll_into_view_if_needed()
                page.wait_for_timeout(250)
                page.evaluate("window.scrollTo({top:0,behavior:'instant'})")
                page.wait_for_function("!document.querySelectorAll('.ui-plotly--editorial')[document.querySelectorAll('.ui-plotly--editorial').length-1].hasAttribute('data-ui-motion-state')")
                wrapper.scroll_into_view_if_needed()
                page.wait_for_function("document.querySelectorAll('.ui-plotly--editorial')[document.querySelectorAll('.ui-plotly--editorial').length-1].dataset.uiMotionState==='visible'")
                page.emulate_media(reduced_motion='reduce')
                page.wait_for_function("!document.documentElement.hasAttribute('data-ui-motion')")
                assert wrapper.evaluate("e=>getComputedStyle(e).opacity==='1'&&getComputedStyle(e).transform==='none'")
                assert page.evaluate('()=>chartState.every(({node,data})=>node.isConnected&&node.hasAttribute("data-ui-plotly-ready")&&JSON.stringify(node.data.map(t=>[t.x,t.y,t.z,t.error_x?.array,t.error_y?.array,t.visible]))===data)&&JSON.stringify(Array.from(document.querySelectorAll("script[data-ui-plotly-spec]")).map(e=>e.textContent))===JSON.stringify(originalSpecs)')
                print('PASS: scientific wrapper reentry, reduced motion and preserved charts/data',flush=True)
            if not check_shared:
                assert not errors, errors
                page.close()
                return header_heights
            # Landing compact evidence shares the adapter; reveal each frame through the existing control.
            page.goto(origin + '/index.html',wait_until='load')
            expected=set(page.locator('[data-ui-plotly-compact]').evaluate_all('nodes=>nodes.map(n=>n.id)'))
            selected_section = page.locator('#selected-works')
            assert selected_section.count() == 1
            assert page.locator('.ui-landing-hero__orbit a[href="#selected-works"]').count() == 1
            if selected_count is not None:
                assert selected_section.locator('[data-ui-slide]').count() == selected_count
            if selected_count == 0:
                assert not expected
                assert selected_section.locator('[data-ui-carousel]').count() == 0
            else:
                assert expected
            for theme in ['dark','light']:
                for locale in ['en','pt-BR']:
                    page.evaluate('([t,l])=>{UI.theme.set(t);UI.i18n.set(l);return UI.plotly.refresh()}',[theme,locale])
                    for width in widths:
                        page.set_viewport_size({'width':width,'height':844})
                        if selected_count == 0:
                            empty_label = 'Coming soon' if locale == 'en' else 'Em breve'
                            assert selected_section.locator('.ui-section-heading__description').inner_text().strip() == empty_label
                        height=header_height(width<1024)
                        if width<1024: assert abs(height-header_heights[(theme,locale,width)])<=1,(theme,locale,width,'Compact header heights differ')
                        seen=set()
                        for evidence in page.locator('[data-ui-evidence]').all():
                            if not evidence.is_visible(): continue
                            for dot in evidence.locator('[data-ui-frame-index]').all():
                                dot.click()
                                page.evaluate('UI.plotly.refresh()')
                                graph=evidence.locator('[data-ui-frame]:not([hidden]) [data-ui-plotly-compact]')
                                if graph.count():
                                    ident=graph.get_attribute('id')
                                    page.wait_for_function('id=>document.getElementById(id).hasAttribute("data-ui-plotly-ready")',arg=ident,timeout=30000)
                                    assert graph.evaluate('g=>g.clientWidth>0&&g.parentElement.scrollWidth<=g.parentElement.clientWidth+1')
                                    seen.add(ident)
                        assert seen==expected,(theme,locale,width,seen,expected)
                        print(f'PASS: {len(seen)} compact Landing charts and shared header at {width}px, {locale}, {theme}',flush=True)
            for legal_route in legal_routes:
                page.goto(origin+'/'+legal_route,wait_until='load')
                for theme in ['dark','light']:
                    for locale in ['en','pt-BR']:
                        page.evaluate('([t,l])=>{UI.theme.set(t);UI.i18n.set(l)}',[theme,locale])
                        for width in [320,390,650,768,1023,1280]:
                            page.set_viewport_size({'width':width,'height':844})
                            header_height(True)
                            assert not page.locator('.ui-header__compact').is_visible()
                            assert page.locator('.ui-header__github').is_visible()
                            assert page.locator('.ui-header__back a').is_visible()
                print(f'PASS: {legal_route} compact header, no local Sections',flush=True)
            assert not errors,errors
            page.close()
            return header_heights
        finally:
            browser.close()


def validate_registered_site(site, source):
    """Check all published reports and run shared page checks only once."""
    registry = load_registry(source)
    records = load_projects(source, registry=registry)
    assert records, 'No published reports to validate'
    selected_count = sum(record['featured_order'] is not None for record in records)
    reference_heights = None
    for record in records:
        chart_count = len(record.get('report', {}).get('charts', []))
        print(f"=== Registered report: {record['id']} ({chart_count} charts) ===", flush=True)
        heights = validate_existing_site(
            site, record['route'], selected_count,
            expected_chart_count=chart_count, check_shared=reference_heights is None,
            legal_routes=tuple(registry['legal'].values()),
        )
        if reference_heights is None:
            reference_heights = heights
        else:
            assert all(abs(heights[key] - height) <= 1 for key, height in reference_heights.items()), (
                record['id'], 'Report header heights differ')
    print(f'PASS: {len(records)} registered reports; shared pages validated once', flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Validate synthetic or existing built report pages')
    parser.add_argument('--site',type=Path)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument('--source', type=Path, help='Portfolio source with the canonical registry')
    selection.add_argument('--report-route')
    parser.add_argument('--selected-count', type=int)
    args=parser.parse_args()
    if args.site:
        if args.source:
            if args.selected_count is not None:
                parser.error('--selected-count is derived from --source')
            validate_registered_site(args.site, args.source)
        elif args.report_route:
            validate_existing_site(args.site, args.report_route, args.selected_count)
        else:
            parser.error('--source or --report-route is required with --site')
    else:
        if args.source or args.report_route or args.selected_count is not None:
            parser.error('Site selection requires --site')
        main()

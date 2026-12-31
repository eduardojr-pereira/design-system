"""Responsibility: Exercise built analytical and interactive consumer pages in a real browser.
Boundaries: Synthetic fixtures and optional existing complete-site validation; no analysis, network service or deployment.
"""
import argparse
import mimetypes
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlparse

from playwright.sync_api import sync_playwright
from support import launch_browser, ORIGIN, header_geometry, wait_visual
from test_builder import fixture, write_json, registry_entry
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
                    page.wait_for_function("() => document.querySelector('#line-chart').closest('[data-ui-plotly-container]').querySelector('h2,h3,h4,h5,h6').textContent.trim() === 'Observações'")
                    assert page.locator('#line-chart').get_attribute('aria-label') == 'Observações'
                    assert not page.locator('#line-chart').evaluate("n=>n.layout.title?.text")
                    assert page.locator('html').evaluate("n=>n.hasAttribute('data-ui-smooth-scroll')")
                    assert page.locator('#line-chart').evaluate("n=>n.closest('[data-ui-plotly-container]').dataset.scrollTrigger==='repeat'&&!n.hasAttribute('data-motion')")
                    page.wait_for_function("() => document.documentElement.dataset.theme === 'light'")
                    assert page.locator('#line-chart').evaluate('(n)=>Array.from(n.data[0].y)')==[2,3]
                    assert page.locator('[data-ui-artifact-explorer]').count()==0
                    assert page.locator('a[download]').count()==1
                    assert page.locator('a[download]').evaluate('a=>fetch(a.href).then(r=>r.text())')=='x,y\n1,2\n2,3\n'
                    page.goto(origin+'/'+app_ident+'/reports/index.html',wait_until='load')
                    assert page.locator('#overview').is_visible()
                    assert page.locator('#overview[data-ui-section]').count()==0
                    assert page.locator('.ui-header__compact').is_visible()
                    page.locator('[data-ui-header-menu] summary').click()
                    assert page.locator('.ui-header__back a').is_visible()
                    assert page.locator('.ui-header__github a').count()==3
                    page.locator('[data-ui-header-menu] summary').press('Escape')
                    assert page.locator('#play').inner_text()=='Jogar'
                    assert page.evaluate('typeof window.Plotly')=='undefined'
                    page.locator('#play').click()
                    page.wait_for_function("() => document.querySelector('#result').textContent === 'fixture'")
                    page.evaluate("UI.i18n.set('en'); UI.theme.set('dark')")
                    assert page.locator('#play').inner_text()=='Play'
                    assert page.locator('#result').inner_text()=='fixture'
                    assert not errors and not bad,(errors,bad)
                    page.close()
                    print(f"PASS: built report + application (intercepted same-origin requests), locale/theme, chart data, authorized download and app state at {viewport['width']} px",flush=True)
            finally:
                browser.close()


import json
TRACE_STATE_CHECK = """() => {
 const issues=[];
 const current=[...document.querySelectorAll('script[data-ui-plotly-spec]')].map(e=>e.textContent);
 if(JSON.stringify(current)!==JSON.stringify(originalSpecs)) issues.push({kind:'specification_changed'});
 const specs=new Map(originalSpecs.map(s=>{const v=JSON.parse(s);return [v.id,v]}));
 for(const {node,data} of chartState){
   const baseline=JSON.parse(data), spec=specs.get(node.id);
   if(!node.isConnected||!node.hasAttribute('data-ui-plotly-ready')||!spec||!Array.isArray(node.data)||node.data.length!==baseline.length||spec.en.data.length!==baseline.length||spec['pt-BR'].data.length!==baseline.length){issues.push({id:node.id,kind:'mount_or_trace_count'});continue;}
   node.data.forEach((t,i)=>{
     const now=[t.x,t.y,t.z,t.error_x?.array,t.error_y?.array,t.visible,t.xaxis,t.yaxis,t.showlegend];
     const fields=['x','y','z','error_x.array','error_y.array','visible','xaxis','yaxis','showlegend'];
     fields.forEach((key,j)=>{if(JSON.stringify(now[j]??null)!==JSON.stringify(baseline[i][j]))issues.push({id:node.id,trace:i,kind:'trace_state_changed',field:key});});
   });
 }
 return {issues,charts:chartState.length};
}"""

def assert_chart_state(page):
    """Preserve scientific arrays, axes, visibility and legends across native preference changes."""
    result = page.evaluate(TRACE_STATE_CHECK)
    print('TRACE CONTRACT:', json.dumps(result, ensure_ascii=False), flush=True)
    assert not result['issues'], result
    return result


def assert_editorial_reentry(page):
    """Observe actual entry and exit before asserting repeat motion and reduced motion."""
    wrapper=page.locator('.ui-plotly--editorial').last
    selector='.ui-plotly--editorial'
    geometry="""e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return {id:e.querySelector('[data-ui-plotly-editorial]')?.id,state:e.getAttribute('data-ui-motion-state'),trigger:e.dataset.scrollTrigger,top:r.top,bottom:r.bottom,height:r.height,viewport:innerHeight,scrollY:scrollY,overlap:Math.max(0,Math.min(r.bottom,innerHeight)-Math.max(r.top,0)),focus:e.matches(':focus-within,:target'),opacity:s.opacity,transform:s.transform,animation:s.animationName,root:document.documentElement.getAttribute('data-ui-motion')}}"""
    def record(phase):
        print('MOTION PHASE:', json.dumps({'phase':phase,**wrapper.evaluate(geometry)},ensure_ascii=False),flush=True)
    def center():
        wrapper.evaluate('e=>e.scrollIntoView({block:"center",inline:"nearest",behavior:"instant"})')
        page.wait_for_function("""s=>{const e=[...document.querySelectorAll(s)].at(-1),r=e.getBoundingClientRect();return Math.min(r.bottom,innerHeight)-Math.max(r.top,0)>=Math.min(r.height,innerHeight)*.25}""",arg=selector,timeout=15000)
        # Let the actual intersection observation settle before the next scroll.
        page.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
    try:
        assert wrapper.get_attribute('data-scroll-trigger')=='repeat'
        page.emulate_media(reduced_motion='no-preference')
        page.wait_for_function("() => document.documentElement.dataset.uiMotion==='active'",timeout=15000)
        record('motion_enabled')
        center()
        # The state alone can already be visible when motion resumes. Center()
        # confirms intersection and lets observation settle; require actual
        # paint at the final endpoint before testing the next exit.
        page.wait_for_function("""s=>{
            const e=[...document.querySelectorAll(s)].at(-1);
            const r=e.getBoundingClientRect(), css=getComputedStyle(e);
            return e.dataset.uiMotionState==='visible' && css.opacity==='1' &&
                css.transform==='none' && css.animationName==='none' &&
                Math.min(r.bottom,innerHeight)-Math.max(r.top,0)>=Math.min(r.height,innerHeight)*.25;
        }""",arg=selector,timeout=15000)
        record('initial_entry_confirmed')
        assert not wrapper.evaluate("e=>e.matches(':focus-within,:target')"), 'Focused or targeted wrapper is deliberately exempt from repeat rearm'
        page.evaluate("window.scrollTo({top:0,behavior:'instant'})")
        page.wait_for_function("s=>{const r=[...document.querySelectorAll(s)].at(-1).getBoundingClientRect();return r.top>=innerHeight||r.bottom<=0}",arg=selector,timeout=15000)
        record('exit_geometry_confirmed')
        page.wait_for_function("s=>![...document.querySelectorAll(s)].at(-1).hasAttribute('data-ui-motion-state')",arg=selector,timeout=15000)
        record('rearmed')
        center()
        page.wait_for_function("s=>[...document.querySelectorAll(s)].at(-1).dataset.uiMotionState==='visible'",arg=selector,timeout=15000)
        record('reentry_confirmed')
        page.emulate_media(reduced_motion='reduce')
        page.wait_for_function("() => !document.documentElement.hasAttribute('data-ui-motion')",timeout=15000)
        assert wrapper.evaluate("e=>getComputedStyle(e).opacity==='1'&&getComputedStyle(e).transform==='none'")
        record('reduced_motion_confirmed')
    except Exception:
        record('failure')
        raise


def assert_landing_headings(page):
    headings = page.locator('.ui-landing-section .ui-section-heading__title,#landing-contact-title')
    assert headings.count() > 0
    assert headings.evaluate_all('''nodes=>nodes.every(node=>{
        const ornament=getComputedStyle(node,'::before');
        return ornament.content==='none' || ornament.content==='normal';
    })''')
    assert page.locator('.ui-landing-hero__bottom').evaluate(
        "e=>parseFloat(getComputedStyle(e).borderTopWidth)>0")



def assert_catalog_gradient(page):
    """Verify computed paint, backing and geometry in the actual built landing."""
    result = page.locator('#all-projects').evaluate("""section=>{
        const style=getComputedStyle(section), root=getComputedStyle(document.documentElement);
        const marquee=getComputedStyle(document.querySelector('.ui-marquee'));
        const canvas=document.createElement('canvas');canvas.width=canvas.height=1;
        const ctx=canvas.getContext('2d');
        const rgba=color=>{ctx.clearRect(0,0,1,1);ctx.fillStyle=color;ctx.fillRect(0,0,1,1);return [...ctx.getImageData(0,0,1,1).data];};
        const rgb=color=>'rgb('+rgba(color).slice(0,3).join(', ')+')';
        const background=root.getPropertyValue('--ui-color-bg').trim();
        const endpoint=root.getPropertyValue('--ui-color-marquee-bg').trim();
        const width=document.documentElement.clientWidth, bounds=section.getBoundingClientRect();
        const probe=document.createElement('div');
        probe.style.cssText='position:absolute;visibility:hidden;width:var(--ui-page-gutter);height:var(--ui-wide-width)';
        section.append(probe);
        const gutter=parseFloat(getComputedStyle(probe).width), limit=parseFloat(getComputedStyle(probe).height);
        probe.remove();
        const expectedPadding=Math.max(gutter,(width-limit)/2);
        const strength=document.documentElement.dataset.theme==='light'?.98:.8;
        const backing=element=>{
            const color=rgba(getComputedStyle(element).backgroundColor), base=rgba(background);
            return Math.abs(color[3]/255-strength)<.015&&color.slice(0,3).every((v,i)=>Math.abs(v-base[i])<=2);
        };
        const catalog=section.querySelector('[data-ui-catalog]'), cards=[...catalog.querySelectorAll('[data-ui-project]')];
        const button=mode=>catalog.querySelector('[data-ui-catalog-mode="'+mode+'"]');
        const original=catalog.dataset.uiCatalogView;
        button('cards').click();
        const cardSurfaces=cards.every(card=>getComputedStyle(card).backgroundColor===rgb(root.getPropertyValue('--ui-color-surface').trim()));
        button('list').click();
        const grid=catalog.querySelector('.ui-catalog__grid');
        const transparent=e=>rgba(getComputedStyle(e).backgroundColor)[3]===0;
        const hasResults=cards.some(card=>!card.hidden);
        const listSurfaces=cards.every(transparent)&&(hasResults?(backing(grid)&&parseFloat(getComputedStyle(grid).paddingInlineStart)>0):transparent(grid));
        const heading=section.querySelector('.ui-section-heading'), controls=catalog.querySelector('.ui-catalog__controls');
        const contiguous=Math.abs(heading.getBoundingClientRect().bottom-controls.getBoundingClientRect().top)<1;
        const toolbarStyle=getComputedStyle(controls);
        const balanced=toolbarStyle.alignItems==='center'&&parseFloat(toolbarStyle.paddingBlockStart)===8&&parseFloat(toolbarStyle.paddingBlockEnd)===8;
        const symmetric=e=>{const s=getComputedStyle(e);return s.paddingBlockStart===s.paddingBlockEnd;};
        const gradient=getComputedStyle(catalog,'::before').backgroundImage;

        button(original).click();
        return {
            gradient:gradient.startsWith('linear-gradient(')&&gradient.includes(rgb(background))&&gradient.endsWith(rgb(endpoint)+')'),
            endpoint:marquee.backgroundColor===rgb(endpoint),
            geometry:Math.abs(bounds.left)<1&&Math.abs(bounds.width-width)<1&&Math.abs(parseFloat(style.paddingInlineStart)-expectedPadding)<1&&Math.abs(parseFloat(style.paddingInlineEnd)-expectedPadding)<1&&bounds.height>=innerHeight-1,
            noOverflow:document.documentElement.scrollWidth<=width+1,
            transparentHeader:transparent(heading)&&transparent(controls)&&contiguous,
            centeredToolbar:balanced&&symmetric(catalog.querySelector(".ui-catalog__area summary"))&&symmetric(catalog.querySelector(".ui-catalog__info > [data-ui-reset]")),
            backing:backing(catalog.querySelector('.ui-catalog__empty')),
            cardSurfaces,listSurfaces
        };
    }""")
    assert all(result.values()), result


def assert_hero_layout(page):
    """Check the settled Hero typography and orbit geometry on a built landing."""
    page.evaluate("""async () => {
        await document.fonts.ready;
        await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
    }""")
    result = page.locator('.ui-landing-hero').evaluate("""hero => {
        const query = selector => hero.querySelector(selector);
        const box = selector => query(selector).getBoundingClientRect();
        const style = selector => getComputedStyle(query(selector));
        const headline = box('.ui-landing-hero__headline');
        const main = box('.ui-landing-hero__main');
        const third = box('.ui-landing-hero__third');
        const orbit = box('.ui-landing-hero__orbit a');
        const divider = box('.ui-landing-hero__bottom');
        const specialty = style('.ui-landing-hero__specialties');
        const fits = (selector, bounds) => [...hero.querySelectorAll(selector)].every(node => {
            const range = document.createRange();
            range.selectNodeContents(node);
            const rect = range.getBoundingClientRect();
            return rect.left >= bounds.left - 1 && rect.right <= bounds.right + 1;
        });
        return {
            width: innerWidth,
            height: innerHeight,
            locale: document.documentElement.lang,
            theme: document.documentElement.dataset.theme,
            typography: style('.ui-landing-hero__fixed > span:first-child').fontFamily.includes('Manrope')
                && style('.ui-landing-hero__fixed > span:nth-child(2)').fontFamily.includes('Manrope')
                && style('.ui-landing-hero__fixed').textTransform === 'capitalize'
                && specialty.fontFamily.includes('IBM Plex Mono')
                && specialty.fontStyle === 'normal' && specialty.textTransform === 'lowercase'
                && Math.abs(parseFloat(specialty.fontSize) - .75 * parseFloat(style('.ui-landing-hero__third').fontSize)) < .02
                && style('.ui-landing-hero__cv .ui-action--pill').textTransform === 'uppercase'
                && style('.ui-landing-hero__bottom p').fontFamily.includes('Inter'),
            fits: fits('.ui-landing-hero__fixed > span', headline)
                && fits('.ui-landing-hero__specialty', box('.ui-landing-hero__specialties')),
            minHeight: hero.getBoundingClientRect().height >= parseFloat(getComputedStyle(hero).minHeight) - 1,
            topGap: orbit.top - third.bottom,
            bottomGap: divider.top - orbit.bottom,
            centered: Math.abs((orbit.left + orbit.right) / 2 - (main.left + main.right) / 2) <= 2,
            side: orbit.left >= headline.right - 1
        };
    }""")
    assert result['typography'] and result['fits'] and result['minHeight'], result
    assert result['bottomGap'] >= -1, result
    if result['width'] <= 850:
        assert result['centered'] and result['topGap'] >= -1, result
        assert abs(result['topGap'] - result['bottomGap']) <= 2, result
    else:
        assert result['side'], result
    return result


def site_router(site):
    site = site.resolve()
    origin = ORIGIN
    def serve(route):
        url = route.request.url
        if not url.startswith(origin + '/'):
            route.abort(); return
        file = (site / unquote(urlparse(url).path).lstrip('/')).resolve()
        if not file.is_relative_to(site) or not file.is_file():
            route.fulfill(status=404, body='Not found'); return
        route.fulfill(status=200, content_type=mimetypes.guess_type(file.name)[0] or 'application/octet-stream', body=file.read_bytes())

    return serve


def validate_about(site):
    serve = site_router(site)
    with sync_playwright() as playwright:
        browser = launch_browser(playwright)
        try:
            for width in (390, 760, 761, 1000, 1001, 1366, 1440, 1920):
                theme, locale = ('light', 'pt-BR') if width % 3 else ('dark', 'en')
                motion = 'no-preference' if width == 1366 else 'reduce'
                page = browser.new_page(viewport={'width': width, 'height': 900}, reduced_motion=motion)
                page.route('**/*', serve)
                page.goto(ORIGIN + '/index.html')
                page.evaluate('([t,l])=>{UI.theme.set(t); UI.i18n.set(l)}', [theme, locale])
                panels = page.locator('#about .ui-landing-about__panels:not([data-ui-measure])')
                panels.scroll_into_view_if_needed()
                page.evaluate('async()=>{await document.fonts.ready; await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}')
                if width > 760:
                    page.wait_for_selector('#about [data-ui-about-measured]:not([data-ui-measure])', timeout=5000)
                items = panels.locator(':scope > details')
                assert items.count() == 4
                assert items.first.get_attribute('open') is not None
                for item in items.all():
                    label=item.locator('.ui-indexed-item__label')
                    expected=min(32,max(20,width*.021)) if width<=760 else min(18,max(13,width*.0118))
                    assert label.evaluate("""(e,args)=>{
                        const s=getComputedStyle(e);
                        return Math.abs(parseFloat(s.fontSize)-args[0])<.05
                            && s.fontFamily.includes('Manrope') && s.fontWeight==='600'
                            && s.writingMode===args[1];
                    }""",[expected,'horizontal-tb' if width<=760 else 'vertical-rl']), (width,theme,locale,expected)
                certification=items.first.locator('.ui-landing-about__credential--certification')
                assert certification.count()==1
                link=certification.get_by_role('link',name='Microsoft Azure AI-900',exact=True)
                assert link.count()==1 and link.is_visible()
                assert link.get_attribute('href').startswith('https://www.certiport.com/')
                assert certification.locator('p, strong').count()==0
                assert certification.evaluate("e=>getComputedStyle(e).gridColumnStart==='1' && getComputedStyle(e).gridColumnEnd==='-1'")
                credentials=items.first.locator('.ui-landing-about__credential p')
                assert credentials.count()>0
                assert credentials.evaluate_all("""els=>els.every(e=>{
                    const s=getComputedStyle(e);
                    return s.fontSize==='14px' && Math.abs(parseFloat(s.lineHeight)-21)<.05;
                })"""), (width,theme,locale)
                years=items.first.locator('.ui-landing-about__credential p strong')
                assert years.count()>0
                assert years.evaluate_all("""els=>els.every(e=>{
                    const s=getComputedStyle(e);
                    return s.fontFamily.includes('IBM Plex Mono') && s.fontWeight==='400';
                })"""), (width,theme,locale)
                for index in (0, 1, 2, 3, 0):
                    item = items.nth(index)
                    if item.get_attribute('open') is None:
                        item.locator('summary').press('Enter')
                    if motion == 'no-preference':
                        # Flush the opening style and wait only for transitions
                        # in the real accordion (including closing siblings).
                        page.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
                        art_opacity=.25 if theme == 'dark' else .5
                        wait_visual(panels, f"""e.getBoundingClientRect().width > 0 &&
                            e.children[{index}].open &&
                            Array.from(e.querySelectorAll('details[open] .ui-landing-about__background')).every(img=>
                                Number(style(img).opacity) === {art_opacity} &&
                                matrix(img).m11 === 1 && matrix(img).m22 === 1) &&
                            !e.getAnimations({{subtree:true}}).some(a=>
                                a instanceof CSSTransition && (a.pending || a.playState === 'running'))""")
                    assert panels.locator('details[open]').count() == 1
                    assert item.get_attribute('open') is not None
                    copy=item.locator('.ui-landing-about__paragraphs p')
                    if copy.count():
                        expected=min(16,max(14,width*.011))
                        assert copy.evaluate_all("""(els,size)=>els.every(e=>{
                            const s=getComputedStyle(e);
                            return s.fontFamily.includes('Inter') && s.fontWeight==='400'
                                && Math.abs(parseFloat(s.fontSize)-size)<.05
                                && Math.abs(parseFloat(s.lineHeight)-size*1.65)<.05;
                        })""",expected), (width,theme,locale,index)
                    image = item.locator('.ui-landing-about__background')
                    assert image.count() == int(index != 0)
                    if index:
                        image.evaluate('img=>img.decode()')
                        gap, opacity = image.evaluate("""img=>[
                            img.closest('details').getBoundingClientRect().right -
                            img.parentElement.getBoundingClientRect().right,
                            Number(getComputedStyle(img).opacity)
                        ]""")
                        assert abs(gap) <= 1, (width, index, gap)
                        assert opacity == (.25 if theme == 'dark' else .5), (width, index, opacity)
                page.close()
                print(f'PASS About {width}px {theme} {locale}')
        finally:
            browser.close()


def validate_cta(site):
    """Validate CTA typography, geometric zoom focus and reversible reveal."""
    serve = site_router(site)
    with sync_playwright() as playwright:
        browser = launch_browser(playwright)
        try:
            for width, height in ((390, 844), (1366, 900), (1920, 1080)):
                for theme in ('dark', 'light'):
                    for locale in ('en', 'pt-BR'):
                        page = browser.new_page(viewport={'width': width, 'height': height},
                                                reduced_motion='no-preference')
                        page.route('**/*', serve)
                        page.goto(ORIGIN + '/index.html')
                        page.evaluate('([t,l])=>{UI.theme.set(t); UI.i18n.set(l)}', [theme, locale])
                        page.evaluate('async()=>{await document.fonts.ready; await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}')
                        cta = page.locator('#cta')
                        assert cta.evaluate("""e=>{
                            const s=getComputedStyle(e.querySelector('h2'));
                            return s.fontFamily.includes('Manrope') && s.fontWeight==='800' && ['0px','normal'].includes(s.letterSpacing);
                        }""")
                        assert page.evaluate("""()=>document.querySelector('#cta').hasAttribute('data-landing-enhanced')""")
                        def seek(fraction):
                            cta.evaluate("""async(e,f)=>{
                                const travel=e.offsetHeight-e.querySelector('.ui-landing-cta__sticky').offsetHeight;
                                window.scrollTo({top:scrollY+e.getBoundingClientRect().top+travel*f,behavior:'instant'});
                                await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
                            }""", fraction)
                        seek(0)
                        assert cta.get_attribute('data-landing-revealed') is None
                        seek(.45)
                        assert cta.evaluate("""e=>{
                            const vectors=[...e.querySelectorAll('[data-landing-vector]')];
                            const lines=[...e.querySelectorAll('[data-landing-line]')];
                            const shapes=JSON.parse(e.querySelector('#landing-cta-outlines').textContent);
                            if (!vectors.every((v,i)=>v.getAttribute('d')===shapes[lines[i].textContent].d)) return false;
                            const zoom=e.querySelector('[data-landing-zoom]').getAttribute('transform');
                            const values=zoom.match(/-?(?:[0-9]*[.])?[0-9]+(?:e[+-]?[0-9]+)?/gi).map(Number);
                            if(values.length!==5 || values[2]<=1) return false;
                            const inverse=vectors[1].transform.baseVal.consolidate().matrix.inverse();
                            const focus=new DOMPoint(-values[3],-values[4]).matrixTransform(inverse);
                            return vectors[1].isPointInFill(focus)
                                && Math.abs(focus.x-shapes[lines[1].textContent].focus)<.01;
                        }"""), (width, theme, locale, 'zoom focus')
                        seek(1)
                        assert cta.get_attribute('data-landing-revealed') is not None
                        assert cta.locator('[data-landing-reveal]').evaluate('e=>!e.inert')
                        seek(0)
                        assert cta.get_attribute('data-landing-revealed') is None
                        page.emulate_media(reduced_motion='reduce')
                        page.wait_for_function("() => !document.querySelector('#cta').hasAttribute('data-landing-enhanced')")
                        assert cta.locator('h2').evaluate('e=>e.getBoundingClientRect().width>1 && getComputedStyle(e).clipPath==="none"')
                        page.close()
                        print(f'PASS CTA {width}x{height} {theme} {locale}', flush=True)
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
    serve = site_router(site)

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
            page.evaluate("""()=>{window.chartState=Array.from(document.querySelectorAll('[data-ui-plotly-editorial]')).map(g=>({node:g,data:JSON.stringify(g.data.map(t=>[t.x,t.y,t.z,t.error_x?.array,t.error_y?.array,t.visible,t.xaxis,t.yaxis,t.showlegend]))}));window.originalSpecs=Array.from(document.querySelectorAll('script[data-ui-plotly-spec]')).map(e=>e.textContent);}""")
            widths = [320,390,650,1280]
            header_heights = {}
            def header_height():
                page.evaluate("async()=>{await Promise.race([ (async()=>{await document.fonts.ready;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))})(), new Promise((_,reject)=>setTimeout(()=>reject(new Error('Header readiness timeout')),15000)) ])}")
                header=page.locator('[data-ui-header]')
                boxes=header_geometry(header)
                assert boxes['aligned'] and boxes['contained'] and boxes['fullLabel'] and not boxes['overflow'],boxes
                return boxes['height']
            for theme in ['dark','light']:
                for locale in ['en','pt-BR']:
                    page.evaluate('([t,l])=>{UI.theme.set(t);UI.i18n.set(l);return UI.plotly.refresh()}',[theme,locale])
                    for width in widths:
                        page.set_viewport_size({'width':width,'height':844})
                        page.evaluate('async()=>{await document.fonts.ready;await UI.plotly.refresh()}')
                        page.wait_for_function("""()=>[...document.querySelectorAll('[data-ui-plotly-editorial]')].every(g=>Math.abs(g._fullLayout.width-g.clientWidth)<=1)""",timeout=30000)
                        geometry=page.evaluate("""()=>[...document.querySelectorAll('[data-ui-plotly-editorial]')].map(g=>({id:g.id,width:g.clientWidth,overflow:g.parentElement.scrollWidth-g.parentElement.clientWidth,plot:g._fullLayout._size.w,height:g._fullLayout._size.h}))""")
                        assert all(x['overflow']<=1 and x['plot']>=100 and x['height']>=100 for x in geometry),(theme,locale,width,geometry)
                        assert_chart_state(page)
                        header_heights[(theme,locale,width)] = header_height()
                        assert page.evaluate("""()=>[...document.querySelectorAll('[data-ui-plotly-editorial]')].every(g=>{const box=g.getBoundingClientRect();return [...g.querySelectorAll('.cbbg,.rangeselector,.updatemenu-header-group')].every(e=>{const r=e.getBoundingClientRect();return r.width===0||(r.left>=box.left-2&&r.right<=box.right+2&&r.top>=box.top-2&&r.bottom<=box.bottom+2);});})"""), (theme,locale,width,'Native control/scale clipped')
                        print(f'PASS: {count} real report charts, {width}px, {locale}, {theme}',flush=True)
            if count:
                # Editorial wrappers rearm; the scientific graph mounts/data remain intact.
                assert_editorial_reentry(page)
                assert_chart_state(page)
                print('PASS: scientific wrapper reentry, reduced motion and preserved charts/data',flush=True)
            if not check_shared:
                assert not errors, errors
                page.close()
                return header_heights
            # Landing uses localized static figures; verify each featured slide.
            page.goto(origin + '/index.html',wait_until='load')
            assert page.locator('script[src*="plotly"]').count()==0
            selected_section = page.locator('#selected-works')
            assert selected_section.count() == 1
            destination = '#selected-works' if selected_section.locator('[data-ui-slide]').count() else '#all-projects'
            assert page.locator(f'.ui-landing-hero__orbit a[href="{destination}"]').count() == 1
            if selected_count is not None:
                assert selected_section.locator('[data-ui-slide]').count() == selected_count
            if selected_count == 0:
                assert selected_section.locator('[data-ui-carousel]').count() == 0
            for theme in ['dark','light']:
                for locale in ['en','pt-BR']:
                    page.evaluate('([t,l])=>{UI.theme.set(t);UI.i18n.set(l)}',[theme,locale])
                    for width in widths:
                        page.set_viewport_size({'width':width,'height':844})
                        if selected_count == 0:
                            empty_label = 'Coming soon' if locale == 'en' else 'Em breve'
                            assert selected_section.locator('.ui-section-heading__description').inner_text().strip() == empty_label
                        height=header_height()
                        assert abs(height-header_heights[(theme,locale,width)])<=1,(theme,locale,width,'Universal header heights differ')
                        assert_hero_layout(page)
                        assert_landing_headings(page)
                        assert_catalog_gradient(page)
                        carousel=selected_section.locator('[data-ui-carousel]')
                        slides=carousel.locator('[data-ui-slide]')
                        if slides.count():
                            track=carousel.locator('[data-ui-carousel-track]')
                            track.press('Home')
                            for index in range(slides.count()):
                                slide=slides.nth(index)
                                page.wait_for_function('i=>{const s=[...document.querySelectorAll("#selected-works [data-ui-slide]")];return s[i].hasAttribute("data-ui-current") && !s[i].inert && s.every((e,j)=>j===i||e.inert)}',arg=index)
                                img=slide.locator(f'[data-figure-locale="{locale}"]')
                                assert img.is_visible()
                                img.scroll_into_view_if_needed()
                                page.wait_for_function('img=>img.complete&&img.naturalWidth>0',arg=img.element_handle())
                                assert slide.locator('[data-figure-locale]:visible').count()==1
                                heights=slides.evaluate_all('nodes=>nodes.map(n=>n.getBoundingClientRect().height)')
                                assert max(heights)-min(heights)<=1
                                if index+1<slides.count():
                                    carousel.locator('[data-ui-carousel-action="next"]').click()
                        print(f'PASS: {slides.count()} static Landing figures and shared header at {width}px, {locale}, {theme}',flush=True)
            page.set_viewport_size({'width':2560,'height':1000})
            for theme in ['dark','light']:
                page.evaluate('t=>UI.theme.set(t)',theme)
                assert_catalog_gradient(page)
            page.emulate_media(forced_colors='active')
            assert page.locator('#all-projects > .ui-catalog').evaluate("e=>getComputedStyle(e,'::before').backgroundImage==='none'")
            page.emulate_media(forced_colors='none')
            for legal_route in legal_routes:
                page.goto(origin+'/'+legal_route,wait_until='load')
                for theme in ['dark','light']:
                    for locale in ['en','pt-BR']:
                        page.evaluate('([t,l])=>{UI.theme.set(t);UI.i18n.set(l)}',[theme,locale])
                        for width in [320,390,650,768,1023,1280]:
                            page.set_viewport_size({'width':width,'height':844})
                            header_height()
                            assert page.locator('.ui-header__compact').is_visible()
                            page.locator('[data-ui-header-menu] summary').click()
                            assert page.locator('.ui-header__github a').count()==3
                            assert page.locator('.ui-header__back a').is_visible()
                            section_ids = page.locator('.ui-legal__section[data-ui-section]').evaluate_all(
                                'sections => sections.map(section => section.id)')
                            document_ids = page.locator('[id]').evaluate_all('nodes => nodes.map(node => node.id)')
                            assert section_ids and len(set(section_ids)) == len(section_ids), (legal_route, section_ids)
                            assert all(ident and not any(c.isspace() or c == '#' for c in ident)
                                       and document_ids.count(ident) == 1 for ident in section_ids), (legal_route, section_ids)
                            expected_hrefs = ['#' + ident for ident in section_ids]
                            actual_hrefs = page.locator('.ui-header__links a').evaluate_all(
                                'links => links.map(link => link.getAttribute("href"))')
                            assert actual_hrefs == expected_hrefs, (legal_route, theme, locale, width, expected_hrefs, actual_hrefs)
                            page.locator('[data-ui-header-menu] summary').press('Escape')
                print(f'PASS: {legal_route} compact header, {len(section_ids)} ordered legal sections',flush=True)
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
    selection.add_argument('--about-only', action='store_true')
    selection.add_argument('--cta-only', action='store_true')
    parser.add_argument('--selected-count', type=int)
    args=parser.parse_args()
    if args.site:
        if args.cta_only:
            validate_cta(args.site)
        elif args.about_only:
            validate_about(args.site)
        elif args.source:
            if args.selected_count is not None:
                parser.error('--selected-count is derived from --source')
            validate_registered_site(args.site, args.source)
        elif args.report_route:
            validate_existing_site(args.site, args.report_route, args.selected_count)
        else:
            parser.error('--source, --report-route, --about-only or --cta-only is required with --site')
    else:
        if args.cta_only or args.about_only or args.source or args.report_route or args.selected_count is not None:
            parser.error('Site selection requires --site')
        main()

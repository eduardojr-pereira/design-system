"""Responsibility: Test canonical Header/Footer composition and consumption regressions.
Boundaries: No production shell implementation or integrated visual acceptance.
"""
import json
from playwright.sync_api import sync_playwright
from support import ROOT, environment, load_page, launch_browser, new_page, close_browser, header_geometry, wait_visual
from presentation import validate_bindings

BRAND=json.loads((ROOT/'config/brand.json').read_text())
NAV=json.loads((ROOT/'config/navigation.json').read_text())
LANDING_IDS=['home','selected-works','all-projects','about','methodology','contact']
LOCAL={'en':{'content.overview':'Overview','content.results':'Results'},'pt-BR':{'content.overview':'Visão geral','content.results':'Resultados'}}
FIXTURE='''{% import 'components/web/header.html' as h %}{% import 'components/web/footer.html' as f %}
{% if report %}{{ h.report_header(brand,navigation,[{'label':'content.overview','href':'#overview'},{'label':'content.results','href':'#results'}],'/portfolio/index.html','/assets/logos/logo_initials.png') }}{% else %}{{ h.landing_header(brand,navigation,"/assets/logos/logo_initials.png") }}{% endif %}
<main>{% for section in (['overview','results'] if report else navigation.sections|map(attribute='id')|list) %}<section id="{{ section }}" data-ui-section><h2>{{ section }}</h2></section>{% endfor %}</main>
{{ f.footer(brand,navigation,'/portfolio/index.html' if report else '', '/assets/logos/logo_initials.png','/privacy/','/terms/',year=2026,report=report) }}'''

def fixture(page, theme='dark', *,report=False,scripts=True,lottie=False):
    body=environment(LOCAL).from_string(FIXTURE).render(brand=BRAND,navigation=NAV,report=report)
    validate_bindings(body,LOCAL)
    load_page(page,body,theme,local=LOCAL,scripts=scripts,lottie=lottie,css='main section{min-height:850px;padding:30px}')
    return page.locator('[data-ui-header]'),page.locator('[data-ui-footer]')

def desktop(page,theme):
    header,footer=fixture(page,theme)
    header.locator("[data-ui-header-menu] summary").wait_for(state="visible")
    assert [item['id'] for item in NAV['sections']]==LANDING_IDS
    assert header.locator('.ui-header__links > a').evaluate_all('es=>es.map(e=>e.getAttribute("href"))')==['#'+ident for ident in LANDING_IDS]
    assert header.locator('.ui-header__links a[href="#home"]').get_attribute('aria-current')=='location'
    page.evaluate("document.querySelector('#all-projects').scrollIntoView()")
    page.wait_for_function("document.querySelector('.ui-header__links > a[href=\"#all-projects\"]').getAttribute('aria-current')==='location'")
    github=header.locator('[data-ui-header-menu]')
    # Keyboard focus reveals the hidden header without changing section position.
    section_scroll=page.evaluate('window.scrollY')
    github.locator('summary').evaluate('e=>e.focus({preventScroll:true})')
    page.wait_for_function("Math.abs(document.querySelector('[data-ui-header]').getBoundingClientRect().top)<=1")
    assert abs(page.evaluate('window.scrollY')-section_scroll)<=1
    github.locator('summary').click();assert github.get_attribute('open') is not None
    assert abs(page.evaluate('window.scrollY')-section_scroll)<=1
    assert github.get_by_role('link',name='Knowledge Base').is_visible()
    assert github.get_by_role('link',name='Methodology',exact=True).is_visible()
    github.locator('summary').press('Escape');assert github.get_attribute('open') is None
    header.get_by_role('button',name='Switch language').click()
    page.wait_for_function("document.documentElement.lang==='pt-BR'")
    assert header.locator('.ui-header__links a[href="#all-projects"]').get_attribute('aria-current')=='location'
    assert abs(page.evaluate('window.scrollY')-section_scroll)<=1
    assert header.get_by_role('button',name='Alterar idioma').inner_text()=='PT'
    assert footer.get_by_role('link',name='Política de Privacidade').get_attribute('href')=='/privacy/'
    header.get_by_role('button',name='Alterar tema').click()
    assert page.locator('html').get_attribute('data-theme')==('light' if theme=='dark' else 'dark')
    assert footer.locator('.ui-footer__navigation .ui-icon-link').evaluate_all('es=>es.map(e=>e.getAttribute("href"))')==['#'+ident for ident in LANDING_IDS]
    # Translation in the closed native disclosure and rendered visibility are separate contracts.
    methodology=header.locator('.ui-header__links a[href="#methodology"]')
    assert github.get_attribute('open') is None
    assert not methodology.is_visible()
    for label in methodology.locator('[data-ui-label]').all():
        assert label.get_attribute('data-i18n-text')=='shared.nav.methodology'
        assert label.text_content().strip()=='Metodologia'
    assert methodology.locator('[data-ui-label]').count()==2
    github.locator('summary').press('Enter')
    assert github.get_attribute('open') is not None
    visible_methodology=github.get_by_role('link',name='Metodologia',exact=True)
    visible_methodology.wait_for(state='visible')
    assert visible_methodology.get_attribute('href')=='#methodology'
    assert methodology.locator('.ui-link__regular').inner_text().strip()=='Metodologia'
    assert header.locator('.ui-header__links a[href="#all-projects"]').get_attribute('aria-current')=='location'
    github.locator('summary').press('Escape')
    assert github.get_attribute('open') is None
    assert github.locator('summary').evaluate('e=>e===document.activeElement')
    assert not methodology.is_visible()
    assert footer.locator('.ui-footer__navigation a[href="#methodology"] [data-i18n-text]').inner_text().strip()=='Metodologia'
    assert footer.locator('.ui-footer__resource').count()==3
    assert footer.locator('.ui-social').count()==1
    assert footer.locator('.ui-return--vertical').count()==0
    assert page.locator('main .ui-social a').count()==0
    assert header.locator('.ui-header__logo').get_attribute('href')==footer.locator('.ui-footer__brand').get_attribute('href')=='#home'
    # Confirm actual shared motion and row geometry rather than independent effects.
    row=footer.locator('.ui-footer__navigation .ui-icon-link').first
    assert row.locator('.ui-link__arrow').count()==0
    assert footer.locator('.ui-footer__resources .ui-link__arrow').count()==3
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
    print(f'PASS: {theme} header, scroll navigation, GitHub, global locale/theme, footer editorial and legal composition',flush=True)

def compact(page,report=False):
    header,footer=fixture(page,report=report)
    header.locator("[data-ui-header-menu] summary").wait_for(state="visible")
    expected=2 if report else len(LANDING_IDS)
    base='/portfolio/index.html' if report else ''
    assert footer.locator('.ui-footer__navigation .ui-icon-link').evaluate_all('es=>es.map(e=>e.getAttribute("href"))')==[base+'#'+ident for ident in LANDING_IDS]
    assert header.locator('.ui-header__links > a').count()==expected
    summary=header.locator('.ui-header__compact > details > summary')
    menu=header.locator('[data-ui-header-menu]')
    assert header.locator('[data-ui-dropdown]').count()==1
    assert summary.locator('.ui-header__menu-bars').is_visible()
    summary.press('Enter')
    assert menu.get_attribute('open') is not None
    assert summary.locator('.ui-header__menu-close').is_visible()
    panel=menu.locator('.ui-dropdown__panel')
    assert panel.locator('[data-ui-dropdown]').count()==0
    assert panel.locator('.ui-header__github a').count()==3
    assert panel.locator('.ui-header__github a').first.is_visible()
    # Wait for the real disclosure animation endpoint, not a fixed delay.
    wait_visual(panel, """style(e).opacity === '1' && (style(e).transform === 'none' || matrix(e).isIdentity) &&
        !e.getAnimations().some(a=>a instanceof CSSAnimation &&
            a.animationName === 'ui-disclosure-in' && (a.pending || a.playState === 'running'))""")
    box=panel.bounding_box();assert box['x']>=-1 and box['x']+box['width']<=page.viewport_size['width']+1,box
    assert header.locator('.ui-header__links > a').first.locator('.ui-link__arrow').is_visible()
    summary.press('Escape');assert menu.get_attribute('open') is None
    assert summary.evaluate('e=>e===document.activeElement')
    summary.click()
    last=header.locator('.ui-header__links > a').last
    last.click()
    assert menu.get_attribute('open') is None
    # The click handler marks aria-current before native anchor navigation completes.
    # Wait for the actual fragment destination, not just its optimistic active state.
    destination=last.get_attribute('href')
    page.wait_for_function("""href=>{
        const target=document.getElementById(href.slice(1));
        const link=document.querySelector('.ui-header__links > a:last-child');
        return location.hash===href && target &&
            Math.abs(target.getBoundingClientRect().top)<=2 &&
            link.getAttribute('aria-current')==='location';
    }""",arg=destination)
    destination_scroll=page.evaluate('window.scrollY')
    # Reopen after anchor navigation, including when downward scrolling hid the header.
    summary.evaluate('e=>{document.activeElement?.blur();e.focus({preventScroll:true})}')
    page.wait_for_function("Math.abs(document.querySelector('[data-ui-header]').getBoundingClientRect().top)<=1")
    assert abs(page.evaluate('window.scrollY')-destination_scroll)<=1
    # Click the already visible control without Playwright's locator auto-scroll.
    point = summary.evaluate("""e=>{
        const r=e.getBoundingClientRect(), x=r.left+r.width/2, y=r.top+r.height/2;
        return {x,y,hit:e.contains(document.elementFromPoint(x,y)),
            visible:r.top>=0 && r.left>=0 && r.bottom<=innerHeight && r.right<=innerWidth};
    }""")
    assert point['visible'] and point['hit'],point
    page.mouse.click(point['x'],point['y'])
    assert menu.get_attribute('open') is not None
    # On this 360x740 fixture the overlay fits; the separate geometry test covers flow.
    page.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
    assert menu.get_attribute('data-ui-menu-mode')=='normal'
    assert page.evaluate('location.hash')==destination
    assert abs(page.evaluate('window.scrollY')-destination_scroll)<=1
    assert last.get_attribute('aria-current')=='location'
    if report: assert header.locator('.ui-header__back a').get_attribute('href')=='/portfolio/index.html#all-projects'
    page.set_viewport_size({'width':1440,'height':900})
    assert menu.get_attribute('open') is not None
    assert header.locator('.ui-header__links').count()==1
    assert header.locator('.ui-header__links > a').count()==expected
    summary.press('Escape')
    page.set_viewport_size({'width':360,'height':740})
    header.get_by_role('button',name='Switch language').click()
    page.wait_for_function("document.querySelector('[data-ui-header-menu] summary').getAttribute('aria-label')==='Menu de navegação'")
    assert page.locator('.ui-social').count()==1
    if report:
        social=footer.locator('.ui-social')
        assert social.locator('a').count()==4
        assert footer.locator('.ui-footer__legal a').last.get_attribute('href')=='#top'
        assert header.locator('.ui-header__logo').get_attribute('href')==footer.locator('.ui-footer__brand').get_attribute('href')=='/portfolio/index.html#home'
    else:
        assert footer.locator('.ui-social').count()==1
        assert footer.locator('.ui-return--vertical').count()==0
    assert page.locator('.ui-social__links').evaluate('e=>getComputedStyle(e).flexDirection')=='row'
    assert page.locator('.ui-social a').evaluate_all('es=>es.map(e=>e.getAttribute("href"))')==[BRAND['linkedin'],BRAND['github'],'mailto:'+BRAND['email'],BRAND['discord']]
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
    print(f'PASS: {"report" if report else "landing"} compact layout, single disclosure, single navigation tree, translation and mobile footer',flush=True)

def compact_geometry(browser):
    # Compare the shared layout, not separate page-specific pixel snapshots.
    for theme in ['dark','light']:
        heights = {}
        logos = {}
        for report in [False,True]:
            page=new_page(browser,viewport={'width':390,'height':844},reduced_motion='reduce')
            header,_=fixture(page,theme,report=report)
            for locale in ['en','pt-BR']:
                page.evaluate('locale=>UI.i18n.set(locale)',locale)
                page.wait_for_function('locale=>document.documentElement.lang===locale',arg=locale)
                for width in [320,360,390,430,650,767,768,1023,1024,1280,1440]:
                    page.set_viewport_size({'width':width,'height':844})
                    page.evaluate("async()=>{await document.fonts.ready;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}")
                    boxes=header_geometry(header)
                    assert boxes['aligned'] and boxes['contained'] and boxes['fullLabel'] and not boxes['overflow'],boxes
                    key=(locale,width)
                    if report:
                        assert abs(boxes['logo']-logos[key])<=.1,boxes
                        assert abs(boxes['height']-heights[key])<=1,boxes
                        menu = header.locator('[data-ui-header-menu]')
                        summary = menu.locator('summary')
                        panel = menu.locator(':scope > .ui-dropdown__panel')
                        group = panel.locator(':scope > .ui-header__github + .ui-header__back:last-child')
                        back = header.locator('.ui-header__back a')
                        assert header.locator('.ui-header__back').count()==1 and group.count()==1
                        assert back.count()==1 and group.locator(':scope > a.ui-return--horizontal').count()==1
                        assert group.locator(':scope > hr.ui-dropdown__divider + a').count()==1
                        assert back.get_attribute('href')=='/portfolio/index.html#all-projects'
                        assert menu.get_attribute('open') is None and not back.is_visible()
                        summary.press('Enter')
                        assert menu.get_attribute('open') is not None and back.is_visible()
                        assert group.locator(':scope > hr.ui-dropdown__divider').is_visible()
                        assert panel.locator('.ui-header__github a').count()==3
                        opened = header_geometry(header)
                        assert opened['fullLabel'] and not opened['overflow'], opened
                        summary.press('Escape')
                        assert menu.get_attribute('open') is None and not back.is_visible()
                        assert summary.evaluate('e=>e===document.activeElement')
                        closed = header_geometry(header)
                        assert abs(closed['height']-heights[key])<=1,closed
                    else:
                        assert header.locator('.ui-header__back').count()==0
                        heights[key]=boxes['height']; logos[key]=boxes['logo']
            page.close()
    print('PASS: shared logo, persistent controls and responsive back-link geometry at 320–1440px, both locales and themes',flush=True)

def menu_animation(page):
    header,_=fixture(page,lottie=True)
    player="UI.assets.get(document.querySelector('[data-ui-header-player]'))"
    page.wait_for_function(f"!!{player}")
    summary=header.locator('[data-ui-header-menu] summary')
    summary.click()
    page.wait_for_function(f"{player}.currentFrame>0")
    assert abs(page.evaluate(f"{player}.playSpeed")-230/60/1.5)<0.001
    page.wait_for_function(f"{player}.isPaused && Math.abs({player}.currentFrame-230)<1")
    page.evaluate(f"window.menuPlayer={player}; UI.theme.set('light')")
    assert page.evaluate(f"{player}===window.menuPlayer")
    summary.click()
    page.wait_for_function(f"{player}.isPaused && Math.abs({player}.currentFrame)<1")
    print('PASS: menu animation speed, endpoints and theme-independent player',flush=True)


def animations(page):
    header,footer=fixture(page,lottie=True)
    art=footer.locator('.ui-footer__navigation [data-ui-icon-animation="home"]')
    art.scroll_into_view_if_needed()
    rest=art.locator('[data-ui-icon-rest]');hover=art.locator('[data-ui-icon-hover]')
    rest.locator('svg').wait_for(state='attached',timeout=15000);hover.locator('svg').wait_for(state='attached',timeout=15000)
    page.wait_for_function("[...document.querySelectorAll('.ui-footer__navigation [data-ui-icon-animation=home] :is([data-ui-icon-rest],[data-ui-icon-hover])')].every(e=>e.hasAttribute('data-ui-lottie-ready'))")
    for id,scale in [('home','1.36'),('award','1'),('projects','.95'),('about','1.8'),('knowledge','1.18'),('gmail','.8')]:
        value=footer.locator(f'.ui-footer__navigation [data-ui-icon-animation="{id}"]').evaluate('e=>getComputedStyle(e).getPropertyValue("--ui-icon-optical-scale").trim()')
        assert float(value)==float(scale),(id,value)
    art.locator('..').locator('..').hover()
    page.wait_for_function("document.querySelector('.ui-footer__navigation [data-ui-icon-animation=home]').hasAttribute('data-ui-playing')")
    page.emulate_media(reduced_motion='reduce')
    page.wait_for_function("UI.assets.get(document.querySelector('.ui-footer__navigation [data-ui-icon-animation=home] [data-ui-icon-hover]'))?.isPaused===true")
    page.evaluate("UI.theme.set('light')")
    page.wait_for_function("document.querySelector('.ui-footer__navigation [data-ui-icon-animation=home] [data-ui-icon-rest]').hasAttribute('data-ui-lottie-ready')")
    assert rest.locator('svg').count()==1
    social=page.locator('.ui-footer__social [data-ui-icon-animation=linkedin]')
    social.scroll_into_view_if_needed()
    social.locator('[data-ui-icon-rest] svg').wait_for(state='attached',timeout=15000)
    assert social.locator('[data-ui-icon-rest]').get_attribute('data-ui-lottie-ready') is not None
    # Simulate the external click without opening an external destination.
    page.emulate_media(reduced_motion='no-preference')
    discord=page.locator('.ui-footer__social [data-ui-icon-animation=discord]')
    discord.scroll_into_view_if_needed()
    discord.locator('[data-ui-icon-hover] svg').wait_for(state='attached',timeout=15000)
    link=discord.locator('xpath=ancestor::a[1]')
    link.evaluate("e=>e.addEventListener('click',event=>event.preventDefault(),{once:true})")
    link.hover();page.wait_for_function("document.querySelector('[data-ui-icon-animation=discord]').hasAttribute('data-ui-playing')")
    link.click();assert discord.get_attribute('data-ui-playing') is None
    page.mouse.move(0,0);assert discord.get_attribute('data-ui-playing') is None
    link.hover();page.wait_for_function("document.querySelector('[data-ui-icon-animation=discord]').hasAttribute('data-ui-playing')")
    page.evaluate("window.dispatchEvent(new Event('blur'))")
    assert discord.get_attribute('data-ui-playing') is None
    assert page.evaluate("document.querySelectorAll('script[src$=\"lottie.min.js\"]').length") == 1
    print('PASS: real footer Lotties, optical scales, global theme reload, reduced motion and single runtime',flush=True)

def pending_animations(page):
    page.add_init_script("""(() => {
        const state = {held: 0, fetches: 0, clears: 0};
        let release;
        const gate = new Promise(resolve => { release = resolve; });
        const fetchOriginal = window.fetch;
        window.fetch = function(input, ...args) {
            const path = new URL(typeof input === 'string' ? input : input.url || input.href, document.baseURI).pathname;
            const home = /\\/animations\\/lottie_home_graphite\\.json$/.test(path);
            if (home) state.fetches++;
            const response = fetchOriginal.call(this, input, ...args);
            return home ? response.then(value => { state.held++; return gate.then(() => value); }) : response;
        };
        const replace = Element.prototype.replaceChildren;
        Element.prototype.replaceChildren = function(...nodes) {
            if (this.closest('footer [data-ui-icon-animation="home"]') && this.matches('[data-ui-icon-rest],[data-ui-icon-hover]') && new Error().stack.includes('/scripts/assets.js')) state.clears++;
            return replace.apply(this,nodes);
        };
        state.release = release;
        window.__pendingIconTest = state;
    })();""")
    _,footer=fixture(page,lottie=True)
    art=footer.locator('.ui-footer__navigation [data-ui-icon-animation="home"]')
    link=art.locator('xpath=ancestor::a[1]')
    page.mouse.move(1,1)
    link.scroll_into_view_if_needed()
    page.wait_for_function('__pendingIconTest.held===1 && __pendingIconTest.clears===2')
    for _ in range(3):
        link.hover();page.mouse.move(1,1)
    for _ in range(120):
        page.keyboard.press('Tab')
        if link.evaluate('e=>document.activeElement===e && e.matches(":focus-visible")'): break
    else: raise AssertionError('Keyboard focus not reached')
    assert art.evaluate("e=>[...e.querySelectorAll('[data-ui-icon-rest],[data-ui-icon-hover]')].every(h=>UI.assets.isPending(h) && !UI.assets.get(h))")
    assert page.evaluate('({fetches:__pendingIconTest.fetches,clears:__pendingIconTest.clears})')=={'fetches':1,'clears':2}
    page.evaluate('__pendingIconTest.release()')
    page.wait_for_function("[...document.querySelectorAll('footer [data-ui-icon-animation=home] :is([data-ui-icon-rest],[data-ui-icon-hover])')].every(h=>UI.assets.get(h) && !UI.assets.isPending(h))")
    assert art.evaluate("e=>[...e.querySelectorAll('[data-ui-icon-rest],[data-ui-icon-hover]')].every(h=>h.querySelectorAll('svg').length===1)")
    print('PASS: pending footer mount survives repeated hover and keyboard focus',flush=True)

def smart_header_theme(page):
    header,_=fixture(page)
    height=header.evaluate('e=>e.offsetHeight')
    def expect_solid_surface():
        page.wait_for_function("""()=>{
            const header=document.querySelector('[data-ui-header]');
            const menu=header.querySelector('.ui-dropdown__panel');
            const h=getComputedStyle(header),m=getComputedStyle(menu);
            return h.backgroundImage==='none' && m.backgroundImage==='none' &&
                h.borderBottomStyle==='solid' && h.borderBottomWidth==='1px' &&
                h.borderBottomColor===m.borderTopColor &&
                h.backgroundColor===getComputedStyle(document.documentElement).backgroundColor;
        }""")
    expect_solid_surface()
    def expect(hidden):
        page.wait_for_function("""hidden=>{
            const h=document.querySelector('[data-ui-header]'), r=h.getBoundingClientRect();
            return h.hasAttribute('data-ui-header-hidden')===hidden &&
                (hidden ? Math.abs(r.bottom)<=1 : Math.abs(r.top)<=1);
        }""",arg=hidden)
        assert header.evaluate('e=>e.offsetHeight')==height
    def move(y,hidden=False):
        page.evaluate("""async y=>{scrollTo({top:y,behavior:'instant'});await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)));}""",y)
        assert page.evaluate('scrollY')==y
        expect(hidden)
    for y in (22,30,24,17): move(y)
    move(200,True)
    move(195,True)
    move(199,True)
    move(186)
    move(193)
    move(220,True)
    # A real Tab must reveal the first header control without hiding focus.
    page.keyboard.press('Tab')
    expect(False)
    assert header.evaluate('e=>e.contains(document.activeElement)')
    move(400)
    page.evaluate('document.activeElement.blur()')
    move(500,True)
    # Programmatic focus and the open native disclosure also protect visibility.
    summary=header.locator('[data-ui-header-menu] summary')
    summary.evaluate('e=>e.focus({preventScroll:true})')
    expect(False)
    summary.click()
    assert header.locator('[data-ui-header-menu]').get_attribute('open') is not None
    move(650)
    menu=header.locator('[data-ui-header-menu]')
    # Closing the native disclosure queues toggle; visibility resets its
    # directional reference on that event. Test a new scroll after closure.
    menu.evaluate("""e=>{
        e.__shellCloseObserved=false;
        e.addEventListener('toggle',function closed(){
            if (e.open) return;
            e.__shellCloseObserved=true;
            e.removeEventListener('toggle',closed);
        });
    }""")
    summary.press('Escape')
    assert menu.get_attribute('open') is None
    page.wait_for_function("document.querySelector('[data-ui-header-menu]').__shellCloseObserved === true")
    menu.evaluate('e=>{delete e.__shellCloseObserved;}')
    assert summary.evaluate('e=>e===document.activeElement')
    assert page.evaluate('scrollY')==650
    expect(False)
    page.evaluate('document.activeElement.blur()')
    move(800,True)
    # Replay the observed late-close ordering deterministically. The native
    # close was tested above; an obsolete notification must not reveal again.
    menu.evaluate("e=>e.dispatchEvent(new ToggleEvent('toggle',{oldState:'open',newState:'closed'}))")
    expect(True)
    move(0)
    # Check the actual CSS transition, not a synthetic theme event.
    result=page.evaluate("""()=>{
        const root=document.documentElement, header=document.querySelector('[data-ui-header]');
        const old=getComputedStyle(root).backgroundColor;
        getComputedStyle(header).backgroundColor;
        UI.theme.set('light');
        getComputedStyle(root).backgroundColor;
        getComputedStyle(header).backgroundColor;
        return {old, theme:root.dataset.theme, transitions:[root,header].map(e=>e.getAnimations().some(a=>a.transitionProperty==='background-color'))};
    }""")
    assert result['theme']=='light' and all(result['transitions']),result
    page.wait_for_function("getComputedStyle(document.documentElement).backgroundColor==='rgb(244, 240, 233)'")
    expect_solid_surface()
    page.emulate_media(reduced_motion='reduce')
    page.wait_for_function("getComputedStyle(document.documentElement).transitionDuration.split(',').every(s=>parseFloat(s)===0)")
    move(100)
    page.evaluate("UI.theme.set('dark')")
    assert page.evaluate("getComputedStyle(document.documentElement).backgroundColor")=='rgb(36, 36, 36)'
    print('PASS: Smart Header, stable header height, direction hysteresis, keyboard/menu protection, shared color transitions and reduced motion',flush=True)

def footer_return(browser):
    for width in (320,390,768,1440):
        for report in (False,True):
            page=new_page(browser,viewport={'width':width,'height':740},reduced_motion='reduce')
            header,footer=fixture(page,report=report)
            page.evaluate("window.scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})")
            assert page.locator('[data-ui-floating-top],.ui-floating-top').count()==0
            assert page.locator('a[href="#top"]').count()==int(report)
            if report:
                link=footer.locator('a[href="#top"]')
                page.evaluate("UI.i18n.set('pt-BR');UI.theme.set('light')")
                assert link.is_visible()
                link.focus();page.keyboard.press('Enter');page.wait_for_function('scrollY<=1')
            page.close()
    page=new_page(browser,viewport={'width':390,'height':740},reduced_motion='reduce')
    body=environment(LOCAL).from_string(FIXTURE).render(brand=BRAND,navigation=NAV,report=True)
    body=body.replace('<main>','<main data-ui-scroll-root>').replace('</main>','')+'</main>'
    load_page(page,body,local=LOCAL,css='main{height:400px;overflow:auto}main section{min-height:850px}')
    link=page.locator('[data-ui-footer] a[href="#top"]');link.scroll_into_view_if_needed()
    assert page.locator('main').evaluate('e=>e.scrollTop')>0
    link.click();page.wait_for_function("document.querySelector('main').scrollTop<=1")
    page.close()
    print('PASS: footer-only return at all tested widths; keyboard, locale/theme and internal root',flush=True)


def fallback(page):
    header,footer=fixture(page,scripts=False)
    header.locator('[data-ui-header-menu] summary').click()
    assert header.get_by_role('link',name='Home',exact=True).is_visible()
    assert not header.locator('[data-ui-language-control]').is_visible()
    assert footer.get_by_role('link',name='Privacy Policy').is_visible()
    assert footer.locator('.ui-icon-art__fallback').first.is_visible()
    assert footer.locator('a[href="#methodology"] .ui-icon-art__fallback svg').is_visible()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    print('PASS: readable native links and static footer without JavaScript',flush=True)

if __name__=='__main__':
    with sync_playwright() as pw:
        browser=launch_browser(pw)
        for theme in ['dark','light']:
            page=new_page(browser,viewport={'width':1440,'height':900});desktop(page,theme);page.close()
        for report in [False,True]:
            page=new_page(browser,viewport={'width':360,'height':740});compact(page,report);page.close()
        compact_geometry(browser)
        footer_return(browser)
        for width in (390,1440):
            page=new_page(browser,viewport={'width':width,'height':900});smart_header_theme(page);page.close()
        page=new_page(browser,viewport={'width':1440,'height':900});menu_animation(page);page.close()
        page=new_page(browser,viewport={'width':1440,'height':900});animations(page);page.close()
        page=new_page(browser,viewport={'width':1440,'height':900},reduced_motion='reduce');pending_animations(page);page.close()
        page=new_page(browser,viewport={'width':360,'height':740},java_script_enabled=False);fallback(page);page.close()
        close_browser(browser)

"""Responsibility: Test canonical navigation behavior.
Boundaries: No production navigation implementation or visual preview.
"""

from playwright.sync_api import sync_playwright

from support import ENV, load_page, launch_browser, new_page, close_browser, wait_visual
FIXTURE = '''{% import 'components/web/navigation.html' as n %}
<nav data-ui-scroll-nav style="position:sticky;top:0;z-index:3;display:flex;gap:20px;background:var(--ui-color-bg)">{{ n.nav_link('Home','#home',true) }}{{ n.nav_link('Projects','#projects') }}{{ n.nav_link('Contact','#contact') }}</nav>
<div id="diagonal">{{ n.diagonal('View Project','#projects') }}</div>
<div id="filters" data-ui-filter="example" style="display:flex;gap:20px">{{ n.filter_button('All','all',true) }}{{ n.filter_button('Selected','selected') }}</div>
<div id="github">{% call n.disclosure('GitHub') %}{{ n.menu_link('Portfolio','#projects') }}{{ n.menu_link('Knowledge Base','#contact') }}{% endcall %}</div>
<div id="areas">{% call n.disclosure(message('shared.catalog.areas'),'area') %}{{ n.area_option(message('shared.catalog.areas'),'all',true) }}{{ n.area_option('Data Analytics','analytics') }}{% endcall %}</div>
<div id="back">{{ n.return_link('← Back to Portfolio','#projects') }}</div>
<div id="top">{{ n.return_link('Back to Top ↑','#home',true) }}</div>
<section data-ui-section id="home">Home</section><section data-ui-section id="projects">Projects</section><section data-ui-section id="contact">Contact</section>'''


def load(page, theme='dark', lottie=False):
    load_page(page, ENV.from_string(FIXTURE).render(), theme, lottie=lottie, css='section{height:850px}#diagonal,#filters,#github,#areas,#back,#top{padding:12px 20px}')


def translate(locator):
    return locator.evaluate('(e)=>{const m=new DOMMatrix(getComputedStyle(e).transform);return [m.m41,m.m42]}')


def test(page, theme):
    load(page, theme)
    link = page.locator('#diagonal a')
    link.hover()
    wait_visual(link, "matrix(e.querySelector('.ui-link__move')).m41 === 8 && matrix(e.querySelector('.ui-link__move')).m42 === 0 && matrix(e.querySelector('.ui-link__arrow')).m41 === 3 && matrix(e.querySelector('.ui-link__arrow')).m42 === -3 && style(e,'::after').transform === 'matrix(1, 0, 0, 1, 0, 0)'")
    assert translate(link.locator('.ui-link__move')) == [8, 0]
    assert translate(link.locator('.ui-link__arrow')) == [3, -3]
    assert link.evaluate("e=>getComputedStyle(e,'::after').transform") == 'matrix(1, 0, 0, 1, 0, 0)'
    nav = page.get_by_role('link', name='Projects', exact=True)
    width = nav.bounding_box()['width']
    nav.hover()
    wait_visual(nav, "style(e.querySelector('.ui-link__semibold')).opacity === '1'")
    assert abs(nav.bounding_box()['width'] - width) < .1
    assert nav.locator('.ui-link__semibold').evaluate('e=>getComputedStyle(e).opacity') == '1'
    page.evaluate("document.addEventListener('ui:filterchange', e=>window.lastFilter=e.detail)")
    page.get_by_role('button', name='Selected').click()
    assert page.get_by_role('button', name='Selected').get_attribute('aria-pressed') == 'true'
    assert page.get_by_role('button', name='All', exact=True).get_attribute('aria-pressed') == 'false'
    assert page.evaluate('window.lastFilter') == {'name': 'example', 'value': 'selected'}
    github = page.locator('#github details')
    github.locator('summary').click()
    assert github.get_attribute('open') is not None
    menu_link = github.get_by_role('link', name='Portfolio', exact=True)
    menu_link.hover()
    wait_visual(menu_link, "matrix(e.querySelector('.ui-link__move')).m41 === 8 && matrix(e.querySelector('.ui-link__move')).m42 === 0 && matrix(e.querySelector('.ui-link__arrow')).m41 === 3 && matrix(e.querySelector('.ui-link__arrow')).m42 === -3")
    assert translate(menu_link.locator('.ui-link__move')) == [8, 0]
    assert translate(menu_link.locator('.ui-link__arrow')) == [3, -3]
    menu_link.focus(); page.keyboard.press('Escape')
    assert github.get_attribute('open') is None
    assert github.locator('summary').evaluate('e=>e===document.activeElement')
    areas = page.locator('#areas details')
    areas.locator('summary').click(); areas.get_by_role('button', name='Data Analytics').click()
    assert areas.get_attribute('open') is None
    assert areas.get_attribute('data-ui-filtered') == 'true'
    assert areas.locator('summary .ui-link__regular').inner_text() == 'Data Analytics'
    assert page.evaluate('window.lastFilter') == {'name': 'area', 'value': 'analytics'}
    areas.locator('summary').click(); page.locator('#back').click(position={'x': 500,'y': 5})
    assert areas.get_attribute('open') is None
    # Both links share the same directional underline and accent, independent of text axis.
    def rule(link):
        return link.evaluate("e=>{const r=getComputedStyle(e,'::after');return [new DOMMatrix(r.transform).m11,r.backgroundColor,getComputedStyle(e.querySelector('.ui-return__next')).color,r.transformOrigin,r.transitionDuration]}")
    for selector,axis in (('#back a',0),('#top a',1)):
        link=page.locator(selector)
        page.locator('#back').hover(position={'x':500,'y':5})
        wait_visual(link, "Math.abs(new DOMMatrix(style(e,'::after').transform).m11) < .01 && style(e,'::after').backgroundColor === style(e.querySelector('.ui-return__next')).color")
        idle=rule(link); assert abs(idle[0])<.01 and idle[1]==idle[2],idle
        link.hover()
        wait_visual(link, "Math.abs(new DOMMatrix(style(e,'::after').transform).m11 - 1) < .01 && style(e,'::after').backgroundColor === style(e.querySelector('.ui-return__next')).color && matrix(e.querySelector('.ui-return__next')).m41 === 0 && matrix(e.querySelector('.ui-return__next')).m42 === 0")
        active=rule(link); assert abs(active[0]-1)<.01 and active[1]==active[2],active
        assert translate(link.locator('.ui-return__current'))[axis]<0
        assert translate(link.locator('.ui-return__next'))==[0,0]
        assert idle[3]!=active[3] and idle[4]==active[4],(idle,active)
        page.locator('#back').hover(position={'x':500,'y':5})
        wait_visual(link, "Math.abs(new DOMMatrix(style(e,'::after').transform).m11) < .01 && style(e,'::after').backgroundColor === style(e.querySelector('.ui-return__next')).color")
        final=rule(link); assert abs(final[0])<.01 and final[1]==final[2] and final[3]==idle[3],final
    page.evaluate("document.getElementById('projects').scrollIntoView({block:'start',behavior:'instant'})")
    assert page.locator('#projects').evaluate("e=>Math.abs(e.getBoundingClientRect().top)<=1 && getComputedStyle(e).scrollMarginTop==='0px'")
    page.wait_for_function("document.querySelector('nav a[href=\"#projects\"]').getAttribute('aria-current')==='location'")
    page.evaluate("window.scrollTo(0, document.documentElement.scrollHeight)")
    page.wait_for_function("document.querySelector('nav a[href=\"#contact\"]').getAttribute('aria-current')==='location'")
    print(f'PASS: {theme} links, arrow, underline, stable nav, filters, dropdowns, return links, scroll state')


def test_footer_dominance(page):
    body = '<nav data-ui-scroll-nav><a href="#first" aria-current="location">First</a><a href="#last">Last</a></nav><section id="first" data-ui-section>First</section><section id="last" data-ui-section>Last</section><footer data-ui-footer>Footer</footer>'
    load_page(page,body,css='nav{position:sticky;top:0;height:70px;background:var(--ui-color-bg)}section{height:1000px}footer{height:600px}')
    page.evaluate("document.documentElement.removeAttribute('data-ui-smooth-scroll')")
    def scroll_to_visible(fraction):
        page.evaluate("fraction=>{const footer=document.querySelector('[data-ui-footer]');const top=footer.getBoundingClientRect().top+scrollY;window.scrollTo({top:top-innerHeight+innerHeight*fraction,behavior:'instant'})}",fraction)
    def expect(href):
        page.wait_for_function("href=>{const active=[...document.querySelectorAll('[data-ui-scroll-nav] a[aria-current]')];return href===null?active.length===0:active.length===1&&active[0].getAttribute('href')===href}",arg=href)
    for width,height in ((1000,700),(390,844)):
        page.set_viewport_size({'width':width,'height':height})
        scroll_to_visible(.25);expect('#last')
        scroll_to_visible(.50);expect('#last')
        scroll_to_visible(.75);expect(None)
        page.evaluate("window.scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})");expect(None)
        scroll_to_visible(.25);expect('#last')
        page.evaluate("window.scrollTo({top:0,behavior:'instant'})");expect('#first')
    # Reaching the page bottom is not sufficient to clear selection if the footer is short.
    page.evaluate("document.querySelector('[data-ui-footer]').style.height='150px';window.scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})");expect('#last')
    print('PASS: strict footer majority, full viewport, short footer, desktop/mobile, reverse scroll and top recovery')


def test_geometry(page):
    body = '''<nav data-ui-scroll-nav><a href="#one">One</a><a href="#two">Two</a><a href="#three">Three</a></nav><section id="one"><p data-i18n-text="content.geometry">Short</p></section><section id="two">Two</section><section id="three">Three</section>'''
    local={'en':{'content.geometry':'Short'},'pt-BR':{'content.geometry':' '.join(['Uma descrição longa']*300)}}
    load_page(page,body,local=local,css='nav{height:40px}section{min-height:850px}p{margin:0;width:260px}html{overflow-anchor:none}')
    page.evaluate("window.scrollTo(0,document.getElementById('two').offsetTop+10)")
    page.wait_for_function("document.querySelector('nav a:nth-child(2)').getAttribute('aria-current')==='location'")
    before=page.evaluate('scrollY')
    page.evaluate("UI.i18n.set('pt-BR')")
    page.wait_for_function("document.querySelector('nav a:nth-child(1)').getAttribute('aria-current')==='location'")
    assert page.evaluate('scrollY')==before
    page.evaluate("document.querySelector('#one p').style.display='none'")
    page.wait_for_function("document.querySelector('nav a:nth-child(2)').getAttribute('aria-current')==='location'")
    assert page.evaluate('scrollY')==before
    print('PASS: active section after locale and layout changes without scrolling')


def test_check_adapter(page):
    requests=[]
    page.on('request',lambda request:requests.append(request.url))
    load(page,lottie=True)
    page.wait_for_function("document.querySelectorAll('[data-ui-check-player][data-ui-lottie-ready]').length===2",timeout=15000)
    assert page.locator('[data-ui-check-player] svg').count()==2
    assert page.evaluate("window.lottie.version") == '5.12.2'
    page.evaluate('''() => {window.checkCalls=[]; window.checkSpeeds=[]; for(const host of document.querySelectorAll('[data-ui-check-player]')) {const p=UI.assets.get(host); const play=p.playSegments.bind(p);p.playSegments=(s,force)=>{checkCalls.push(s);checkSpeeds.push([s,p.playSpeed,p.frameRate]);return play(s,force);};}}''')
    area = page.locator('#areas details');area.locator('summary').click(); area.get_by_role('button',name='Data Analytics').click()
    assert area.get_attribute('open') is not None
    page.wait_for_function("!document.querySelector('#areas details').open")
    segments = page.evaluate('checkCalls')
    assert [0,44] in segments and [85,119] in segments
    assert all(abs(speed-(end-start)/rate/1.5)<0.001 for (start,end),speed,rate in page.evaluate("checkSpeeds"))
    page.evaluate("UI.theme.set('light')")
    page.wait_for_function("document.querySelectorAll('[data-ui-check-player][data-ui-lottie-ready]').length===2")
    # Closed details hides the panel: Chromium innerText can be empty even with intact DOM labels.
    assert area.get_attribute('open') is None
    assert area.get_attribute('data-ui-value') == 'analytics'
    selected = area.locator('button[aria-pressed=true]')
    assert selected.count() == 1
    assert selected.get_attribute('data-ui-filter-value') == 'analytics'
    assert selected.locator('[data-ui-label]').all_text_contents() == ['Data Analytics', 'Data Analytics']
    assert area.locator('summary [data-ui-label]').all_text_contents() == ['Data Analytics', 'Data Analytics']
    assert area.locator('summary .ui-link__regular').inner_text() == 'Data Analytics'
    assert area.locator('button[data-ui-filter-value="all"]').get_attribute('aria-pressed') == 'false'
    assert page.evaluate('''() => {const h=document.querySelector('#areas [aria-pressed="true"] [data-ui-check-player]');return Math.abs(UI.assets.get(h).currentFrame-44)<1;}''')
    assert sum(url.endswith('/vendor/lottie/lottie.min.js') for url in requests)==1
    assert sum(url.endswith('/animations/lottie_checkbox_v1_orange.json') for url in requests)==1
    print('PASS: real Lottie SVG, cached source/player, segments, delayed closing and theme reload with selection preserved')


def test_localized_link_destinations(page):
    load_page(page, '<a id="localized" href="/safe" data-ui-href-en="/english" data-ui-href-pt-br="https://example.org/portuguese">Localized</a>')
    link = page.locator('#localized')
    page.evaluate("UI.i18n.set('en')")
    assert link.evaluate('e => e.href') == page.evaluate("new URL('/english', document.baseURI).href")
    assert link.get_attribute('target') is None
    page.evaluate("UI.i18n.set('pt-BR')")
    assert link.evaluate('e => e.href') == 'https://example.org/portuguese'
    assert link.get_attribute('target') == '_blank' and link.get_attribute('rel') == 'noopener noreferrer'
    for unsafe in ('javascript:alert(1)', 'data:text/html,unsafe', '//example.org/unsafe', 'https://user:pass@example.org/'):
        page.evaluate("value => { const a=document.querySelector('#localized'); a.setAttribute('data-ui-href-pt-br', value); document.dispatchEvent(new Event('ui:languagechange')); }", unsafe)
        assert link.evaluate('e => e.href') == 'https://example.org/portuguese'
    page.evaluate("UI.i18n.set('en')")
    assert link.get_attribute('target') is None and link.get_attribute('rel') is None
    print('PASS: localized links accept validated destinations and reject unsafe URL changes')


if __name__ == '__main__':
    with sync_playwright() as pw:

        browser = launch_browser(pw)

        page = new_page(browser, viewport={'width': 1000, 'height': 700})
        page.set_default_timeout(5000)

        test(page, 'dark'); page.close()
        page = new_page(browser); test_localized_link_destinations(page); page.close()
        page = new_page(browser, viewport={'width':1000,'height':700})
        test(page, 'light'); page.close()
        page = new_page(browser, viewport={'width':1000,'height':700})
        test_check_adapter(page); page.close()
        page = new_page(browser, viewport={'width':1000,'height':700})
        test_geometry(page); page.close()
        page = new_page(browser, viewport={'width':1000,'height':700})
        test_footer_dominance(page); page.close()
        page = new_page(browser, viewport={'width':390,'height':844}, reduced_motion='reduce')

        load(page)
        link=page.locator('#diagonal a');link.hover()
        assert translate(link.locator('.ui-link__move')) == [0,0]
        assert translate(link.locator('.ui-link__arrow')) == [0,0]
        page.locator('#areas summary').click()
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.locator('#areas button').last.click()
        assert page.locator('#areas details').get_attribute('open') is None
        print('PASS: mobile width and reduced motion')
        page = new_page(browser, java_script_enabled=False)
        load(page);page.locator('#github summary').click()
        assert page.locator('#github details').get_attribute('open') is not None
        assert page.locator('#github').get_by_role('link',name='Portfolio').is_visible()
        print('PASS: native disclosure without JavaScript')

        close_browser(browser)

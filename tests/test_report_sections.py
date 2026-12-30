"""Responsibility: Test reusable search, localization and independent disclosure state.
Boundaries: No consumer report generation or publication.
"""
from playwright.sync_api import sync_playwright
from support import environment, load_page, launch_browser, new_page, close_browser

def shared_search_checks():
    local={'en':{'content.search':'Search notes','content.close':'Close notes search','content.placeholder':'Note title'},'pt-BR':{'content.search':'Buscar notas','content.close':'Fechar busca de notas','content.placeholder':'Título da nota'}}
    image={'src':'/assets/badges/licenses/mit.svg','label':'Example','alt':'Example','caption':'Example'}
    html=environment(local).from_string("{% import 'components/web/disclosure.html' as d %}{% import 'components/web/analytical.html' as a %}{% import 'components/web/badges.html' as b %}{{ d.search_control('notes',message('content.search'),message('content.close'),message('content.placeholder')) }}{{ a.image_figure(image) }}{{ b.badges([image]) }}").render(image=image)
    with sync_playwright() as pw:
        browser=launch_browser(pw)
        try:
            page=new_page(browser,locale='pt-BR',reduced_motion='reduce');load_page(page,html,local=local,lottie=True)
            page.evaluate("window.queries=[];document.addEventListener('ui:searchchange',e=>queries.push(e.detail.query))")
            toggle=page.locator('[data-ui-search-toggle]');query=page.locator('[data-ui-search-query]')
            assert toggle.get_attribute('aria-label')=='Buscar notas'
            toggle.click();assert query.evaluate('e=>e===document.activeElement')
            query.fill('ação');assert page.evaluate('queries.at(-1)')=='ação'
            assert page.evaluate("UI.disclosure.matches('Acao em notas','ação')")
            assert page.locator('img').count()==2
            assert page.locator('img:not(.ui-badges img)').count()==1
            assert page.locator('.ui-badges img').count()==1
            assert page.locator('img:not(.ui-badges img)').evaluate_all("els=>els.every(e=>e.getAttribute('src')==='/assets/badges/licenses/mit.svg')")
            assert page.locator('.ui-badges img').get_attribute('src')=='/assets/badges/licenses/mit.svg'
            page.evaluate("UI.i18n.set('en')");assert query.input_value()=='ação' and toggle.get_attribute('aria-label')=='Close notes search' and query.get_attribute('placeholder')=='Note title'
            assert page.locator('img').evaluate_all("els=>els.every(e=>e.getAttribute('src')==='/assets/badges/licenses/mit.svg')")
            query.press('Escape');assert not query.is_visible() and query.input_value()=='' and page.evaluate('queries.at(-1)')=='' and toggle.evaluate('e=>e===document.activeElement')
            assert not page.locator('[data-ui-artifact-explorer]').count()
            page.close()
        finally: close_browser(browser)
    print('PASS: independent reusable search control, bilingual labels, focus, query event and fixed image sources',flush=True)

def persistent_editorial_search_checks():
    local={'en':{'content.search':'Search notes','content.close':'Close notes search','content.placeholder':'Note title'},'pt-BR':{'content.search':'Buscar notas','content.close':'Fechar busca de notas','content.placeholder':'Título da nota'}}
    html=environment(local).from_string("{% import 'components/web/disclosure.html' as d %}{{ d.search_control('notes',message('content.search'),message('content.close'),message('content.placeholder'),editorial=true,persistent='(max-width:650px)') }}").render()
    with sync_playwright() as pw:
        browser=launch_browser(pw)
        try:
            page=new_page(browser,viewport={'width':390,'height':844},locale='pt-BR',reduced_motion='reduce')
            load_page(page,html,local=local,lottie=True)
            control=page.locator('[data-ui-search-control]')
            toggle=control.locator('[data-ui-search-toggle]')
            query=control.locator('[data-ui-search-query]')
            assert control.get_attribute('data-ui-search-direct') is not None
            assert query.is_visible() and not toggle.is_visible()
            query.fill('ação');query.press('Escape')
            assert query.is_visible() and query.input_value()==''
            page.set_viewport_size({'width':1000,'height':844})
            page.wait_for_function("!document.querySelector('[data-ui-search-control]').hasAttribute('data-ui-search-direct')")
            assert toggle.is_visible() and not query.is_visible()
            toggle.click();assert query.is_visible()
            page.close()
        finally: close_browser(browser)
    print('PASS: persistent editorial search independent of catalogue wrapper',flush=True)

def disclosure_timing(page):
    local={'en':{'content.row':'Panel','content.search':'Search','content.close':'Close','content.placeholder':'Query'},
           'pt-BR':{'content.row':'Painel','content.search':'Busca','content.close':'Fechar','content.placeholder':'Consulta'}}
    html=environment(local).from_string("""{% import 'components/web/disclosure.html' as d %}
    <div data-ui-disclosure-required>{% for n in range(3) %}
    {% call d.indexed_item(n+1,message('content.row'),opened=loop.first,group='timing',required_selection=true,color_token='--ui-color-accent',inactive_color_token='--ui-color-text') %}<p>Content</p>{% endcall %}
    {% endfor %}</div>
    {{ d.search_control('timing-search',message('content.search'),message('content.close'),message('content.placeholder')) }}""").render()
    load_page(page,html,local=local,lottie=True)
    page.wait_for_function("document.querySelectorAll('[data-ui-toggle-player][data-ui-lottie-ready]').length===4",timeout=15000)
    page.evaluate("""() => {
        window.timingPlayers=[...document.querySelectorAll('[data-ui-toggle-player]')].map(h=>UI.assets.get(h));
        window.timingEnd=p=>Math.ceil(p.totalFrames)-1;
    }""")
    rows=page.locator('.ui-indexed-item')
    assert rows.first.locator('.ui-indexed-item__body').evaluate("e=>getComputedStyle(e).transitionDuration")=='1.5s, 1.5s'
    rows.nth(1).locator('summary').click()
    page.wait_for_function("""() => {
        const [a,b]=timingPlayers;
        return a.currentFrame<timingEnd(a)*.85 && a.currentFrame>0 &&
               b.currentFrame>timingEnd(b)*.3 && b.currentFrame<timingEnd(b)*.75;
    }""")
    # Interrupt the opening row and change theme: the same player must reverse in place.
    page.evaluate("""() => {
        const outgoing=timingPlayers[1], stop=outgoing.goToAndStop.bind(outgoing);
        window.interruptedFrame=outgoing.currentFrame;
        window.outgoingStops=[];
        outgoing.goToAndStop=(...args)=>{outgoingStops.push(args);return stop(...args);};
        document.querySelectorAll('.ui-indexed-item > summary')[2].click();
        UI.theme.set('light');
    }""")
    page.wait_for_function("""() => {
        const [,b,c]=timingPlayers;
        return b.playDirection===-1 && b.currentFrame<interruptedFrame &&
               b.currentFrame>0 && c.currentFrame>0;
    }""")
    assert page.evaluate("outgoingStops.length===0")
    assert page.evaluate("""() => timingPlayers.every((p,i)=>p===UI.assets.get(document.querySelectorAll('[data-ui-toggle-player]')[i]))""")
    assert page.evaluate("""() => timingPlayers.slice(0,3).every(p=>Math.abs(p.playSpeed-timingEnd(p)/p.frameRate/1.5)<.001)""")
    page.wait_for_function("timingPlayers[0].currentFrame<1 && timingPlayers[1].currentFrame<1 && timingPlayers[2].currentFrame>=timingEnd(timingPlayers[2])-1")
    assert rows.nth(2).get_attribute('open') is not None and page.locator('.ui-indexed-item[open]').count()==1
    page.locator('[data-ui-search-toggle]').click()
    page.wait_for_function("timingPlayers[3].currentFrame>0 && timingPlayers[3].currentFrame<timingEnd(timingPlayers[3])")
    assert page.evaluate("Math.abs(timingPlayers[3].playSpeed-timingEnd(timingPlayers[3])/timingPlayers[3].frameRate/1.5)<.001")
    page.emulate_media(reduced_motion='reduce')
    page.wait_for_function("timingPlayers[3].currentFrame>=timingEnd(timingPlayers[3])-1")
    assert rows.first.locator('.ui-indexed-item__body').evaluate("e=>getComputedStyle(e).transitionDuration")=='0s'
    print('PASS: shared 1500ms disclosure/search timing, reversal, theme continuity and reduced motion',flush=True)


if __name__=='__main__':
    shared_search_checks();persistent_editorial_search_checks()
    with sync_playwright() as pw:
        browser=launch_browser(pw)
        try:
            page=new_page(browser,viewport={'width':1000,'height':900})
            disclosure_timing(page)
            page.close()
        finally: close_browser(browser)

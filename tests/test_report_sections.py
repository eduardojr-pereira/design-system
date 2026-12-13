"""Responsibility: Test reusable search, localization and independent disclosure state.
Boundaries: No consumer report generation or publication.
"""
from playwright.sync_api import sync_playwright
from support import environment, load_page, launch_browser, new_page, close_browser

def shared_search_checks():
    local={'en':{'content.search':'Search notes','content.close':'Close notes search','content.placeholder':'Note title'},'pt-BR':{'content.search':'Buscar notas','content.close':'Fechar busca de notas','content.placeholder':'Título da nota'}}
    image={'src':'/assets/badges/licenses/mit.svg','label':'Example','alt':'Example','caption':'Example'}
    html=environment(local).from_string("{% import 'components/web/disclosure.html' as d %}{% import 'components/web/analytical.html' as a %}{% import 'components/web/interactive.html' as i %}{% import 'components/web/badges.html' as b %}{{ d.search_control('notes',message('content.search'),message('content.close'),message('content.placeholder')) }}{{ a.image_figure(image) }}{{ i.evidence([image]) }}{{ b.badges([image]) }}").render(image=image)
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
            assert page.locator('img').count()==3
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

if __name__=='__main__':
    shared_search_checks();persistent_editorial_search_checks()

"""Responsibility: Verify motion first paint, directional triggers, visibility and fallbacks.
Boundaries: No production animation implementation or integrated visual acceptance.
"""
from support import load_page, launch_browser, new_page, close_browser
from playwright.sync_api import sync_playwright
fixture='''<section id="hero" data-motion="reveal-left" data-scroll-trigger="load" style="--ui-motion-distance:100vw;--ui-motion-opacity:.15;--ui-motion-duration:1650ms;--ui-motion-delay:50ms">Hero</section><script>window.initialOpacity=getComputedStyle(document.querySelector('#hero')).opacity;</script><div class="spacer"></div><section id="once" data-motion="reveal-up" data-scroll-trigger="once">Once</section><div class="spacer"></div><section id="repeat" data-ui-plotly-container data-motion="reveal-up" data-scroll-trigger="repeat"><div id="graph">Repeat</div></section><div class="spacer"></div><section id="focus" data-motion="fade" data-scroll-trigger="once"><button>Focus</button></section><div class="spacer"></div>'''
def load(page):
    load_page(page, fixture, css='body{margin:0}section{height:120px}.spacer{height:1200px}')

if __name__ == '__main__':
    with sync_playwright() as pw:

        browser=launch_browser(pw)
        page=new_page(browser, viewport={'width':1000,'height':700})

        load(page);assert page.evaluate('window.initialOpacity')=='0.15',page.evaluate('window.initialOpacity')
        page.wait_for_function("document.querySelector('#hero').dataset.uiMotionState === 'visible'")
        assert page.locator('#once').evaluate('(e)=>getComputedStyle(e).opacity')=='0'
        page.locator('#once').scroll_into_view_if_needed();page.wait_for_function("document.querySelector('#once').dataset.uiMotionState === 'visible'")
        page.locator('#repeat').scroll_into_view_if_needed();page.wait_for_function("document.querySelector('#repeat').dataset.uiMotionState === 'visible'")
        page.evaluate('window.scrollTo(0,0)');page.wait_for_function("!document.querySelector('#repeat').hasAttribute('data-ui-motion-state')")
        assert page.locator('#once').get_attribute('data-ui-motion-state')=='visible'
        page.locator('#repeat').scroll_into_view_if_needed();page.wait_for_function("document.querySelector('#repeat').dataset.uiMotionState === 'visible'")
        page.evaluate("window.graphIdentity = document.querySelector('#graph')")
        assert page.evaluate("typeof UI.motion.replay === 'undefined'")
        page.evaluate("UI.i18n.set(UI.i18n.current()==='en'?'pt-BR':'en')")
        assert page.locator('#hero').get_attribute('data-ui-motion-state')=='visible'
        assert page.locator('#repeat').get_attribute('data-ui-motion-state')=='entering'
        page.evaluate("UI.i18n.set(UI.i18n.current()==='en'?'pt-BR':'en')")
        assert page.locator('#repeat').get_attribute('data-ui-motion-state')=='entering'
        page.wait_for_function("document.querySelector('#repeat').dataset.uiMotionState==='visible'")
        page.evaluate("UI.theme.set(UI.theme.current()==='dark'?'light':'dark')")
        assert page.locator('#repeat').get_attribute('data-ui-motion-state')=='visible'
        # Real partial exit cannot rearm; full exit and upward reentry must reverse.
        top=page.locator('#repeat').evaluate('e=>e.getBoundingClientRect().top+scrollY')
        page.evaluate('y=>scrollTo({top:y+60,behavior:"instant"})',top)
        page.wait_for_timeout(300)
        assert page.locator('#repeat').get_attribute('data-ui-motion-state')=='visible'
        page.evaluate('y=>scrollTo({top:y+180,behavior:"instant"})',top)
        page.wait_for_function("!document.querySelector('#repeat').hasAttribute('data-ui-motion-state')")
        page.evaluate('y=>scrollTo({top:y+60,behavior:"instant"})',top)
        page.wait_for_function("document.querySelector('#repeat').hasAttribute('data-ui-motion-reverse')")
        page.wait_for_function("document.querySelector('#repeat').dataset.uiMotionState==='visible'")
        assert page.evaluate("document.querySelector('#graph')===window.graphIdentity")
        page.locator('#focus button').focus();assert page.locator('#focus').get_attribute('data-ui-motion-state')=='visible'
        page.emulate_media(reduced_motion='reduce');page.wait_for_function("!document.documentElement.hasAttribute('data-ui-motion')")
        assert page.locator('#repeat').evaluate('(e)=>getComputedStyle(e).opacity')=='1'
        # Visibility must remain current even when the entry observer is stopped.
        page.evaluate("() => { window.visibilitySamples=[]; window.unsubscribeVisibility=UI.motion.observeVisibility(document.querySelector('#hero'), value=>window.visibilitySamples.push(value)); }")
        page.evaluate('window.scrollTo(0,0)')
        page.wait_for_function('window.visibilitySamples.at(-1)===true')
        page.evaluate('window.scrollTo(0,document.documentElement.scrollHeight)')
        page.wait_for_function('window.visibilitySamples.at(-1)===false')
        page.evaluate('window.unsubscribeVisibility(); window.visibilityCount=window.visibilitySamples.length; window.scrollTo(0,0)')
        page.wait_for_timeout(150)
        assert page.evaluate('window.visibilitySamples.length===window.visibilityCount')

        print('PASS: initial style, load, scroll once, repeat/reentry, partial exit, direction, visible locale replay, theme stability, focus, runtime reduced motion')
        page.evaluate('window.scrollTo(0,0)')
        page.emulate_media(reduced_motion='no-preference')
        page.wait_for_function("document.documentElement.dataset.uiMotion==='active'")
        # Offscreen content already shown must not disappear merely on preference change.
        page.wait_for_timeout(100)
        assert page.locator('#repeat').get_attribute('data-ui-motion-state')=='visible'
        assert page.locator('#once').get_attribute('data-ui-motion-state')=='visible'
        page.locator('#repeat').scroll_into_view_if_needed()
        page.wait_for_timeout(100)
        page.evaluate('window.scrollTo(0,0)')
        page.wait_for_function("!document.querySelector('#repeat').hasAttribute('data-ui-motion-state')")
        page.locator('#repeat').scroll_into_view_if_needed()
        page.wait_for_function("document.querySelector('#repeat').dataset.uiMotionState==='visible'")
        assert page.locator('#hero').get_attribute('data-ui-motion-state')=='visible'
        print('PASS: resume motion without hiding previous content and repeat')
        page=new_page(browser, reduced_motion='reduce');load(page);assert page.evaluate('window.initialOpacity')=='1';assert page.locator('#once').evaluate('(e)=>getComputedStyle(e).opacity')=='1';print('PASS: reduced motion on load')
        page=new_page(browser, java_script_enabled=False);load(page);assert page.locator('#hero').evaluate('(e)=>getComputedStyle(e).opacity')=='1';assert page.locator('#once').evaluate('(e)=>getComputedStyle(e).opacity')=='1';print('PASS: without JavaScript')
        page=new_page(browser);page.add_init_script('delete window.IntersectionObserver');load(page);assert page.evaluate('window.initialOpacity')=='1';assert page.locator('#once').evaluate('(e)=>getComputedStyle(e).opacity')=='1';print('PASS: without IntersectionObserver')
        close_browser(browser)

"""Responsibility: Verify motion first paint, directional triggers, visibility and fallbacks.
Boundaries: No production animation implementation or integrated visual acceptance.
"""
from contextlib import ExitStack, contextmanager
from traceback import format_exception

from support import ENV, load_page, launch_browser, new_page, close_browser
from playwright.sync_api import sync_playwright


@contextmanager
def managed(resource, close):
    """Keep the scenario failure primary if cleanup also fails."""
    try:
        yield resource
    except BaseException as failure:
        try:
            close(resource)
        except BaseException as cleanup:
            detail = ''.join(format_exception(cleanup, chain=False))
            failure.add_note(f"Fixture cleanup also failed: {detail}")
        raise
    else:
        close(resource)


def motion_page(browser, **options):
    return managed(new_page(browser, **options), lambda page: page.close())


fixture='''<section id="hero" data-motion="reveal-left" data-scroll-trigger="load" style="--ui-motion-distance:100vw;--ui-motion-opacity:.15;--ui-motion-duration:1650ms;--ui-motion-delay:50ms">Hero</section><script>window.initialOpacity=getComputedStyle(document.querySelector('#hero')).opacity;</script><div class="spacer"></div><section id="once" data-motion="reveal-up" data-scroll-trigger="once">Once</section><div class="spacer"></div><section id="repeat" data-ui-plotly-container data-motion="reveal-up" data-scroll-trigger="repeat"><div id="graph">Repeat</div></section><div class="spacer"></div><section id="focus" data-motion="fade" data-scroll-trigger="once"><button>Focus</button></section><div class="spacer"></div>'''
def load(page):
    load_page(page, fixture, css='body{margin:0}section{height:120px}.spacer{height:1200px}')


def pointer_activation(browser):
    # Native pointer hit testing during actual locale-triggered entry, not a JS click.
    body = '''<section id="pointer-motion" data-motion="reveal-up" data-scroll-trigger="repeat" data-motion-order="2"><details class="ui-dropdown" data-ui-dropdown><summary>Mode</summary><div class="ui-dropdown__panel"><button type="button">Choice</button></div></details></section>'''
    for width,touch in ((1100,False),(390,True)):
        with motion_page(browser,viewport={'width':width,'height':780},has_touch=touch) as page:
            load_page(page,body,css='body{margin:0;padding:120px 30px} #pointer-motion{width:260px;height:180px} summary{width:160px;height:25px;cursor:pointer}')
            wrapper=page.locator('#pointer-motion');menu=wrapper.locator('details');summary=menu.locator('summary')
            page.wait_for_function("document.querySelector('#pointer-motion').dataset.uiMotionState==='visible'")
            # Initiate real locale replay with a free focus path.
            page.evaluate("UI.i18n.set(UI.i18n.current()==='en'?'pt-BR':'en')")
            assert wrapper.get_attribute('data-ui-motion-state')=='entering'
            box=summary.bounding_box();assert box and box['height']>0
            x,y=box['x']+40,box['y']+box['height']/2
            if touch:
                page.touchscreen.tap(x,y)
            else:
                page.mouse.move(x,y);page.mouse.down()
                assert wrapper.get_attribute('data-ui-motion-pointer-held') is not None
                down=summary.bounding_box();assert abs(down['y']-box['y'])<=2,(box,down)
                page.mouse.up()
            page.wait_for_function("document.querySelector('#pointer-motion details').open")
            assert wrapper.get_attribute('data-ui-motion-pointer-held') is None
            assert wrapper.get_attribute('data-ui-motion-state')=='visible'
            page.keyboard.press('Escape')
            page.wait_for_function("!document.querySelector('#pointer-motion details').open")
            summary.blur();page.evaluate("UI.i18n.set(UI.i18n.current()==='en'?'pt-BR':'en')")
            summary.focus();assert wrapper.get_attribute('data-ui-motion-state')=='visible'
            page.keyboard.press('Enter');assert menu.evaluate('e=>e.open')
        print('PASS: native pointer activation during locale replay, cleanup and keyboard focus',width,'touch' if touch else 'mouse',flush=True)

def disclosure_contract(browser):
    body=ENV.from_string("""{% import 'components/web/disclosure.html' as d %}
    <section>{% call d.indexed_item(1,'First',true,'a') %}<p>One</p>{% endcall %}</section>
    <section>{% call d.indexed_item(2,'Second',false,'b') %}<p>Two</p>{% endcall %}</section>
    <div data-ui-disclosure-required>
      {% for label in ['Choice', 'Alternative'] %}
        {% call d.indexed_item(loop.index,label,opened=loop.first,group='special',required_selection=true) %}<p>{{ label }}</p>{% endcall %}
      {% endfor %}
    </div>""").render()
    for touch,scripts in ((False,True),(True,True),(False,False)):
        with motion_page(browser,viewport={'width':390 if touch else 950,'height':800},has_touch=touch,reduced_motion='reduce',java_script_enabled=scripts) as page:
            load_page(page,body,scripts=scripts)
            content=page.locator('details[name="ui-content-disclosure"]'); special=page.locator('details[name="special"]')
            assert content.count()==2 and page.locator('details[name="ui-content-disclosure"][open]').count()==0
            for i,expected in ((0,1),(1,1),(1,0)):
                summary=content.nth(i).locator('summary')
                if touch: summary.tap()
                else: summary.focus();page.keyboard.press('Enter')
                assert page.locator('details[name="ui-content-disclosure"][open]').count()==expected
                assert special.first.evaluate('e=>e.open')
            assert page.locator('details[name="ui-content-disclosure"][open]').count()==0
            for index in (1, 0):
                summary = special.nth(index).locator('summary')
                if touch:
                    summary.tap()
                else:
                    summary.press('Enter')
                assert special.evaluate_all('rows => rows.map(row => row.open)') == [index == 0, index == 1]
                if scripts:
                    summary.click()
                    assert special.nth(index).evaluate('e => e.open')
    print('PASS: native content exclusivity across groups, close active, specialized selection independent, keyboard/touch/no JS',flush=True)


def animated_icon_contract(browser):
    body=ENV.from_string("{% import 'components/web/animated_icons.html' as a %}<a id='animated' href='#end'>{{ a.icon('home') }}</a><p id='end'>End</p>").render()
    with motion_page(browser,viewport={'width':950,'height':800}) as page:
        load_page(page,body,'dark',lottie=True,css='#animated{display:block;width:44px;margin:40px}')
        link=page.locator('#animated');host=link.locator('[data-ui-icon-hover]')
        host.locator('svg').wait_for(state='attached')
        page.wait_for_function("document.querySelector('[data-ui-icon-hover]').hasAttribute('data-ui-lottie-ready')")
        page.evaluate("""()=>{const h=document.querySelector('[data-ui-icon-hover]'),p=UI.assets.get(h),play=p.goToAndPlay;window.originalPlayer=p;window.starts=0;p.goToAndPlay=function(...args){starts++;return play.apply(this,args)}}""")
        page.keyboard.press('Tab');assert link.evaluate('e=>e.matches(":focus-visible")')
        assert page.evaluate('starts')==1
        link.hover();assert page.evaluate('starts')==1
        page.mouse.move(0,0);assert page.evaluate('starts')==1
        # The existing theme event replaces copper players; the new player resumes the active state.
        page.evaluate("UI.theme.set('light')")
        page.wait_for_function("()=>{const p=UI.assets.get(document.querySelector('[data-ui-icon-hover]'));return p&&p!==originalPlayer&&!p.isPaused}")
        assert page.evaluate("""()=>{const p=UI.assets.get(document.querySelector('[data-ui-icon-hover]')),raw=getComputedStyle(document.documentElement).getPropertyValue('--ui-color-accent').trim(),rgb=[1,3,5].map(i=>parseInt(raw.slice(i,i+2),16)/255);let found=false;function walk(v){if(!v||typeof v!=='object')return;if(['st','fl'].includes(v.ty)&&v.c?.a===0&&rgb.every((x,i)=>Math.abs(x-v.c.k[i])<1e-9))found=true;Object.values(v).forEach(walk)}walk(p.animationData);return found}""")
        page.emulate_media(reduced_motion='reduce')
        page.wait_for_function("UI.assets.get(document.querySelector('[data-ui-icon-hover]')).isPaused")
    print('PASS: overlapping hover/focus does not restart; copper token on replacement and reduced motion',flush=True)


def hash_navigation(browser):
    with motion_page(browser, viewport={'width': 1000, 'height': 700}) as page:
        body = '<div style="height:1600px"></div><section id="anchor"><div style="height:2200px"></div><div id="offscreen" data-motion="fade" data-scroll-trigger="once">Offscreen target descendant</div></section><div style="height:1600px"></div>'
        load_page(page, body, css='body{margin:0}')
        assert page.locator('#offscreen').get_attribute('data-ui-motion-state') is None
        page.evaluate("location.hash='anchor'")
        page.wait_for_function("document.querySelector('#offscreen').dataset.uiMotionState==='visible'")
        assert page.locator('#offscreen').evaluate('e=>e.getBoundingClientRect().top>innerHeight')
    print('PASS: programmatic hash reveals offscreen descendant', flush=True)

if __name__ == '__main__':
    with sync_playwright() as pw, ExitStack() as fixtures:

        browser = fixtures.enter_context(managed(launch_browser(pw), close_browser))
        # Keep these four pages observable through the last scenario for late errors.
        page = fixtures.enter_context(motion_page(browser, viewport={'width':1000,'height':700}))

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
        # Observe a real, nonzero intersection before testing the next full exit.
        # The probe is registered after motion resumes; the next frame lets the
        # existing runtime observer finish the same delivery cycle.
        page.evaluate("""() => {
            window.__repeatEntryObserved = false;
            window.__repeatEntryProbe = new IntersectionObserver(entries => {
                if (entries.some(entry => entry.isIntersecting &&
                    entry.intersectionRect.width > 0 && entry.intersectionRect.height > 0)) {
                    window.__repeatEntryProbe.disconnect();
                    requestAnimationFrame(() => {window.__repeatEntryObserved = true;});
                }
            });
            window.__repeatEntryProbe.observe(document.querySelector('#repeat'));
        }""")
        try:
            page.locator('#repeat').scroll_into_view_if_needed()
            page.wait_for_function("window.__repeatEntryObserved === true")
            assert page.locator('#repeat').get_attribute('data-ui-motion-state')=='visible'
        finally:
            page.evaluate("""() => {
                window.__repeatEntryProbe.disconnect();
                delete window.__repeatEntryProbe;
                delete window.__repeatEntryObserved;
            }""")
        page.evaluate('window.scrollTo(0,0)')
        page.wait_for_function("!document.querySelector('#repeat').hasAttribute('data-ui-motion-state')")
        page.locator('#repeat').scroll_into_view_if_needed()
        page.wait_for_function("document.querySelector('#repeat').dataset.uiMotionState==='visible'")
        assert page.locator('#hero').get_attribute('data-ui-motion-state')=='visible'
        print('PASS: resume motion without hiding previous content and repeat')
        page = fixtures.enter_context(motion_page(browser, reduced_motion='reduce'))
        load(page)
        assert page.evaluate('window.initialOpacity')=='1'
        assert page.locator('#once').evaluate('(e)=>getComputedStyle(e).opacity')=='1'
        print('PASS: reduced motion on load')
        page = fixtures.enter_context(motion_page(browser, java_script_enabled=False))
        load(page)
        assert page.locator('#hero').evaluate('(e)=>getComputedStyle(e).opacity')=='1'
        assert page.locator('#once').evaluate('(e)=>getComputedStyle(e).opacity')=='1'
        print('PASS: without JavaScript')
        page = fixtures.enter_context(motion_page(browser))
        page.add_init_script('delete window.IntersectionObserver')
        load(page)
        assert page.evaluate('window.initialOpacity')=='1'
        assert page.locator('#once').evaluate('(e)=>getComputedStyle(e).opacity')=='1'
        print('PASS: without IntersectionObserver')
        pointer_activation(browser)
        hash_navigation(browser)
        disclosure_contract(browser)
        animated_icon_contract(browser)

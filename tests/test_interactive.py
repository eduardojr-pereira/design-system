"""Responsibility: Perform isolated integration checks of canonical interactive templates.
Boundaries: No production implementation or visual preview.
"""
from playwright.sync_api import sync_playwright

from support import ENV, load_page, launch_browser, new_page, close_browser
from test_builder import registry_collections

COLLECTION_FILTERS = [{"value": item["id"], "label": item["filter_label"]["en"]} for item in registry_collections()]
PIXEL = 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100"%3E%3Crect width="200" height="100" fill="gray"/%3E%3C/svg%3E'
PROJECTS = [dict(title='Bike Sharing', description='Demanda histórica', collection='selected', collection_label='Selected', areas=['analytics','forecasting'], domains=['Analytics','Predictive Modeling'], topics=['Analytics','Machine Learning'], badges=[dict(label='Pandas')], search='regression', links=[dict(label=ENV.globals['message']('shared.project.notebook'),href='#notebook',primary=False),dict(label=ENV.globals['message']('shared.project.view'),href='#bike',primary=True)], subtitle='Demand insights', href='#bike',frames=[dict(src=PIXEL,alt='Figure one',caption='Figure one'),dict(src=PIXEL,alt='Figure two',caption='Figure two')],metrics=[dict(value='100',label='Example metric'),dict(value='200',label='Another metric')]),dict(title='Hangman', description='Jogo da Forca', collection='learning', collection_label='Learning', areas=['python'], topics=['Python'], badges=[], search='game', links=[dict(label=ENV.globals['message']('shared.project.view'),href='#hangman',primary=True)],href='#hangman',frames=[],metrics=[])]
FIXTURE = '''{% import 'components/web/interactive.html' as i %}<section id="catalog">{{ i.catalog('catalog', projects, areas, collections) }}</section><section id="selected">{{ i.selected_projects(projects) }}</section><section id="marquee">{{ i.marquee('example@example.org','#contact') }}</section><section id="contact">Contact</section>'''

def load(page, theme='dark', scripts=True):
    html=ENV.from_string(FIXTURE).render(projects=PROJECTS,collections=COLLECTION_FILTERS,areas=[dict(value='analytics',label='Analytics'),dict(value='forecasting',label='Predictive Modeling'),dict(value='python',label='Python')])
    load_page(page, html, theme, css='section{margin:20px;min-width:0}#contact{min-height:300px}', scripts=scripts)


def search_focus(page):
    field=page.get_by_role('searchbox')
    search=page.locator('.ui-catalog__search')
    closed_height=search.bounding_box()['height']
    search.locator('[data-ui-search-toggle]').click()
    assert abs(search.bounding_box()['height']-closed_height)<=1
    control=search.locator('.ui-field__control')
    assert control.evaluate('e=>e.classList.contains("ui-underline") && e.hasAttribute("data-ui-focus-within")')
    page.mouse.move(0,0)
    field.focus()
    page.wait_for_function('''e=>Math.abs(new DOMMatrix(getComputedStyle(e,'::after').transform).a-1)<.001''',arg=control.element_handle())
    # Text fields may match :focus-visible even after pointer input.
    focus = field.evaluate("""e=>{const s=getComputedStyle(e);return {visible:e.matches(':focus-visible'),style:s.outlineStyle,width:parseFloat(s.outlineWidth)}}""")
    if focus['visible']:
        assert focus['style'] not in ('none','hidden') and focus['width'] >= 2, focus
    else:
        assert focus['style'] == 'none', focus
    field.press('Tab')
    page.keyboard.press('Shift+Tab')
    assert field.evaluate("""e=>{const s=getComputedStyle(e);return e===document.activeElement && e.matches(':focus-visible') && !['none','hidden'].includes(s.outlineStyle) && parseFloat(s.outlineWidth)>=2}""")
    assert field.evaluate('e=>getComputedStyle(e).fontSize')=='16px'
    field.fill('forca')
    assert page.locator('[data-ui-project]:visible').count()==1
    search.locator('[data-ui-search-toggle]').click()
    assert search.locator('input[type=search]').input_value()=='' and not field.is_visible() and page.locator('[data-ui-project]:visible').count()==2
    search.locator('[data-ui-search-toggle]').click()
    assert field.evaluate('e=>e===document.activeElement')
    page.mouse.move(0,0)
    field.blur()
    page.wait_for_function('''e=>Math.abs(new DOMMatrix(getComputedStyle(e,'::after').transform).a)<.001''',arg=control.element_handle())


def selected_action(page, hover=False):
    link=page.locator('[data-ui-slide]').first.get_by_role('link',name='View Project')
    assert link.get_attribute('href')=='#bike'
    assert link.evaluate('e=>e.classList.contains("ui-link--diagonal") && e.classList.contains("ui-action--pill")')
    assert link.locator('.ui-link__arrow').count()==1
    assert link.evaluate('e=>e.getBoundingClientRect().width<=e.closest(".ui-feature__copy").getBoundingClientRect().width')
    if hover:
        link.hover()
        page.wait_for_function("e=>Math.abs(new DOMMatrix(getComputedStyle(e).transform).a-1)<.001",arg=link.locator('.ui-action__fill').element_handle())
        page.mouse.move(0,0)


def marquee_spacing(page):
    marquee = page.locator('[data-ui-marquee]')
    assert marquee.evaluate("e=>{const s=getComputedStyle(e);return s.borderBlockStartWidth==='0px'&&s.borderBlockEndWidth==='0px'}")
    lanes = marquee.locator('.ui-marquee__lanes').first
    # F02: the marquee uses the common section rhythm, not its former private minimum.
    assert lanes.evaluate("""e=>{const probe=document.createElement('div');probe.style.cssText='position:absolute;visibility:hidden;padding-block:var(--ui-section-padding)';e.append(probe);const expected=parseFloat(getComputedStyle(probe).paddingBlockStart);probe.remove();const s=getComputedStyle(e);return expected>0&&Math.abs(parseFloat(s.paddingBlockStart)-expected)<=.1&&Math.abs(parseFloat(s.paddingBlockEnd)-expected)<=.1}""")
    assert lanes.locator('.ui-marquee__unit').first.evaluate("e=>parseFloat(getComputedStyle(e).columnGap)>=40")


def desktop(page, theme):
    load(page,theme)
    assert page.locator('#selected .ui-project-title').evaluate_all('els=>els.length>0&&els.every(e=>e.tagName==="H2")')
    search_focus(page)
    cards=page.locator('[data-ui-project]:visible');assert cards.count()==2
    page.get_by_role('button',name='Learning Labs').click();assert cards.count()==1 and 'Hangman' in cards.first.inner_text()
    page.get_by_role('searchbox').fill('forca');assert cards.count()==1
    page.get_by_role('searchbox').fill('xyz');assert cards.count()==0 and page.get_by_text('No projects match your search.').is_visible()
    page.locator('.ui-catalog__info [data-ui-reset]').click();assert cards.count()==2
    page.locator('.ui-catalog__area summary').click();page.get_by_role('button',name='Analytics',exact=True).click();assert cards.count()==1 and 'Bike Sharing' in cards.first.inner_text()
    page.locator('.ui-catalog__info [data-ui-reset]').click();assert cards.count()==2
    secondary=page.get_by_role('button',name='Predictive Modeling',exact=True)
    if not secondary.is_visible(): page.locator('.ui-catalog__area summary').click()
    secondary.click()
    assert cards.count()==1 and 'Bike Sharing' in cards.first.inner_text()
    page.locator('.ui-catalog__info [data-ui-reset]').click();assert cards.count()==2
    page.get_by_role('searchbox').fill('Machine Learning');assert cards.count()==1 and 'Bike Sharing' in cards.first.inner_text()
    page.locator('.ui-catalog__info [data-ui-reset]').click();assert cards.count()==2
    link=cards.first.get_by_role('link',name='View Project');link.hover();page.wait_for_timeout(600)
    matrix=lambda loc: loc.evaluate('(e)=>{const m=new DOMMatrix(getComputedStyle(e).transform);return [m.m41,m.m42]}')
    assert matrix(link.locator('.ui-link__move'))==[8,0] and matrix(link.locator('.ui-link__arrow'))==[3,-3]
    selected_action(page,hover=True)
    sel=page.locator('[data-ui-carousel]');assert sel.get_by_role('button',name='Previous project').is_disabled()
    sel.get_by_role('button',name='Next project').click();page.wait_for_timeout(800);assert sel.locator('[data-ui-carousel-count]').inner_text()=='02 / 02';assert sel.get_by_role('button',name='Next project').is_disabled()
    sel.get_by_role('button',name='Previous project').click();page.wait_for_timeout(800);assert sel.locator('[data-ui-carousel-count]').inner_text()=='01 / 02'
    sel.get_by_role('button',name='Figure two').click();assert sel.locator('[data-ui-frame]:visible').get_attribute('alt')=='Figure two'
    assert sel.get_by_role('button',name='Figure two').get_attribute('aria-current')=='true'
    sel.get_by_role('button',name='Pause results').click();assert sel.get_by_role('button',name='Play results').is_visible()
    m=page.locator('[data-ui-marquee]')
    marquee_spacing(page)
    m.scroll_into_view_if_needed();page.mouse.move(0,0);page.wait_for_timeout(400)
    t=m.locator('.ui-marquee__lanes .ui-marquee__track').first
    before=t.evaluate('e=>e.style.transform');page.wait_for_timeout(200);assert t.evaluate('e=>e.style.transform')!=before
    m.get_by_role('link',name='Contact invitation').hover();page.wait_for_timeout(650);assert m.locator('[data-marquee-hover]').count()==1
    before=t.evaluate('e=>e.style.transform');page.wait_for_timeout(250);assert t.evaluate('e=>e.style.transform')!=before
    assert m.locator('.ui-marquee__lane').count()==1 and m.locator('.ui-link__arrow').count()==0
    assert m.evaluate('e=>getComputedStyle(e).backgroundColor')=='rgb(70, 86, 107)'
    assert m.locator('.ui-marquee__cursor').evaluate('e=>getComputedStyle(e).backgroundColor')=='rgba(0, 0, 0, 0)'
    assert m.locator('[data-ui-marquee-link]').evaluate('e=>getComputedStyle(e).cursor')=='pointer'
    assert m.locator('.ui-marquee__cursor').evaluate('e=>getComputedStyle(e).pointerEvents')=='none'
    m.get_by_role('button',name='Pause marquee').click();page.mouse.move(0,0);before=t.evaluate('e=>e.style.transform');page.wait_for_timeout(250);assert t.evaluate('e=>e.style.transform')==before
    m.get_by_role('button',name='Play marquee').click();page.mouse.move(0,0);m.scroll_into_view_if_needed();page.wait_for_function('(before)=>document.querySelector(".ui-marquee__lanes .ui-marquee__track").style.transform!==before',arg=before,timeout=3000)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    print(f'PASS: {theme} catalogue, shared diagonal, carousel, evidence, single slate band, transparent orbit and pause')

def main():
    with sync_playwright() as p:
        browser=launch_browser(p)
        page=new_page(browser, viewport={'width':1280,'height':900})
        desktop(page,'dark');page.close()
        page=new_page(browser, viewport={'width':1280,'height':900});desktop(page,'light');page.close()
        mobile=new_page(browser, viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce');load(mobile)
        search_focus(mobile)
        selected_action(mobile)
        direct=new_page(browser,viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce')
        html=ENV.from_string(FIXTURE.replace("i.catalog('catalog', projects, areas, collections)","i.catalog('catalog', projects, areas, collections, section_motion=true, editorial=true)")).render(projects=PROJECTS,collections=COLLECTION_FILTERS,areas=[dict(value='analytics',label='Analytics'),dict(value='forecasting',label='Predictive Modeling'),dict(value='python',label='Python')])
        load_page(direct,html)
        editorial=direct.locator('[data-ui-project].ui-project-card--editorial')
        assert editorial.count()==2 and editorial.locator('.ui-badges').count()==0
        assert 'Pandas' in editorial.first.get_attribute('data-search')
        assert editorial.first.locator('.ui-eyebrow').evaluate("e=>getComputedStyle(e).textTransform==='uppercase'&&getComputedStyle(e).fontStyle==='normal'&&parseFloat(getComputedStyle(e,'::before').width)>0")
        # Check the actual right alignment, not CSSOM keyword serialization.
        # Reduced motion and scrolling stabilize the fixture before measuring.
        direct.mouse.move(0,0)
        for card in editorial.all():
            card.scroll_into_view_if_needed(timeout=5000)
            row=card.locator('.ui-project-card__links')
            geometry=row.evaluate("""e=>{const c=e.closest('.ui-project-card'),s=getComputedStyle(c),r=e.getBoundingClientRect(),b=e.querySelector('.ui-project-card__primary').getBoundingClientRect(),q=c.getBoundingClientRect();return {display:getComputedStyle(e).display,justify:getComputedStyle(e).justifyContent,rowWidth:r.width,ctaWidth:b.width,rightGap:Math.abs(r.right-b.right),leftGap:b.left-r.left,cardGap:Math.abs(q.right-parseFloat(s.borderRightWidth)-parseFloat(s.paddingRight)-r.right)}}""")
            print('Editorial CTA geometry:',geometry,flush=True)
            assert geometry['display']=='flex' and geometry['ctaWidth']>0 and geometry['rowWidth']>geometry['ctaWidth']+8 and geometry['rightGap']<=1 and geometry['leftGap']>8 and geometry['cardGap']<=1, geometry
        assert direct.locator('.ui-feature .ui-caption').get_by_text('Pandas',exact=True).count()==1
        assert direct.locator('.ui-feature .ui-badges img').count()==0
        field=direct.get_by_role('searchbox',name='Search',exact=True)
        assert field.is_visible() and not direct.locator('[data-ui-search-toggle]').is_visible()
        assert direct.locator('[data-ui-search-control] [data-ui-toggle-player]').get_attribute('data-ui-lottie-ready') is None
        field.fill('forca');assert direct.locator('[data-ui-project]:visible').count()==1
        field.press('Escape');assert field.input_value()=='' and direct.locator('[data-ui-project]:visible').count()==2
        direct.evaluate("UI.i18n.set('pt-BR')")
        assert direct.get_by_role('searchbox',name='Busca',exact=True).is_visible()
        direct.close()
        marquee_spacing(mobile)
        assert mobile.locator('[data-ui-marquee]').get_attribute('data-ui-running') is None
        assert mobile.locator('[data-ui-evidence-toggle]').is_disabled()
        assert mobile.evaluate('document.documentElement.scrollWidth<=innerWidth')
        mobile.locator('[data-ui-carousel] [data-ui-carousel-action="next"]').click();assert mobile.locator('[data-ui-carousel-count]').inner_text()=='02 / 02'
        print('PASS: mobile layout, reduced motion and carousel controls')
        static=new_page(browser, java_script_enabled=False,viewport={'width':390,'height':844});load(static,scripts=False)
        assert static.locator('[data-ui-project]:visible').count()==2
        marquee_spacing(static)
        assert static.get_by_role('link',name='Contact invitation').is_visible()
        assert static.locator('[data-ui-frame]:visible').count()==1
        assert not static.locator('.ui-catalog__controls').is_visible()
        print('PASS: static content and links without JavaScript')
        close_browser(browser)

if __name__=='__main__':main()

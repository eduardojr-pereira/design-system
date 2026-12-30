"""Responsibility: Perform isolated integration checks of canonical interactive templates.
Boundaries: No production implementation or visual preview.
"""
import sys
from playwright.sync_api import sync_playwright

from support import ENV, load_page, launch_browser, new_page, close_browser, wait_visual
PIXEL = 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100"%3E%3Crect width="200" height="100" fill="gray"/%3E%3C/svg%3E'
PROJECTS = [dict(title='Bike Sharing', description='Demanda histórica', primary_domain_label='Analytics', areas=['analytics','forecasting'], domains=['Analytics','Predictive Modeling'], topics=['Analytics','Machine Learning'], badges=[dict(label='Pandas')], search='regression', links=[dict(label=ENV.globals['message']('shared.project.notebook'),href='#notebook',primary=False),dict(label=ENV.globals['message']('shared.project.view'),href='#bike',primary=True)], subtitle='Demand insights', href='#bike',figure=dict(paths={'en':PIXEL,'pt-BR':PIXEL},label='Figure one')),dict(title='Hangman', description='Jogo da Forca', primary_domain_label='Python', areas=['python'], topics=['Python'], badges=[], search='game', links=[dict(label=ENV.globals['message']('shared.project.view'),href='#hangman',primary=True)],href='#hangman',figure=dict(paths={'en':PIXEL,'pt-BR':PIXEL},label='Figure one'))]
FIXTURE = '''{% import 'components/web/interactive.html' as i %}<section id="catalog" class="ui-section ui-landing-section ui-landing-catalog">{{ i.catalog('catalog', projects, areas) }}</section><section id="selected">{{ i.selected_projects(projects) }}</section><section id="marquee">{{ i.marquee('#contact') }}</section><section id="contact">Contact</section>'''

def load(page, theme='dark', scripts=True):
    html=ENV.from_string(FIXTURE).render(projects=PROJECTS,areas=[dict(value='analytics',label='Analytics'),dict(value='forecasting',label='Predictive Modeling'),dict(value='python',label='Python')])
    load_page(page, html, theme, css='@import url("/styles/landing.css");section{margin:20px;min-width:0}#contact{min-height:300px}', scripts=scripts)


def search_focus(page):
    field=page.get_by_role('searchbox')
    search=page.locator('.ui-catalog__search')
    toggle=search.locator('[data-ui-search-toggle]')
    assert toggle.locator('.ui-search-control__toggle-label').inner_text()=='Search'
    assert toggle.evaluate("e=>e.firstElementChild.matches('[data-ui-toggle-art]') && e.lastElementChild.matches('.ui-search-control__toggle-label') && e.firstElementChild.getBoundingClientRect().right<=e.lastElementChild.getBoundingClientRect().left")
    closed_height=search.bounding_box()['height']
    search.locator('[data-ui-search-toggle]').click()
    assert abs(search.bounding_box()['height']-closed_height)<=1
    assert not toggle.locator('.ui-search-control__toggle-label').is_visible()
    control=search.locator('.ui-field__control')
    assert control.evaluate('e=>e.classList.contains("ui-underline") && e.hasAttribute("data-ui-focus-within")')
    page.mouse.move(0,0)
    field.focus()
    page.wait_for_function('''e=>Math.abs(new DOMMatrix(getComputedStyle(e,'::after').transform).a-1)<.001''',arg=control.element_handle())
    # The animated underline is the catalogue search focus indicator.
    assert field.evaluate("e=>getComputedStyle(e).outlineStyle==='none'")
    field.press('Tab')
    page.keyboard.press('Shift+Tab')
    assert field.evaluate("e=>e===document.activeElement && e.matches(':focus-visible') && getComputedStyle(e).outlineStyle==='none'")
    page.wait_for_function('''e=>{const s=getComputedStyle(e,'::after');return parseFloat(s.height)>=2 && Math.abs(new DOMMatrix(s.transform).a-1)<.001}''',arg=control.element_handle())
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


def view_modes(page):
    root=page.locator('[data-ui-catalog]')
    field=root.get_by_role('searchbox')
    cards=root.locator('[data-ui-project]')
    card_button=root.locator('[data-ui-catalog-mode="cards"]')
    list_button=root.locator('[data-ui-catalog-mode="list"]')
    assert root.get_attribute('data-ui-catalog-view')=='cards'
    assert card_button.get_attribute('aria-pressed')=='true'
    assert list_button.get_attribute('aria-pressed')=='false'
    assert root.locator('.ui-catalog__info').evaluate("e=>[...e.children].map(c=>c.matches('[data-ui-reset]')?'reset':c.matches('.ui-catalog__view')?'view':'other').join(',')==='reset,view'")
    assert root.locator('.ui-catalog__area summary').evaluate("e=>e.firstElementChild.matches('.ui-dropdown__icon') && e.firstElementChild.getBoundingClientRect().right<=e.lastElementChild.getBoundingClientRect().left")
    assert root.locator('[data-ui-count]').evaluate("e=>{const s=getComputedStyle(e);return e.getAttribute('role')==='status' && s.position==='absolute' && s.clipPath==='inset(50%)' && s.display!=='none' && !e.hasAttribute('aria-hidden')}")
    assert card_button.evaluate("e=>getComputedStyle(e,'::after').content==='none' && getComputedStyle(e).color!==getComputedStyle(e.nextElementSibling).color")
    assert list_button.evaluate("e=>getComputedStyle(e,'::after').content==='none'")
    assert root.evaluate("e=>e.closest('section').getBoundingClientRect().height>=innerHeight-1")
    assert field.evaluate("e=>getComputedStyle(e).fontSize==='16px' && parseFloat(getComputedStyle(e,'::placeholder').fontSize)===13")
    original=cards.evaluate_all("els=>els.map(e=>[e.querySelector('h3').textContent,e.querySelector('a').getAttribute('href')])")
    field.fill('forca')
    list_button.click()
    assert root.get_attribute('data-ui-catalog-view')=='list'
    assert list_button.get_attribute('aria-pressed')=='true' and card_button.get_attribute('aria-pressed')=='false'
    assert field.input_value()=='forca' and root.locator('[data-ui-project]:visible').count()==1
    assert list_button.evaluate("e=>getComputedStyle(e,'::after').content==='none' && getComputedStyle(e).color!==getComputedStyle(e.previousElementSibling).color")
    assert root.evaluate("e=>e.closest('section').getBoundingClientRect().height>=innerHeight-1")
    field.fill('no-match-xyz')
    assert root.locator('[data-ui-project]:visible').count()==0
    assert root.locator('[data-ui-count]').text_content()=='0 projects'
    assert root.evaluate("e=>e.closest('section').getBoundingClientRect().height>=innerHeight-1")
    field.fill('')
    assert root.locator('[data-ui-project]:visible').count()==2
    page.wait_for_function("()=>{const els=[...document.querySelectorAll('[data-ui-project]')];return els[1].getBoundingClientRect().top>=els[0].getBoundingClientRect().bottom-1}")
    assert cards.first.evaluate("e=>getComputedStyle(e).borderRadius==='0px'")
    assert cards.evaluate_all("els=>els.map(e=>[e.querySelector('h3').textContent,e.querySelector('a').getAttribute('href')])")==original
    root.locator('.ui-catalog__area summary').click()
    root.get_by_role('button',name='Python',exact=True).click()
    card_button.click()
    assert root.get_attribute('data-ui-catalog-view')=='cards' and root.locator('[data-ui-project]:visible').count()==1
    list_button.press('Enter')
    assert root.get_attribute('data-ui-catalog-view')=='list' and root.locator('[data-ui-project]:visible').count()==1
    page.evaluate("UI.i18n.set('pt-BR')")
    assert list_button.get_attribute('aria-label')=='Visualização em lista'
    assert root.locator('.ui-search-control__toggle-label').text_content()=='Pesquisar'
    assert list_button.get_attribute('aria-pressed')=='true' and root.locator('[data-ui-project]:visible').count()==1
    root.locator('.ui-catalog__info [data-ui-reset]').click()
    assert root.get_attribute('data-ui-catalog-view')=='list' and root.locator('[data-ui-project]:visible').count()==2
    page.evaluate("UI.i18n.set('en')")
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    card_button.click()
    assert card_button.get_attribute('aria-pressed')=='true'
    print('PASS: cards/list, smaller placeholder, filters, keyboard, locale and intact project content')


def typography_contract(page):
    """Check canonical faces, shared summary scale and compact controls at two root sizes."""
    assert page.evaluate("""async()=> {
        const requests = ['400 16px Inter', 'italic 400 16px Inter',
            '600 20px Manrope', '400 16px "Source Serif 4"', '400 14px "IBM Plex Mono"'];
        const faces = await Promise.all(requests.map(request=>document.fonts.load(request)));
        await document.fonts.ready;
        return faces.every(group=>group.length>0 && group.every(face=>face.status==='loaded'));
    }"""), 'Canonical typography faces did not load'
    for root in (16, 20):
        page.evaluate("size=>document.documentElement.style.fontSize=size+'px'",root)
        result=page.evaluate("""()=> {
            const q=s=>document.querySelector(s), s=e=>getComputedStyle(e);
            const root=parseFloat(s(document.documentElement).fontSize);
            const summary=Math.min(root,Math.max(.875*root,innerWidth*.011));
            const close=(actual,expected)=>Math.abs(parseFloat(actual)-expected)<.05;
            const metric=(selector,size,line,family,weight)=>{
                const c=s(q(selector));
                return close(c.fontSize,size) && (line===null || close(c.lineHeight,size*line))
                    && (!family || c.fontFamily.includes(family)) && (!weight || c.fontWeight===weight);
            };
            const cap=s(q('.ui-marquee__caption'));
            const field=q('[data-ui-search-query]'), placeholder=getComputedStyle(field,'::placeholder');
            return {
                summaryCard:metric('.ui-project-card__subtitle',summary,1.5,'Inter','400'),
                summarySelected:metric('.ui-feature .ui-project-description',summary,1.65,'Inter','400'),
                selectedSubtitle:s(q('.ui-feature .ui-project-subtitle')).fontFamily.includes('Source Serif 4')
                    && s(q('.ui-feature .ui-project-subtitle')).fontWeight==='400',
                selectedPosition:metric('.ui-selected__position',root*.75,null,'IBM Plex Mono','400'),
                figureCaption:metric('.ui-feature__figure figcaption',root*.875,null,'Inter','400'),
                compactAction:metric('.ui-project-card__primary',root*.8125,null,'Inter','700'),
                compactDropdown:metric('.ui-catalog__area .ui-dropdown__item',root*.8125,null,'Inter',null),
                field:close(s(field).fontSize,root) && close(placeholder.fontSize,root*.8125),
                marquee:close(cap.fontSize,root*.875) && close(cap.lineHeight,root*.875*1.5)
                    && cap.fontFamily.includes('IBM Plex Mono') && cap.fontWeight==='400'
            };
        }""")
        assert all(result.values()), (root,result)
    page.evaluate("async()=>{document.documentElement.style.removeProperty('font-size');await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}")
    print('PASS: canonical faces, shared summary and compact control scales at 16px and 20px')


def selected_action(page, hover=False):
    link=page.locator('[data-ui-slide]').first.get_by_role('link',name='View Project')
    assert link.get_attribute('href')=='#bike'
    assert link.evaluate('e=>e.classList.contains("ui-link--diagonal") && e.classList.contains("ui-action--pill")')
    assert link.locator('.ui-link__arrow').count()==1
    assert link.evaluate('''e=>{
        const style=getComputedStyle(e),body=getComputedStyle(document.body);
        return style.fontFamily===body.fontFamily && style.fontSize===body.fontSize &&
            style.fontWeight===body.fontWeight && style.textTransform==='uppercase';
    }''')
    assert link.evaluate('e=>e.getBoundingClientRect().width<=e.closest(".ui-feature__copy").getBoundingClientRect().width')
    if hover:
        link.hover()
        page.wait_for_function("e=>Math.abs(new DOMMatrix(getComputedStyle(e).transform).a-1)<.001",arg=link.locator('.ui-action__fill').element_handle())
        page.mouse.move(0,0)


def marquee_spacing(page):
    marquee = page.locator('[data-ui-marquee]')
    assert marquee.evaluate("e=>{const s=getComputedStyle(e);return s.borderBlockStartWidth==='0px'&&s.borderBlockEndWidth==='0px'}")
    lanes = marquee.locator('.ui-marquee__lane').first
    # The outer band owns the common section rhythm; lanes add no padding.
    assert lanes.evaluate("e=>getComputedStyle(e).paddingBlockStart==='0px'&&getComputedStyle(e).paddingBlockEnd==='0px'")
    assert marquee.evaluate("""e=>{const probe=document.createElement('div');probe.style.cssText='position:absolute;visibility:hidden;padding-block:var(--ui-section-padding)';e.append(probe);const expected=parseFloat(getComputedStyle(probe).paddingBlockStart);probe.remove();const s=getComputedStyle(e);return expected>0&&Math.abs(parseFloat(s.paddingBlockStart)-expected)<=.1&&Math.abs(parseFloat(s.paddingBlockEnd)-expected)<=.1}""")
    assert lanes.locator('.ui-marquee__unit').first.evaluate("e=>parseFloat(getComputedStyle(e).columnGap)>=40")


def desktop(page, theme):
    load(page,theme)
    typography_contract(page)
    assert page.locator('#selected .ui-project-title').evaluate_all('els=>els.length>0&&els.every(e=>e.tagName==="H2")')
    search_focus(page)
    view_modes(page)
    cards=page.locator('[data-ui-project]:visible');assert cards.count()==2
    assert page.locator('[data-ui-filter=collection], [data-collection]').count()==0
    page.locator('.ui-catalog__area summary').click();page.get_by_role('button',name='Python',exact=True).click();assert cards.count()==1 and 'Hangman' in cards.first.inner_text()
    page.locator('.ui-catalog__area summary').click()
    page.get_by_role('searchbox').fill('forca');assert cards.count()==1
    page.get_by_role('searchbox').fill('xyz');assert cards.count()==0 and page.get_by_text('No projects match your search.').is_visible()
    page.locator('.ui-catalog__info [data-ui-reset]').click();assert cards.count()==2
    page.locator('.ui-catalog__area summary').click();page.get_by_role('button',name='Analytics',exact=True).click();assert cards.count()==1 and 'Bike Sharing' in cards.first.inner_text()
    # Multiple areas use OR; the query is combined with that selection.
    page.get_by_role('button',name='Python',exact=True).click()
    assert cards.count()==2
    page.locator('[data-ui-area-chip="python"]').click()
    assert cards.count()==1 and 'Bike Sharing' in cards.first.inner_text()
    page.get_by_role('searchbox').fill('forca');assert cards.count()==0
    page.locator('.ui-catalog__info [data-ui-reset]').click();assert cards.count()==2
    secondary=page.get_by_role('button',name='Predictive Modeling',exact=True)
    if not secondary.is_visible(): page.locator('.ui-catalog__area summary').click()
    secondary.click()
    assert cards.count()==1 and 'Bike Sharing' in cards.first.inner_text()
    page.locator('.ui-catalog__info [data-ui-reset]').click();assert cards.count()==2
    page.get_by_role('searchbox').fill('Machine Learning');assert cards.count()==1 and 'Bike Sharing' in cards.first.inner_text()
    page.get_by_role('searchbox').fill('Pandas');assert cards.count()==1 and 'Bike Sharing' in cards.first.inner_text()
    page.locator('.ui-catalog__info [data-ui-reset]').click();assert cards.count()==2
    link=cards.first.get_by_role('link',name='View Project')
    link.hover()
    wait_visual(link, """matrix(e.querySelector('.ui-link__move')).m41 === 8 &&
        matrix(e.querySelector('.ui-link__move')).m42 === 0 &&
        matrix(e.querySelector('.ui-link__arrow')).m41 === 3 &&
        matrix(e.querySelector('.ui-link__arrow')).m42 === -3""")
    matrix=lambda loc: loc.evaluate('(e)=>{const m=new DOMMatrix(getComputedStyle(e).transform);return [m.m41,m.m42]}')
    assert matrix(link.locator('.ui-link__move'))==[8,0] and matrix(link.locator('.ui-link__arrow'))==[3,-3]
    selected_action(page,hover=True)
    sel=page.locator('[data-ui-carousel]')
    for action, expected in (('Previous project','02 / 02'),('Next project','01 / 02'),('Next project','02 / 02'),('Previous project','01 / 02')):
        assert sel.get_by_role('button',name=action).is_enabled()
        sel.get_by_role('button',name=action).click()
        page.wait_for_function("expected=>document.querySelector('[data-ui-carousel-count]').textContent===expected",arg=expected)
    assert sel.get_by_role('button',name='Previous project').is_enabled()
    assert sel.get_by_role('button',name='Next project').is_enabled()
    assert sel.locator('[data-ui-slide]').count()==2
    assert sel.locator('[data-figure-locale="en"]:visible').count()==2
    heights=sel.locator('[data-ui-slide]').evaluate_all('nodes=>nodes.map(n=>n.getBoundingClientRect().height)')
    assert max(heights)-min(heights)<=1
    marquee_contour(page, theme)
    print(f'PASS: {theme} catalogue, shared diagonal, carousel and figures')


def marquee_contour(page, theme):
    m=page.locator('[data-ui-marquee]')
    marquee_spacing(page)
    m.scroll_into_view_if_needed()
    page.mouse.move(0,0)
    control=m.locator('.ui-marquee__control')
    wait_visual(m, """e.hasAttribute('data-ui-running') &&
        style(e.querySelector('.ui-marquee__control')).opacity === '0'""")
    assert control.evaluate('e=>getComputedStyle(e).opacity')=='0'
    caption=m.locator('.ui-marquee__caption')
    assert caption.evaluate("e=>{const s=getComputedStyle(e);return s.fontSize==='14px'&&s.fontFamily.includes('IBM Plex Mono')&&s.color===getComputedStyle(e.closest('[data-ui-marquee]').querySelector('.ui-marquee__asterisk')).color}")
    arrow=m.locator('.ui-marquee__arrow')
    assert arrow.evaluate("e=>e.getBoundingClientRect().width===20&&getComputedStyle(e).transitionDuration==='1.5s'")
    t=m.locator('.ui-marquee__lane .ui-marquee__track').first
    # Observe motion over a real interval, not just its instantaneous state.
    before=t.evaluate('e=>getComputedStyle(e).transform');page.wait_for_timeout(200);assert t.evaluate('e=>getComputedStyle(e).transform')!=before
    m.get_by_role('link',name='Explore collaboration opportunities').hover()
    wait_visual(m, """e.querySelectorAll('[data-ui-marquee-mask-active]').length === 1 &&
        style(e.querySelector('.ui-marquee__mask')).visibility === 'visible' &&
        style(e.querySelector('.ui-marquee__control')).opacity === '1'""")
    assert m.locator('[data-ui-marquee-mask-active]').count()==1
    before=t.evaluate('e=>getComputedStyle(e).transform');page.wait_for_timeout(250);assert t.evaluate('e=>getComputedStyle(e).transform')!=before
    assert m.locator('.ui-marquee__lane').count()==1 and m.locator('.ui-link__arrow').count()==0
    assert m.evaluate('e=>getComputedStyle(e).backgroundColor')=='rgb(70, 86, 107)'
    mask=m.locator('.ui-marquee__mask')
    link=m.locator('[data-ui-marquee-link]')
    assert link.evaluate('e=>getComputedStyle(e).cursor')=='pointer'
    assert control.evaluate('e=>getComputedStyle(e).opacity')=='1'
    page.wait_for_function("()=>{const m=new DOMMatrix(getComputedStyle(document.querySelector('.ui-marquee__arrow')).transform);return Math.abs(m.b-Math.SQRT1_2)<.001&&Math.abs(m.a+Math.SQRT1_2)<.001}")
    assert mask.evaluate("""e=>{const s=getComputedStyle(e);return s.visibility==='visible'&&s.pointerEvents==='none'&&s.clipPath.startsWith('circle(90px at')&&s.backgroundColor===getComputedStyle(e.closest('[data-ui-marquee]')).backgroundColor&&e.getAttribute('aria-hidden')==='true'}""")
    assert m.evaluate("""e=>{const t=e.querySelector('.ui-marquee__lane .ui-marquee__track'),c=e.querySelector('.ui-marquee__mask .ui-marquee__track'),s=getComputedStyle(c.querySelector('.ui-marquee__unit'));return t.textContent===c.textContent&&getComputedStyle(t).transform===getComputedStyle(c).transform&&Math.abs(t.getBoundingClientRect().left-c.getBoundingClientRect().left)<.1&&Math.abs(t.getBoundingClientRect().top-c.getBoundingClientRect().top)<.1&&s.webkitTextStrokeWidth==='1.5px'&&s.color==='rgba(0, 0, 0, 0)'&&!c.querySelector('[data-i18n-text]')}""")
    page.mouse.move(0,0)
    assert mask.evaluate("e=>getComputedStyle(e).visibility")== 'hidden'
    assert link.evaluate("e=>getComputedStyle(e).cursor")=='pointer'
    assert control.evaluate('e=>getComputedStyle(e).opacity')=='0'
    page.wait_for_function("()=>getComputedStyle(document.querySelector('.ui-marquee__arrow')).transform==='none'")
    control.locator('button').focus()
    assert control.evaluate('e=>getComputedStyle(e).opacity')=='1'
    control.locator('button').blur()
    # The mask is recreated from the translated source, never independently translated.
    locale=page.evaluate("UI.i18n.current()")
    page.evaluate("UI.i18n.set('pt-BR')")
    page.wait_for_function("""()=>{const t=document.querySelector('.ui-marquee__lane .ui-marquee__track'),c=document.querySelector('.ui-marquee__mask .ui-marquee__track');return c&&t.textContent.includes('VAMOS CONVERSAR')&&t.textContent===c.textContent&&getComputedStyle(t).transform===getComputedStyle(c).transform}""")
    assert link.get_attribute("aria-label")=="Explore possibilidades de colaboração"
    assert caption.inner_text()=="Explore possibilidades de colaboração"
    page.evaluate("locale=>UI.i18n.set(locale)",locale)
    # Negative observation: the paused track must remain at the same position.
    m.hover();m.get_by_role('button',name='Pause marquee').click();page.mouse.move(0,0);before=t.evaluate('e=>getComputedStyle(e).transform');page.wait_for_timeout(250);assert t.evaluate('e=>getComputedStyle(e).transform')==before
    m.hover();m.get_by_role('button',name='Play marquee').click();page.mouse.move(0,0);m.scroll_into_view_if_needed();page.wait_for_function('(before)=>getComputedStyle(document.querySelector(".ui-marquee__lane .ui-marquee__track")).transform!==before',arg=before,timeout=3000)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    print(f'PASS: {theme} single slate band, synchronized contour mask and pause')

def carousel_scroll_motion(page):
    html=ENV.from_string("""{% import 'components/web/interactive.html' as i %}
        <div class="spacer"></div>{{ i.selected_projects(projects, section_motion=true) }}<div class="spacer"></div>""").render(projects=PROJECTS)
    load_page(page,html,css='.spacer{height:120vh}')
    carousel=page.locator('[data-ui-carousel]')
    track=carousel.locator('[data-ui-carousel-track]')
    page.wait_for_selector('[data-ui-carousel-outside]',state='attached')
    page.evaluate("""() => {
        window.slideEvents=[];
        document.addEventListener('animationstart',event=>{
            const slide=event.target.closest('[data-ui-current]');
            if(slide && event.target.matches('.ui-project-title'))
                slideEvents.push([slide.getAttribute('data-ui-slide-enter'),slide.getAttribute('data-ui-slide-exit')]);
        });
    }""")
    top,height=track.evaluate('e=>[e.getBoundingClientRect().top+scrollY,e.getBoundingClientRect().height]')
    viewport=page.evaluate('innerHeight')
    reachable=min(height,viewport)
    def scroll(y):
        page.evaluate('y=>scrollTo({top:y,behavior:"instant"})',y)
    def event(enter,exit,count=1):
        page.wait_for_function('v=>slideEvents.filter(e=>e[0]===v[0]&&e[1]===v[1]).length>=v[2]',arg=[enter,exit,count])
    scroll(top-viewport+.35*reachable);event('scroll-down',None)
    scroll(top+height-.14*reachable);event(None,'scroll-down')
    title=carousel.locator('[data-ui-current] .ui-project-title')
    page.wait_for_function("getComputedStyle(document.querySelector('[data-ui-current] .ui-project-title')).opacity==='0'")
    scroll(top+height-.38*reachable);event('scroll-up',None)
    scroll(top-viewport+.12*reachable);event(None,'scroll-up')
    scroll(top-viewport+.35*reachable);event('scroll-down',None,2)
    for action,expected in (('previous','02 / 02'),('next','01 / 02')):
        carousel.locator(f'[data-ui-carousel-action="{action}"]').evaluate('e=>e.click()')
        page.wait_for_function("v=>document.querySelector('[data-ui-carousel-count]').textContent===v",arg=expected)
    scroll(0)
    page.wait_for_selector('[data-ui-carousel-outside]',state='attached')
    link=carousel.locator('[data-ui-current] a')
    link.evaluate('e=>e.focus({preventScroll:true})')
    assert title.evaluate('e=>getComputedStyle(e).opacity')=='1'
    link.blur()
    page.emulate_media(reduced_motion='reduce')
    assert title.evaluate('e=>getComputedStyle(e).opacity')=='1'
    print('PASS: repeated directional slide entry/exit, circular controls, focus and reduced motion')


def marquee_only():
    html=ENV.from_string("""{% import 'components/web/interactive.html' as i %}<div style="height:120vh"></div>{{ i.marquee('#contact') }}<div id="contact" style="height:120vh">Contact</div>""").render()
    with sync_playwright() as p:
        browser=launch_browser(p)
        for theme in ('dark','light'):
            page=new_page(browser,viewport={'width':1280,'height':900})
            load_page(page,html,theme)
            marquee_contour(page,theme)
            page.close()
        for options in (
            {'viewport':{'width':390,'height':844},'is_mobile':True,'has_touch':True},
            {'viewport':{'width':1280,'height':900},'reduced_motion':'reduce'},
            {'viewport':{'width':1280,'height':900},'java_script_enabled':False},
        ):
            page=new_page(browser,**options)
            load_page(page,html,scripts=options.get('java_script_enabled',True))
            marquee_spacing(page)
            assert page.locator('.ui-marquee__mask .ui-marquee__track').count()==0
            link=page.locator('[data-ui-marquee-link]')
            assert link.evaluate('e=>getComputedStyle(e).cursor')=='pointer'
            link.click()
            page.wait_for_function("location.hash==='#contact'")
            page.close()
        close_browser(browser)
        print('PASS: marquee touch, reduced motion and no-JavaScript fallback')


def main():
    with sync_playwright() as p:
        browser=launch_browser(p)
        page=new_page(browser, viewport={'width':1280,'height':900})
        carousel_scroll_motion(page);page.close()
        page=new_page(browser, viewport={'width':1280,'height':900})
        desktop(page,'dark');page.close()
        page=new_page(browser, viewport={'width':1280,'height':900});desktop(page,'light');page.close()
        mobile=new_page(browser, viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce');load(mobile)
        search_focus(mobile)
        selected_action(mobile)
        direct=new_page(browser,viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce')
        html=ENV.from_string(FIXTURE.replace("i.catalog('catalog', projects, areas)","i.catalog('catalog', projects, areas, section_motion=true, editorial=true)")).render(projects=PROJECTS,areas=[dict(value='analytics',label='Analytics'),dict(value='forecasting',label='Predictive Modeling'),dict(value='python',label='Python')])
        load_page(direct,html,css='@import url("/styles/landing.css");')
        typography_contract(direct)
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
        view_modes(direct)
        assert direct.locator('[data-ui-search-control] [data-ui-toggle-player]').get_attribute('data-ui-lottie-ready') is None
        field.fill('forca');assert direct.locator('[data-ui-project]:visible').count()==1
        field.press('Escape');assert field.input_value()=='' and direct.locator('[data-ui-project]:visible').count()==2
        direct.evaluate("UI.i18n.set('pt-BR')")
        assert direct.get_by_role('searchbox',name='Pesquisar',exact=True).is_visible()
        direct.close()
        marquee_spacing(mobile)
        assert mobile.locator('[data-ui-marquee]').get_attribute('data-ui-running') is None
        assert mobile.locator('.ui-marquee__mask .ui-marquee__track').count()==0
        assert mobile.locator('[data-ui-marquee-link]').evaluate('e=>getComputedStyle(e).cursor')=='pointer'
        assert mobile.locator('[data-figure-locale="en"]:visible').count()==2
        assert mobile.evaluate('document.documentElement.scrollWidth<=innerWidth')
        mobile.locator('[data-ui-carousel] [data-ui-carousel-action="next"]').click();assert mobile.locator('[data-ui-carousel-count]').inner_text()=='02 / 02'
        print('PASS: mobile layout, reduced motion and carousel controls')
        static=new_page(browser, java_script_enabled=False,viewport={'width':390,'height':844});load(static,scripts=False)
        assert static.locator('[data-ui-project]:visible').count()==2
        marquee_spacing(static)
        assert static.get_by_role('link',name='Explore collaboration opportunities').is_visible()
        assert static.locator('.ui-marquee__mask .ui-marquee__track').count()==0
        assert static.locator('[data-figure-locale="en"]:visible').count()==2
        assert not static.locator('.ui-catalog__controls').is_visible()
        print('PASS: static content and links without JavaScript')
        close_browser(browser)

if __name__=='__main__':
    if '--marquee-only' in sys.argv:marquee_only()
    else:main()

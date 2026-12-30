"""Responsibility: Verify isolated Contact layout geometry in the built site.
Boundaries: No live CAPTCHA, mail, credentials, original repository writes or external network.
"""
from pathlib import Path
import sys, os, shutil, mimetypes
from urllib.parse import urlparse, unquote
from playwright.sync_api import sync_playwright
site=Path(sys.argv[1]).resolve()
origin='http://127.0.0.1:18766'
with sync_playwright() as pw:
    exe=os.getenv('UI_TEST_BROWSER') or shutil.which('chromium') or shutil.which('google-chrome')
    browser=pw.chromium.launch(headless=True,**({'executable_path':exe} if exe else {}))
    page=browser.new_page(reduced_motion='reduce',locale='en-US')
    def route(r):
        u=urlparse(r.request.url)
        if f'{u.scheme}://{u.netloc}'!=origin: return r.abort()
        p=(site/unquote(u.path).lstrip('/')).resolve()
        if p.is_dir(): p=p/'index.html'
        if not p.is_relative_to(site) or not p.is_file(): return r.fulfill(status=404,body='Not found')
        r.fulfill(status=200,content_type=mimetypes.guess_type(p.name)[0] or 'application/octet-stream',body=p.read_bytes())
    page.route('**/*',route)
    page.goto(origin+'/#contact',wait_until='load')
    page.wait_for_function("!document.querySelector('[data-landing-form-fields]').disabled")
    page.evaluate('document.fonts.ready')
    assert page.locator('[data-landing-form] [role="status"]').count()==1
    assert page.locator('[data-ui-send] .ui-send__feedback').count()==0
    privacy=page.locator('.ui-landing-contact__privacy')
    if privacy.count():
        assert privacy.locator('a.ui-link.ui-underline.ui-link--muted').count()==1
        assert privacy.locator('a').get_attribute('href')==page.locator('.ui-footer__legal a').first.get_attribute('href')
        assert privacy.evaluate("e=>e.nextElementSibling.matches('[data-landing-form-status]')")
    geometry="""() => {const q=s=>document.querySelector(s), r=s=>q(s).getBoundingClientRect();const f=r('.ui-landing-contact__form'), n=r('#landing-name'), e=r('#landing-email');return {top:f.top-r('#contact').top,height:f.height,name:n.top-f.top,email:e.top-f.top,nameX:n.left,emailX:e.left,send:r('[data-ui-send] button').top-f.top,centerError:Math.abs((r('[data-ui-send] button').left+r('[data-ui-send] button').width/2)-(f.left+f.width/2)),overflow:q('.ui-landing-contact__form').scrollWidth-q('.ui-landing-contact__form').clientWidth};}"""
    cases=0
    for width in (1920,1366,1024,1001,1000,960,851,850,828,761,760,768,670,431,430,390,360,320):
        page.set_viewport_size({'width':width,'height':760 if width>760 else 844})
        for lang in ('en','pt-BR'):
            for theme in ('dark','light'):
                page.evaluate("([l,t])=>{UI.i18n.set(l);UI.theme.set(t);const form=document.querySelector('[data-landing-form]');form.dataset.contactReady='false';for(const f of form.querySelectorAll('[data-contact-field]')){f.value=f.type==='email'?'test@example.com':'Synthetic';f.dispatchEvent(new Event('input'));}}",[lang,theme])
                page.evaluate("document.querySelector('[data-landing-form]').requestSubmit()")
                assert page.locator('#landing-email').get_attribute('aria-invalid')=='false'
                assert not page.locator('#landing-email-error').inner_text().strip()
                valid=page.evaluate(geometry)
                if width<=760:
                    # The illustration and beam cover the section behind the form, not a grid row.
                    assert page.evaluate("""()=>{const q=s=>document.querySelector(s),r=s=>q(s).getBoundingClientRect(),s=r('#contact'),f=r('.ui-landing-contact__form'),p=r('.ui-landing-contact__plates'),b=r('.ui-landing-contact__beam');
                        return [p,b].every(a=>Math.abs(a.top-s.top)<=1&&Math.abs(a.bottom-s.bottom)<=1&&Math.abs(a.width-s.width)<=1)
                            && f.top>=p.top && f.bottom<=p.bottom && Math.abs(f.left-s.left-(s.right-f.right))<=1
                            && getComputedStyle(q('.ui-landing-contact__scrim')).backgroundColor!=='rgba(0, 0, 0, 0)';}"""),(width,lang,theme)
                for field in page.locator('[data-contact-field]').all():
                    assert field.evaluate('''e=>{
                        const search=document.querySelector('.ui-catalog__search [data-ui-search-query]');
                        const p=getComputedStyle(e,'::placeholder');
                        const s=getComputedStyle(search,'::placeholder');
                        return p.fontSize==='13px' &&
                            p.fontSize===s.fontSize &&
                            p.fontFamily===s.fontFamily &&
                            p.fontWeight===s.fontWeight &&
                            getComputedStyle(e).fontSize==='16px';
                    }'''),(width,lang,theme)
                    field.focus()
                    assert field.evaluate("""e=>{const s=getComputedStyle(e),u=getComputedStyle(e.parentElement,'::after');
                        return s.outlineStyle==='none' && parseFloat(u.height)>=2 && Math.abs(new DOMMatrix(u.transform).a-1)<.001;}"""),(width,lang,theme)
                page.locator('#landing-message').blur()
                page.evaluate("()=>{const f=document.querySelector('#landing-email');f.value='test';f.dispatchEvent(new Event('input'));document.querySelector('[data-landing-form]').requestSubmit();}")
                invalid=page.evaluate(geometry)
                assert page.locator('#landing-email').get_attribute('aria-invalid')=='true'
                assert page.locator('#landing-email-error').inner_text().strip()
                assert page.locator('#landing-email').evaluate("""e=>{const u=getComputedStyle(e.parentElement,'::after');return getComputedStyle(e).outlineStyle==='none' && u.backgroundColor===getComputedStyle(e).borderBottomColor;}"""),(width,lang,theme)
                if abs(invalid['nameX']-invalid['emailX'])>2: assert abs(invalid['name']-invalid['email'])<=1,(width,lang,theme,invalid)
                for k in ('top','height','send'):
                    assert abs(valid[k]-invalid[k])<=1,(width,lang,theme,k,valid,invalid)
                assert invalid['overflow']<=1,(width,lang,theme,invalid)
                assert invalid['centerError']<=1,(width,lang,theme,invalid)
                # Exercise all actual error messages through the existing translation service.
                for reason in ('required','length','characters','invalid'):
                    page.evaluate("r=>UI.i18n.bind(document.querySelector('#landing-email-error'),'text','content.landing.contact.'+r)",reason)
                    g=page.evaluate(geometry)
                    assert abs(g['height']-invalid['height'])<=1,(width,lang,theme,reason,g,invalid)
                # Verify new feedback messages in the reserved general status region.
                for reason in ('rateLimited','verificationFailed','transportFailed'):
                    page.evaluate("r=>UI.i18n.bind(document.querySelector('[data-landing-form-status]'),'text','content.landing.contact.'+r)",reason)
                    g=page.evaluate(geometry)
                    for k in ('top','height','send'):
                        assert abs(g[k]-invalid[k])<=1,(width,lang,theme,reason,k,g,invalid)
                page.evaluate("UI.i18n.clear(document.querySelector('[data-landing-form-status]'))")
                # Simulated shared action cell; no provider or real transport.
                page.evaluate("document.querySelector('[data-landing-form]').dataset.contactReady='true'")
                before=page.evaluate(geometry)
                page.evaluate("()=>{const s=document.querySelector('[data-contact-verification]');document.querySelector('[data-ui-send]').inert=true;s.hidden=false;const d=document.createElement('div');d.dataset.layoutDummy='';d.style.width=s.clientWidth<300?'150px':'300px';d.style.height=s.clientWidth<300?'140px':'65px';s.append(d);}")
                after=page.evaluate(geometry)
                for k in ('top','height','send'):
                    assert abs(before[k]-after[k])<=1,(width,lang,theme,k,before,after)
                assert after['overflow']<=1,(width,lang,theme,after)
                assert page.evaluate("""()=>{const s=document.querySelector('[data-ui-send]'),v=document.querySelector('[data-contact-verification]'),a=s.getBoundingClientRect(),b=v.getBoundingClientRect(),r=s.parentElement.getBoundingClientRect();
                    return s.parentElement===v.parentElement && s.inert && getComputedStyle(s).opacity==='0' && getComputedStyle(v).display!=='none'
                        && Math.abs(a.top+a.height/2-b.top-b.height/2)<=1 && b.top>=r.top-1 && b.bottom<=r.bottom+1;}"""),(width,lang,theme)
                page.evaluate("()=>{document.querySelector('[data-layout-dummy]').remove();document.querySelector('[data-contact-verification]').hidden=true;document.querySelector('[data-ui-send]').inert=false;document.querySelector('[data-landing-form]').dataset.contactReady='false';}")
                assert page.locator('[data-ui-send]').evaluate("e=>!e.inert&&getComputedStyle(e).opacity==='1'")
                cases+=1
    # Root-size preference changes typography proportionally. Keep transport disabled.
    for width in (390,1280):
        page.set_viewport_size({'width':width,'height':844 if width<761 else 800})
        for lang in ('en','pt-BR'):
            for theme in ('dark','light'):
                page.evaluate("([l,t])=>{UI.i18n.set(l);UI.theme.set(t);document.documentElement.style.fontSize='20px';document.querySelector('[data-landing-form]').dataset.contactReady='false';}",[lang,theme])
                assert page.evaluate("""()=>{
                    const q=s=>document.querySelector(s), css=(s,p=null)=>getComputedStyle(q(s),p);
                    const field=css('#landing-email'), search=css('[data-ui-search-query]');
                    const placeholder=css('#landing-email','::placeholder'), sp=css('[data-ui-search-query]','::placeholder');
                    const label=css('label[for="landing-email"]'), error=css('#landing-email-error');
                    const status=css('[data-landing-form-status]');
                    return field.fontSize==='20px' && search.fontSize==='20px'
                        && placeholder.fontSize==='16.25px' && sp.fontSize===placeholder.fontSize
                        && label.fontSize==='15px' && error.fontSize==='15px' && status.fontSize==='15px'
                        && Math.abs(parseFloat(status.lineHeight)-22.5)<.05;
                }"""), (width,lang,theme)
                assert page.evaluate(geometry)['overflow']<=1,(width,lang,theme,'expanded root overflow')
    page.evaluate("document.documentElement.style.removeProperty('font-size')")
    page.emulate_media(forced_colors='active')
    page.locator('#landing-name').focus()
    assert page.locator('#landing-name').evaluate("""e=>{const u=getComputedStyle(e.parentElement,'::after');return getComputedStyle(e).outlineStyle==='none' && u.forcedColorAdjust==='none' && Math.abs(new DOMMatrix(u.transform).a-1)<.001;}""")
    browser.close()
print(f'PASS: {cases} Contact layout cases + 8 expanded-root typography cases; no external network or mail')

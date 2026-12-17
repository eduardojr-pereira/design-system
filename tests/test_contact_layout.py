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
                page.evaluate("()=>{const f=document.querySelector('#landing-email');f.value='test';f.dispatchEvent(new Event('input'));document.querySelector('[data-landing-form]').requestSubmit();}")
                invalid=page.evaluate(geometry)
                assert page.locator('#landing-email').get_attribute('aria-invalid')=='true'
                assert page.locator('#landing-email-error').inner_text().strip()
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
                # Simulated slot only; never load the real provider or send data.
                page.evaluate("document.querySelector('[data-landing-form]').dataset.contactReady='true'")
                before=page.evaluate(geometry)
                page.evaluate("()=>{const s=document.querySelector('[data-contact-verification]');s.hidden=false;const d=document.createElement('div');d.dataset.layoutDummy='';d.style.width=s.clientWidth<300?'150px':'300px';d.style.height=s.clientWidth<300?'140px':'65px';s.append(d);}")
                after=page.evaluate(geometry)
                assert abs(before['send']-after['send'])<=1,(width,lang,theme,before,after)
                assert after['overflow']<=1,(width,lang,theme,after)
                page.evaluate("()=>{document.querySelector('[data-layout-dummy]').remove();document.querySelector('[data-contact-verification]').hidden=true;document.querySelector('[data-landing-form]').dataset.contactReady='false';}")
                cases+=1
    browser.close()
print(f'PASS: {cases} Contact layout cases; no external network or mail')

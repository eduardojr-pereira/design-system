"""Responsibility: Test safe-preview, report localization and disclosure-state regressions.
Boundaries: No consumer report generation or publication.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright, expect
from support import environment, load_page, launch_browser, new_page, close_browser
from presentation import validate_bindings
from artifact_preview import prepare_artifact, MAX_BYTES, MAX_ROWS, MAX_COLUMNS

LOCAL={
 'en':{'content.result':'Synthetic result','content.limit':'Synthetic limitation','content.file':'Model evaluation','content.topic':'Statistics','content.method':'Time-series CV','content.source':'Source dataset','content.metric':'Rows','content.value':'1,200'},
 'pt-BR':{'content.result':'Resultado sintético','content.limit':'Limitação sintética','content.file':'Avaliação do modelo','content.topic':'Estatística','content.method':'Validação cruzada temporal','content.source':'Conjunto de dados de origem','content.metric':'Linhas','content.value':'1.200'}
}


def preview_checks():
    with TemporaryDirectory() as tmp:
        root=Path(tmp); (root/'data.csv').write_text('name,value\n'+'<tag>,5\n'*25); (root/'long.txt').write_text('a'*(MAX_BYTES+1)); (root/'summary.json').write_text('{"value":"<script>alert(1)</script>"}'); (root/'diagram.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"/>'); (root/'report.pdf').write_bytes(b'%PDF'); (root/'bad.txt').write_bytes(b'\xff'); (root/'link.txt').symlink_to(root/'long.txt')
        allowed={p.name for p in root.iterdir()}
        csv_item=prepare_artifact(root,'data.csv',allowed)
        assert csv_item['kind']=='csv' and len(csv_item['rows'])==MAX_ROWS and csv_item['truncated'] and csv_item['rows'][0][0]=='<tag>'
        assert MAX_ROWS==5
        (root/'ordered.csv').write_text('name,value\n'+''.join(f'row-{i},{i}\n' for i in range(8)))
        ordered=prepare_artifact(root,'ordered.csv',{'ordered.csv'})
        assert ordered['rows']==[[f'row-{i}',str(i)] for i in range(5)] and ordered['truncated'] and ordered['href']=='ordered.csv'
        (root/'exact.csv').write_text('name,value\n'+''.join(f'row-{i},{i}\n' for i in range(5)))
        assert not prepare_artifact(root,'exact.csv',{'exact.csv'})['truncated']
        (root/'wide.csv').write_text(','.join('x' for _ in range(MAX_COLUMNS+2))+'\n'+','.join('y'*400 for _ in range(MAX_COLUMNS+2)))
        wide=prepare_artifact(root,'wide.csv',{'wide.csv'}); assert wide['truncated'] and len(wide['columns'])==MAX_COLUMNS and len(wide['rows'][0][0])==300
        assert len(prepare_artifact(root,'long.txt',allowed)['text'])==MAX_BYTES
        assert prepare_artifact(root,'summary.json',allowed)['kind']=='text'
        assert prepare_artifact(root,'diagram.svg',allowed)['kind']=='image'
        assert prepare_artifact(root,'report.pdf',allowed)['kind']=='fallback'
        assert prepare_artifact(root,'bad.txt',allowed)['kind']=='fallback'
        for name in ('../data.csv','/data.csv','link.txt','not-authorized.txt','a\\b'):
            try: prepare_artifact(root,name,allowed|{'../data.csv','/data.csv','a\\b'})
            except ValueError: pass
            else: raise AssertionError(name)
        assert prepare_artifact(root,'summary.json',allowed)['href']=='summary.json'
        # Even explicitly authorized existing files need portable published names.
        for name in ('with space.csv','caf\u00e9.csv','literal%20.csv','hash#.csv','double..csv'):
            (root/name).write_text('name,value\nx,1',encoding='utf-8')
            try: prepare_artifact(root,name,{name})
            except ValueError: pass
            else: raise AssertionError(name)
        (root/'nested').mkdir()
        (root/'nested/data-01.csv').write_text('name,value\nx,1',encoding='utf-8')
        assert prepare_artifact(root,'nested/data-01.csv',{'nested/data-01.csv'})['href']=='nested/data-01.csv'
        from routing import relative_href, validate_links
        href=relative_href('report/index.html','nested/data-01.csv')
        validate_links({'report/index.html':f'<a href="{href}" download>File</a>'},{'nested/data-01.csv'})
    print('PASS: explicit allowlist, safe paths, inert formats and bounded previews',flush=True)


def markup(categories=False):
    env=environment(LOCAL); m=env.globals['message']
    files=[{'name':'evaluation.csv','format':'CSV','href':'/fixture-data/evaluation.csv','label':m('content.file'),'kind':'csv','columns':[{'label':'RMSE'},{'label':'Model'}],'rows':[['10','<script>test</script>']],'truncated':True},
           {'name':'summary.json','format':'JSON','href':'/fixture-data/summary.json','label':m('content.file'),'kind':'text','text':'{"value":"<script>test</script>"}','truncated':False},
           {'name':'report.pdf','format':'PDF','href':'/fixture-data/report.pdf','kind':'fallback','truncated':False},
           {'name':'image.png','format':'PNG','href':'/fixture-data/missing.png','title':m('content.file'),'kind':'image','truncated':False}]
    for file,kind in zip(files,('tables','metrics','figures','figures'),strict=True):
        file['type']=m('shared.artifacts.'+kind)
    if categories:
        files[2]['category']=m('content.topic')
        files[3]['category']=m('content.method')
    items=[{'label':m('shared.conclusion.results'),'comment':m('content.result'),'body':[m('content.result')]},{'label':m('shared.conclusion.findings'),'comment':m('content.limit'),'body':[m('content.limit')]},{'label':m('shared.conclusion.next_steps'),'comment':m('content.limit'),'body':[]}]
    sources=[{'label':m('content.source'),'href':'/source','overview':[{'label':m('content.metric'),'value':m('content.value')}]}]
    topics=[{'label':m('content.topic'),'href':'/kb/statistics'}];methods=[m('content.method')]
    descriptors={key:dict(id=key,title=title,description=None) for key,title in [('conclusion','shared.conclusion.title'),('outputs','shared.artifacts.title'),('references','shared.references.title'),('technical-only','shared.references.title'),('empty','shared.conclusion.title')]}
    tpl="""{% import 'components/web/report_sections.html' as r %}<main>{{ r.conclusion(descriptors.conclusion,items,limitations=[limitation],next_steps=[limitation]) }}{{ r.outputs(descriptors.outputs,files,level=3) }}{{ r.references(descriptors.references,sources,topics,methods) }}{{ r.references(descriptors['technical-only'],none,topics,methods) }}{{ r.conclusion(descriptors.empty,[],[]) }}</main>"""
    html=env.from_string(tpl).render(items=items,files=files,sources=sources,topics=topics,methods=methods,descriptors=descriptors,limitation=m('content.limit'))
    validate_bindings(html,LOCAL); assert '<script>test</script>' not in html and '&lt;script&gt;test&lt;/script&gt;' in html
    return html


def state_check(page, locale):
    is_pt=locale=='pt-BR'
    assert page.locator('html').get_attribute('lang')==locale
    assert page.locator('#conclusion-title').text_content()==('Conclusão' if is_pt else 'Conclusion')
    assert page.locator('#references-title').text_content()==('Referências' if is_pt else 'References')
    assert page.locator('#references .ui-method-badge').inner_text()==('Validação cruzada temporal' if is_pt else 'Time-series CV')
    assert page.locator('#references .ui-reference-topics a').inner_text()==('Estatística' if is_pt else 'Statistics')
    assert page.locator('#references .ui-metric strong').inner_text()==('1.200' if is_pt else '1,200')
    assert page.locator('#references .ui-reference-topics svg').count()==1
    assert page.locator('#technical-only .ui-grid--two').count()==0
    assert page.locator('#empty').count()==0
    assert page.locator('.ui-indexed-item').count()==2
    assert page.locator('#outputs [data-ui-artifact-explorer]').count()==1
    assert page.locator('#conclusion .ui-beyond-results').count()==1


def browser_checks(html):
    with sync_playwright() as pw:
        browser=launch_browser(pw)
        try:
            page=new_page(browser,locale='pt-BR',viewport={'width':1280,'height':900},reduced_motion='reduce');load_page(page,html,local=LOCAL,lottie=True,css='main{margin:20px;min-width:0}')
            state_check(page,'pt-BR')
            assert page.locator('#conclusion .ui-indexed-list').evaluate("e=>getComputedStyle(e).borderTopWidth==='0px'")
            rows=page.locator('.ui-indexed-item');rows.nth(0).locator('summary').click();rows.nth(1).locator('summary').click()
            types=page.locator('[data-ui-filter=artifact-type] [data-ui-filter-value]')
            assert page.locator('[data-ui-artifact-preview]:visible h4').inner_text()=='evaluation.csv'
            types.nth(1).click()
            assert page.locator('[data-ui-artifact-preview]:visible h4').inner_text()=='summary.json'
            types.nth(0).click()
            assert page.locator('[data-ui-artifact-preview]:visible h4').inner_text()=='evaluation.csv'
            types.nth(1).click()
            toggle=page.locator('[data-ui-search-toggle]');toggle.click();query=page.locator('[data-ui-search-query]');query.fill('avaliacao json')
            assert page.locator('[data-ui-artifact-item]:visible').count()==1
            page.locator('[data-ui-artifact-select]:visible').click()
            assert page.locator('[data-ui-artifact-preview]:visible h4').inner_text()=='summary.json'
            assert page.locator('[data-ui-artifact-preview]:visible pre').inner_text()=='{"value":"<script>test</script>"}'
            expect(page.locator('[data-ui-artifact-preview]:visible pre')).to_have_accessible_name('summary.json')
            assert toggle.get_attribute('aria-label')=='Fechar busca'
            page.wait_for_function("document.querySelector('[data-ui-search-control] [data-ui-toggle-player]').hasAttribute('data-ui-lottie-ready')")
            assert page.evaluate("Math.round(UI.assets.get(document.querySelector('[data-ui-search-control] [data-ui-toggle-player]')).currentFrame) >= 28")
            for locale in ('en','pt-BR','en'):
                page.evaluate('(locale)=>UI.i18n.set(locale)',locale);state_check(page,locale)
                assert query.input_value()=='avaliacao json' and query.is_visible()
                assert rows.nth(0).get_attribute('open') is None and rows.nth(1).get_attribute('open') is not None
                assert page.locator('[data-ui-artifact-item]:visible').count()==1
                assert page.locator('[data-ui-artifact-preview]:visible h4').inner_text()=='summary.json'
                assert toggle.get_attribute('aria-label')==('Close search' if locale=='en' else 'Fechar busca')
                assert query.get_attribute('placeholder')==('Search titles, names or formats…' if locale=='en' else 'Buscar títulos, nomes ou formatos…')
                assert page.locator('[data-ui-artifact-preview]:visible a[download]').inner_text()==('Download file' if locale=='en' else 'Baixar arquivo')
                expect(page.locator('[data-ui-artifact-preview]:visible a[download]')).to_have_accessible_name(('Download file' if locale=='en' else 'Baixar arquivo')+' summary.json')
                expect(page.locator('[data-ui-artifact-image]')).to_have_attribute('alt','Model evaluation' if locale=='en' else 'Avaliação do modelo')
            page.evaluate("UI.theme.set('light')")
            assert query.input_value()=='avaliacao json' and page.locator('[data-ui-artifact-preview]:visible h4').inner_text()=='summary.json'
            query.fill('no match');assert page.locator('[data-ui-artifact-empty]').is_visible();assert page.locator('[data-ui-artifact-preview]:visible').count()==0
            page.evaluate("UI.i18n.set('pt-BR')");assert page.locator('[data-ui-artifact-empty]').inner_text()=='Nenhum arquivo encontrado.'
            query.press('Escape');assert not query.is_visible() and query.input_value()=='' and toggle.get_attribute('aria-expanded')=='false'
            assert page.locator('[data-ui-artifact-item]:visible').count()==1
            assert page.locator('[data-ui-artifact-preview]:visible h4').inner_text()=='summary.json'
            page.wait_for_function("UI.assets.get(document.querySelector('[data-ui-search-control] [data-ui-toggle-player]'))?.currentFrame===0")
            print('PASS: PT-BR cold startup, repeated locale/theme switches preserve query, selection and expansion; localized accessibility and real Lottie settling',flush=True)
            page.close()
            page=new_page(browser,viewport={'width':360,'height':740},reduced_motion='reduce');load_page(page,markup(categories=True),local=LOCAL,css='main{margin:12px;min-width:0}')
            page.locator('[data-ui-filter=artifact-type] [data-ui-filter-value]').nth(2).click()
            assert page.locator('[data-ui-artifact-preview]:visible h4').inner_text()=='report.pdf'
            page.locator('[data-ui-artifact-select]').nth(2).click()
            assert page.locator('[data-ui-artifact-preview]:visible').inner_text().find('Preview unavailable')>=0
            page.evaluate("UI.i18n.set('pt-BR')");assert 'Prévia indisponível' in page.locator('[data-ui-artifact-preview]:visible').inner_text()
            page.locator('[data-ui-artifact-select]').nth(3).click();page.locator('[data-ui-image-error]').wait_for(state='visible');assert 'Prévia indisponível' in page.locator('[data-ui-image-error]').inner_text()
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
            types=page.locator('[data-ui-filter=artifact-type] [data-ui-filter-value]')
            types.nth(0).click();assert page.locator('[data-ui-artifact-preview]:visible h4').inner_text()=='evaluation.csv'
            types.nth(2).click();assert page.locator('[data-ui-artifact-preview]:visible h4').inner_text()=='Avaliação do modelo'
            expect(page.locator('[data-ui-artifact-preview]:visible a[download]')).to_have_accessible_name('Baixar arquivo Avaliação do modelo')
            assert page.locator('.ui-artifact-previews').evaluate("e=>getComputedStyle(e).borderTopWidth==='0px'")
            assert page.locator('.ui-artifact-layout').evaluate("""e=>{
                const list=e.querySelector('.ui-artifact-list').getBoundingClientRect();
                const preview=e.querySelector('.ui-artifact-previews').getBoundingClientRect();
                const parent=e.getBoundingClientRect();
                return preview.top>=list.bottom-1 && Math.abs(list.left-preview.left)<1 &&
                    Math.abs(list.width-parent.width)<1 && Math.abs(preview.width-parent.width)<1;
            }""")
            print('PASS: mobile stacking, unsupported/missing image fallback and no overflow',flush=True)
            preview=page.locator('[data-ui-artifact-preview]:visible h4')
            links=page.locator('[data-ui-artifact-select]')
            category=page.locator('[data-ui-filter=artifact-category] [data-ui-filter-value]')
            category.nth(1).click();expect(preview).to_have_text('report.pdf')
            category.nth(0).click();expect(preview).to_have_text('Avaliação do modelo')
            toggle=page.locator('[data-ui-search-toggle]');toggle.click()
            query=page.locator('[data-ui-search-query]')
            query.fill('report.pdf');expect(preview).to_have_text('report.pdf')
            query.fill('no match');expect(preview).to_have_count(0)
            expect(page.locator('[data-ui-artifact-select][aria-current]')).to_have_count(0)
            query.press('Escape');expect(preview).to_have_text('Avaliação do modelo')
            expect(links.nth(3)).to_have_attribute('aria-current','true')
            toggle.click();query.fill('report.pdf');links.nth(2).click()
            query.press('Escape');expect(preview).to_have_text('report.pdf')
            types.nth(0).click();expect(preview).to_have_text('evaluation.csv')
            types.nth(2).click();expect(preview).to_have_text('report.pdf')
            page.evaluate("UI.i18n.set('en');UI.theme.set('light')")
            expect(preview).to_have_text('report.pdf')
            expect(links.nth(2)).to_have_attribute('aria-current','true')
            print('PASS: explicit selection survives category, search, no matches, type, locale and theme; explicit replacement wins',flush=True)
            page.close()
            for motion in ('no-preference','reduce'):
                page=new_page(browser,java_script_enabled=False,viewport={'width':360,'height':740},reduced_motion=motion)
                load_page(page,html,local=LOCAL,scripts=False)
                row=page.locator('.ui-indexed-item').nth(1)
                row.locator('summary').click()
                expect(row).to_have_attribute('open','')
                # Native CSS disclosure can still be transitioning after the click.
                # Auto-retry the original visibility requirements; never relax them.
                previews=page.locator('[data-ui-artifact-preview]')
                downloads=page.locator('[data-ui-artifact-preview] a[download]')
                expect(previews).to_have_count(4)
                expect(downloads).to_have_count(4)
                expect(page.locator('[data-ui-artifact-preview]:visible')).to_have_count(4,timeout=5000)
                expect(page.locator('[data-ui-artifact-preview] a[download]:visible')).to_have_count(4,timeout=5000)
                for item, name in zip(downloads.all(), ('evaluation.csv','summary.json','report.pdf','Model evaluation'), strict=True):
                    expect(item).to_have_accessible_name('Download file '+name)
                    expect(item.locator('svg.ui-link__arrow--download')).to_have_count(1)
                    expect(item.locator('svg')).to_have_attribute('aria-hidden','true')
                    assert not item.evaluate("e=>e.classList.contains('ui-action')")
                    expect(item).to_be_visible()
                    item.scroll_into_view_if_needed()
                    expect(item).to_be_in_viewport()
                assert not page.locator('[data-ui-search-control]').is_visible()
                assert page.locator('iframe,object,embed').count()==0
                print(f'PASS: native disclosure and all authorized download links without JavaScript ({motion})',flush=True)
                page.close()
        finally: close_browser(browser)

def shared_search_checks():
    local={'en':{'content.search':'Search notes','content.close':'Close notes search','content.placeholder':'Note title'},'pt-BR':{'content.search':'Buscar notas','content.close':'Fechar busca de notas','content.placeholder':'Título da nota'}}
    image={'src':'/assets/badges/status/passed_en.svg','en_src':'/assets/badges/status/passed_en.svg','pt_br_src':'/assets/badges/status/passed_pt_br.svg','label':'Example','alt':'Example','caption':'Example'}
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
            assert page.locator('img').count()==3 and page.locator('img').evaluate_all("els=>els.every(e=>e.getAttribute('src')==='/assets/badges/status/passed_pt_br.svg')")
            page.evaluate("UI.i18n.set('en')");assert query.input_value()=='ação' and toggle.get_attribute('aria-label')=='Close notes search' and query.get_attribute('placeholder')=='Note title'
            assert page.locator('img').evaluate_all("els=>els.every(e=>e.getAttribute('src')==='/assets/badges/status/passed_en.svg')")
            query.press('Escape');assert not query.is_visible() and query.input_value()=='' and page.evaluate('queries.at(-1)')=='' and toggle.evaluate('e=>e===document.activeElement')
            assert not page.locator('[data-ui-artifact-explorer]').count()
            page.close()
        finally: close_browser(browser)
    print('PASS: independent reusable search control, bilingual labels, focus, query event and shared image variants',flush=True)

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

def preview_motion_checks():
    with sync_playwright() as pw:
        browser=launch_browser(pw)
        try:
            for motion in ('no-preference','reduce'):
                page=new_page(browser,viewport={'width':1280,'height':900},reduced_motion=motion)
                load_page(page,markup(),local=LOCAL,lottie=True)
                result=page.evaluate("""() => {
                    const filters=document.querySelectorAll('[data-ui-filter=artifact-type] [data-ui-filter-value]');
                    filters[1].click();
                    const panel=document.querySelector('[data-ui-artifact-preview]:not([hidden])');
                    const animation=panel.getAnimations().find(a=>a.animationName==='ui-motion-enter');
                    document.querySelector('[data-ui-artifact-select][aria-current=true]').click();
                    const same=panel.getAnimations().find(a=>a.animationName==='ui-motion-enter');
                    return {name:panel.querySelector('h4').textContent,animated:!!animation,stable:animation===same,
                        count:document.querySelectorAll('[data-ui-artifact-preview]:not([hidden])').length};
                }""")
                assert result=={'name':'summary.json','animated':motion=='no-preference','stable':True,'count':1},result
                link=page.locator('[data-ui-artifact-preview]:visible a[download]')
                expect(link).to_have_accessible_name('Download file summary.json')
                expect(link.locator('svg.ui-link__arrow--download')).to_have_count(1)
                assert link.get_attribute('href')=='/fixture-data/summary.json'
                link.hover()
                page.wait_for_function("""expected=>{
                    const icon=document.querySelector('[data-ui-artifact-preview]:not([hidden]) .ui-link__arrow--download');
                    return Math.abs(new DOMMatrix(getComputedStyle(icon).transform).m42-expected)<.05;
                }""",arg=3 if motion=='no-preference' else 0)
                page.close()
        finally: close_browser(browser)
    print('PASS: shared download icon, native link, preview entry, unchanged selection and reduced motion',flush=True)

if __name__=='__main__':
    preview_checks();browser_checks(markup());shared_search_checks();persistent_editorial_search_checks();preview_motion_checks()

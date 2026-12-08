"""Responsibility: Run real Plotly regressions for locale, presentation and interaction preservation.
Boundaries: No project model evaluation or production chart implementation.
"""
from copy import deepcopy
import json
from playwright.sync_api import sync_playwright
from support import environment, load_page, launch_browser, new_page, close_browser
from plotly_presentation import chart_payload
from plotly.offline import get_plotlyjs

LOCAL={
 'en':{'content.title':'Hourly demand','content.x':'Hour','content.y':'Rentals','content.a':'Working day','content.b':'Holiday','content.name':'Observed','content.hover':'Hour %{text}: %{y:.2f}<extra></extra>','content.menu':'Show both','content.alt':'Interactive demand','content.fallback':'See the source notebook.'},
 'pt-BR':{'content.title':'Demanda horária','content.x':'Hora','content.y':'Aluguéis','content.a':'Dia útil','content.b':'Feriado','content.name':'Observado','content.hover':'Hora %{text}: %{y:.2f}<extra></extra>','content.menu':'Mostrar ambos','content.alt':'Demanda interativa','content.fallback':'Consulte o notebook.'}}
FIGURE={'data':[{'type':'scatter','mode':'markers','x':['work','holiday'],'y':[1234.56,456.78],'customdata':['original A','original B'],'name':'Observed','marker':{'size':14},'selectedpoints':[1]}, {'type':'scatter','mode':'markers','x':['work','holiday'],'y':[321,654],'name':'Model','visible':'legendonly'}], 'layout':{'width':900,'height':340,'margin':{'l':70,'r':25,'b':60,'t':90},'xaxis':{'type':'category','tickmode':'array','tickvals':['work','holiday'],'ticktext':['Working day','Holiday']},'yaxis':{'range':[0,1500]},'updatemenus':[{'type':'dropdown','active':0,'buttons':[{'label':'Show both','method':'restyle','args':[{'visible':[True,True]}]},{'label':'Hide model','method':'restyle','args':[{'visible':[True,'legendonly']}]}]}]}}
TRANSLATIONS={'layout':{'title.text':'content.title','xaxis.title.text':'content.x','yaxis.title.text':'content.y','xaxis.ticktext':['content.a','content.b'],'updatemenus[0].buttons[0].label':'content.menu'},'traces':[{'index':0,'fields':{'name':'content.name','text':['content.a','content.b'],'hovertemplate':'content.hover'}}]}
COLORS=[{'trace':0,'path':'marker.color','palette':'ep-muted-pastel','index':0}]

def payload(ident, **kwargs):
    return chart_payload(ident,deepcopy(FIGURE),translations=TRANSLATIONS,colors=COLORS,palette='ep-muted-pastel',local=LOCAL,**kwargs)

def validate_payload():
    raw=str(payload('demand')); assert '</script>' not in raw[:-9]; assert 'localeModule' not in raw; assert '%{text}' in LOCAL['en']['content.hover']
    default_config = {'responsive': True, 'displaylogo': False}
    for supplied in (None, {}, default_config, {'displaylogo': True}, {'scrollZoom': True}):
        encoded = str(payload('demand', config=supplied))
        assert json.loads(encoded[encoded.index('>')+1:-9])['config'] == {**default_config, **(supplied or {})}
    try:
        payload('demand', config=[])
    except ValueError:
        pass
    else:
        raise AssertionError('Invalid chart configuration accepted')
    for bad in [{'layout':{'yaxis.range':'content.title'}},{'traces':[{'index':0,'fields':{'x':'content.a'}}]},{'layout':{'title.text':'content.missing'}},{'layout':{'title.text':['content.a','content.b']}},{'layout':{'xaxis.ticktext':['content.a']}},{'layout':{'xaxis.ticktext':'content.a'}},{'traces':[{'index':0,'fields':{'name':['content.a','content.b']}}]},{'traces':[{'index':0,'fields':{'text':['content.a']}}]}]:
        try: chart_payload('demand',FIGURE,translations=bad,local=LOCAL)
        except ValueError: pass
        else: raise AssertionError('Unsafe binding accepted')
    scale_fig={'data':[{'type':'heatmap','z':[[1,2],[3,4]]}], 'layout':{}}
    spec=str(chart_payload('heatmap',scale_fig,colors=[{'trace':0,'path':'colorscale','palette':'nuuk'}],local=LOCAL))
    cfg=json.loads(spec[spec.index('>')+1:-9]); vals=cfg['colors'][0]['values']; assert vals['light']==vals['dark'] and vals['light'][0][0]==0 and vals['light'][-1][0]==1
    print('PASS: chart payload, safe serialization, canonical categorical/continuous palettes and presentation-only translation fields',flush=True)


def fixture(page, scripts=True):
    # Exercise logo sanitization and duplicate-ID protection with an explicit opt-in.
    env=environment(LOCAL)
    body=env.from_string("{% import 'components/web/plotly.html' as p %}{{ p.chart('demand',message('content.alt'),message('content.fallback')) }}{{ p.chart('second',message('content.alt'),message('content.fallback')) }}").render()+str(payload('demand',config={'displaylogo':True}))+str(chart_payload('second',{'data':[{'type':'scatter','x':['2024-01-01','2024-02-01','2024-03-01'],'y':[1,2,3]}],'layout':{'height':300,'xaxis':{'type':'date','tickmode':'array','tickvals':['2024-01-01','2024-02-01','2024-03-01'],'tickformat':'%b %Y'}}},translations={'layout':{'title.text':'content.title'}},config={'displaylogo':True},local=LOCAL))
    load_page(page,body,local=LOCAL,scripts=scripts)


def load_runtime(page):
    # Actual installed Plotly.js, not a fake. Load after DOMContentLoaded to exercise late runtime.
    page.evaluate("()=>{window.localeRequests=0; const originalFetch=window.fetch;window.fetch=(url,...args)=>{if(String(url).endsWith('/vendor/plotly/pt-BR.json'))window.localeRequests++;return originalFetch(url,...args)}}")
    page.add_script_tag(content=get_plotlyjs())
    page.evaluate('UI.plotly.refresh()')
    page.wait_for_function("document.querySelectorAll('[data-ui-plotly-ready]').length===2")
    assert page.evaluate('window.localeRequests')==1
    check_modebar_contract(page)


def check_modebar_contract(page):
    assert page.locator('[data-ui-plotly] a.modebar-btn--logo').count()==2
    assert page.evaluate("""() => [...document.querySelectorAll('[data-ui-plotly] a.modebar-btn--logo')].every(a=>a.target==='_blank' && a.relList.contains('noopener') && a.relList.contains('noreferrer') && !a.querySelector('g[id=symbol]'))""")
    assert page.evaluate("""() => {const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);return ids.length===new Set(ids).size}""")


def check_locale(page, locale, theme):
    check_modebar_contract(page)
    pt=locale=='pt-BR'; info=page.evaluate("() => {const g=document.getElementById('demand');return {title:g.layout.title.text,x:g.layout.xaxis.title.text,y:g.layout.yaxis.title.text,ticks:g.layout.xaxis.ticktext,menu:g.layout.updatemenus[0].buttons[0].label,name:g.data[0].name,traceText:g.data[0].text,hover:g.data[0].hovertemplate,locale:g._context.locale,separators:g.layout.separators,bg:g.layout.paper_bgcolor,color:g.data[0].marker.color,modebar:[...g.querySelectorAll('.modebar-btn')].map(e=>e.getAttribute('data-title'))}}")
    assert info['title']==('Demanda horária' if pt else 'Hourly demand'),info
    assert info['x']==('Hora' if pt else 'Hour') and info['y']==('Aluguéis' if pt else 'Rentals'),info
    assert info['ticks']==(['Dia útil','Feriado'] if pt else ['Working day','Holiday']),info
    assert info['menu']==('Mostrar ambos' if pt else 'Show both'),info
    assert info['name']==('Observado' if pt else 'Observed') and info['hover']==LOCAL[locale]['content.hover'],info
    assert info['traceText']==info['ticks'],info
    assert info['locale']==locale and info['separators']==(',.' if pt else '.,'),info
    assert info['bg'].lower()==('#333230' if theme=='dark' else '#ffffff'),info
    assert info['color']==('#7CA5A8' if theme=='dark' else '#427C83'),info
    assert ('Ampliar zoom' if pt else 'Zoom in') in info['modebar'],info
    assert ('Fev 2024' if pt else 'Feb 2024') in page.locator('#second .xtick').all_text_contents()


def main_browser(browser):
    page=new_page(browser,locale='pt-BR',viewport={'width':950,'height':800});fixture(page);load_runtime(page)
    print('Plotly.js runtime:',page.evaluate('Plotly.version'),flush=True)
    check_locale(page,'pt-BR','dark')
    page.evaluate("Plotly.Fx.hover(document.getElementById('demand'),[{curveNumber:0,pointNumber:0}])")
    page.wait_for_function("document.querySelector('#demand .hoverlayer').textContent.includes('Dia útil')")
    assert '1234,56' in page.locator('#demand .hoverlayer').text_content() or '1.234,56' in page.locator('#demand .hoverlayer').text_content()
    page.evaluate("Plotly.Fx.unhover(document.getElementById('demand'))")
    page.evaluate("async()=>{let g=document.getElementById('demand');await Plotly.relayout(g,{'xaxis.range':[-.1,.8],'yaxis.range':[100,1000],'updatemenus[0].active':1});await Plotly.restyle(g,{visible:'legendonly'},[1]);await Plotly.restyle(g,{selectedpoints:[[0]]},[0]);window.originalGraph=g;window.originalData=JSON.stringify(g.data.map(t=>[t.x,t.y,t.customdata,t.visible,t.selectedpoints]));window.originalRange=JSON.stringify([g.layout.xaxis.range,g.layout.yaxis.range,g.layout.updatemenus[0].active]);}")
    for locale,theme in [('en','light'),('pt-BR','dark'),('en','dark')]:
        page.evaluate("([l,t])=>{UI.i18n.set(l);UI.theme.set(t);return UI.plotly.refresh()}",[locale,theme]);check_locale(page,locale,theme)
        assert page.evaluate("()=>{const g=document.getElementById('demand');return g===originalGraph && JSON.stringify(g.data.map(t=>[t.x,t.y,t.customdata,t.visible,t.selectedpoints]))===originalData && JSON.stringify([g.layout.xaxis.range,g.layout.yaxis.range,g.layout.updatemenus[0].active])===originalRange}")
    print('PASS: PT-BR cold startup, live locale/theme, native modebar, category labels, hover tokens, preserved zoom/data/visibility/selection/menu',flush=True)
    # Failure after native locale switched: reverting to last committed locale must reconcile.
    page.evaluate("""async()=>{const old=Plotly.relayout;Plotly.relayout=(g,...args)=>{if(g.id==='demand'){return Promise.reject(new Error('partial locale failure'));}return old(g,...args)};try{UI.i18n.set('pt-BR');await UI.plotly.refresh();if(document.getElementById('demand')._context.locale!=='pt-BR'||document.getElementById('demand').layout.title.text!=='Hourly demand')throw Error('partial failure not reproduced');}finally{Plotly.relayout=old;}UI.i18n.set('en');await UI.plotly.refresh();}""")
    check_locale(page,'en','dark')
    assert page.evaluate("()=>{const g=document.getElementById('demand');return g===originalGraph && JSON.stringify(g.data.map(t=>[t.x,t.y,t.customdata,t.visible,t.selectedpoints]))===originalData && JSON.stringify([g.layout.xaxis.range,g.layout.yaxis.range,g.layout.updatemenus[0].active])===originalRange}")
    # Inject rapid consecutive changes and one rejected update; other figures still settle.
    page.evaluate("()=>{const old=Plotly.relayout;window.failure=0;Plotly.relayout=(g,...args)=>{if(g.id==='demand'&&!failure++){return Promise.reject(new Error('fixture failure'));}return old(g,...args)}; UI.i18n.set('pt-BR');UI.theme.set('light');UI.i18n.set('en');UI.theme.set('dark');UI.i18n.set('pt-BR');return UI.plotly.refresh()}")
    assert page.evaluate("document.getElementById('second').layout.title.text")=='Demanda horária'
    page.evaluate('UI.plotly.refresh()');check_locale(page,'pt-BR','dark')
    print('PASS: rapid changes, isolated chart failure and retry, late runtime',flush=True)
    page.close()
    page=new_page(browser,locale='en-US',viewport={'width':360,'height':760});fixture(page);load_runtime(page)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    assert page.locator('#demand').get_attribute('aria-label')=='Interactive demand'
    assert page.locator('[data-ui-plotly-fallback]').first.is_hidden()
    page.close();page=new_page(browser,viewport={'width':360,'height':760});fixture(page,scripts=False)
    assert page.locator('[data-ui-plotly-fallback]').first.is_visible()
    print('PASS: narrow chart containment and accessible static fallback without JavaScript',flush=True);page.close()

def editorial_horizontal_browser(browser):
    labels=['Polynomial ridge (degree 2)','Histogram gradient boosting','categorical__weather_condition']
    figure={'data':[{'type':'bar','orientation':'h','x':[100,200,300],'y':labels,'error_x':{'type':'data','array':[15,25,35],'visible':True}}], 'layout':{'height':360,'margin':{'l':205,'r':30,'t':70,'b':60},'yaxis':{'autorange':'reversed'}}}
    env=environment(LOCAL)
    body=env.from_string("{% import 'components/web/plotly.html' as p %}{{ p.chart('horizontal',message('content.alt'),editorial=true) }}").render()+str(chart_payload('horizontal',figure,local=LOCAL))
    page=new_page(browser,viewport={'width':950,'height':800});load_page(page,body,local=LOCAL,css='body{margin:8px}')
    page.add_script_tag(content=get_plotlyjs());page.evaluate('UI.plotly.refresh()')
    page.locator('#horizontal[data-ui-plotly-ready]').wait_for()
    # Charts without an explicit configuration use the canonical no-logo default.
    assert page.locator('#horizontal a.modebar-btn--logo').count()==0
    assert page.evaluate("document.getElementById('horizontal')._context.displaylogo === false")
    page.evaluate("async()=>{let g=document.getElementById('horizontal');await Plotly.relayout(g,{'xaxis.range':[0,400]});window.original=JSON.stringify([g.data[0].x,g.data[0].y,g.data[0].error_x.array,g.layout.xaxis.range]);}")
    for width in (390,320,950):
        page.set_viewport_size({'width':width,'height':800});page.evaluate('UI.plotly.refresh()')
        page.wait_for_function("""()=>{let g=document.getElementById('horizontal');return Math.abs(g._fullLayout.width-g.clientWidth)<=1 && (innerWidth>=640 ? g.layout.margin.l===205 : g.layout.margin.l<170);}""")
        assert page.evaluate("""()=>{let g=document.getElementById('horizontal'),v=g.parentElement;return v.scrollWidth<=v.clientWidth+1 && g._fullLayout._size.w>100 && JSON.stringify([g.data[0].x,g.data[0].y,g.data[0].error_x.array,g.layout.xaxis.range])===original;}""")
        if width<640: assert page.evaluate("document.getElementById('horizontal').layout.yaxis.ticktext.some(t=>t.includes('<br>'))")
    page.close();print('PASS: editorial horizontal bars fit narrow and wide containers; labels, data, errors and zoom preserved',flush=True)


def evidence_scope_browser(browser, *, expect_global=False):
    """Use a real evidence control with one unrelated chart and two compact frames."""
    env=environment(LOCAL)
    message=env.globals['message']
    frames=[dict(chart=dict(id=ident,label=message('content.alt'),fallback=message('content.fallback'),payload=payload(ident)),caption=message('content.title')) for ident in ('compact_a','compact_b')]
    body=env.from_string("{% import 'components/web/interactive.html' as i %}{% import 'components/web/plotly.html' as p %}{{ i.evidence(frames) }}{{ p.chart('outside',message('content.alt')) }}").render(frames=frames)+str(payload('outside'))
    page=new_page(browser,viewport={'width':950,'height':800},reduced_motion='reduce')
    try:
        load_page(page,body,local=LOCAL)
        page.add_script_tag(content=get_plotlyjs());page.evaluate('UI.plotly.refresh()')
        page.wait_for_function("['compact_a','outside'].every(id=>document.getElementById(id).hasAttribute('data-ui-plotly-ready'))")
        assert not page.locator('#compact_b').is_visible()
        page.evaluate('''()=>{window.evidenceReads={globalScans:0,lookups:[]};const qs=Document.prototype.querySelectorAll,byId=Document.prototype.getElementById;Document.prototype.querySelectorAll=function(s){if(s==='script[type="application/json"][data-ui-plotly-spec]'&&new Error().stack.includes('plotly.js'))evidenceReads.globalScans++;return qs.call(this,s)};Document.prototype.getElementById=function(id){if(['compact_a','compact_b','outside'].includes(id)&&new Error().stack.includes('plotly.js'))evidenceReads.lookups.push(id);return byId.call(this,id)}}''')
        dot=page.locator('[data-ui-evidence] [data-ui-frame-index="1"]')
        dot.click()
        page.locator('#compact_b[data-ui-plotly-ready]').wait_for()
        assert dot.get_attribute('aria-current')=='true' and page.locator('#compact_b').is_visible()
        assert not page.locator('#compact_a').is_visible()
        page.evaluate('()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)))')
        counts=page.evaluate('evidenceReads')
        if expect_global:
            assert counts['globalScans']>=1 and 'outside' in counts['lookups'], counts
        else:
            assert counts=={'globalScans':0,'lookups':[]}, counts
        assert page.locator('#outside[data-ui-plotly-ready]').is_visible()
        print(f"PASS: evidence click ({'baseline global discovery reproduced' if expect_global else 'local discovery only'}): {counts}",flush=True)
        return counts
    finally:
        page.close()


def delayed_geometry_browser(browser):
    """A locale update must apply the live width after a delayed native react."""
    env=environment(LOCAL)
    body=env.from_string("{% import 'components/web/plotly.html' as p %}{{ p.chart('race',message('content.alt'),editorial=true) }}").render()+str(payload('race'))
    page=new_page(browser,viewport={'width':1050,'height':800},reduced_motion='reduce')
    try:
        load_page(page,body,local=LOCAL)
        page.add_script_tag(content=get_plotlyjs());page.evaluate('UI.plotly.refresh()')
        page.locator('#race[data-ui-plotly-ready]').wait_for()
        assert page.locator('#race').evaluate('n=>n.clientWidth>=700')
        page.evaluate('''()=>{const graph=document.getElementById('race'),native=Plotly.react;window.geometryRace={entered:false,done:false};Plotly.react=async function(node,...args){if(node===graph&&!geometryRace.entered){geometryRace.entered=true;await new Promise(resolve=>geometryRace.release=resolve)}return native.call(this,node,...args)};UI.i18n.set('pt-BR');UI.plotly.refresh().then(()=>geometryRace.done=true)}''')
        page.wait_for_function('geometryRace.entered && typeof geometryRace.release === "function"')
        page.locator('#race').evaluate("n=>{n.style.width='500px'}")
        page.wait_for_function("document.getElementById('race').clientWidth===500")
        # Let ResizeObserver report the changed geometry while react is blocked.
        page.evaluate('()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)))')
        page.evaluate('geometryRace.release()')
        page.wait_for_function('geometryRace.done')
        state=page.locator('#race').evaluate('n=>({client:n.clientWidth,width:n.layout.width,right:n.layout.margin.r,locale:n._context.locale})')
        assert state=={'client':500,'width':500,'right':12,'locale':'pt-BR'}, state
        print('PASS: delayed native locale update reconciles editorial width without second resize',flush=True)
    finally:
        page.close()

if __name__=='__main__':
    validate_payload()
    with sync_playwright() as pw:
        browser=launch_browser(pw)
        try: main_browser(browser); editorial_horizontal_browser(browser); evidence_scope_browser(browser); delayed_geometry_browser(browser)
        finally: close_browser(browser)

/*
 * Responsibility: Render native Plotly figures with shared theme and locale state.
 * Boundaries: No analytical transformation or independent preference ownership.
 */
(() => {
    'use strict';
    window.UI ??= {};
    const graphs = new Map();
    let localeRegistration;
    const clone = value => JSON.parse(JSON.stringify(value));
    const report = (node, error) => console.error('UI Plotly:', node.id, error);
    function contrast(layout, data) {
        const css = getComputedStyle(document.documentElement);
        const color = name => css.getPropertyValue('--ui-color-' + name).trim();
        const text = color('text'), muted = color('muted'), border = color('border'), bg = color('bg');
        const patch = {
            paper_bgcolor: 'rgba(0,0,0,0)', plot_bgcolor: 'rgba(0,0,0,0)',
            'font.color': text, 'title.font.color': text, 'legend.font.color': text,
            'legend.bgcolor': 'rgba(0,0,0,0)', 'hoverlabel.bgcolor': bg,
            'hoverlabel.font.color': text, 'hoverlabel.bordercolor': border,
            'modebar.bgcolor': 'rgba(0,0,0,0)', 'modebar.color': muted, 'modebar.activecolor': color('accent'),
            separators: UI.i18n.current() === 'pt-BR' ? ',.' : '.,'
        };
        function axis(key) {
            Object.assign(patch, {[key+'.gridcolor']: border, [key+'.zerolinecolor']: border,
                [key+'.linecolor']: border, [key+'.tickfont.color']: muted, [key+'.title.font.color']: text,
                [key+'.automargin']: true});
        }
        for (const [key, value] of Object.entries(layout)) {
            if (/^[xy]axis\d*$/.test(key)) {
                axis(key);
                if (value.rangeslider) Object.assign(patch,{[key+'.rangeslider.bgcolor']:bg,[key+'.rangeslider.bordercolor']:border});
                if (value.rangeselector) Object.assign(patch,{[key+'.rangeselector.bgcolor']:bg,[key+'.rangeselector.bordercolor']:border,[key+'.rangeselector.font.color']:text,[key+'.rangeselector.activecolor']:border});
            }
            if (/^scene\d*$/.test(key)) {
                patch[key+'.bgcolor']='rgba(0,0,0,0)';
                for (const dimension of ['xaxis','yaxis','zaxis']) {
                    const a=key+'.'+dimension;
                    patch[a+'.gridcolor']=border;patch[a+'.tickfont.color']=muted;
                    patch[a+'.title.font.color']=text;patch[a+'.backgroundcolor']=bg;
                }
            }
            if (/^coloraxis\d*$/.test(key)) Object.assign(patch,{[key+'.colorbar.tickfont.color']:muted,[key+'.colorbar.title.font.color']:text});
        }
        if (data.some(t=>!t.type || ['scatter','scattergl','bar','box','violin','heatmap','histogram','contour'].includes(t.type))) for (const a of ['xaxis','yaxis']) if (!layout[a]) axis(a);
        (layout.annotations||[]).forEach((a,i)=>{ if (!a.bgcolor) patch[`annotations[${i}].font.color`]=text; });
        (layout.updatemenus||[]).forEach((_,i)=>Object.assign(patch,{[`updatemenus[${i}].bgcolor`]:bg,[`updatemenus[${i}].bordercolor`]:border,[`updatemenus[${i}].font.color`]:text}));
        (layout.sliders||[]).forEach((_,i)=>Object.assign(patch,{[`sliders[${i}].bgcolor`]:bg,[`sliders[${i}].bordercolor`]:border,[`sliders[${i}].font.color`]:text}));
        return patch;
    }
    // The two native figures differ only in localized text. Derive changes instead of storing a third presentation contract.
    function localized(a,b,path='',out={}) {
        if (JSON.stringify(a)===JSON.stringify(b)) return out;
        if (Array.isArray(a) && Array.isArray(b) && a.length===b.length && a.some(v=>v && typeof v==='object')) {
            a.forEach((v,i)=>localized(v,b[i],`${path}[${i}]`,out));
        } else if (a && b && !Array.isArray(a) && typeof a==='object' && typeof b==='object') {
            for (const key of Object.keys(a)) localized(a[key],b[key],path?`${path}.${key}`:key,out);
        } else out[path]=clone(b);
        return out;
    }
    function config(locale,compact) {return {responsive:true,displaylogo:false,locale,...(compact?{staticPlot:true,displayModeBar:false}:{})};}
    // R1/R2 identified these editorial mounts; leave compact and unaffected figures on the original path.
    const narrowMounts = new Set(["plot-benchmark", "plot-calibration-curves", "plot-center-coverage", "plot-composition", "plot-correlation-matrix", "plot-cultivar-centroids", "plot-cv", "plot-dbscan-noise", "plot-decomposition", "plot-fasting-age-performance", "plot-fasting-ap", "plot-fasting-calibration", "plot-fasting-pr", "plot-fasting-roc", "plot-fold-comparison", "plot-hourly-cv", "plot-hourly-heatmap", "plot-hourly-profile", "plot-hourly-workday", "plot-importance", "plot-initial-benchmark", "plot-mec-ap", "plot-median-ari-gower", "plot-permutation-importance", "plot-precision-recall-curves", "plot-prevalence-age", "plot-prevalence-bmi", "plot-quantiles", "plot-retail-specifications", "plot-roc-curves", "plot-sensitivity", "plot-silhouette-gower"]);
    const horizontalLegends = new Set(["plot-benchmark", "plot-calibration-curves", "plot-composition", "plot-cultivar-centroids", "plot-dbscan-noise", "plot-decomposition", "plot-fasting-age-performance", "plot-fasting-ap", "plot-fasting-calibration", "plot-fasting-pr", "plot-fasting-roc", "plot-fold-comparison", "plot-hourly-profile", "plot-hourly-workday", "plot-mec-ap", "plot-median-ari-gower", "plot-precision-recall-curves", "plot-prevalence-age", "plot-prevalence-bmi", "plot-quantiles", "plot-retail-specifications", "plot-roc-curves", "plot-silhouette-gower"]);
    // Scope the shared odds-ratios ID by its existing localized accessible-label key.
    function diabetesOdds(node) {
        return node.id==='plot-odds-ratios' && node.getAttribute('data-i18n-aria-label')==='content.diabetes.chart.odds_ratios.title';
    }
    function adaptedMount(node) {
        return !node.hasAttribute('data-ui-plotly-compact') && node.hasAttribute('data-ui-plotly-editorial') && (narrowMounts.has(node.id)||diabetesOdds(node));
    }
    // Break only existing words for narrow categorical labels; do not replace translations.
    function wrapTick(text, limit) {
        if(typeof text!=='string'||text.includes('<'))return text;
        const lines=[];let line='';
        for(const word of text.split(' ')) {
            if(line && (line+' '+word).length>limit){lines.push(line);line=word;}
            else line=line?line+' '+word:word;
        }
        if(line)lines.push(line);
        return lines.join('<br>');
    }
    function responsiveFigure(node, fig, narrow, width) {
        const data=clone(fig.data), layout=clone(fig.layout);
        layout.width=width;layout.autosize=false;
        layout.title={...layout.title,text:''};
        if (!narrow) return {data,layout};
        layout.margin={...layout.margin,l:Math.min(layout.margin?.l??80,110),r:Math.min(layout.margin?.r??80,18),autoexpand:true};
        if (horizontalLegends.has(node.id)) {
            layout.legend={...layout.legend,orientation:'h',x:0,xanchor:'left',y:-0.22,yanchor:'top'};
            layout.height=(layout.height??450)+160;
        }
        if (node.id==='plot-hourly-cv'||node.id==='plot-correlation-matrix'||diabetesOdds(node)) {
            const axis=layout.yaxis;
            if(Array.isArray(axis?.ticktext))axis.ticktext=axis.ticktext.map(label=>wrapTick(label,15));
        }
        const bars=data.filter(t=>t.type==='heatmap'&&t.showscale!==false&&!t.coloraxis);
        if (bars.length) {
            layout.margin.b=Math.max(layout.margin.b??80,170);
            layout.height=(layout.height??450)+90;
            const css=getComputedStyle(document.documentElement);
            const fg=css.getPropertyValue('--ui-color-text').trim();
            for (const t of bars) t.colorbar={...t.colorbar,orientation:'h',x:0.5,xanchor:'center',y:-0.22,yanchor:'top',len:0.82,lenmode:'fraction',thickness:12,thicknessmode:'pixels',tickfont:{...t.colorbar?.tickfont,color:fg},title:{...t.colorbar?.title,side:'top',font:{...t.colorbar?.title?.font,color:fg}}};
            if (node.id==='plot-sensitivity') {
                if(data.length!==4||layout.annotations?.length!==4)throw new Error('Unexpected sensitivity panel structure');
                layout.height=1420;layout.margin={...layout.margin,l:70,r:18,t:65,b:190};
                for(let i=0;i<4;i++) {
                    const suffix=i===0?'':String(i+1),top=1-i*0.25;
                    layout['xaxis'+suffix].domain=[0,1];layout['yaxis'+suffix].domain=[top-0.17,top];
                    layout.annotations[i].x=0.5;layout.annotations[i].y=top+0.018;
                }
                for(const t of bars)t.colorbar.y=-0.035;
            }
            if (node.id==='plot-center-coverage'||node.id==='plot-correlation-matrix') {
                const bottom=node.id==='plot-correlation-matrix'?260:210;
                layout.height+=bottom-layout.margin.b;layout.margin.b=bottom;
                for(const t of bars)Object.assign(t.colorbar,{xref:'paper',yref:'container',y:0.035,yanchor:'bottom'});
            }
        }
        return {data,layout};
    }
    // Apply contrast before newPlot; a clean native layout must not inherit geometry from a prior mode.
    function applyFields(target, fields) {
        for(const [path,value] of Object.entries(fields)) {
            const keys=path.replace(/\[(\d+)\]/g,'.$1').split('.');
            let cursor=target;
            for(const key of keys.slice(0,-1)) {if(cursor[key]==null||typeof cursor[key]!=='object')cursor[key]={};cursor=cursor[key];}
            cursor[keys.at(-1)]=value;
        }
    }
    function carryInteraction(node, data, layout) {
        for (const [key,axis] of Object.entries(node.layout||{})) {
            if (/^[xy]axis\d*$/.test(key)&&layout[key]&&axis.autorange===false&&Array.isArray(axis.range)) {
                layout[key].range=clone(axis.range);layout[key].autorange=false;
            }
        }
        if(node.layout?.dragmode!==undefined)layout.dragmode=node.layout.dragmode;
        for(let i=0;i<data.length;i++)for(const key of ['visible','selectedpoints']) {
            if(node.data?.[i]?.[key]!==undefined)data[i][key]=clone(node.data[i][key]);
        }
    }
    async function applyResponsive(node,state,runtime,fig,locale,theme) {
        const width=node.clientWidth,narrow=width<=480;
        if(!state.ready||state.invalid||state.width!==width||state.locale!==locale||state.theme!==theme) {
            const {data,layout}=responsiveFigure(node,fig,narrow,width);
            if(state.ready)carryInteraction(node,data,layout);
            applyFields(layout,contrast(layout,data));
            if(state.ready)runtime.purge(node);
            state.ready=false;
            node.removeAttribute('data-ui-plotly-ready');
            await runtime.newPlot(node,data,layout,{...config(locale,false),responsive:false});
            state.ready=true;
        }
        state.width=width;state.height=node.clientHeight;
    }
    async function apply(node,state) {
        if (!node.isConnected || node.closest('[hidden],[inert]') || !node.clientWidth) return;
        const runtime=window.Plotly, locale=UI.i18n.current(), theme=UI.theme.current();
        const compact=node.hasAttribute('data-ui-plotly-compact'), fig=state.figures[locale];
        localeRegistration ??= UI.assets.json(JSON.parse(document.getElementById('ui-config').textContent).plotly.locale).then(module=>runtime.register(module)).catch(error=>{localeRegistration=undefined;throw error;});
        await localeRegistration;
        const adapted=adaptedMount(node);
        if(adapted)await applyResponsive(node,state,runtime,fig,locale,theme);
        else if (!state.ready) {
            const layout=clone(fig.layout);delete layout.width;layout.autosize=true;
            // The existing localized section heading is the accessible title, not a duplicate inside the graph.
            layout.title={...layout.title,text:''};
            if (compact) {delete layout.height;layout.margin={l:45,r:12,t:18,b:40,autoexpand:true};}
            await runtime.newPlot(node,clone(fig.data),layout,config(locale,compact));
            state.ready=true;
        } else if (state.locale!==locale || state.invalid) {
            // Keep current native interaction state (ranges, trace visibility, active controls).
            const from=state.figures[locale==='en'?'pt-BR':'en'];
            await runtime.react(node,node.data,node.layout,config(locale,compact));
            const patch=localized(from.layout,fig.layout);delete patch['title.text'];
            if(Object.keys(patch).length)await runtime.relayout(node,patch);
            for(let i=0;i<fig.data.length;i++) {
                const fields=localized(from.data[i],fig.data[i]);
                if(Object.keys(fields).length)await runtime.restyle(node,Object.fromEntries(Object.entries(fields).map(([k,v])=>[k,[v]])),[i]);
            }
        }
        if(!adapted && (state.invalid || state.theme!==theme || state.locale!==locale)) await runtime.relayout(node,contrast(node.layout,node.data));
        state.theme=theme;state.locale=locale;state.invalid=false;
        node.setAttribute('data-ui-plotly-ready','');
        const fallback=node.closest('[data-ui-plotly-container]')?.querySelector('[data-ui-plotly-fallback]');if(fallback)fallback.hidden=true;
        if(!adapted) {
            if(state.width!==node.clientWidth || (compact && state.height!==node.clientHeight)) await runtime.Plots.resize(node);
            state.width=node.clientWidth;state.height=node.clientHeight;
        }
    }
    function schedule(node,state) {
        state.dirty=true;
        if(!state.pending) state.pending=(async()=>{
            while(state.dirty && node.isConnected) {
                state.dirty=false;
                try { await apply(node,state); }
                catch(error) {
                    state.invalid=true;
                    if (!state.ready || !node._fullLayout || !node.querySelector('.plot-container')) {
                        state.ready=false;
                        node.removeAttribute('data-ui-plotly-ready');
                        const fallback=node.closest('[data-ui-plotly-container]')?.querySelector('[data-ui-plotly-fallback]');
                        if(fallback)fallback.hidden=false;
                        try { window.Plotly.purge(node); } catch(cleanupError) { report(node,cleanupError); }
                        state.width=node.clientWidth;state.height=node.clientHeight;
                    }
                    report(node,error);
                }
            }
        })().finally(()=>{state.pending=null;if(state.dirty)schedule(node,state);});
        return state.pending;
    }
    const observer=new ResizeObserver(entries=>{for(const {target:node} of entries){const s=graphs.get(node);if(s && node.clientWidth && (s.width!==node.clientWidth || (node.hasAttribute('data-ui-plotly-compact')&&s.height!==node.clientHeight))) {
        if(adaptedMount(node)) {
            clearTimeout(s.resizeTimer);s.resizeTimer=setTimeout(()=>schedule(node,s),120);
        } else schedule(node,s);
    }}});
    function refresh() {
        if(!window.Plotly || !UI.i18n?.isReady() || !UI.theme || !UI.assets)return Promise.resolve([]);
        for(const element of document.querySelectorAll('script[data-ui-plotly-spec]')) {
            if(element.dataset.uiPlotlyLoaded)continue;
            const figures=JSON.parse(element.textContent),node=document.getElementById(figures.id);
            if(!node?.hasAttribute('data-ui-plotly'))throw new Error('Missing Plotly mount: '+figures.id);
            graphs.set(node,{figures,ready:false,dirty:false,pending:null});element.dataset.uiPlotlyLoaded='1';observer.observe(node);
        }
        return Promise.all([...graphs].map(([node,state])=>schedule(node,state)));
    }
    window.UI.plotly=Object.freeze({refresh});
    document.addEventListener('ui:themechange',refresh);
    document.addEventListener('ui:languagechange',refresh);
    document.addEventListener('ui:evidencechange',()=>requestAnimationFrame(refresh));
    window.addEventListener('load',refresh,{once:true});
    if(UI.i18n?.isReady())refresh();
})();

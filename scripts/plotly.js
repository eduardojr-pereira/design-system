/*
 * Responsibility: Apply canonical report and compact evidence presentation to Plotly figures through the single UI theme and locale, with serialized per-graph updates.
 * Boundaries: No analytical transformations, runtime downloads or independent preferences.
 */
(() => {
    'use strict';
    window.UI ??= {};
    const graphs = new WeakMap();
    const registered = new WeakMap();
    const specifications = new WeakMap();
    const report = (node, error) => console.error('UI Plotly:', node.id || '(unknown chart)', error);
    const copy = value => JSON.parse(JSON.stringify(value));
    const pathParts = path => path.replace(/\[(\d+)\]/g, '.$1').split('.');
    function put(object, path, value) {
        const parts = pathParts(path);
        if (parts.some(p => ['__proto__','prototype','constructor'].includes(p))) throw new Error('Invalid chart field');
        let target = object;
        for (let i=0; i<parts.length-1; i++) {
            const k = parts[i];
            if (typeof target[k] === 'string' && k === 'title') target[k]={text:target[k]};
            target[k] ??= /^\d+$/.test(parts[i+1]) ? [] : {};
            if (typeof target[k] !== 'object') throw new Error(`Invalid chart field: ${path}`);
            target = target[k];
        }
        target[parts.at(-1)] = copy(value);
    }
    const isCartesianAxis = key => /^[xy]axis\d*$/.test(key);
    function themeLayout(layout, spec, theme, locale, editorial=false) {
        const css = getComputedStyle(document.documentElement);
        const color = name => css.getPropertyValue('--ui-color-'+name).trim();
        const font = css.getPropertyValue('--ui-font-body').trim();
        const heading = css.getPropertyValue('--ui-font-heading').trim();
        const background = color(editorial ? 'bg' : 'surface');
        const text = color('text'), border = color('border'), muted = color('muted');
        const rootSize = parseFloat(css.fontSize);
        const small = rootSize * .875;
        const caption = rootSize * .75;
        const out = {
            paper_bgcolor:background, plot_bgcolor:background, 'font.color':text, 'font.family':font,
            'title.font.color':text, 'title.font.family':heading,
            'hoverlabel.bgcolor':background, 'hoverlabel.bordercolor':border, 'hoverlabel.font.color':text, 'hoverlabel.font.family':font,
            'legend.font.color':text, 'legend.bgcolor':background,
            'modebar.bgcolor':background, 'modebar.color':muted, 'modebar.activecolor':color('accent'),
            separators:locale==='pt-BR'?',.': '.,'
        };
        if (editorial) {
            Object.assign(out, {
                'font.size': caption,
                'hoverlabel.font.size': small,
                'legend.font.size': caption,
                'title.text': ''
            });
        }
        if (spec.colorway) out.colorway=spec.colorway[theme];
        function axis(key, value) {
            for (const [name, val] of Object.entries({gridcolor:border,zerolinecolor:border,linecolor:border,'tickfont.color':muted,'title.font.color':text})) out[key+'.'+name]=val;
            if (editorial) {
                out[key+'.tickfont.size'] = caption;
                out[key+'.title.font.size'] = caption;
                out[key+'.automargin'] = true;
            }
            if (value?.rangeslider) { out[key+'.rangeslider.bgcolor']=background; out[key+'.rangeslider.bordercolor']=border; }
            if (value?.rangeselector) { out[key+'.rangeselector.bgcolor']=background; out[key+'.rangeselector.activecolor']=border; out[key+'.rangeselector.bordercolor']=border; out[key+'.rangeselector.font.color']=text; }
        }
        for (const [key,value] of Object.entries(layout)) {
            if (isCartesianAxis(key)) axis(key,value);
            if (/^scene\d*$/.test(key)) {
                out[key+'.bgcolor']=background;
                for (const a of ['xaxis','yaxis','zaxis']) { axis(key+'.'+a,value?.[a]); out[key+'.'+a+'.backgroundcolor']=background; }
            }
            if (/^coloraxis\d*$/.test(key)) {out[key+'.colorbar.tickfont.color']=muted;out[key+'.colorbar.title.font.color']=text;}
        }
        // Default Cartesian axes may not exist in the input layout.
        if (spec.data.some(t=>['scatter','scattergl','bar','box','violin','heatmap','histogram','contour','waterfall','funnel','candlestick','ohlc'].includes(t.type||'scatter'))) {for(const key of ['xaxis','yaxis']) if (!layout[key]) axis(key);}
        (layout.updatemenus||[]).forEach((_,i)=>Object.assign(out,{[`updatemenus[${i}].bgcolor`]:background,[`updatemenus[${i}].bordercolor`]:border,[`updatemenus[${i}].font.color`]:text}));
        (layout.sliders||[]).forEach((_,i)=>Object.assign(out,{[`sliders[${i}].bgcolor`]:background,[`sliders[${i}].bordercolor`]:border,[`sliders[${i}].font.color`]:text,[`sliders[${i}].currentvalue.font.color`]:text}));
        if (editorial) {
            (layout.annotations || []).forEach((_, i) => {
                out[`annotations[${i}].font.family`] = font;
                out[`annotations[${i}].font.size`] = caption;
            });
        }
        return out;
    }

    function editorialLayout(node, layout, spec) {
        const margin = layout.margin ??= {};
        const axes = Object.entries(layout).filter(
            ([key]) => isCartesianAxis(key)
        );
        const selectors = axes.filter(
            ([, axis]) => axis.rangeselector
        );
        const menus = layout.updatemenus || [];

        const hasControls = selectors.length > 0 || menus.length > 0;
        const hasLongLabels = spec.data.some(
            trace => trace.type === 'bar' && trace.orientation === 'h'
        );
        const hasColorbar = spec.data.some(
            trace => ['heatmap', 'contour'].includes(trace.type) ||
                     trace.colorbar ||
                     trace.marker?.colorbar
        );
        const hasLegend = layout.showlegend !== false &&
            (layout.showlegend === true ||
             spec.data.filter(trace => trace.showlegend !== false &&
                 trace.type !== 'heatmap').length > 1);

        node.toggleAttribute(
            'data-ui-plotly-dense',
            hasControls || hasLongLabels || hasColorbar
        );

        // Reserve a separate top area for the native modebar.
        // Legend and native selectors occupy independent rows.
        const oldTop = margin.t ?? 75;
        const newTop = Math.max(
            oldTop,
            hasControls ? 150 : hasLegend ? 90 : 52
        );

        margin.t = newTop;
        margin.autoexpand = true;

        layout.height = (layout.height || 400) + newTop - oldTop;

        const innerHeight = Math.max(
            180,
            layout.height - margin.t - (margin.b ?? 65)
        );

        if (hasLegend) {
            layout.legend = {
                ...(layout.legend || {}),
                orientation: 'h',
                x: 0,
                xanchor: 'left',
                y: 1 + 8 / innerHeight,
                yanchor: 'bottom'
            };
        }

        const controlY = 1 + (hasLegend ? 54 : 12) / innerHeight;

        if (selectors.length === 1) {
            Object.assign(selectors[0][1].rangeselector, {
                x: 0,
                xanchor: 'left',
                y: controlY,
                yanchor: 'bottom'
            });
        }

        if (menus.length === 1 && selectors.length <= 1) {
            Object.assign(menus[0], {
                x: 1,
                xanchor: 'right',
                y: controlY,
                yanchor: 'bottom'
            });
        }
    }

    function presentation(spec, layout, theme, locale, editorial=false) {
        const msg = ref => Array.isArray(ref) ? ref.map(msg) : UI.i18n.format(ref,{},locale);
        const patch = themeLayout(layout,spec,theme,locale,editorial);
        for (const [path,ref] of Object.entries(spec.translations?.layout||{})) {
            if (editorial && path === 'title.text') continue;
            patch[path] = msg(ref);
        }
        const traces = new Map();
        const fields = i => { if (!traces.has(i)) traces.set(i,{});return traces.get(i); };
        for (const item of spec.translations?.traces||[]) for (const [path,ref] of Object.entries(item.fields)) fields(item.index)[path]=msg(ref);
        for (const item of spec.colors||[]) fields(item.trace)[item.path]=item.values[theme];
        return {patch,traces};
    }
    function registerLocale(runtime) {
        if (!registered.has(runtime)) {
            const path=JSON.parse(document.getElementById('ui-config').textContent).plotly.locale;
            const registration=UI.assets.json(path).then(module=>runtime.register(copy(module)))
                .catch(error=>{registered.delete(runtime);throw error;});
            registered.set(runtime,registration);
        }
        return registered.get(runtime);
    }
    function normalizeModebarLogo(node) {
        for (const logo of node.querySelectorAll('a.modebar-btn--logo')) {
            if (logo.target === '_blank') logo.relList.add('noopener','noreferrer');
            // The pinned vendor logo's group ID is decorative and has no references.
            logo.querySelector('svg g[id="symbol"]')?.removeAttribute('id');
        }
    }
    const compactGeometry = 'ResizeObserver' in window ? new ResizeObserver(entries=>{
        for (const {target:node} of entries) {
            const state=graphs.get(node);
            if (state && node.clientWidth && node.clientHeight &&
                (!state.ready || state.width!==node.clientWidth || state.height!==node.clientHeight)) schedule(node,state);
        }
    }) : null;
    async function apply(node,state) {
        const runtime=window.Plotly;
        if (!runtime?.newPlot || !runtime?.relayout || !runtime?.restyle || !runtime?.react) return;
        await registerLocale(runtime);
        const theme=UI.theme.current(), locale=UI.i18n.current();
        const compact=node.hasAttribute('data-ui-plotly-compact');
        if (compact && (node.closest('[hidden],[inert]') || !node.clientWidth || !node.clientHeight)) return;
        if (state.ready && state.theme===theme && state.locale===locale) {
            if (compact && (state.width!==node.clientWidth || state.height!==node.clientHeight)) {
                await runtime.Plots.resize(node); state.width=node.clientWidth;state.height=node.clientHeight;
            }
            return;
        }
        const spec=state.spec, config={...spec.config,responsive:true,locale,...(compact?{staticPlot:true,displayModeBar:false}:{})};
        const editorial = node.hasAttribute('data-ui-plotly-editorial');
        const {patch,traces}=presentation(
            spec,state.ready?node.layout:spec.layout,theme,locale,editorial || compact
        );
        if (!state.ready) {
            const layout=copy(spec.layout), data=copy(spec.data);
            delete layout.width; layout.autosize=true;
            if (editorial) editorialLayout(node, layout, spec);
            if (compact) {
                // Only presentation changes: preserve all traces and original source specs.
                delete layout.height;
                layout.margin={l:52,r:12,t:30,b:38,autoexpand:true};
                layout.legend={...(layout.legend||{}),orientation:'h',x:0,y:1.02,xanchor:'left',yanchor:'bottom'};
                for (const [key,axis] of Object.entries(layout)) if (isCartesianAxis(key) && axis?.rangeslider) axis.rangeslider.visible=false;
            }
            for (const [path,value] of Object.entries(patch)) put(layout,path,value);
            for (const [index,update] of traces) for (const [path,value] of Object.entries(update)) put(data[index],path,value);
            await runtime.newPlot(node,data,layout,config);
            // Also cover redraws initiated by the native Plotly toolbar or responsive layout.
            node.on('plotly_afterplot',()=>normalizeModebarLogo(node));
            normalizeModebarLogo(node);
            state.ready=true;
            node.setAttribute('data-ui-plotly-ready','');
            const fallback=node.closest('[data-ui-plotly-container]')?.querySelector('[data-ui-plotly-fallback]');
            if (fallback) fallback.hidden=true;
        } else {
            // Only native locale config requires react. Use the LIVE data/layout, not the original spec.
            // Relayout/restyle update presentation attributes only; do not reset ranges, menus or selection.
            if (state.locale!==locale) await runtime.react(node,node.data,node.layout,config);
            await runtime.relayout(node,patch);
            for (const [index,update] of traces) {
                const values=Object.fromEntries(Object.entries(update).map(([path,value])=>[path,[copy(value)]]));
                await runtime.restyle(node,values,[index]);
            }
        }
        normalizeModebarLogo(node);
        state.theme=theme;state.locale=locale;
        if (compact) {
            if (state.width!==undefined && (state.width!==node.clientWidth || state.height!==node.clientHeight)) await runtime.Plots.resize(node);
            state.width=node.clientWidth;state.height=node.clientHeight;
        }
    }
    function schedule(node,state) {
        state.dirty=true;
        if (state.pending) return state.pending;
        state.pending=(async()=>{
            while (state.dirty && node.isConnected) {
                state.dirty=false;
                try { await apply(node,state); }
                catch (error) { state.theme=null;state.locale=null;report(node,error); }
            }
        })().finally(()=>{state.pending=null;if(state.dirty&&node.isConnected) schedule(node,state);});
        return state.pending;
    }
    function refresh() {
        if (!window.Plotly || !UI.theme || !UI.i18n || !UI.assets) return Promise.resolve([]);
        const tasks=[];
        for (const element of document.querySelectorAll('script[type="application/json"][data-ui-plotly-spec]')) {
            try {
                let spec=specifications.get(element);
                if (!spec) { spec=JSON.parse(element.textContent);specifications.set(element,spec); }
                const node=document.getElementById(spec.id);
                if (!node?.hasAttribute('data-ui-plotly')) throw new Error(`Missing chart target: ${spec.id}`);
                let state=graphs.get(node);
                if (!state) { state={spec,ready:false,dirty:false,pending:null};graphs.set(node,state);if(node.hasAttribute('data-ui-plotly-compact')) compactGeometry?.observe(node); }
                else if (state.spec.id!==spec.id) throw new Error('Chart ID changed');
                tasks.push(schedule(node,state));
            } catch(error) {report(element,error);}
        }
        return Promise.allSettled(tasks);
    }
    window.UI.plotly=Object.freeze({refresh});
    document.addEventListener('ui:themechange',refresh);
    document.addEventListener('ui:languagechange',refresh);
    document.addEventListener('ui:evidencechange',()=>requestAnimationFrame(refresh));
    window.addEventListener('resize',()=>requestAnimationFrame(refresh),{passive:true});
    if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',refresh,{once:true}); else refresh();
    window.addEventListener('load',refresh,{once:true});
    // Late external Plotly script: load is non-bubbling but observable in capture.
    document.addEventListener('load',event=>{if(event.target instanceof HTMLScriptElement && window.Plotly) refresh();},true);
})();

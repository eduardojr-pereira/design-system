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
    let discoveredRuntime;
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

    function editorialLayout(layout, spec) {
        const margin = layout.margin ??= {};
        const axes = Object.entries(layout).filter(
            ([key]) => isCartesianAxis(key)
        );
        const selectors = axes.filter(
            ([, axis]) => axis.rangeselector
        );
        const menus = layout.updatemenus || [];

        const hasControls = selectors.length > 0 || menus.length > 0;
        const hasLegend = layout.showlegend !== false &&
            (layout.showlegend === true ||
             spec.data.filter(trace => trace.showlegend !== false &&
                 trace.type !== 'heatmap').length > 1);

        // Reserve a separate top area for the native modebar.
        // Legend and native selectors occupy independent rows.
        const oldTop = margin.t ?? 75;
        const newTop = hasControls ? (hasLegend ? 112 : 76) : hasLegend ? 56 : 30;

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

        const controlY = 1 + (hasLegend ? 36 : 8) / innerHeight;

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
        return layout;
    }

    function horizontalGeometry(width, spec, patch, layout) {
        const traces=spec.data;
        const axis=spec.layout.yaxis || {};
        if (!traces.length || !traces.every(t=>t.type==='bar' && t.orientation==='h' &&
            (!t.yaxis || t.yaxis==='y') && Array.isArray(t.y) && t.y.every(v=>typeof v==='string')) ||
            (axis.type && axis.type!=='category')) return {};
        const values=axis.tickvals || [...new Set(traces.flatMap(t=>t.y))];
        const labels=patch['yaxis.ticktext'] || axis.ticktext || values;
        if (labels.length!==values.length || labels.some(v=>typeof v!=='string' || /[<>]/.test(v))) return {};
        const original=layout.margin || {};
        const result={};
        if (width>=640) {
            result['margin.l']=original.l??80;
            result['margin.r']=original.r??80;
            result.height=layout.height;
            result['yaxis.ticktext']=labels;
        } else {
            const css=getComputedStyle(document.documentElement);
            const size=parseFloat(css.fontSize)*.75;
            const context=document.createElement('canvas').getContext('2d');
            context.font=`${size}px ${css.getPropertyValue('--ui-font-body').trim()}`;
            const budget=Math.max(64,Math.min(155,Math.floor(width*.36)));
            function wrap(label) {
                const lines=[];let line='';
                for(const part of label.split(/(?<=[_ -])/u)) {
                    if(line && context.measureText(line+part).width>budget) {lines.push(line.trimEnd());line='';}
                    for(const char of part) {
                        if(line && context.measureText(line+char).width>budget) {lines.push(line.trimEnd());line='';}
                        line+=char;
                    }
                }
                if(line) lines.push(line.trimEnd());
                return lines.join('<br>');
            }
            const wrapped=labels.map(wrap);
            const maxLines=Math.max(1,...wrapped.map(v=>v.split('<br>').length));
            const measured=Math.max(...wrapped.flatMap(v=>v.split('<br>').map(line=>context.measureText(line).width)));
            const dense=values.length>=16 && maxLines===1 && measured<=size*3;
            result['margin.l']=Math.min(budget+12,Math.max(28,Math.ceil(measured)+18));
            result['margin.r']=16;
            if(dense) {
                const legend=layout.legend?.orientation==='h';
                const top=Math.max(original.t??30,legend?92:38);
                const bottom=original.b??65;
                const row=Math.max(20,Math.min(30,traces.length*9+4),size*1.2+5);
                result['margin.t']=top;
                result.height=Math.ceil(top+bottom+values.length*row);
                if(legend) result['legend.y']=1+8/(values.length*row);
            } else {
                result.height=Math.max(layout.height,(original.t??30)+(original.b??65)+values.length*Math.max(27,maxLines*size*1.2+8));
            }
            result['yaxis.ticktext']=wrapped.map(v=>v.replaceAll('&','&amp;'));
        }
        result['yaxis.tickmode']='array';
        result['yaxis.tickvals']=values;
        return result;
    }

    // Compute display geometry from the immutable editorial base, never from
    // previous responsive patches. Only presentation fields are returned.
    // Opt-in responsive panel metadata; charts without it retain their existing presentation.
    function panelGeometry(node,state,patch,result,traces,base,narrow) {
        const meta=state.spec.layout.meta || {};
        const profile=meta.uiPanels;
        const msg=key=>UI.i18n.format(key);
        if (meta.uiShortTicks) {
            for (const [axis,keys] of Object.entries(meta.uiShortTicks)) {
                if (narrow) result[axis+'.ticktext']=keys.map(msg);
                else result[axis+'.ticktext']=patch[axis+'.ticktext'] || base[axis].ticktext;
            }
        }
        if (!profile) return;
        const {mode,count,panelHeight}=profile;
        if (mode==='select' && !state.panelPicker) {
            const label=document.createElement('label'); label.className='ui-plotly-panel-picker';
            const text=document.createElement('span'); UI.i18n.bind(text,'text',profile.picker);
            const select=document.createElement('select');
            profile.panels.forEach((panel,i)=>{const o=document.createElement('option');o.value=String(i);UI.i18n.bind(o,'text',panel.label);select.append(o);});
            state.panelSelected=profile.initial; select.value=String(state.panelSelected);
            label.append(text,select);node.parentElement.before(label);state.panelPicker=label;
            select.addEventListener('change',()=>{state.panelSelected=Number(select.value);state.panelDirty=true;schedule(node,state);});
        }
        if (state.panelPicker) state.panelPicker.hidden=!narrow;
        const selected=state.panelSelected;
        const panelKey=narrow ? mode+':'+(mode==='select'?selected:'all') : 'desktop';
        const changed=state.panelKey!==panelKey;
        const axis=(letter,i)=>letter+'axis'+(i?String(i+1):'');
        const axisRef=(letter,i)=>letter+(i?String(i+1):'');
        const span=mode==='stack' ? panelHeight/(count*panelHeight+(count-1)*90) : 1;
        if (narrow) result.height=mode==='stack' ? count*panelHeight+(count-1)*90+result['margin.t']+result['margin.b'] : panelHeight+result['margin.t']+result['margin.b'];
        for(let i=0;i<count;i++) {
            const x=axis('x',i), y=axis('y',i);
            const on=mode!=='select'||i===selected;
            result[x+'.domain']=narrow&&on?[0,1]:base[x].domain;
            result[y+'.domain']=narrow&&on?(mode==='stack'?[Math.max(0,1-i*(1-span)/(count-1)-span),1-i*(1-span)/(count-1)]:[0,1]):base[y].domain;
            if (mode==='select') {
                for(const a of [x,y]) {
                    result[a+'.visible']=narrow?on:(base[a].visible??true);
                    result[a+'.showticklabels']=narrow?on:(base[a].showticklabels??true);
                    const title=profile.panels[i][a===x?'x':'y'];
                    result[a+'.title.text']=narrow&&on?msg(title):(patch[a+'.title.text']??base[a].title?.text??'');
                }
            }
        }
        if (profile.annotationPanels) profile.annotationPanels.forEach((i,j)=>{
            const a=base.annotations[j]; result[`annotations[${j}].x`]=narrow?.5:a.x;
            result[`annotations[${j}].y`]=narrow?result[axis('y',i)+'.domain'][1]:a.y;
        });
        if (mode==='select' && changed) state.spec.data.forEach((trace,i)=>{
            const on=trace.xaxis===axisRef('x',selected);
            traces.set(i,{...traces.get(i),visible:narrow?on:(trace.visible??true),showlegend:narrow?on:(trace.showlegend??true)});
        });
        state.panelKey=panelKey;state.panelDirty=false;
    }

    function editorialGeometry(node, state, patch) {
        const width=node.clientWidth;
        if (!width) return {layout:{}, traces:new Map()};
        const spec=state.spec;
        const base=state.editorialBase ??= editorialLayout(copy(spec.layout),spec);
        const narrow=width<640;
        const margin=base.margin;
        const selectors=Object.entries(base).filter(([key,axis])=>isCartesianAxis(key) && axis.rangeselector);
        const menus=base.updatemenus || [];
        const scales=[];
        spec.data.forEach((trace,i)=>{
            if (trace.showscale!==false && !trace.coloraxis && (['heatmap','contour'].includes(trace.type) || trace.colorbar)) scales.push([i,'colorbar']);
            if (trace.marker?.colorbar && trace.marker.showscale!==false && !trace.marker.coloraxis) scales.push([i,'marker.colorbar']);
        });
        const colorAxes=Object.entries(base).filter(([key,axis])=>/^coloraxis\d*$/.test(key) && axis.showscale!==false);
        const singleScale=scales.length+colorAxes.length===1;
        const legend=base.legend;
        const stack=narrow && selectors.length===1 && menus.length===1;
        const top=margin.t+(stack?58:0);
        const bottom=singleScale?Math.max(margin.b??65,130):margin.b??65;
        const height=base.height+top-margin.t+bottom-(margin.b??65);
        const inner=Math.max(180,height-top-bottom);
        const result={width,height,'margin.l':narrow?Math.min(margin.l??80,60):margin.l??80,
            'margin.r':narrow?12:margin.r??80,'margin.t':top,'margin.b':bottom};
        if (legend) for (const key of ['orientation','x','xanchor','y','yanchor']) if (legend[key]!==undefined) result['legend.'+key]=legend[key];
        const controlY=1+(legend?.orientation==='h'?36:8)/inner;
        for (const [key,axis] of selectors) {
            for (const field of ['x','xanchor','y','yanchor']) if (axis.rangeselector[field]!==undefined) result[`${key}.rangeselector.${field}`]=axis.rangeselector[field];
            if(stack) result[`${key}.rangeselector.y`]=controlY+58/inner;
        }
        menus.forEach((menu,i)=>{
            for (const field of ['x','xanchor','y','yanchor']) if (menu[field]!==undefined) result[`updatemenus[${i}].${field}`]=menu[field];
            if(stack) Object.assign(result,{[`updatemenus[${i}].x`]:0,[`updatemenus[${i}].xanchor`]:'left',[`updatemenus[${i}].y`]:controlY});
        });
        // Preserve native scale values and palette. Move only the scale's
        // presentation below the plot at every width, avoiding native SVG
        // geometry artifacts when the colorbar changes orientation in place.
        const traces=new Map();
        const scaleGeometry={orientation:'h',x:.5,xanchor:'center',
            y:-64/inner,yanchor:'top',len:.85,lenmode:'fraction',thickness:10,thicknessmode:'pixels',
            'title.side':'top','title.font.size':parseFloat(getComputedStyle(document.documentElement).fontSize)*.75,
            'tickfont.size':parseFloat(getComputedStyle(document.documentElement).fontSize)*.625,tickangle:0};
        if (singleScale) {
            for (const [i,path] of scales) traces.set(i,Object.fromEntries(Object.entries(scaleGeometry).map(([k,v])=>[`${path}.${k}`,v])));
            for (const [key] of colorAxes) for (const [k,v] of Object.entries(scaleGeometry)) result[`${key}.colorbar.${k}`]=v;
        }
        // Keep categorical heatmap labels available, even at narrow widths.
        if (singleScale && spec.data.some(t=>t.type==='heatmap')) {
            result['xaxis.tickangle']=narrow?-55:spec.layout.xaxis?.tickangle??'auto';
            result['xaxis.tickfont.size']=parseFloat(getComputedStyle(document.documentElement).fontSize)*(narrow?.625:.75);
        }
        if (!singleScale && !selectors.length && !menus.length) Object.assign(result,horizontalGeometry(width,spec,patch,base));
        panelGeometry(node,state,patch,result,traces,base,narrow);
        return {layout:result,traces};
    }
    function mergeGeometry(target,geometry) {
        Object.assign(target.patch,geometry.layout);
        for(const [index,fields] of geometry.traces) target.traces.set(index,{...target.traces.get(index),...fields});
    }
    async function restyleTraces(runtime,node,traces) {
        const panelUpdates=[...traces].filter(([,u])=>Object.hasOwn(u,'visible') && Object.hasOwn(u,'showlegend'));
        if(panelUpdates.length) await runtime.restyle(node,{visible:panelUpdates.map(([,u])=>u.visible),showlegend:panelUpdates.map(([,u])=>u.showlegend)},panelUpdates.map(([i])=>i));
        for (const [index,original] of traces) {
            const update={...original};
            if(Object.hasOwn(update,'visible') && Object.hasOwn(update,'showlegend')) {delete update.visible;delete update.showlegend;}
            if(!Object.keys(update).length) continue;
            const values=Object.fromEntries(Object.entries(update).map(([path,value])=>[path,[copy(value)]]));
            await runtime.restyle(node,values,[index]);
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
    const graphGeometry = 'ResizeObserver' in window ? new ResizeObserver(entries=>{
        for (const {target:node} of entries) {
            const state=graphs.get(node);
            const compact=node.hasAttribute('data-ui-plotly-compact');
            if (state && node.clientWidth && node.clientHeight &&
                (!state.ready || state.width!==node.clientWidth || (compact && state.height!==node.clientHeight))) schedule(node,state);
        }
    }) : null;
    async function apply(node,state) {
        const runtime=window.Plotly;
        if (!runtime?.newPlot || !runtime?.relayout || !runtime?.restyle || !runtime?.react) return;
        await registerLocale(runtime);
        const theme=UI.theme.current(), locale=UI.i18n.current();
        const compact=node.hasAttribute('data-ui-plotly-compact');
        if (compact && (node.closest('[hidden],[inert]') || !node.clientWidth || !node.clientHeight)) return;
        const editorial = node.hasAttribute('data-ui-plotly-editorial');
        if (state.ready && state.theme===theme && state.locale===locale) {
            if (editorial && (state.width!==node.clientWidth || state.panelDirty) && node.clientWidth) {
                const {patch}=presentation(state.spec,node.layout,theme,locale,true);
                const geometry=editorialGeometry(node,state,patch);
                await runtime.relayout(node,geometry.layout);
                await restyleTraces(runtime,node,geometry.traces);
                state.width=geometry.layout.width;
                if (node.clientWidth && state.width!==node.clientWidth) state.dirty=true;
            }
            if (compact && (state.width!==node.clientWidth || state.height!==node.clientHeight)) {
                await runtime.Plots.resize(node); state.width=node.clientWidth;state.height=node.clientHeight;
            }
            return;
        }
        const spec=state.spec, config={...spec.config,responsive:true,locale,...(compact?{staticPlot:true,displayModeBar:false}:{})};
        const updates=presentation(
            spec,state.ready?node.layout:spec.layout,theme,locale,editorial || compact
        );
        // Native locale updates can await while the container changes size.
        // Measure immediately before applying the presentation, not before react.
        if (state.ready && state.locale!==locale) await runtime.react(node,node.data,node.layout,config);
        if (editorial) mergeGeometry(updates,editorialGeometry(node,state,updates.patch));
        const {patch,traces}=updates;
        if (!state.ready) {
            const layout=copy(spec.layout), data=copy(spec.data);
            delete layout.width; layout.autosize=true;
            if (editorial) layout.margin={...layout.margin,autoexpand:true};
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
            // Relayout/restyle update presentation attributes only; do not reset ranges, menus or selection.
            await runtime.relayout(node,patch);
            await restyleTraces(runtime,node,traces);
        }
        normalizeModebarLogo(node);
        state.theme=theme;state.locale=locale;
        if (editorial) {
            // Record the geometry actually applied. Reconcile changes during awaited operations.
            state.width=patch.width;
            if (node.clientWidth && state.width!==node.clientWidth) state.dirty=true;
        }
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
        if (!window.Plotly || !UI.theme || !UI.i18n?.isReady() || !UI.assets) return Promise.resolve([]);
        discoveredRuntime=window.Plotly;
        const tasks=[];
        for (const element of document.querySelectorAll('script[type="application/json"][data-ui-plotly-spec]')) {
            try {
                let spec=specifications.get(element);
                if (!spec) { spec=JSON.parse(element.textContent);specifications.set(element,spec); }
                const node=document.getElementById(spec.id);
                if (!node?.hasAttribute('data-ui-plotly')) throw new Error(`Missing chart target: ${spec.id}`);
                let state=graphs.get(node);
                if (!state) { state={spec,ready:false,dirty:false,pending:null};graphs.set(node,state);if(node.hasAttribute('data-ui-plotly-compact') || node.hasAttribute('data-ui-plotly-editorial')) graphGeometry?.observe(node); }
                else if (state.spec.id!==spec.id) throw new Error('Chart ID changed');
                tasks.push(schedule(node,state));
            } catch(error) {report(element,error);}
        }
        return Promise.allSettled(tasks);
    }
    function discoverRuntime() {
        if (window.Plotly && window.Plotly!==discoveredRuntime) return refresh();
    }
    function refreshEvidence(root) {
        if (!window.Plotly || !UI.i18n?.isReady()) return;
        if (window.Plotly!==discoveredRuntime || !(root instanceof Element) || !root.matches('[data-ui-evidence]')) return refresh();
        // Canonical evidence frames share one local root; global discovery is explicit for new mounts.
        for (const node of root.querySelectorAll('[data-ui-plotly]')) {
            const state=graphs.get(node);
            if (state) schedule(node,state);
        }
    }
    window.UI.plotly=Object.freeze({refresh});
    document.addEventListener('ui:themechange',refresh);
    document.addEventListener('ui:languagechange',refresh);
    document.addEventListener('ui:evidencechange',event=>{const root=event.target;requestAnimationFrame(()=>refreshEvidence(root));});
    window.addEventListener('resize',()=>requestAnimationFrame(refresh),{passive:true});
    // Initial discovery follows the committed language event; late consumers can initialize immediately.
    if (UI.i18n?.isReady()) discoverRuntime();
    window.addEventListener('load',discoverRuntime,{once:true});
    // Late external Plotly script: load is non-bubbling but observable in capture.
    document.addEventListener('load',event=>{if(event.target instanceof HTMLScriptElement) discoverRuntime();},true);
})();

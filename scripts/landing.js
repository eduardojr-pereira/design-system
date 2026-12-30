/*
 * Responsibility: Coordinate landing-specific specialty cycling, scroll-driven CTA media and contact illustration.
 * Boundaries: No duplicated theme, locale, shared component state, analytics, backend, or simulated delivery success.
 */
(() => {
    'use strict';
    const reduced = matchMedia('(prefers-reduced-motion: reduce)');
    const fine = matchMedia('(hover:hover) and (pointer:fine)');
    const clamp = value => Math.max(0, Math.min(1, value));
    const hero = document.getElementById('home');
    function heroSpecialties(section) {
        const control = section.querySelector('[data-landing-specialties]');
        const phrases = [...control.querySelectorAll('.ui-landing-hero__specialty')];
        let index = 0;
        const paused = () => control.getAttribute('aria-pressed') === 'true';
        let visible = true;
        function visibility() { control.toggleAttribute('data-landing-suspended', document.hidden || !visible); }
        UI.motion.observeVisibility(section, value => { visible = value; visibility(); });
        function preference() { control.disabled = reduced.matches; }
        control.addEventListener('animationend', event => {
            if (event.animationName !== 'ui-hero-specialty-cycle' || event.target !== phrases[index] || paused() || reduced.matches) return;
            phrases[index].removeAttribute('data-landing-active');
            index = (index + 1) % phrases.length;
            phrases[index].setAttribute('data-landing-active', '');
        });
        // The specialty line itself is the persistent pause/resume action,
        // with native keyboard and touch activation and no extra visible control.
        control.addEventListener('click', () => control.setAttribute('aria-pressed', String(!paused())));
        document.addEventListener('visibilitychange', visibility);
        reduced.addEventListener('change', preference);
        preference(); visibility();
        control.setAttribute('data-landing-enhanced', '');
    }
    if (hero) heroSpecialties(hero);
    function cta(section) {
        const stage = section.querySelector('[data-landing-stage]');
        const sticky = section.querySelector('.ui-landing-cta__sticky');
        const curtain = section.querySelector('[data-landing-curtain]');
        const zoom = section.querySelector('[data-landing-zoom]');
        const vectors = [...section.querySelectorAll('[data-landing-vector]')];
        const lines = [...section.querySelectorAll('[data-landing-line]')];
        const reveal = section.querySelector('[data-landing-reveal]');
        const video = section.querySelector('[data-landing-video]');
        const playbackControl = section.querySelector('[data-landing-video-control]');
        const toggle = playbackControl.querySelector('button');
        const toggleLabel = toggle.querySelector('[data-ui-label]');
        const outlines = JSON.parse(section.querySelector('#landing-cta-outlines').textContent);
        let geometry = null, raf = 0, visible = false, paused = reduced.matches, failed = false, blocked = false, pending = false;
        video.muted=true;video.defaultMuted=true;video.playsInline=true;
        const animate = () => !reduced.matches && innerHeight > 450;
        function update() {
            raf = 0;
            if (!geometry) return;
            const g = geometry;
            const travel = section.offsetHeight - sticky.offsetHeight;
            const progress = animate() && travel > 0 ? clamp(-section.getBoundingClientRect().top / travel) : 1;
            const t = clamp((progress - .07) / .79);
            const center = t*t*(3-2*t), scale = Math.pow(g.max, t);
            const x = g.x + (g.cx-g.x)*center, y = g.y + (g.cy-g.y)*center;
            zoom.setAttribute('transform', `translate(${x} ${y}) scale(${scale}) translate(${-g.x} ${-g.y})`);
            curtain.style.visibility = t >= 1 ? 'hidden' : 'visible';
            section.toggleAttribute('data-landing-revealed', t >= .99);
            const focused = reveal.contains(document.activeElement);
            reveal.inert = t < .99 && !focused;
        }
        function schedule() { if (!raf) raf = requestAnimationFrame(update); }
        function resize() {
            const w = stage.clientWidth, h = stage.clientHeight;
            if (!w || !h) return;
            const shapes = lines.map(line => outlines[line.textContent]);
            if (shapes.some(x => !x)) return;
            section.toggleAttribute('data-landing-enhanced', animate());
            curtain.setAttribute('viewBox', `0 0 ${w} ${h}`);
            for (const el of [section.querySelector('#landing-cta-mask'),section.querySelector('[data-landing-mask-base]'),section.querySelector('[data-landing-cover]')]) {
                el.setAttribute('width',w); el.setAttribute('height',h);
            }
            const fs = Math.min(h*.34, (w-Math.min(w*.08,148))*2048/Math.max(...shapes.map(s=>s.width)));
            const k = fs/2048;
            shapes.forEach((shape,i)=>{
                const x=(w-shape.width*k)/2, y=h/2-fs*1.72/2+fs*.73+i*fs*.92;
                vectors[i].setAttribute('d',shape.d);
                vectors[i].setAttribute('transform',`translate(${x} ${y}) scale(${k} ${-k})`);
                if (i===1) geometry={x:x+shape.focus*k,y:y-607.232000*k,cx:w/2,cy:h/2,max:Math.max(2,Math.max(w/(278.528000*k),h/(1214.464000*k))*1.65)};
            });
            schedule();
        }
        function playback() {
            playbackControl.hidden = failed;
            toggle.setAttribute('aria-pressed',String(paused||blocked));
            toggle.toggleAttribute('data-landing-play-blocked',blocked);
            const key='content.landing.cta.'+(paused||blocked?'play':'pause');
            UI.i18n.bind(toggleLabel,'text',key);
            UI.i18n.bind(toggle,'title',key);
            if (paused || !visible || document.hidden || failed) {video.pause();return;}
            if(blocked||pending||!video.paused)return;
            pending=true;
            video.play().then(()=>{blocked=false;}).catch(error=>{
                // An interrupted play request is not a user pause.
                if(error.name!=='AbortError' && visible && !document.hidden && !paused)blocked=true;
            }).finally(()=>{pending=false; if(blocked||paused||!visible||document.hidden)playback();else if(video.paused && video.readyState>=2)requestAnimationFrame(playback);});
        }
        toggle.addEventListener('click',()=>{if(blocked){blocked=false;paused=false;}else paused=!paused;playback();});
        video.addEventListener('canplay',playback);
        video.addEventListener('playing',()=>{blocked=false;playback();});
        video.addEventListener('error',()=>{failed=true;section.querySelector('[data-landing-video-error]').hidden=false;playback();});
        if ('IntersectionObserver' in window) new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;if(visible){video.preload='auto';blocked=false;}playback();}).observe(stage);
        else { visible=true; }
        if ('ResizeObserver' in window) new ResizeObserver(resize).observe(stage);
        addEventListener('scroll',schedule,{passive:true});
        addEventListener('resize',resize,{passive:true});
        document.addEventListener('visibilitychange',()=>{if(!document.hidden)blocked=false;playback();});
        document.addEventListener('ui:languagechange',()=>{resize();playback();});
        reduced.addEventListener('change',()=>{if(reduced.matches)paused=true;resize();playback();});
        resize(); playback();
    }
    function contact(section) {
        const plate=section.querySelector('.ui-landing-contact__plates');
        const beam=section.querySelector('[data-landing-beam]');
        const cone=section.querySelector('[data-landing-cone]');
        const core=section.querySelector('[data-landing-core]');
        const gradient=section.querySelector('#landing-beam-gradient');
        const title=section.querySelector('#landing-contact-title');
        const compactViewport=matchMedia('(max-width:760px)');
        let progress=0,target=0,frame=0,last=0,geometry=null,hover=false,keyFocus=false,keyboard=false,touchLit=false;
        const smooth=x=>x*x*(3-2*x);
        function paint(value) {
            progress=clamp(value); if(!geometry)return;
            const g=geometry, lamp=smooth(clamp(progress/.18)), emerge=smooth(clamp((progress-.18)/.11)), growth=smooth(clamp((progress-.29)/.71));
            const travel=.075*emerge+.925*growth, start=g.x+6*g.scale, tip=start+(g.end-start)*travel, y=g.y+(g.ey-g.y)*travel;
            const width=Math.max(2,Math.min(compactViewport.matches?48:92,g.h*.15,(g.end-start)*.16)*travel);
            const set=(name,value)=>section.style.setProperty('--ui-contact-'+name,value);
            set('cut-start',`${g.x+(35+45*growth)*g.scale}px`);set('cut-end',`${g.x+(49+45*growth)*g.scale}px`);
            set('lamp',lamp);set('beam',emerge);
            gradient.setAttribute('x1',start);gradient.setAttribute('x2',Math.max(start+1,tip));gradient.setAttribute('y1',g.y);gradient.setAttribute('y2',y);
            cone.setAttribute('d',`M ${start} ${g.y-3} L ${tip} ${y-width} L ${tip} ${y+width} L ${start} ${g.y+3} Z`);
            core.setAttribute('d',`M ${start} ${g.y-1.8} L ${tip} ${y-width*.29} L ${tip} ${y+width*.29} L ${start} ${g.y+1.8} Z`);
        }
        function measure() {
            const w=plate.clientWidth,h=plate.clientHeight;if(!w||!h)return;
            const scale=Math.max(w/1774,h/887), iw=1774*scale, ih=887*scale;
            const x=(w-iw)*(compactViewport.matches?0:.2)+iw*.154,y=(h-ih)*.5+ih*.202;
            const box=section.getBoundingClientRect(),t=title.getBoundingClientRect();
            const end=compactViewport.matches?Math.min(w+5,x+w*.68):Math.min(w*.76,Math.max(x+140,t.left-box.left+t.width*.43));
            geometry={w,h,scale,x,y,end,ey:y+Math.min(compactViewport.matches?20:48,h*.058)};
            beam.setAttribute('viewBox',`0 0 ${w} ${h}`);
            for(const [key,value] of Object.entries({x,y,rx:iw*.052,ry:ih*.09})) section.style.setProperty('--ui-contact-'+key,value+'px');
            paint(progress);
        }
        function tick(now) {
            frame=0;const dt=Math.min(50,now-last);last=now;
            const diff=target-progress;paint(progress+Math.sign(diff)*Math.min(Math.abs(diff),dt/(diff>0?2800:1800)));
            if(Math.abs(target-progress)>.0001)frame=requestAnimationFrame(tick);
        }
        function sync() {
            const r=section.getBoundingClientRect();
            const shown=Math.max(0,Math.min(innerHeight,r.bottom)-Math.max(0,r.top));
            const ratio=shown/Math.max(1,Math.min(r.height,innerHeight));
            if(!shown){hover=false;keyFocus=false;touchLit=false;}else if(!fine.matches){if(ratio>=.42)touchLit=true;else if(ratio<.10)touchLit=false;}
            target=shown>0&&(fine.matches?(hover||keyFocus):touchLit)?1:0;
            if(reduced.matches){if(frame)cancelAnimationFrame(frame);frame=0;paint(1);return;}
            if(!frame&&Math.abs(target-progress)>.0001){last=performance.now();frame=requestAnimationFrame(tick);}
        }
        section.addEventListener('pointerenter',e=>{if(fine.matches&&e.pointerType!=='touch'){hover=true;sync();}});
        section.addEventListener('pointerleave',()=>{hover=false;sync();});
        addEventListener('keydown',e=>{if(e.key==='Tab')keyboard=true;});
        addEventListener('pointerdown',()=>{keyboard=false;keyFocus=false;sync();},{passive:true});
        section.addEventListener('focusin',()=>{if(keyboard){keyFocus=true;sync();}});
        section.addEventListener('focusout',e=>{if(!section.contains(e.relatedTarget)){keyFocus=false;sync();}});
        addEventListener('scroll',sync,{passive:true});addEventListener('resize',()=>{measure();sync();},{passive:true});
        document.addEventListener('ui:languagechange',measure);
        reduced.addEventListener('change',sync);fine.addEventListener('change',()=>{hover=false;touchLit=false;sync();});
        if('ResizeObserver' in window)new ResizeObserver(measure).observe(section);
        measure();sync();
    }
    function stabilizeAbout(panels) {
        const wide=matchMedia('(width > 760px)');
        const railCount=panels.querySelectorAll(':scope > details').length;
        if(railCount)panels.style.setProperty('--ui-about-rail-count',String(railCount));
        let previousWidth=0, pending=0;
        function measure(){
            pending=0;
            if(!wide.matches){panels.style.removeProperty('--ui-about-min-height');panels.removeAttribute('data-ui-about-measured');previousWidth=0;return;}
            const width=panels.getBoundingClientRect().width;if(!width)return;
            previousWidth=width;
            const clone=panels.cloneNode(true);clone.removeAttribute('data-ui-disclosure-required');clone.removeAttribute('data-ui-about-measured');
            clone.setAttribute('data-ui-measure','');clone.inert=true;clone.setAttribute('aria-hidden','true');
            clone.querySelectorAll('[id]').forEach(node=>node.removeAttribute('id'));
            clone.style.width=width+'px';
            clone.style.removeProperty('--ui-about-min-height');
            for(const node of [clone,...clone.querySelectorAll('[data-scroll-trigger], [data-motion]')]){
                node.removeAttribute('data-scroll-trigger');node.removeAttribute('data-motion');
            }
            const items=[...clone.querySelectorAll(':scope > details')];
            items.forEach(item=>{item.removeAttribute('name');item.open=false;});
            panels.parentElement.append(clone);
            let height=0;
            try { for(const item of items){item.open=true;height=Math.max(height,clone.getBoundingClientRect().height);item.open=false;} }
            finally { clone.remove(); }
            if(height){panels.style.setProperty('--ui-about-min-height',Math.ceil(height+2)+'px');panels.setAttribute('data-ui-about-measured','');}
        }
        const schedule=()=>{if(!pending)pending=requestAnimationFrame(measure);};
        if('ResizeObserver' in window)new ResizeObserver(()=>{if(Math.abs(panels.getBoundingClientRect().width-previousWidth)>.5)schedule();}).observe(panels);
        addEventListener('resize',schedule,{passive:true});wide.addEventListener('change',schedule);
        document.addEventListener('ui:languagechange',schedule);document.fonts?.ready.then(schedule);schedule();
    }
    document.querySelectorAll('.ui-landing-about__panels').forEach(stabilizeAbout);
    function methodology(track) {
        const svg = track.querySelector('svg');
        const base = svg.querySelector('[data-methodology-base]');
        const fill = svg.querySelector('[data-methodology-fill]');
        const dot = svg.querySelector('[data-methodology-dot]');
        const steps = [...track.querySelectorAll('.ui-methodology__step')];
        let length = 0, current = 0, target = 0, frame = 0, last = 0;
        let anchors = [], visible = true;
        function geometry() {
            const w = track.clientWidth, h = track.clientHeight;
            if (!w || !h) return;
            const left = Math.max(10, w * .06), right = w - left;
            anchors = steps.map((step, i) => ({x:i % 2 ? right : left, y:step.offsetTop + 48}));
            let d = `M${left} 0 L${left} ${anchors[0].y}`;
            anchors.slice(1).forEach((p,i) => {
                const prev = anchors[i], dy = p.y-prev.y;
                d += ` C${prev.x} ${prev.y+dy*.85} ${p.x} ${prev.y+dy*.15} ${p.x} ${p.y}`;
            });
            d += ` L${right} ${h}`;
            svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
            base.setAttribute('d',d); fill.setAttribute('d',d);
            length = fill.getTotalLength();
            measure(); paint();
        }
        function measure() {
            if (!length) return;
            const rect = track.getBoundingClientRect();
            const y = clamp((innerHeight*.48-rect.top)/rect.height)*rect.height;
            let lo=0, hi=length;
            for(let i=0;i<24;i++) {
                const mid=(lo+hi)/2;
                if(fill.getPointAtLength(mid).y<y) lo=mid; else hi=mid;
            }
            target = y >= rect.height ? 1 : y <= 0 ? 0 : (lo+hi)/2/length;
            if (reduced.matches) { current=target; paint(); return; }
            if (!frame && visible && !document.hidden) { last=0; frame=requestAnimationFrame(animate); }
        }
        function paint() {
            if (!length) return;
            const distance=current*length, point=fill.getPointAtLength(distance);
            fill.setAttribute('stroke-dasharray', `${distance} ${length+1}`);
            fill.style.visibility=distance>0?'visible':'hidden';
            dot.setAttribute('cx',point.x); dot.setAttribute('cy',point.y);
            let active=-1;
            steps.forEach((step,i)=>{const reached=point.y>=anchors[i].y-.5;step.toggleAttribute('data-reached',reached);if(reached)active=i;});
            steps.forEach((step,i)=>step.toggleAttribute('data-active',i===active));
        }
        function animate(now) {
            frame=0;
            if (!visible || document.hidden) return;
            const dt=last?Math.min(50,now-last):16.7; last=now;
            current += (target-current)*(1-Math.exp(-dt/240));
            if(Math.abs(target-current)*length<.1 || reduced.matches) current=target;
            paint();
            if(current!==target) frame=requestAnimationFrame(animate);
        }
        track.setAttribute('data-methodology-enhanced','');
        UI.motion.observeVisibility(track,value=>{visible=value;if(value)measure();});
        addEventListener('scroll',measure,{passive:true});
        addEventListener('resize',geometry,{passive:true});
        document.addEventListener('ui:languagechange',geometry);
        document.addEventListener('visibilitychange',measure);
        reduced.addEventListener('change',measure);
        if ('ResizeObserver' in window) new ResizeObserver(geometry).observe(track);
        document.fonts?.ready.then(geometry);
        geometry(); current=target; paint();
    }
    document.querySelectorAll('[data-landing-methodology]').forEach(methodology);
    document.querySelectorAll('[data-landing-cta]').forEach(cta);
    document.querySelectorAll('[data-landing-contact]').forEach(contact);

})();

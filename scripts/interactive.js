/*
 * Responsibility: Manage catalogue filtering, slide/evidence controls and marquee motion.
 * Boundaries: No project data ownership, theme preference or independent translations.
 */

(() => {
    'use strict';
    const reduced = matchMedia('(prefers-reduced-motion: reduce)');
    const fine = matchMedia('(hover:hover) and (pointer:fine)');
    const all = (root, selector) => [...root.querySelectorAll(selector)];
    function catalog(root) {
        const collection=root.querySelector('[data-ui-filter="collection"]');
        const area=root.querySelector('[data-ui-filter="area"]');
        const input=root.querySelector('[data-ui-search-query]');
        const toggle=root.querySelector('[data-ui-search-toggle]');
        const chips=root.querySelector('[data-ui-area-chips]');
        const chipButtons=all(chips,'[data-ui-area-chip]');
        const count=root.querySelector('[data-ui-count]');
        const empty=root.querySelector('[data-ui-empty]');
        const cards=all(root,'[data-ui-project]');
        const animations=new WeakMap();
        const selectedAreas=()=>JSON.parse(area.dataset.uiValue||'[]');
        function update(animate=true) {
            const chosen=selectedAreas(), selected=collection.dataset.uiValue||'all';
            const before=new Map();
            if(animate&&!reduced.matches&&typeof Element.prototype.animate==='function') for(const card of cards){
                animations.get(card)?.cancel();
                if(!card.hidden)before.set(card,card.getBoundingClientRect());
            }
            const focused=document.activeElement;
            let total=0;
            cards.forEach(card=>{
                card.hidden=!((selected==='all'||selected===card.dataset.collection) &&
                    (!chosen.length||chosen.some(value=>card.dataset.areas.split(/\s+/).includes(value))) && UI.disclosure.matches(card.dataset.search,input.value));
                if(!card.hidden)total++;
            });
            for(const chip of chipButtons)chip.hidden=!chosen.includes(chip.dataset.uiAreaChip);
            chips.hidden=!chosen.length;
            if(chipButtons.includes(focused)&&focused.hidden)area.querySelector('summary').focus({preventScroll:true});
            UI.i18n.bind(count,'text','shared.catalog.count',{count:total});
            empty.hidden=total!==0;
            root.querySelector('.ui-catalog__info [data-ui-reset]').hidden=!input.value&&!chosen.length&&selected==='all';
            if(animate&&!reduced.matches&&typeof Element.prototype.animate==='function'){
                const style=getComputedStyle(root), time=style.getPropertyValue('--ui-duration-nav').trim();
                const duration=parseFloat(time)*(time.endsWith('ms')?1:1000);
                const easing=style.getPropertyValue('--ui-ease-smooth').trim();
                if(duration>0)for(const card of cards){
                    if(card.hidden || (card.hasAttribute('data-motion') && document.documentElement.hasAttribute('data-ui-motion') && card.dataset.uiMotionState !== 'visible'))continue;
                    const old=before.get(card), now=card.getBoundingClientRect();
                    const dx=old?old.left-now.left:0,dy=old?old.top-now.top:0;
                    if(!old||Math.abs(dx)+Math.abs(dy)>1) animations.set(card,card.animate(old?[{translate:`${dx}px ${dy}px`},{translate:'0px 0px'}]:[{opacity:0},{opacity:1}],{duration,easing}));
                }
            }
        }
        root.addEventListener('ui:filterchange',()=>update());
        root.addEventListener('ui:searchchange',()=>update());
        chipButtons.forEach(chip=>chip.addEventListener('click',()=>{
            UI.navigation.select(area,selectedAreas().filter(value=>value!==chip.dataset.uiAreaChip));
        }));
        all(root,'[data-ui-reset]').forEach(button=>button.addEventListener('click',()=>{
            input.value='';UI.navigation.select(collection,'all',false);UI.navigation.select(area,[],false);update();
            (input.closest('[hidden]')?toggle:input).focus({preventScroll:true});
        }));
        reduced.addEventListener('change',()=>{if(reduced.matches)for(const card of cards)animations.get(card)?.cancel();});
        root.setAttribute('data-ui-enhanced','');update(false);
    }
    function evidence(root) {
        const frames=all(root,'[data-ui-frame]'), captions=all(root,'[data-ui-caption]'), dots=all(root,'[data-ui-frame-index]');
        const toggle=root.querySelector('[data-ui-evidence-toggle]');
        const cycleToken = getComputedStyle(root).getPropertyValue('--ui-duration-evidence-cycle').trim();
        const cycleDuration = parseFloat(cycleToken) * (cycleToken.endsWith('ms') ? 1 : 1000);
        let index=0, requested=true, visible=!('IntersectionObserver' in window), timer;
        function render(animate=false) {
            frames.forEach((frame,i)=>{frame.hidden=i!==index;frame.removeAttribute('data-entering');if(i===index && animate && !reduced.matches)frame.setAttribute('data-entering','');});
            captions.forEach((caption,i)=>caption.hidden=i!==index);
            dots.forEach((dot,i)=>dot.setAttribute('aria-current',String(i===index)));
            root.dispatchEvent(new Event('ui:evidencechange',{bubbles:true}));
        }
        function schedule() {
            clearInterval(timer);
            const playing=requested && !reduced.matches;
            if(toggle){toggle.textContent=playing?'Ⅱ':'▶';UI.i18n.bind(toggle,'aria-label',playing?'shared.project.pause':'shared.project.play');toggle.disabled=reduced.matches;}
            if(playing && Number.isFinite(cycleDuration) && cycleDuration > 0 && visible && !document.hidden && !root.closest('[inert]') && !root.matches(':hover,:focus-within') && frames.length>1)
                timer=setInterval(()=>{index=(index+1)%frames.length;render(true);},cycleDuration);
        }
        dots.forEach((dot,i)=>dot.addEventListener('click',()=>{index=i;render(true);schedule();}));
        toggle?.addEventListener('click',()=>{requested=!requested;schedule();});
        ['pointerenter','pointerleave','focusin','focusout'].forEach(event=>root.addEventListener(event,()=>requestAnimationFrame(schedule)));
        document.addEventListener('visibilitychange',schedule);
        root.addEventListener('ui:slidechange',()=>{schedule();root.dispatchEvent(new Event('ui:evidencechange',{bubbles:true}));});
        reduced.addEventListener('change',schedule);
        if('IntersectionObserver' in window)new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;schedule();}).observe(root);
        root.setAttribute('data-ui-enhanced','');render();schedule();
    }
    function carousel(root) {
        const track=root.querySelector('[data-ui-carousel-track]'), slides=all(track,'[data-ui-slide]');
        const prev=root.querySelector('[data-ui-carousel-action="previous"]'),next=root.querySelector('[data-ui-carousel-action="next"]');
        const count=root.querySelector('[data-ui-carousel-count]');
        let index=0, settle, drag=null, blockClick=false;
        const clamp=i=>Math.max(0,Math.min(slides.length-1,i));
        function update(i,animate=false) {
            const before=index; index=clamp(i);
            slides.forEach((slide,j)=>{slide.inert=j!==index;slide.toggleAttribute('data-ui-current',j===index);slide.removeAttribute('data-ui-slide-enter');if(j===index && animate && !reduced.matches)slide.dataset.uiSlideEnter=index<before?'reverse':'forward';all(slide,'[data-ui-evidence]').forEach(e=>e.dispatchEvent(new Event('ui:slidechange')));});
            const focused=document.activeElement;
            prev.disabled=index===0;next.disabled=index===slides.length-1;
            if((focused===prev && prev.disabled)||(focused===next && next.disabled))track.focus({preventScroll:true});
            count.textContent=`${String(index+1).padStart(2,'0')} / ${String(slides.length).padStart(2,'0')}`;
            root.style.setProperty('--ui-carousel-progress',`${(index+1)/slides.length*100}%`);
        }
        function go(i) {i=clamp(i); if(slides[index].contains(document.activeElement))track.focus({preventScroll:true}); update(i,i!==index);track.scrollTo({left:i*track.clientWidth,behavior:reduced.matches?'instant':'smooth'});}
        prev.addEventListener('click',()=>go(index-1));next.addEventListener('click',()=>go(index+1));
        track.addEventListener('keydown',event=>{if(event.target!==track)return;const map={ArrowLeft:index-1,ArrowRight:index+1,Home:0,End:slides.length-1};if(event.key in map){event.preventDefault();go(map[event.key]);}});
        track.addEventListener('scroll',()=>{clearTimeout(settle);settle=setTimeout(()=>{const i=clamp(Math.round(track.scrollLeft/Math.max(1,track.clientWidth)));if(i!==index)update(i,true);},120);},{passive:true});
        track.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'||e.button!==0||e.target.closest('a,button,input,select,textarea'))return;drag={id:e.pointerId,x:e.clientX,left:track.scrollLeft,moved:false};});
        track.addEventListener('pointermove',e=>{if(!drag||e.pointerId!==drag.id)return;const dx=e.clientX-drag.x;if(Math.abs(dx)>6&&!drag.moved){drag.moved=true;track.setPointerCapture(e.pointerId);track.setAttribute('data-dragging','');}if(drag.moved){e.preventDefault();track.scrollLeft=drag.left-dx;}});
        function end(){if(!drag)return;const moved=drag.moved;drag=null;track.removeAttribute('data-dragging');if(moved){blockClick=true;go(Math.round(track.scrollLeft/Math.max(1,track.clientWidth)));setTimeout(()=>blockClick=false,0);}}
        window.addEventListener('pointerup',end);window.addEventListener('pointercancel',end);
        track.addEventListener('click',e=>{if(blockClick){e.preventDefault();e.stopPropagation();}},true);
        window.addEventListener('resize',()=>track.scrollTo({left:index*track.clientWidth,behavior:'instant'}));
        // The section header remains in the carousel's own containing block.
        // Measure against the stable root top, not the shrinking header itself.
        const heading=root.querySelector('[data-ui-carousel-header]');
        if(heading){
            let pending=0;
            function pin(){
                pending=0;
                const style=getComputedStyle(heading), offset=parseFloat(style.top);
                heading.toggleAttribute('data-ui-pinned',style.position==='sticky' && Number.isFinite(offset) && root.getBoundingClientRect().top<offset-.5);
            }
            function schedulePin(){if(!pending)pending=requestAnimationFrame(pin);}
            window.addEventListener('scroll',schedulePin,{passive:true});
            window.addEventListener('resize',schedulePin,{passive:true});
            document.addEventListener('ui:languagechange',schedulePin);
            if('ResizeObserver' in window){
                const observer=new ResizeObserver(schedulePin);
                observer.observe(root);
                const globalHeader=document.querySelector('.ui-header');
                if(globalHeader)observer.observe(globalHeader);
            }
            schedulePin();
        }
        root.setAttribute('data-ui-enhanced','');update(0);
    }
    function marquee(root) {
        const link=root.querySelector('[data-ui-lens]'), lanes=root.querySelector('.ui-marquee__lanes'), toggle=root.querySelector('[data-ui-marquee-toggle]');
        const tracks=all(lanes,'.ui-marquee__track');
        let lens=null,lensTracks=[], widths=[1,1], offsets=[0,0], paused=false, hover=false, focused=false, visible=!('IntersectionObserver' in window), raf=0,last=0,velocity=1,boost=0,scroll=window.scrollY;
        const motion = getComputedStyle(root);
        const speeds = {compact:parseFloat(motion.getPropertyValue('--ui-speed-marquee-compact')), full:parseFloat(motion.getPropertyValue('--ui-speed-marquee')), secondary:parseFloat(motion.getPropertyValue('--ui-speed-marquee-secondary'))};
        const ramp=parseFloat(motion.getPropertyValue('--ui-marquee-ramp')), maxBoost=parseFloat(motion.getPropertyValue('--ui-marquee-scroll-boost')), scrollReference=parseFloat(motion.getPropertyValue('--ui-marquee-scroll-reference'));
        function paint(){tracks.forEach((track,i)=>{const transform=`translate3d(${i===0?offsets[i]-widths[i]:-offsets[i]}px,0,0)`;track.style.transform=transform;if(lensTracks[i])lensTracks[i].style.transform=transform;});}
        function stop(){cancelAnimationFrame(raf);raf=0;last=0;scroll=window.scrollY;}
        function eligible(){return !reduced.matches&&!paused&&visible&&!document.hidden;}
        function target(){return hover||focused?0:1;}
        function tick(now){
            raf=0;
            if(!eligible()){stop();return;}
            const dt=last?Math.min((now-last)/1000,.05):0;last=now;
            const current=window.scrollY;
            const scrollBoost=dt>0?Math.min(maxBoost,Math.abs(current-scroll)/dt/scrollReference*maxBoost):0;
            scroll=current;
            const ease=1-Math.exp(-dt/ramp);
            boost+=(scrollBoost-boost)*ease;
            const wanted=target();
            velocity+=(wanted-velocity)*ease;
            if(Math.abs(wanted-velocity)<.015)velocity=wanted;
            const speed=(root.clientWidth<640?speeds.compact:speeds.full)*(1+boost)*velocity;
            offsets=offsets.map((o,i)=>(o+dt*speed*(i===0?1:speeds.secondary))%widths[i]);
            paint();
            if(wanted||velocity>0)raf=requestAnimationFrame(tick);else{last=0;boost=0;}
        }
        function schedule(){
            if(eligible()){
                if(!raf&&(target()||velocity>0)){scroll=window.scrollY;last=0;raf=requestAnimationFrame(tick);}
            }else{stop();boost=0;velocity=paused||hover||focused?0:1;}
            toggle.textContent=paused?'▶':'Ⅱ';UI.i18n.bind(toggle,'aria-label',paused?'shared.marquee.play':'shared.marquee.pause');
        }
        function decorativeCopy(node){const copy=node.cloneNode(true);for(const element of [copy,...copy.querySelectorAll("*")])for(const attr of [...element.attributes])if(attr.name.startsWith("data-i18n-"))element.removeAttribute(attr.name);return copy;}
        function layout(){stop();lens?.remove();lens=null;lensTracks=[];link.removeAttribute('data-lens-active');root.toggleAttribute('data-ui-running',!reduced.matches);tracks.forEach((track,i)=>{const first=track.firstElementChild;track.replaceChildren(first);if(reduced.matches)return;const ratio=offsets[i]/widths[i];widths[i]=Math.max(1,first.getBoundingClientRect().width);offsets[i]=ratio*widths[i];const count=Math.ceil(root.clientWidth/widths[i])+2;for(let n=1;n<count;n++)track.append(decorativeCopy(first));});if(!reduced.matches){lens=decorativeCopy(lanes);lens.classList.add('ui-marquee__lens');lens.setAttribute('aria-hidden','true');link.append(lens);lensTracks=all(lens,'.ui-marquee__track');paint();}schedule();}
        link.addEventListener('pointerenter',e=>{if(fine.matches&&e.pointerType==='mouse'){hover=true;schedule();}});
        link.addEventListener('pointermove',e=>{if(!fine.matches||reduced.matches||e.pointerType!=='mouse'||!lens)return;const r=link.getBoundingClientRect();link.style.setProperty('--ui-lens-x',`${e.clientX-r.left}px`);link.style.setProperty('--ui-lens-y',`${e.clientY-r.top}px`);link.setAttribute('data-lens-active','');});
        link.addEventListener('pointerleave',()=>{hover=false;link.removeAttribute('data-lens-active');schedule();});
        link.addEventListener('focus',()=>{focused=true;schedule();});link.addEventListener('blur',()=>{focused=false;schedule();});
        toggle.addEventListener('click',()=>{paused=!paused;schedule();});
        document.addEventListener('visibilitychange',schedule);
        document.addEventListener('ui:languagechange',layout);
        reduced.addEventListener('change',layout);fine.addEventListener('change',()=>{hover=false;link.removeAttribute('data-lens-active');schedule();});
        if('IntersectionObserver' in window)new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;schedule();}).observe(root);
        window.addEventListener('resize',layout);document.fonts?.ready.then(layout);layout();
    }
    function init(){all(document,'[data-ui-catalog]').forEach(catalog);all(document,'[data-ui-evidence]').forEach(evidence);all(document,'[data-ui-carousel]').forEach(carousel);all(document,'[data-ui-marquee]').forEach(marquee);}
    if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();

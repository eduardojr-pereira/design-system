/*
 * Responsibility: Manage shared disclosure, search, catalogue, carousel controls and marquee motion.
 * Boundaries: No project data ownership, theme preference or independent translations.
 */

(() => {
    'use strict';
    window.UI ??= {};
    const reduced = matchMedia('(prefers-reduced-motion: reduce)');
    const fine = matchMedia('(hover:hover) and (pointer:fine)');
    const all = (root, selector) => [...root.querySelectorAll(selector)];
    const states = new WeakMap();
    const normalize = value => String(value).normalize('NFD').replace(/\p{Diacritic}/gu,'').toLowerCase().trim();
    function matches(text,query) {
        const target=normalize(text);
        return normalize(query).split(/\s+/).filter(Boolean).every(word=>target.includes(word));
    }
    function toggleArt(art,active,animate=true,colorToken='--ui-color-accent') {
        if (!art) return;
        active=Boolean(active);
        const host=art.querySelector('[data-ui-toggle-player]');
        let state=states.get(art);
        if (!state) {
            state={active,animate:false}; states.set(art,state);
        }
        const previous=state.active;
        state.active=active;
        state.animate=animate;
        state.colorToken=colorToken;
        art.toggleAttribute('data-ui-active',active);
        if (colorToken) art.style.setProperty('--ui-toggle-color',`var(${colorToken})`);
        else art.style.removeProperty('--ui-toggle-color');
        if (!host || !UI.assets) return;
        const last=player=>Math.max(0,Math.ceil(player.totalFrames)-1);
        const settle=player=>player.goToAndStop(state.active?last(player):0,true);
        const synchronize=player=>{
            const end=state.active?last(player):0;
            if (!state.animate || reduced.matches || document.hidden || Math.abs(player.currentFrame-end)<1 ||
                !UI.assets.setInteractiveSpeed(player,last(player))) {
                settle(player);return;
            }
            player.setDirection(end>player.currentFrame?1:-1);
            player.play();
        };
        const player=UI.assets.get(host);
        if (player) {
            if (previous!==active || !animate) synchronize(player);
        } else if (!UI.assets.isPending(host)) {
            UI.assets.mount(host,{id:'search_to_x',onReady:player=>{
                if (states.get(art)!==state) return;
                player.goToAndStop(previous?last(player):0,true);
                synchronize(player);
            }});
        }
    }
    function searchControl(control) {
        const toggle=control.querySelector('[data-ui-search-toggle]');
        const field=control.querySelector('[data-ui-search-field]');
        const input=control.querySelector('[data-ui-search-query]');
        const art=toggle.querySelector('[data-ui-toggle-art]');
        let opened=false;
        const persistent=control.dataset.uiSearchPersistent ? matchMedia(control.dataset.uiSearchPersistent) : null;
        function notify() {
            control.dispatchEvent(new CustomEvent('ui:searchchange',{bubbles:true,detail:{query:input.value}}));
        }
        function setOpen(value,focus=true) {
            opened=value;field.hidden=!value;
            toggle.setAttribute('aria-expanded',String(value));
            UI.i18n.bind(toggle,'aria-label',persistent?.matches?control.dataset.uiSearchClearLabel:value?control.dataset.uiSearchCloseLabel:control.dataset.uiSearchLabel);
            control.toggleAttribute('data-ui-search-direct',Boolean(persistent?.matches));
            if (!persistent?.matches) toggleArt(art,value,focus,control.dataset.uiSearchColor);
            else if (states.has(art)) {
                UI.assets?.unmount(art.querySelector('[data-ui-toggle-player]'));
                states.delete(art);
                art.removeAttribute('data-ui-active');
                art.style.removeProperty('--ui-toggle-color');
            }
            if(value && focus) input.focus();
            if(!value) {input.value='';notify();if(focus) toggle.focus();}
        }
        function clear(){input.value='';notify();input.focus({preventScroll:true});}
        toggle.addEventListener('click',()=>persistent?.matches?clear():setOpen(!opened));
        input.addEventListener('input',notify);
        input.addEventListener('keydown',event=>{if(event.key==='Escape'){event.preventDefault();if(persistent?.matches)clear();else setOpen(false);}});
        persistent?.addEventListener('change',()=>{if(persistent.matches)setOpen(true,false);else if(!input.value)setOpen(false,false);else setOpen(true,false);});
        control.hidden=false;setOpen(Boolean(persistent?.matches),false);
    }
    function indexedItem(item) {
        const art=item.querySelector(':scope > summary [data-ui-toggle-art]');
        const update=animate=>toggleArt(art,item.open,animate,(!item.open&&item.dataset.uiDisclosureInactiveColor)||item.dataset.uiDisclosureColor||null);
        update(false);
        item.addEventListener('toggle',()=>update(true));
        // A required-selection consumer uses native exclusive details, but
        // activating the already selected summary must not empty the group.
        if (item.name && item.name !== 'ui-content-disclosure' && item.parentElement?.hasAttribute('data-ui-disclosure-required')) {
            item.querySelector(':scope > summary').addEventListener('click',event=>{
                const condition=item.parentElement.dataset.uiDisclosureRequired;
                if (item.open && (!condition || matchMedia(condition).matches)) event.preventDefault();
            });
        }
    }
    function initDisclosure(){
        document.querySelectorAll('[data-ui-search-control]').forEach(searchControl);
        document.querySelectorAll('[data-ui-disclosure-required]').forEach(group=>{
            const condition=group.dataset.uiDisclosureRequired;
            if(!condition)return;
            const media=matchMedia(condition), items=[...group.querySelectorAll(':scope > details:not([name="ui-content-disclosure"])')];
            if(!media.matches)items.forEach(item=>item.open=false);
            const ensure=()=>{if(media.matches&&!items.some(item=>item.open)&&items.length)items[0].open=true;};
            media.addEventListener('change',ensure);ensure();
        });
        document.querySelectorAll('.ui-indexed-item').forEach(indexedItem);
    }
    const settleAll=()=>document.querySelectorAll('[data-ui-toggle-art]').forEach(art=>{
        const state=states.get(art);if(state) toggleArt(art,state.active,false,state.colorToken);
    });
    reduced.addEventListener('change',settleAll);
    document.addEventListener('visibilitychange',()=>{if(document.hidden) settleAll();});
    window.UI.disclosure=Object.freeze({matches,toggleArt});

    function catalog(root) {
        const area=root.querySelector('[data-ui-filter="area"]');
        const input=root.querySelector('[data-ui-search-query]');
        const toggle=root.querySelector('[data-ui-search-toggle]');
        const chips=root.querySelector('[data-ui-area-chips]');
        const chipButtons=all(chips,'[data-ui-area-chip]');
        const count=root.querySelector('[data-ui-count]');
        const empty=root.querySelector('[data-ui-empty]');
        const cards=all(root,'[data-ui-project]');
        const animations=new WeakMap();
        const modeButtons=all(root,'[data-ui-catalog-mode]');
        modeButtons.forEach(button=>button.addEventListener('click',()=>{
            const mode=button.dataset.uiCatalogMode;
            if(mode!=='cards'&&mode!=='list')return;
            for(const card of cards)animations.get(card)?.cancel();
            root.dataset.uiCatalogView=mode;
            for(const item of modeButtons)item.setAttribute('aria-pressed',String(item===button));
        }));
        const selectedAreas=()=>JSON.parse(area.dataset.uiValue||'[]');
        function update(animate=true) {
            const chosen=selectedAreas();
            const before=new Map();
            if(animate&&!reduced.matches&&typeof Element.prototype.animate==='function') for(const card of cards){
                animations.get(card)?.cancel();
                if(!card.hidden)before.set(card,card.getBoundingClientRect());
            }
            const focused=document.activeElement;
            let total=0;
            cards.forEach(card=>{
                card.hidden=!((!chosen.length||chosen.some(value=>card.dataset.areas.split(/\s+/).includes(value))) && matches(card.dataset.search,input.value));
                if(!card.hidden)total++;
            });
            for(const chip of chipButtons)chip.hidden=!chosen.includes(chip.dataset.uiAreaChip);
            chips.hidden=!chosen.length;
            if(chipButtons.includes(focused)&&focused.hidden)area.querySelector('summary').focus({preventScroll:true});
            UI.i18n.bind(count,'text','shared.catalog.count',{count:total});
            empty.hidden=total!==0;
            root.querySelector('.ui-catalog__info [data-ui-reset]').hidden=!input.value&&!chosen.length;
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
            input.value='';UI.navigation.select(area,[],false);update();
            (input.closest('[hidden]')?toggle:input).focus({preventScroll:true});
        }));
        reduced.addEventListener('change',()=>{if(reduced.matches)for(const card of cards)animations.get(card)?.cancel();});
        root.setAttribute('data-ui-enhanced','');update(false);
    }
    function carousel(root) {
        const track=root.querySelector('[data-ui-carousel-track]'), slides=all(track,'[data-ui-slide]');
        const prev=root.querySelector('[data-ui-carousel-action="previous"]'),next=root.querySelector('[data-ui-carousel-action="next"]');
        const count=root.querySelector('[data-ui-carousel-count]');
        if (!slides.length) return;
        let index=0, settle, drag=null, blockClick=false, pending=null, moving=false, revision=0;
        const clamp=i=>Math.max(0,Math.min(slides.length-1,i));
        const wrap=i=>(i%slides.length+slides.length)%slides.length;
        const physicalIndex=()=>clamp(Math.round(track.scrollLeft/Math.max(1,track.clientWidth)));
        const motionRuns=new WeakMap();
        let visible=true;
        function clearMotion(slide) {
            motionRuns.delete(slide);
            slide.removeAttribute('data-ui-slide-enter');
            slide.removeAttribute('data-ui-slide-exit');
        }
        function animate(slide,state,direction) {
            clearMotion(slide);
            if (reduced.matches || slide.matches(':focus-within') || (!visible && !direction.startsWith('scroll-'))) return Promise.resolve();
            // Resolve the removed animation before starting a new run of the same keyframes.
            slide.getAnimations({subtree:true});
            const run={}; motionRuns.set(slide,run);
            slide.setAttribute(state,direction);
            const animations=slide.getAnimations({subtree:true}).filter(a=>a.animationName==='ui-motion-enter');
            return Promise.allSettled(animations.map(a=>a.finished)).then(()=>{
                if (motionRuns.get(slide)===run) clearMotion(slide);
            });
        }
        function update(i) {
            if (i!==index && slides[index].contains(document.activeElement)) track.focus({preventScroll:true});
            index=i;
            slides.forEach((slide,j)=>{slide.inert=j!==index;slide.toggleAttribute('data-ui-current',j===index);clearMotion(slide);});
            count.textContent=`${String(index+1).padStart(2,'0')} / ${String(slides.length).padStart(2,'0')}`;
            root.style.setProperty('--ui-carousel-progress',`${(index+1)/slides.length*100}%`);
        }
        function jump(i) { track.scrollTo({left:i*track.clientWidth,behavior:'instant'}); }
        function interrupt() {
            revision++; pending=null; moving=false;
            clearTimeout(settle); slides.forEach(clearMotion);
        }
        async function go(i,direction) {
            const target=wrap(i);
            if (!moving && target===index) return;
            pending={index:target,direction};
            if (moving) return;
            moving=true; clearTimeout(settle);
            const ticket=++revision;
            if (slides[index].contains(document.activeElement)) track.focus({preventScroll:true});
            await animate(slides[index],'data-ui-slide-exit',direction);
            if (ticket!==revision) return;
            const request=pending;
            pending=null;
            update(request.index); jump(index); moving=false;
            animate(slides[index],'data-ui-slide-enter',request.direction);
        }
        function step(delta) { go((pending?.index??index)+delta,delta<0?'reverse':'forward'); }
        prev.disabled=next.disabled=slides.length===1;
        prev.addEventListener('click',()=>step(-1)); next.addEventListener('click',()=>step(1));
        track.addEventListener('keydown',event=>{
            if(event.target!==track)return;
            const key=event.key;
            if(!['ArrowLeft','ArrowRight','Home','End'].includes(key))return;
            event.preventDefault();
            if(key==='ArrowLeft'||key==='ArrowRight')step(key==='ArrowLeft'?-1:1);
            else go(key==='Home'?0:slides.length-1,key==='Home'?'reverse':'forward');
        });
        track.addEventListener('scroll',()=>{
            clearTimeout(settle);
            if(moving)return;
            settle=setTimeout(()=>{
                const i=physicalIndex();
                if(i!==index){const direction=i<index?'reverse':'forward';update(i);animate(slides[index],'data-ui-slide-enter',direction);}
            },120);
        },{passive:true});
        track.addEventListener('wheel',e=>{if(Math.abs(e.deltaX)>Math.abs(e.deltaY)||e.shiftKey)interrupt();},{passive:true});
        track.addEventListener('pointerdown',e=>{
            if(slides.length<2||e.target.closest('a,button,input,select,textarea'))return;
            interrupt();
            if(e.pointerType!=='mouse'||e.button!==0)return;
            drag={id:e.pointerId,x:e.clientX,left:track.scrollLeft,moved:false};
        });
        track.addEventListener('pointermove',e=>{if(!drag||e.pointerId!==drag.id)return;const dx=e.clientX-drag.x;if(Math.abs(dx)>6&&!drag.moved){drag.moved=true;track.setPointerCapture(e.pointerId);track.setAttribute('data-dragging','');}if(drag.moved){e.preventDefault();track.scrollLeft=drag.left-dx;}});
        function end(){if(!drag)return;const moved=drag.moved;drag=null;track.removeAttribute('data-dragging');if(moved){blockClick=true;const i=physicalIndex(),direction=i<index?'reverse':'forward';jump(i);if(i!==index){update(i);animate(slides[index],'data-ui-slide-enter',direction);}setTimeout(()=>blockClick=false,0);}}
        window.addEventListener('pointerup',end);window.addEventListener('pointercancel',end);
        track.addEventListener('click',e=>{if(blockClick){e.preventDefault();e.stopPropagation();}},true);
        window.addEventListener('resize',()=>{interrupt();jump(index);});
        reduced.addEventListener('change',()=>{if(reduced.matches){const target=pending?.index??index;interrupt();update(target);jump(index);}});
        root.setAttribute('data-ui-enhanced','');update(0);
        if(root.hasAttribute('data-ui-carousel-motion') && 'IntersectionObserver' in window){
            let observed=false;
            UI.motion.observeVisibility(track,(value,direction)=>{
                const wasVisible=visible;
                visible=value;
                root.toggleAttribute('data-ui-carousel-outside',!visible);
                if(!moving && (value || (observed && wasVisible))){
                    animate(slides[index],value?'data-ui-slide-enter':'data-ui-slide-exit',
                        direction<0?'scroll-up':'scroll-down');
                }
                observed=true;
            },{editorial:true});
        }
    }
    function marquee(root) {
        const link=root.querySelector('[data-ui-marquee-link]'), track=link.querySelector('.ui-marquee__lane .ui-marquee__track');
        const mask=link.querySelector('.ui-marquee__mask'), toggle=root.querySelector('[data-ui-marquee-toggle]');
        const maskSupported=CSS.supports('clip-path','circle(90px at 50% 50%)')&&CSS.supports('-webkit-text-stroke','1px white');
        let maskTrack=null, width=1, offset=0, paused=false, hover=false, focused=false, visible=!('IntersectionObserver' in window), raf=0,last=0,velocity=1,boost=0,scroll=window.scrollY;
        const motion = getComputedStyle(root);
        const speeds = {compact:parseFloat(motion.getPropertyValue('--ui-speed-marquee-compact')), full:parseFloat(motion.getPropertyValue('--ui-speed-marquee')), hover:parseFloat(motion.getPropertyValue('--ui-speed-marquee-hover'))};
        const ramp=parseFloat(motion.getPropertyValue('--ui-marquee-ramp')), maxBoost=parseFloat(motion.getPropertyValue('--ui-marquee-scroll-boost')), scrollReference=parseFloat(motion.getPropertyValue('--ui-marquee-scroll-reference'));
        function paint(){
            root.style.setProperty('--ui-marquee-transform',`translate3d(${offset-width}px,0,0)`);
        }
        function stop(){cancelAnimationFrame(raf);raf=0;last=0;scroll=window.scrollY;}
        function eligible(){return !reduced.matches&&!paused&&visible&&!document.hidden;}
        function target(){return focused&&!hover?0:hover?speeds.hover:1;}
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
            offset=(offset+dt*speed)%width;
            paint();
            if(wanted||velocity>0)raf=requestAnimationFrame(tick);else{last=0;boost=0;}
        }
        function schedule(){
            if(eligible()){
                if(!raf&&(target()||velocity>0)){scroll=window.scrollY;last=0;raf=requestAnimationFrame(tick);}
            }else{stop();boost=0;velocity=paused?0:target();}
            toggle.textContent=paused?'▶':'Ⅱ';UI.i18n.bind(toggle,'aria-label',paused?'shared.marquee.play':'shared.marquee.pause');
        }
        function decorativeCopy(node){
            const copy=node.cloneNode(true);
            for(const element of [copy,...copy.querySelectorAll('*')])for(const attr of [...element.attributes])if(attr.name.startsWith('data-i18n-'))element.removeAttribute(attr.name);
            return copy;
        }
        function hideMask(){link.removeAttribute('data-ui-marquee-mask-active');}
        function layout(){
            stop();hideMask();mask.replaceChildren();maskTrack=null;
            root.toggleAttribute('data-ui-running',!reduced.matches);
            const first=track.firstElementChild;track.replaceChildren(first);
            if(!reduced.matches){
                const ratio=offset/width;
                width=Math.max(1,first.getBoundingClientRect().width);offset=ratio*width;
                const count=Math.ceil(root.clientWidth/width)+2;
                for(let n=1;n<count;n++)track.append(decorativeCopy(first));
                if(maskSupported&&fine.matches){
                    maskTrack=decorativeCopy(track);mask.append(maskTrack);
                }
                paint();
            }else root.style.removeProperty('--ui-marquee-transform');
            schedule();
        }
        function follow(e){
            if(!fine.matches||reduced.matches||e.pointerType!=='mouse'){if(hover)leave();else hideMask();return;}
            if(!hover){hover=true;schedule();}
            if(!maskTrack)return;
            const r=link.getBoundingClientRect();
            link.style.setProperty('--ui-marquee-x',`${e.clientX-r.left}px`);
            link.style.setProperty('--ui-marquee-y',`${e.clientY-r.top}px`);
            link.setAttribute('data-ui-marquee-mask-active','');
        }
        function leave(){hover=false;hideMask();schedule();}
        link.addEventListener('pointerenter',follow);
        link.addEventListener('pointermove',follow);
        link.addEventListener('pointerleave',leave);
        link.addEventListener('pointercancel',leave);
        link.addEventListener('focus',()=>{focused=true;schedule();});
        link.addEventListener('blur',()=>{focused=false;schedule();});
        toggle.addEventListener('click',()=>{paused=!paused;schedule();});
        document.addEventListener('visibilitychange',()=>{if(document.hidden){hover=false;hideMask();}schedule();});
        document.addEventListener('ui:languagechange',layout);
        reduced.addEventListener('change',()=>{hover=false;layout();});fine.addEventListener('change',()=>{hover=false;layout();});
        if('IntersectionObserver' in window)new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;if(!visible){hover=false;hideMask();}schedule();}).observe(root);
        window.addEventListener('resize',layout);document.fonts?.ready.then(layout);layout();
    }
    function init(){initDisclosure();all(document,'[data-ui-catalog]').forEach(catalog);all(document,'[data-ui-carousel]').forEach(carousel);all(document,'[data-ui-marquee]').forEach(marquee);}
    if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();

/*
 * Responsibility: Manage shared editorial entry, directional scroll and visibility.
 * Boundaries: No theme, translation or component state ownership.
 */
(() => {
    'use strict';
    const root = document.documentElement;
    const selector = '[data-motion]:is([data-scroll-trigger="load"],[data-scroll-trigger="once"],[data-scroll-trigger="repeat"])';
    const state = 'data-ui-motion-state';
    const reduced = matchMedia('(prefers-reduced-motion: reduce)');
    let active = !reduced.matches && 'IntersectionObserver' in window && document.readyState === 'loading' && !document.body;
    let observer;
    let locale = root.lang;
    const scrolls = new Map();
    const position = el => el === document ? scrollY : el.scrollTop;
    const scrollRoot = el => el.closest('[data-ui-scroll-root]') || document;
    function track(el) {
        if (!scrolls.has(el)) scrolls.set(el,{y:position(el),direction:1,fast:false,time:0});
        return scrolls.get(el);
    }
    function onScroll(event) {
        const el = event.target === document ? document : event.target;
        if (el !== document && !el.matches?.('[data-ui-scroll-root]')) return;
        const record=track(el), y=position(el), delta=y-record.y;
        if (!delta) return;
        Object.assign(record,{y,direction:Math.sign(delta),fast:Math.abs(delta)>innerHeight*.6,time:performance.now()});
    }
    track(document);
    document.addEventListener('scroll',onScroll,{capture:true,passive:true});
    const thresholds = Array.from({length:101},(_,i)=>i/100);
    function reachableVisibility(entry, viewport=entry.rootBounds) {
        const box=entry.boundingClientRect;
        if (!entry.isIntersecting || !viewport || !box.width || !box.height) return 0;
        const visible=entry.intersectionRect.width*entry.intersectionRect.height;
        if (!visible) return 0;
        const reachable=Math.min(box.width,viewport.width)*Math.min(box.height,viewport.height);
        // Very large targets use first intersection when native ratio resolution is insufficient.
        return reachable/(box.width*box.height)<.04 ? 1 : visible/reachable;
    }
    const visibilityListeners = new Map();
    let visibilityObserver = null;
    function observeVisibility(element, listener, {editorial=false}={}) {
        if (!('IntersectionObserver' in window)) {
            listener(true);
            return () => {};
        }
        if (!visibilityObserver) {
            visibilityObserver = new IntersectionObserver(entries => {
                for (const entry of entries) {
                    for (const subscription of visibilityListeners.get(entry.target) || []) {
                        const visible=subscription.editorial ?
                            reachableVisibility(entry)>=(subscription.visible ? .20 : .25) :
                            entry.isIntersecting;
                        if (visible===subscription.visible) continue;
                        subscription.visible=visible;
                        subscription.listener(visible,track(scrollRoot(entry.target)).direction);
                    }
                }
            },{threshold:thresholds});
        }
        let listeners = visibilityListeners.get(element);
        if (!listeners) {
            listeners = new Set();
            visibilityListeners.set(element, listeners);
            visibilityObserver.observe(element);
        }
        const subscription={listener,editorial,visible:undefined};
        listeners.add(subscription);
        return () => {
            listeners.delete(subscription);
            if (!listeners.size && visibilityListeners.get(element) === listeners) {
                visibilityListeners.delete(element);
                visibilityObserver.unobserve(element);
            }
        };
    }
    function show(element,animate=false) {
        element.setAttribute(state,animate && active?'entering':'visible');
        if (element.dataset.scrollTrigger==='once') observer?.unobserve(element);
    }
    function revealPath(element) {
        if (!element) return;
        for(let current=element.closest(selector);current;current=current.parentElement?.closest(selector)) {
            if (!current.hasAttribute('data-ui-motion-pointer-held')) show(current);
        }
        element.querySelectorAll?.(selector).forEach(e=>{if(!e.hasAttribute('data-ui-motion-pointer-held')) show(e);});
    }
    function revealHash() {
        try { revealPath(document.getElementById(decodeURIComponent(location.hash.slice(1)))); } catch (_) { /* Invalid fragment. */ }
    }
    function initialize(resuming=false) {
        if (!active) return;
        locale = root.lang;
        const entered=new WeakSet();
        const lastPosition=new WeakMap();
        const armedAt=new WeakMap();
        try {
            observer=new IntersectionObserver(entries=>{
                for(const entry of entries) {
                    const el=entry.target;
                    const scroll=track(scrollRoot(el));
                    const previous=lastPosition.get(el);
                    lastPosition.set(el,scroll.y);
                    if (!entry.isIntersecting || entry.intersectionRect.width<=0 || entry.intersectionRect.height<=0) {
                        if ((!resuming || entered.has(el)) && el.dataset.scrollTrigger==='repeat' && !el.matches(':focus-within,:target') && previous!==undefined && previous!==scroll.y && el.hasAttribute(state)) {
                            const b=entry.boundingClientRect, v=scrollRoot(el)===document?entry.rootBounds:scrollRoot(el).getBoundingClientRect();
                            if(v && (b.bottom<=v.top || b.top>=v.bottom || b.right<=v.left || b.left>=v.right)){el.removeAttribute(state);armedAt.set(el,scroll.y);}
                        }
                        continue;
                    }
                    entered.add(el);
                    if(el.hasAttribute(state)) continue;
                    const viewport=scrollRoot(el)===document?entry.rootBounds:scrollRoot(el).getBoundingClientRect();
                    if (!viewport || !entry.boundingClientRect.width || !entry.boundingClientRect.height) continue;
                    const fast=scroll.fast && performance.now()-scroll.time<220;
                    if(!fast && reachableVisibility(entry,viewport)<.25) continue;
                    el.toggleAttribute('data-ui-motion-reverse',scroll.direction<0);
                    show(el,!fast && armedAt.get(el)!==scroll.y && !el.matches(':focus-within,:target'));
                    armedAt.delete(el);
                }
            },{threshold:thresholds});
            for(const el of document.querySelectorAll(selector)) {
                track(scrollRoot(el));
                if(el.matches(':focus-within,:target') || el.closest(':target')) show(el);
                else if(el.dataset.scrollTrigger==='load') { if(!resuming) show(el,true); }
                else if(!(resuming && el.dataset.scrollTrigger==='once' && el.hasAttribute(state))) observer.observe(el);
            }
            revealHash();
        } catch(error) { stop(); console.error('UI motion initialization failed:',error); }
    }
    // Replay only visible editorial targets after an actual locale commit.
    function replayVisible() {
        if (root.lang === locale) return;
        locale = root.lang;
        if (!active || !observer) return;
        const targets = [...document.querySelectorAll(selector)].filter(el => {
            if (el.hasAttribute('data-ui-motion-pointer-held') || el.matches(':focus-within,:target') || el.closest(':target') || !el.getClientRects().length || getComputedStyle(el).visibility !== 'visible') return false;
            const box = el.getBoundingClientRect(), container = scrollRoot(el);
            const view = container === document ? {top:0,left:0,bottom:innerHeight,right:innerWidth} : container.getBoundingClientRect();
            return Math.min(box.bottom,view.bottom,innerHeight)>Math.max(box.top,view.top,0) &&
                Math.min(box.right,view.right,innerWidth)>Math.max(box.left,view.left,0);
        });
        if (!targets.length) return;
        for (const el of targets) show(el);
        // One style flush restarts the same CSS animation, even on rapid toggles.
        void root.offsetWidth;
        for (const el of targets) {
            el.toggleAttribute('data-ui-motion-reverse',track(scrollRoot(el)).direction<0);
            show(el,true);
        }
    }
    document.addEventListener('ui:languagechange',replayVisible);
    function stop(){active=false;observer?.disconnect();root.removeAttribute('data-ui-motion');document.querySelectorAll(selector).forEach(e=>show(e));}
    if(active) root.setAttribute('data-ui-motion','active');
    document.addEventListener('DOMContentLoaded',()=>initialize(),{once:true});
    document.addEventListener('animationend',e=>{if(['ui-motion-enter','ui-motion-mask'].includes(e.animationName)&&e.target.matches(selector))e.target.setAttribute(state,'visible');});
    // Keep the hit target stable from native pointer press through click.
    // Focus can otherwise cancel a translating reveal between down and up.
    const held = new Set();
    let releaseTimer=0, heldPointer=null;
    function releasePointer() {
        clearTimeout(releaseTimer); releaseTimer=0; heldPointer=null;
        for (const el of held) {
            el.removeAttribute('data-ui-motion-pointer-held');
            if (el.matches(':focus-within,:target')) show(el);
        }
        held.clear();
    }
    document.addEventListener('pointerdown',e=>{
        if (!e.isPrimary || e.button!==0) return;
        releasePointer();
        heldPointer=e.pointerId;
        for(let el=e.target.closest?.(selector);el;el=el.parentElement?.closest(selector)) {
            if(el.getAttribute(state)==='entering') {
                el.setAttribute('data-ui-motion-pointer-held',''); held.add(el);
            }
        }
    },true);
    document.addEventListener('pointerup',e=>{
        if(e.pointerId===heldPointer) releaseTimer=setTimeout(releasePointer,0);
    },true);
    document.addEventListener('pointercancel',e=>{if(e.pointerId===heldPointer) releasePointer();},true);
    // Click's target is fixed before capture; release before native activation.
    document.addEventListener('click',releasePointer,true);
    document.addEventListener('keydown',releasePointer,true);
    window.addEventListener('blur',releasePointer);
    window.addEventListener('pagehide',releasePointer);
    document.addEventListener('focusin',e=>revealPath(e.target));
    window.addEventListener('hashchange',revealHash);
    document.addEventListener('click',e=>{const a=e.target.closest?.('a[href^="#"]');if(a){try{revealPath(document.getElementById(decodeURIComponent(a.hash.slice(1))));}catch(_){}}},true);
    reduced.addEventListener('change',e=>{if(e.matches){stop();return;}if(!('IntersectionObserver' in window)||document.readyState==='loading')return;document.querySelectorAll(selector).forEach(el=>show(el));active=true;root.setAttribute('data-ui-motion','active');initialize(true);});
    window.UI ??= {};
    window.UI.motion=Object.freeze({observeVisibility});
})();

/*
 * Responsibility: Manage scroll/load animation triggers, interruption and explicit replay; initialize synchronously in the head.
 * Boundaries: No translation or theme preference ownership.
 */

(() => {
    'use strict';
    const root = document.documentElement;
    const selector = '[data-motion]:is([data-scroll-trigger="load"], [data-scroll-trigger="once"], [data-scroll-trigger="repeat"])';
    const state = 'data-ui-motion-state';
    const inViewThreshold = .25;
    const editorialRepeats = '[data-motion][data-motion-profile="editorial"][data-scroll-trigger="repeat"]';
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
    let observer = null;
    let active = false;
    let deferredLoad = new WeakSet();
    const visibilityListeners = new Map();
    let visibilityObserver = null;
    function observeVisibility(element, listener) {
        if (!('IntersectionObserver' in window)) {
            listener(true);
            return () => {};
        }
        if (!visibilityObserver) {
            visibilityObserver = new IntersectionObserver(entries => {
                for (const entry of entries) {
                    for (const callback of visibilityListeners.get(entry.target) || []) {
                        callback(entry.isIntersecting);
                    }
                }
            });
        }
        let listeners = visibilityListeners.get(element);
        if (!listeners) {
            listeners = new Set();
            visibilityListeners.set(element, listeners);
            visibilityObserver.observe(element);
        }
        listeners.add(listener);
        return () => {
            listeners.delete(listener);
            if (!listeners.size && visibilityListeners.get(element) === listeners) {
                visibilityListeners.delete(element);
                visibilityObserver.unobserve(element);
            }
        };
    }
    const parallaxMedia = matchMedia('(min-width: 761px) and (hover: hover) and (pointer: fine)');
    const parallaxSelector = '[data-ui-parallax]';
    let parallaxTargets = [], parallaxFrame = 0;

    function parallaxEnabled() { return active && !reduced.matches && parallaxMedia.matches && !document.hidden; }
    function updateParallax() {
        parallaxFrame = 0;
        const enabled = parallaxEnabled();
        root.toggleAttribute('data-ui-parallax-active', enabled && parallaxTargets.length > 0);
        if (!enabled) return;
        const top = document.querySelector('[data-ui-header]')?.offsetHeight || 0;
        const height = Math.max(1, innerHeight - top);
        const updates = [];
        for (const element of parallaxTargets) {
            const type = element.dataset.uiParallax;
            const anchor = type === 'hero' ? element.closest('section') || element : element;
            const rect = anchor.getBoundingClientRect();
            const available = !element.closest('[hidden],[inert],details:not([open])') && rect.width > 0 && rect.height > 0 && rect.bottom > top && rect.top < innerHeight && rect.right > 0 && rect.left < innerWidth;
            if (!available) { updates.push([element,0]); continue; }
            const distance = parseFloat(getComputedStyle(element).getPropertyValue('--ui-parallax-distance')) || 0;
            const clamp = (value, min, max) => Math.max(min, Math.min(max,value));
            // Hero holds at rest and moves only during exit; media and panel backgrounds move reversibly around the viewport center.
            const progress = type === 'hero' ? clamp((top-rect.top)/Math.max(1,rect.height),0,1) : clamp((top+height/2-rect.top-rect.height/2)/(height/2+rect.height/2),-1,1);
            updates.push([element,progress*distance]);
        }
        for (const [element,y] of updates) element.style.setProperty('--ui-parallax-y', `${y.toFixed(2)}px`);
    }
    function scheduleParallax() {
        if (!parallaxTargets.length || parallaxFrame) return;
        parallaxFrame = requestAnimationFrame(updateParallax);
    }
    function initializeParallax() {
        parallaxTargets = Array.from(document.querySelectorAll(parallaxSelector));
        if (!parallaxTargets.length) return;
        window.addEventListener('scroll',scheduleParallax,{passive:true});
        window.addEventListener('resize',scheduleParallax,{passive:true});
        document.addEventListener('toggle',scheduleParallax,true);
        document.addEventListener('ui:languagechange',scheduleParallax);
        document.addEventListener('visibilitychange',scheduleParallax);
        parallaxMedia.addEventListener('change',scheduleParallax);
        if ('ResizeObserver' in window) {
            const geometry = new ResizeObserver(scheduleParallax);
            geometry.observe(document.body);
            for (const target of parallaxTargets) geometry.observe(target);
        }
        scheduleParallax();
    }

    function reveal(element, animate = true) {
        if (element.hasAttribute(state)) return;
        element.setAttribute(state, animate && active ? 'entering' : 'visible');
        if (element.dataset.scrollTrigger === 'once') observer?.unobserve(element);
    }

    function showImmediately(element) {
        element.setAttribute(state, 'visible');
        if (element.dataset.scrollTrigger === 'once') observer?.unobserve(element);
    }

    function stop() {
        active = false;
        deferredLoad = new WeakSet();
        observer?.disconnect();
        root.removeAttribute('data-ui-motion');
        document.querySelectorAll(selector).forEach(showImmediately);
    }

    function initialize(resuming = false) {
        if (!active) return;
        const entered = new WeakSet();
        try {
            observer = new IntersectionObserver(entries => {
                for (const entry of entries) {
                    const element = entry.target;
                    if (entry.isIntersecting) {
                        if (element.dataset.motionEntry === 'in-view' && entry.intersectionRatio < inViewThreshold) continue;
                        entered.add(element);
                        if (deferredLoad.has(element)) {
                            deferredLoad.delete(element);
                            observer.unobserve(element);
                            if (element.matches(':focus-within, :target')) { showImmediately(element); continue; }
                            element.removeAttribute(state);
                            void root.offsetWidth;
                        }
                        reveal(element);
                    } else if ((!resuming || entered.has(element)) && element.dataset.scrollTrigger === 'repeat' &&
                               !element.matches(':focus-within, :target')) {
                        // Rearm only when completely outside the viewport.
                        const box = element.getBoundingClientRect();
                        if (box.bottom <= 0 || box.top >= window.innerHeight ||
                            box.right <= 0 || box.left >= window.innerWidth) {
                            element.removeAttribute(state);
                        }
                    }
                }
            }, { threshold: [0, inViewThreshold] });
            for (const element of document.querySelectorAll(selector)) {
                if (element.matches(':focus-within, :target')) {
                    showImmediately(element);
                } else if (element.dataset.scrollTrigger === 'load') {
                    reveal(element);
                } else if (!(resuming && element.dataset.scrollTrigger === 'once' && element.hasAttribute(state))) {
                    observer.observe(element);
                }
            }
        } catch (error) {
            stop();
            console.error('UI motion initialization failed:', error);
        }
    }

    // A single synchronous bootstrap prevents a visible-to-hidden flash.
    // If loaded late or unsupported, leave content visible instead.
    active = !reduced.matches && 'IntersectionObserver' in window &&
        document.readyState === 'loading' && !document.body;
    if (active) root.setAttribute('data-ui-motion', 'active');

    document.addEventListener('DOMContentLoaded', () => { initialize(); initializeParallax(); }, { once: true });
    document.addEventListener('animationend', event => {
        if (event.animationName === 'ui-motion-enter' && event.target.matches(selector)) {
            event.target.setAttribute(state, 'visible');
        }
    });
    document.addEventListener('focusin', event => {
        let target = event.target.closest(selector);
        while (target) {
            showImmediately(target);
            target = target.parentElement?.closest(selector);
        }
    });
    reduced.addEventListener('change', event => {
        if (event.matches) { stop(); scheduleParallax(); return; }
        if (!('IntersectionObserver' in window) || document.readyState === 'loading') return;
        // Restore explicit replay and repeat-on-reentry, never hide previously visible content.
        document.querySelectorAll(selector).forEach(showImmediately);
        active = true;
        root.setAttribute('data-ui-motion', 'active');
        initialize(true);
        scheduleParallax();
    });

    // For an explicit replay (e.g. after the locale controller swaps content).
    // The caller owns any fade-out and must perform the text change first.
    window.UI ??= {};
    window.UI.motion = Object.freeze({
        observeVisibility,
        replay(scope, { visibleEditorial = false, deferOffscreenLoad = false, top = 0 } = {}) {
            if (!active || reduced.matches) return;
            const replaySelector = visibleEditorial ? editorialRepeats : '[data-motion][data-scroll-trigger="load"]';
            let targets = Array.from(scope.querySelectorAll(replaySelector));
            if (scope.matches?.(replaySelector)) targets.unshift(scope);
            if (deferOffscreenLoad) {
                targets = targets.filter(element => {
                    if (element.matches(':focus-within, :target')) return false;
                    const box = element.getBoundingClientRect();
                    if (box.bottom > top && box.top < innerHeight && box.right > 0 && box.left < innerWidth) return true;
                    deferredLoad.add(element);
                    observer?.observe(element);
                    return false;
                });
            }
            if (visibleEditorial) {
                // Do not reveal unreached content, restart offscreen sections or hide keyboard focus.
                targets = targets.filter(element => {
                    if (!element.hasAttribute(state) || element.matches(':focus-within, :target')) return false;
                    const box = element.getBoundingClientRect();
                    return box.width > 0 && box.height > 0 && box.bottom > top && box.top < innerHeight &&
                        box.right > 0 && box.left < innerWidth && getComputedStyle(element).visibility === 'visible';
                });
            }
            if (!targets.length) return;
            for (const element of targets) element.removeAttribute(state);
            // Force the reset once for the group, not once per element.
            void root.offsetWidth;
            targets.forEach(element => reveal(element));
        }
    });
})();

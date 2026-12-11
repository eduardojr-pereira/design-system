/*
 * Responsibility: Measure the universal header, coordinate optional menu animation and preserve directional sticky behavior.
 * Boundaries: Preference buttons call global services; no local preference state.
 */
(() => {
    'use strict';
    function init(header) {
        const details = header.querySelector('[data-ui-header-menu]');
        const controls = header.querySelector('.ui-header__controls');
        const host = header.querySelector('[data-ui-header-player]');
        const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
        controls.hidden = false;
        header.setAttribute('data-ui-enhanced','');
        controls.querySelector('[data-ui-language-control]').addEventListener('click', () => UI.i18n.set(UI.i18n.current() === 'en' ? 'pt-BR' : 'en'));
        controls.querySelector('[data-ui-theme-control]').addEventListener('click', () => UI.theme.set(UI.theme.current() === 'dark' ? 'light' : 'dark'));
        const measure = () => document.documentElement.style.setProperty('--ui-sticky-offset',`${header.offsetHeight}px`);
        window.addEventListener('resize',measure,{passive:true});
        document.fonts?.ready.then(measure);
        if ('ResizeObserver' in window) new ResizeObserver(measure).observe(header);
        measure();
        // The native disclosure owns state. Animation is an optional enhancement,
        // available only when a provenance-approved animation is in the asset manifest.
        const hasAnimation = !!JSON.parse(document.getElementById('ui-config').textContent).lottie.animations.hamburger;
        const openedFrame = 230;
        let target = null;
        function synchronizeAnimation(animate) {
            const player = UI.assets.get(host);
            if (!player) return;
            const end = details.open ? openedFrame : 0;
            target = null;
            if (!animate || reducedMotion.matches || Math.abs(player.currentFrame-end)<1) {
                player.goToAndStop(end,true);
                return;
            }
            target = end;
            player.setDirection(end>player.currentFrame?1:-1);
            player.setSpeed(6);
            player.play();
        }
        function configureAnimation() {
            target = null;
            if (!hasAnimation || reducedMotion.matches) { UI.assets.unmount(host); return; }
            UI.assets.mount(host,{id:'hamburger',variant:'theme',onReady:player=>{
                player.addEventListener('enterFrame',()=>{
                    if (target===null || UI.assets.get(host)!==player) return;
                    if ((target===openedFrame && player.currentFrame>=target) || (target===0 && player.currentFrame<=target)) {
                        const end=target; target=null; player.goToAndStop(end,true);
                    }
                });
                synchronizeAnimation(false);
            }});
        }
        details.addEventListener('toggle',()=>synchronizeAnimation(true));
        reducedMotion.addEventListener('change',configureAnimation);
        configureAnimation();
        const readingRoot = document.querySelector('[data-ui-scroll-root]') || document;
        let travel=0, direction=0, anchorUntil=0;
        const show=()=>{header.removeAttribute('data-ui-header-hidden');travel=0;};
        const locked=()=>reducedMotion.matches || header.matches(':focus-within') || !!header.querySelector('details[open]') || performance.now()<anchorUntil;
        const lockAnchor=()=>{anchorUntil=performance.now()+1200;show();};
        UI.motion.subscribeScroll((root,delta,y)=>{
            if(root!==readingRoot)return;
            if(y<=20 || locked()){show();return;}
            const next=Math.sign(delta);
            if(next!==direction){direction=next;travel=0;}
            travel+=Math.abs(delta);
            if(travel>=(direction>0?28:12)){header.toggleAttribute('data-ui-header-hidden',direction>0);travel=0;}
        });
        header.addEventListener('focusin',show);
        header.addEventListener('toggle',()=>{if(header.querySelector('details[open]'))show();},true);
        document.addEventListener('click',event=>{const a=event.target.closest?.('a[href]');if(a && a.hash && a.pathname===location.pathname && a.origin===location.origin)lockAnchor();},true);
        window.addEventListener('hashchange',lockAnchor);
        window.addEventListener('resize',show,{passive:true});
        reducedMotion.addEventListener('change',show);
    }
    const start = () => document.querySelectorAll('[data-ui-header]').forEach(init);
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded',start,{once:true}); else start();
})();

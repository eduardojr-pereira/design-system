/*
 * Responsibility: Manage shared animated link icon hover and focus playback and static presentation.
 * Boundaries: UI.assets exclusively owns source/runtime loading, caching, recoloring and disposal.
 */
(() => {
    'use strict';
    const reduced = matchMedia('(prefers-reduced-motion: reduce)');
    function init(art) {
        const link = art.closest('a');
        const rest = art.querySelector('[data-ui-icon-rest]');
        const hover = art.querySelector('[data-ui-icon-hover]');
        const id = art.dataset.uiIconAnimation;
        const tone = art.dataset.uiIconTone;
        const restVariant = 'theme';
        const hoverVariant = ['editorial','social'].includes(tone) ? 'copper' : restVariant;
        const last = player => { player.loop = false; player.goToAndStop(Math.max(0,Math.ceil(player.totalFrames)-1),true); };
        let mounted = false, pointer = false, focus = false;
        let previousPlayer = null, previousPlaying = false;
        function sync() {
            const active = (pointer || focus) && !document.hidden && document.hasFocus();
            art.toggleAttribute('data-ui-playing',active);
            const player = UI.assets.get(hover);
            const playing = active && !reduced.matches;
            if (player === previousPlayer && playing === previousPlaying) return;
            previousPlayer = player; previousPlaying = playing;
            if (player) { if (playing) { player.loop = tone !== 'editorial'; player.goToAndPlay(0,true); } else last(player); }
        }
        function mount(retry = false) {
            if (mounted && !retry) return;
            mounted = true;
            if (!UI.assets.get(rest) && !UI.assets.isPending(rest)) UI.assets.mount(rest,{id,variant:restVariant,...(id==='initials'?{colorToken:'--ui-color-text'}:{}),onReady:last});
            if (!UI.assets.get(hover) && !UI.assets.isPending(hover)) UI.assets.mount(hover,{id,variant:hoverVariant,...(id==='initials'?{colorToken:'--ui-color-accent'}:{}),onReady:sync});
        }
        link.addEventListener('pointerenter', e => { if(e.pointerType === 'mouse') { pointer=true; mount(true); sync(); } });
        link.addEventListener('pointerleave', () => { pointer=false; sync(); });
        link.addEventListener('focus', () => { focus=link.matches(':focus-visible'); if(focus) mount(true); sync(); });
        const reset = () => { pointer=false; focus=false; sync(); };
        link.addEventListener('pointerdown', reset);
        link.addEventListener('click', reset);
        window.addEventListener('blur', reset);
        window.addEventListener('pagehide', reset);
        link.addEventListener('blur', () => { focus=false; sync(); });
        reduced.addEventListener('change',sync);
        document.addEventListener('visibilitychange',reset);
        if ('IntersectionObserver' in window) {
            const observer = new IntersectionObserver(entries => { if(entries.some(e=>e.isIntersecting)) { mount(); observer.disconnect(); } },{rootMargin:'160px'});
            observer.observe(art);
        } else mount();
    }
    const start = () => document.querySelectorAll('[data-ui-icon-animation]').forEach(init);
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded',start,{once:true}); else start();
})();

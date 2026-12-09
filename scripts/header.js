/*
 * Responsibility: Place the same navigation nodes in responsive disclosure and measure the sticky offset.
 * Boundaries: Preference buttons call global services; no local preference state.
 */
(() => {
    'use strict';
    function init(header) {
        const entry = header.querySelector('.ui-header__entry');
        const desktop = header.querySelector('.ui-header__desktop');
        const compact = header.querySelector('.ui-header__compact');
        const details = compact.querySelector('details');
        const panel = details.querySelector('.ui-dropdown__panel');
        const links = desktop.firstElementChild;
        const controls = header.querySelector('.ui-header__controls');
        const nav = header.querySelector('.ui-header__nav');
        const logo = header.querySelector('.ui-header__logo');
        const back = header.querySelector('.ui-header__back');
        const items = [...links.children].filter(node => node.matches('a'));
        const github = links.querySelector(':scope > [data-ui-dropdown]');
        controls.hidden = false;
        header.setAttribute('data-ui-enhanced','');
        controls.querySelector('[data-ui-language-control]').addEventListener('click', () => UI.i18n.set(UI.i18n.current() === 'en' ? 'pt-BR' : 'en'));
        controls.querySelector('[data-ui-theme-control]').addEventListener('click', () => UI.theme.set(UI.theme.current() === 'dark' ? 'light' : 'dark'));
        const expanded = window.matchMedia('(min-width: 64rem)');
        const returnRow = window.matchMedia('(max-width:47.999rem)');
        const allowsExpanded = header.hasAttribute('data-ui-header-landing');
        let frame = 0;
        function layout() {
            frame = 0;
            if (back) {
                const destination = returnRow.matches ? entry : nav;
                if (back.parentElement !== destination) {
                    const focus = back.contains(document.activeElement) ? document.activeElement : null;
                    destination.append(back);
                    focus?.focus({preventScroll:true});
                }
            }
            const was = header.hasAttribute('data-ui-compact');
            if (was && (!allowsExpanded || !expanded.matches)) {
                document.documentElement.style.setProperty('--ui-sticky-offset',`${header.offsetHeight}px`);
                return;
            }
            const focused = document.activeElement;
            const inside = links.contains(focused) && !github.contains(focused);
            const githubFocused = github.contains(focused);
            // Measure natural desktop width synchronously, then restore the single node tree.
            header.removeAttribute('data-ui-compact');
            desktop.hidden = false; compact.hidden = true;
            if (links.parentElement !== desktop) desktop.append(links);
            if (github.parentElement !== links) links.append(github);
            items.forEach(a => { a.classList.remove('ui-link--diagonal','ui-dropdown__item'); a.classList.add('ui-underline'); });
            const css = getComputedStyle(entry);
            const available = header.clientWidth - parseFloat(css.paddingLeft) - parseFloat(css.paddingRight) - 2*parseFloat(css.columnGap) - logo.offsetWidth - controls.offsetWidth;
            const required = links.scrollWidth + (back ? back.scrollWidth + parseFloat(getComputedStyle(nav).columnGap) : 0);
            const narrow = !allowsExpanded || !expanded.matches || required > available + 1;
            if (narrow) {
                header.setAttribute('data-ui-compact','');
                compact.hidden = !items.length; desktop.hidden = true;
                panel.append(links);
                nav.insertBefore(github, compact.nextSibling);
                github.classList.add('ui-header__github');
                items.forEach(a => { a.classList.remove('ui-underline'); a.classList.add('ui-link--diagonal','ui-dropdown__item'); });
                if (!was) details.open = false;
            } else {
                github.classList.remove('ui-header__github');
                if (was) details.open = false;
            }
            if (was !== narrow) github.open=false;
            if (githubFocused && document.activeElement !== focused) {
                github.querySelector('summary').focus({preventScroll:true});
            } else if (inside && document.activeElement !== focused) {
                if (narrow && !details.open) details.querySelector('summary').focus({preventScroll:true});
                else focused.focus({preventScroll:true});
            } else if (was && !narrow && compact.contains(focused)) (items[0] || github.querySelector('summary')).focus({preventScroll:true});
            document.documentElement.style.setProperty('--ui-sticky-offset',`${header.offsetHeight}px`);
        }
        const schedule = () => { if (!frame) frame = requestAnimationFrame(layout); };
        window.addEventListener('resize',schedule);
        expanded.addEventListener('change',schedule);
        returnRow.addEventListener('change',schedule);
        document.addEventListener('ui:languagechange',schedule);
        document.fonts?.ready.then(schedule);
        if ('ResizeObserver' in window) {
            let width = header.clientWidth;
            new ResizeObserver(() => {
                document.documentElement.style.setProperty('--ui-sticky-offset',`${header.offsetHeight}px`);
                if (width !== header.clientWidth) { width = header.clientWidth; schedule(); }
            }).observe(header);
        }
        layout();
        const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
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

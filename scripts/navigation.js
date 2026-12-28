/*
 * Responsibility: Manage header geometry, visibility and controls, menu disclosure, filter selection and active section navigation.
 * Boundaries: Consume global asset and i18n services; no preference ownership.
 */

(() => {
    'use strict';
    const hoverCapability=matchMedia('(hover:hover) and (pointer:fine)');
    const syncHover=()=>document.documentElement.toggleAttribute('data-ui-hover',hoverCapability.matches);
    syncHover();hoverCapability.addEventListener('change',syncHover);
    const dropdown = '[data-ui-dropdown]';
    const filter = '[data-ui-filter]';
    const option = '[data-ui-filter-value]';
    const reduced = matchMedia('(prefers-reduced-motion: reduce)');
    const closeTimers = new WeakMap();
    const checkHost = item => item.querySelector('[data-ui-check-player]');
    function initChecks() {
        for (const item of document.querySelectorAll(`${option}:has([data-ui-check])`)) {
            UI.assets.mount(checkHost(item), {id:'checkbox', colorToken:'--ui-color-accent',
                onReady: player => snapCheck(player,item.getAttribute('aria-pressed') === 'true')});
        }
    }
    function snapCheck(player, selected) {
        player.resetSegments(true);
        player.goToAndStop(selected ? 44 : 0, true);
    }
    function animateCheck(item, selected, animate) {
        const host = checkHost(item);
        const player = host && UI.assets.get(host);
        if (!player) return false;
        const segment = selected ? [0, 44] : [85, 119];
        if (reduced.matches || !animate || !UI.assets.setInteractiveSpeed(player, segment[1] - segment[0])) {
            snapCheck(player, selected);
            return false;
        }
        player.playSegments(segment, true);
        return true;
    }

    function select(group, value, notify = true) {
        const options = [...group.querySelectorAll(option)].filter(el => el.closest(filter) === group);
        const multiple=group.hasAttribute('data-ui-multiple');
        if(multiple && !Array.isArray(value)) return false;
        const chosen = multiple ? options.filter(el=>value.includes(el.dataset.uiFilterValue)) : options.filter(el=>el.dataset.uiFilterValue===value);
        if ((!multiple && !chosen.length) || (multiple && chosen.length!==new Set(value).size)) return false;
        let animated = false;
        for (const item of options) {
            const selected = chosen.includes(item);
            const changed = item.getAttribute('aria-pressed') !== String(selected);
            item.setAttribute('aria-pressed', String(selected));
            if (changed) animated = animateCheck(item, selected, notify) || animated;
        }
        group.dataset.uiValue = multiple ? JSON.stringify(chosen.map(el=>el.dataset.uiFilterValue)) : value;
        if (group.matches(dropdown)) {
            if(!multiple) for (const part of group.querySelector('summary').querySelectorAll('[data-ui-label]'))
                UI.i18n.bindFrom(part, chosen[0].querySelector('[data-ui-label]'));
            group.dataset.uiFiltered = String(multiple ? chosen.length>0 : value !== (group.dataset.uiDefault || 'all'));
        }
        if (notify) group.dispatchEvent(new CustomEvent('ui:filterchange', {
            bubbles: true, detail: { name: group.dataset.uiFilter, value }
        }));
        return { animated };
    }
    function closeDisclosure(el, restore = false) {
        clearTimeout(closeTimers.get(el));
        el.open = false;
        if (restore) el.querySelector('summary').focus();
    }
    function initHeaderVisibility(header, details) {
        const position = () => Math.max(0, Math.min(scrollY, document.documentElement.scrollHeight - innerHeight));
        const hideDistance = 24, showDistance = 12;
        const hidden = 'data-ui-header-hidden';
        let edge = position(), frame = 0;
        function reveal() {
            edge = position();
            header.removeAttribute(hidden);
        }
        function update() {
            frame = 0;
            const y = position();
            if (reduced.matches || details.open || header.querySelector(':focus-visible') || y <= header.offsetHeight) {
                reveal();
                return;
            }
            // Track the directional extreme, not individual scroll-event deltas.
            // Small reversals around the same position must not toggle visibility.
            if (header.hasAttribute(hidden)) {
                edge = Math.max(edge, y);
                if (edge - y >= showDistance) reveal();
            } else {
                edge = Math.min(edge, y);
                if (y - edge >= hideDistance) {
                    header.setAttribute(hidden, '');
                    edge = y;
                }
            }
        }
        window.addEventListener('scroll', () => {
            if (!frame) frame = requestAnimationFrame(update);
        }, { passive: true });
        window.addEventListener('resize', reveal, { passive: true });
        window.addEventListener('pageshow', reveal);
        header.addEventListener('focusin', reveal);
        details.addEventListener('toggle', reveal);
        reduced.addEventListener('change', reveal);
    }
    function initHeader(header) {
        const details = header.querySelector('[data-ui-header-menu]');
        const controls = header.querySelector('.ui-header__controls');
        const host = header.querySelector('[data-ui-header-player]');
        controls.hidden = false;
        header.setAttribute('data-ui-enhanced','');
        controls.querySelector('[data-ui-language-control]').addEventListener('click', () => UI.i18n.set(UI.i18n.current() === 'en' ? 'pt-BR' : 'en'));
        controls.querySelector('[data-ui-theme-control]').addEventListener('click', () => UI.theme.set(UI.theme.current() === 'dark' ? 'light' : 'dark'));
        const panel = details.querySelector('.ui-dropdown__panel');
        let returnScroll = null, frame = 0;
        function measure() {
            frame = 0;
            const wasFlow = details.dataset.uiMenuMode === 'flow';
            // Measure the closed shell with the panel out of flow.
            details.dataset.uiMenuMode = 'normal';
            const offset = header.offsetHeight;
            const root = document.documentElement;
            const value = `${offset}px`;
            if (root.style.getPropertyValue('--ui-sticky-offset') !== value) root.style.setProperty('--ui-sticky-offset',value);
            if (!details.open) return;
            const available = Math.max(0, innerHeight - offset);
            if (panel.offsetHeight > available && innerWidth >= 540 && panel.querySelector('.ui-header__links')) {
                details.dataset.uiMenuMode = 'columns';
            }
            if (panel.offsetHeight > available) {
                details.dataset.uiMenuMode = 'flow';
                if (!wasFlow) {
                    returnScroll = scrollY;
                    header.scrollIntoView({block:'start',behavior:'instant'});
                }
            } else if (wasFlow && returnScroll !== null) {
                window.scrollTo({top:returnScroll,behavior:'instant'});
                returnScroll = null;
            }
        }
        const scheduleMeasure = () => { if (!frame) frame = requestAnimationFrame(measure); };
        window.addEventListener('resize',scheduleMeasure,{passive:true});
        document.addEventListener('ui:languagechange',scheduleMeasure);
        document.fonts?.ready.then(scheduleMeasure);
        if ('ResizeObserver' in window) {
            const geometry = new ResizeObserver(scheduleMeasure);
            for (const el of header.querySelectorAll('.ui-header__logo,.ui-header__controls,.ui-header__back')) geometry.observe(el);
        }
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
            if (!animate || reduced.matches || Math.abs(player.currentFrame-end)<1 || !UI.assets.setInteractiveSpeed(player, openedFrame)) {
                player.goToAndStop(end,true);
                return;
            }
            target = end;
            player.setDirection(end>player.currentFrame?1:-1);
            player.play();
        }
        function configureAnimation() {
            target = null;
            if (!hasAnimation || reduced.matches) { UI.assets.unmount(host); return; }
            UI.assets.mount(host,{id:'hamburger',onReady:player=>{
                player.addEventListener('enterFrame',()=>{
                    if (target===null || UI.assets.get(host)!==player) return;
                    if ((target===openedFrame && player.currentFrame>=target) || (target===0 && player.currentFrame<=target)) {
                        const end=target; target=null; player.goToAndStop(end,true);
                    }
                });
                synchronizeAnimation(false);
            }});
        }
        details.addEventListener('click',event=>{
            if (event.target.closest('a[href^="#"]') && !event.button && !event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) returnScroll = null;
        });
        details.addEventListener('toggle',()=>{
            if (!details.open && returnScroll !== null) {
                const position = returnScroll;
                returnScroll = null;
                measure();
                window.scrollTo({top:position,behavior:'instant'});
            } else measure();
            synchronizeAnimation(true);
        });
        reduced.addEventListener('change',configureAnimation);
        configureAnimation();
        initHeaderVisibility(header, details);
    }
    function init() {
        document.querySelectorAll('[data-ui-header]').forEach(initHeader);
        initChecks();
        reduced.addEventListener('change', () => { for (const item of document.querySelectorAll(`${option}:has([data-ui-check])`)) animateCheck(item,item.getAttribute('aria-pressed') === 'true',false); });
        for (const group of document.querySelectorAll(filter)) {
            const selected = [...group.querySelectorAll(option)].find(el => el.getAttribute('aria-pressed') === 'true');
            if(group.hasAttribute('data-ui-multiple')) select(group,[...group.querySelectorAll(option)].filter(el=>el.closest(filter)===group && el.getAttribute('aria-pressed')==='true').map(el=>el.dataset.uiFilterValue),false);
            else if (selected) select(group, selected.dataset.uiFilterValue, false);
        }
        document.addEventListener('toggle', event => {
            const el = event.target;
            if (!(el instanceof HTMLDetailsElement) || !el.matches(dropdown)) return;
            if (!el.open) {
                clearTimeout(closeTimers.get(el));
                return;
            }
            for (const other of document.querySelectorAll(`${dropdown}[open]`)) {
                if (other !== el) closeDisclosure(other);
            }
        }, true);
        document.addEventListener('click', event => {
            const target = event.target.closest('a, button, summary');
            for (const el of document.querySelectorAll(`${dropdown}[open]`)) {
                if (!el.contains(event.target)) closeDisclosure(el);
            }
            if (!target) return;
            const group = target.closest(filter);
            if (group && target.matches(option)) {
                const value=target.dataset.uiFilterValue, multiple=group.hasAttribute('data-ui-multiple');
                const values=multiple?JSON.parse(group.dataset.uiValue||'[]'):null;
                const result=select(group,multiple?(values.includes(value)?values.filter(v=>v!==value):[...values,value]):value);
                if (group.matches(dropdown) && !multiple) {
                    clearTimeout(closeTimers.get(group));
                    // Keep the existing brief single-select feedback window independent of full Lottie travel.
                    if (result?.animated) {
                        closeTimers.set(group, setTimeout(() => closeDisclosure(group, true), 460));
                    } else closeDisclosure(group, true);
                }
            } else if (target.matches('a') && target.closest(dropdown)) {
                closeDisclosure(target.closest(dropdown), true);
            }
        });
        document.addEventListener('keydown', event => {
            if (event.key !== 'Escape') return;
            const el = event.target.closest(`${dropdown}[open]`);
            if (el) { event.preventDefault(); closeDisclosure(el, true); }
        });
        // A responsive disclosure may be a permanent list at wider widths.
        for (const root of document.querySelectorAll('[data-ui-responsive-disclosure]')) {
            const menu = root.querySelector(':scope > details');
            if (!menu) continue;
            const media = matchMedia(root.dataset.uiResponsiveDisclosure);
            const sync = () => {
                menu.open = !media.matches;
                menu.toggleAttribute('data-ui-dropdown', media.matches);
            };
            media.addEventListener('change', sync);
            sync();
        }
        for (const root of document.querySelectorAll('[data-ui-scroll-root]')) {
            root.addEventListener('click', event => {
                const link = event.target.closest('a[href="#top"]');
                if (!link || event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
                root.scrollTo({top: 0});
            });
        }
        const groups = [...document.querySelectorAll('[data-ui-scroll-nav]')].map(root => {
            const items = [...root.querySelectorAll('a[href^="#"]')].flatMap(link => {
                let section;
                try { section = document.getElementById(decodeURIComponent(link.hash.slice(1))); }
                catch { return []; }
                return section ? [{ link, section }] : [];
            });
            const targets = new Set(items.map(({section}) => section.closest('[data-ui-scroll-root]')));
            return { root, items, scrollRoot: targets.size === 1 ? [...targets][0] : null };
        }).filter(group => group.items.length);
        if (!groups.length) return;
        let frame = 0, locked = null, timer = 0;
        const neutralAreas = [...document.querySelectorAll('[data-ui-footer], [data-ui-nav-neutral]')];
        const header = document.querySelector('[data-ui-header]');
        const usableOffset = () => Math.min(innerHeight, Math.max(0, parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--ui-sticky-offset')) || 0));
        function visibleHeight(rect, offset) {
            return Math.max(0, Math.min(rect.bottom, innerHeight) - Math.max(rect.top, offset));
        }
        function neutralDominates(offset, rectangle) {
            const usable = innerHeight - offset;
            return usable > 0 && neutralAreas.some(area => visibleHeight(rectangle(area), offset) > usable / 2);
        }
        function rectangles() {
            const measured = new Map();
            return area => {
                if (!measured.has(area)) measured.set(area, area.getBoundingClientRect());
                return measured.get(area);
            };
        }
        function orderedItems(items, rectangle) {
            return items.map(item => ({item, top: rectangle(item.section).top})).sort((a,b) => a.top - b.top);
        }
        function activate(group, item) {
            for (const entry of group.items) {
                if (entry === item) {
                    entry.link.setAttribute('aria-current', 'location');
                    entry.link.removeAttribute('data-ui-departed');
                } else {
                    if (!group.root.closest('[data-ui-header]') && entry.link.hasAttribute('aria-current') && entry.link.matches(':hover')) {
                        entry.link.setAttribute('data-ui-departed', '');
                    }
                    entry.link.removeAttribute('aria-current');
                }
            }
        }
        function update() {
            frame = 0;
            const bottom = Math.ceil(window.scrollY + window.innerHeight) >= document.documentElement.scrollHeight - 2;
            const top = usableOffset();
            const neutralRectangle = rectangles();
            const neutralActive = neutralDominates(top, neutralRectangle);
            const transitionVisible = neutralAreas.some(area => area.hasAttribute('data-ui-nav-neutral') && visibleHeight(neutralRectangle(area), top) > 0);
            for (const group of groups) {
                // Keep measurements local to one group, before activate writes attributes.
                const rectangle = rectangles();
                if (group.scrollRoot) {
                    const viewport = rectangle(group.scrollRoot);
                    const footer = neutralAreas.find(area => group.scrollRoot.contains(area) && visibleHeight(rectangle(area), viewport.top) > viewport.height / 2);
                    if (footer) { activate(group, null); continue; }
                    const match = locked && group.items.find(entry => entry.section === locked);
                    const offset = parseFloat(getComputedStyle(group.items[0].section).scrollMarginTop) || 0;
                    const sorted = orderedItems(group.items, rectangle);
                    activate(group, match || (sorted.filter(entry => entry.top <= viewport.top + offset + 2).at(-1) || sorted[0]).item);
                    continue;
                }
                if (neutralActive) { activate(group, null); continue; }
                if (locked) {
                    const match = group.items.find(entry => entry.section === locked);
                    if (match) { activate(group, match); continue; }
                }
                if (transitionVisible) {
                    const dominant = group.items.find(entry => visibleHeight(rectangle(entry.section), top) > (innerHeight - top) / 2);
                    activate(group, dominant || null); continue;
                }
                const offset = Math.max(group.root.closest('[data-ui-header]') ? top : 0, parseFloat(getComputedStyle(group.items[0].section).scrollMarginTop) || 0);
                const sorted = orderedItems(group.items, rectangle);
                const entry = bottom && document.documentElement.scrollHeight > innerHeight ? sorted.at(-1) :
                    sorted.filter(entry => entry.top <= offset + 2).at(-1) || sorted[0];
                activate(group, entry.item);
            }
        }
        const schedule = () => { if (!frame) frame = requestAnimationFrame(update); };
        const unlock = () => { locked = null; clearTimeout(timer); schedule(); };
        for (const group of groups) for (const item of group.items) {
            item.link.addEventListener('pointerleave', () => item.link.removeAttribute('data-ui-departed'));
            item.link.addEventListener('click', event => {
                if (event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
                locked = item.section;
                for (const g of groups) {
                    const match = g.items.find(entry => entry.section === locked);
                    if (match) activate(g, match);
                }
                clearTimeout(timer);
                timer = setTimeout(unlock, 1200);
            });
        }
        window.addEventListener('scroll', schedule, { passive: true });
        for (const root of new Set(groups.map(group => group.scrollRoot).filter(Boolean))) {
            root.addEventListener('scroll', schedule, { passive: true });
            root.addEventListener('scrollend', unlock);
        }
        window.addEventListener('resize', schedule);
        document.addEventListener('ui:languagechange', schedule);
        document.addEventListener('ui:themechange', schedule);
        // Section heights can change without a window resize (fonts, images, filtering).
        if ('ResizeObserver' in window) {
            const geometry = new ResizeObserver(schedule);
            geometry.observe(document.body);
            for (const area of neutralAreas) geometry.observe(area);
            if (header) geometry.observe(header);
            for (const group of groups) for (const item of group.items) geometry.observe(item.section);
        }
        window.addEventListener('scrollend', unlock);
        window.addEventListener('wheel', unlock, { passive: true });
        window.addEventListener('touchstart', unlock, { passive: true });
        window.addEventListener('keydown', event => {
            if (['ArrowUp', 'ArrowDown', 'PageUp', 'PageDown', 'Home', 'End', ' '].includes(event.key)) unlock();
        });
        window.addEventListener('hashchange', schedule);
        update();
    }
    function localizedLinks() {
        const attribute = UI.i18n.current() === 'pt-BR' ? 'data-ui-href-pt-br' : 'data-ui-href-en';
        document.querySelectorAll('a[data-ui-href-en][data-ui-href-pt-br]').forEach(link => {
            const href = link.getAttribute(attribute);
            // Reject ambiguous syntax before parsing. Only explicit HTTPS or same-origin paths are supported.
            if (!href || /[\s\x00-\x1f\x7f\\]/.test(href) || href.startsWith('//')) return;
            const external = href.startsWith('https://');
            if (!external && /^[a-z][a-z0-9+.-]*:/i.test(href)) return;
            let target;
            try { target = new URL(href, document.baseURI); } catch { return; }
            if (target.username || target.password) return;
            if (external ? target.protocol !== 'https:' :
                !['http:', 'https:'].includes(target.protocol) || target.origin !== window.location.origin) return;
            link.href = target.href;
            if (external) { link.target = '_blank'; link.rel = 'noopener noreferrer'; }
            else { link.removeAttribute('target'); link.removeAttribute('rel'); }
        });
    }
    document.addEventListener('ui:languagechange', localizedLinks);
    if (UI.i18n.isReady()) localizedLinks();
    window.UI ??= {};
    window.UI.navigation = Object.freeze({ select });
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init, { once: true });
    else init();
})();

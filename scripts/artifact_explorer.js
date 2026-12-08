/*
 * Responsibility: Manage file list filtering and preview selection without retrieving or executing artifact content.
 * Boundaries: Localization bindings, search matching and animation remain canonical services.
 */
(() => {
    'use strict';
    function init(root) {
        const items=[...root.querySelectorAll('[data-ui-artifact-item]')];
        const panels=[...root.querySelectorAll('[data-ui-artifact-preview]')];
        const links=items.map(item=>item.querySelector('[data-ui-artifact-select]'));
        const control=root.querySelector('[data-ui-search-control]');
        const empty=root.querySelector('[data-ui-artifact-empty]');
        const groups=[...root.querySelectorAll('[data-ui-artifact-filter]')];
        const remembered=new Map();
        const previews=root.querySelector('.ui-artifact-previews');
        let selected=-1, query='';
        function value(name) {
            const group=groups.find(group=>group.dataset.uiFilter===name);
            return group?.dataset.uiValue || group?.querySelector('[aria-pressed="true"]')?.dataset.uiFilterValue || 'all';
        }
        function select(index) {
            selected=index;
            previews.hidden=index<0;
            links.forEach((link,i)=>{ if(i===selected) link.setAttribute('aria-current','true');else link.removeAttribute('aria-current'); });
            panels.forEach((panel,i)=>panel.hidden=i!==selected);
        }
        function filter() {
            const type=value('artifact-type'), category=value('artifact-category');
            items.forEach(item=>item.hidden=!(
                (type==='all'||item.dataset.uiArtifactType===type) &&
                (category==='all'||item.dataset.uiArtifactCategory===category) &&
                UI.disclosure.matches(item.dataset.search,query)
            ));
            const visible=items.map((item,index)=>item.hidden?-1:index).filter(index=>index>=0);
            empty.hidden=visible.length>0;
            const preferred=remembered.get(type);
            select(visible.includes(preferred)?preferred:visible.includes(selected)?selected:(visible[0]??-1));
        }
        links.forEach((link,i)=>link.addEventListener('click',event=>{
            if(event.button!==0||event.ctrlKey||event.metaKey||event.shiftKey||event.altKey) return;
            event.preventDefault();
            // Only explicit choices replace the preference for the active type.
            remembered.set(value('artifact-type'),i);
            select(i);
        }));
        control.addEventListener('ui:searchchange',event=>{query=event.detail.query;filter();});
        root.addEventListener('ui:filterchange',event=>{if(groups.includes(event.target)) filter();});
        groups.forEach(group=>group.hidden=false);
        root.querySelectorAll('[data-ui-artifact-image]').forEach(image=>{
            const failure=()=>{ image.hidden=true; image.parentElement.querySelector('[data-ui-image-error]').hidden=false; };
            image.addEventListener('error',failure); if(image.complete&&!image.naturalWidth) failure();
        });
        filter();
        // Static bilingual search metadata and global DOM bindings preserve selection, query and disclosure state.
    }
    const start=()=>document.querySelectorAll('[data-ui-artifact-explorer]').forEach(init);
    if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',start,{once:true});else start();
})();

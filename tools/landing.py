"""Responsibility: Project canonical institutional content, validated catalog records and prepared project evidence into landing component inputs.
Boundaries: No preference state, analytical execution, URL discovery, generic build orchestration or deployment.
"""
from pathlib import Path
from validation import fields, localized, require
from routing import relative_href
from badge_catalog import active_entry
from presentation import inert_json, dictionaries, register_message
from institutional import institutional_data, institutional_media_paths
from markupsafe import Markup

ROOT = Path(__file__).resolve().parents[1]


def landing_data(plan):
    """Select and validate the canonical institutional content."""
    if 'landing_content' not in plan:
        return None
    require(plan['landing_content'] is True, 'Invalid institutional landing selection')
    data = institutional_data(ROOT)
    institutional_media_paths(ROOT, data)
    return data


def landing_context(data, base, local, brand, report_routes, records, catalog, evidence, *, collections, domains, shared_messages=None):
    if data is None:
        return {}
    media = {key: base + path for key, path in data['media'].items()}
    def ref(key,value):
        key='content.landing.'+key
        register_message(local, key, value, collision='Duplicate landing translation')
        return {'key':key,'text':value['en']}
    copy={key:ref(key,value) for key,value in data['copy'].items()}
    # Keep the institutional signature authoritative; the Hero selects its
    # first two disciplines and the first rotating specialty from it.
    shared_copy=dictionaries() if shared_messages is None else shared_messages
    signature = {lang: shared_copy[lang].get('shared.brand.tagline') for lang in local}
    localized(signature, 'institutional signature')
    segments = {lang: value.split(' · ') for lang, value in signature.items()}
    require(all(len(parts) >= 3 and all(part.strip() for part in parts[:3]) for parts in segments.values()), 'Invalid institutional signature segments')
    for i,key in enumerate(('one','two','specialty.0')):
        values={lang:segments[lang][i].lower() for lang in local}
        copy['hero.'+key]=ref('signature.'+key,values)
    hero_specialties=[copy['hero.specialty.'+str(i)] for i in range(5)]
    collection_labels = {item['id']: ref('collection.' + item['id'] + '.label', item['label']) for item in collections}
    filters = [{'value': item['id'], 'label': ref('collection.' + item['id'] + '.filter_label', item['filter_label'])} for item in collections]
    projects=[]; selected=[]; areas={}; topic_labels={}
    explore=ref('catalog.explore',{'en':'Explore Project','pt-BR':'Explorar Projeto'})
    copy['marquee.ring']=ref('marquee.ring',{'en':'GET IN TOUCH ✳ GET IN TOUCH ✳ ','pt-BR':'ENTRE EM CONTATO ✳ ENTRE EM CONTATO ✳ '})
    for index,record in enumerate(records):
        project_id=record['id']; prefix=f'project.{project_id}'; kind=record['collection_id']
        editorial=record.get('landing_card',{'title':record['name'],'subtitle':record['description']})
        title=ref(prefix+'.title',editorial['title']); subtitle=ref(prefix+'.subtitle',editorial['subtitle'])
        desc=ref(prefix+'.description',record['description']); search_title=ref(prefix+'.search_title',record['name']); topic_refs=[]
        for topic in record['topics']:
            if topic['id'] not in topic_labels:
                topic_labels[topic['id']]=ref('topic.'+topic['id'],topic['label'])
            topic_refs.append(topic_labels[topic['id']])
        domain_refs=[]
        for domain in record['domains']:
            if domain['id'] not in areas:
                areas[domain['id']]=ref('domain.'+domain['id'],domain['label'])
            domain_refs.append(areas[domain['id']])
        badges=[]
        for ident in record['technologies']:
            entry=active_entry(ident,catalog); label=entry['label']
            badges.append({'label':label})
        report=relative_href('index.html', report_routes[project_id])
        links=[{'label':explore,'href':report,'primary':True}]
        p={'title':title,'subtitle':subtitle,'description':desc,'search_title':search_title,'collection':kind,'collection_label':collection_labels[kind],'areas':[domain['id'] for domain in record['domains']],'domains':domain_refs,'topics':topic_refs,'badges':badges,'links':links,'href':report}
        projects.append(p)
        if record['featured_order'] is not None:
            entry=record.get('showcase')
            require(entry is not None and project_id in evidence,'Featured record requires declared project evidence: '+project_id)
            inputs=evidence[project_id]
            inputs.merge(local)
            messages=dictionaries(local, shared=shared_copy)
            def message(key):
                return inputs.project_message(messages,key)
            # Share the same metadata-derived title hierarchy with reports.
            display_title, display_subtitle = (record['title'], record['subtitle'])
            title = ref(prefix+'.feature.title', display_title)
            subtitle = ref(prefix+'.feature.subtitle', display_subtitle) if display_subtitle else None
            frames=[]; metrics=[]; chart_ids=set()
            require(isinstance(entry['frames'],list) and entry['frames'], 'Featured project needs evidence frames')
            require(isinstance(entry['metrics'],list) and entry['metrics'], 'Featured project needs metrics')
            for i,frame in enumerate(entry['frames']):
                fields(frame,{'chart','caption'},'showcase frame')
                ident=frame['chart']
                require(isinstance(ident,str) and ident not in chart_ids,'Duplicate or invalid showcase chart')
                chart_ids.add(ident)
                frames.append({'chart':inputs.chart(ident,local,mount=f'selected-{index}-{i}',messages=messages), 'caption':message(frame['caption'])})
            metric_refs={}
            for m in entry['metrics']:
                key=m['metric']
                if key not in metric_refs:
                    metric_refs[key]=ref(f"{prefix}.metric_value.{key.removeprefix(inputs.prefix)}",inputs.metric_value(key))
                metrics.append({'label':message(m['label']),'value':metric_refs[key]})
            selected.append((record['featured_order'], {**p,'title':title,'subtitle':subtitle,'frames':frames,'metrics':metrics}))
    selected = [project for _, project in sorted(selected, key=lambda entry: entry[0])]
    panels=[]
    for i,panel in enumerate(data['about']):
        required={'label','eyebrow','title','body','detail'}
        optional={'link','background','credentials'}
        require(isinstance(panel,dict) and required<=set(panel)<=required|optional,'Invalid about panel')
        require(isinstance(panel['body'],list) and len(panel['body'])>0,'Invalid about paragraphs')
        prefix=f'about.{i}'
        item={k:ref(f'{prefix}.{k}',panel[k]) for k in ('label','eyebrow','title','detail')}
        item['body']=[ref(f'{prefix}.body.{j}',paragraph) for j,paragraph in enumerate(panel['body'])]
        if 'link' in panel:
            item['link']=ref(f'{prefix}.link',panel['link'])
        if 'background' in panel:
            require(panel['background'] in {'about_journey','about_approach','about_knowledge'},'Invalid About background')
            item['background']=media[panel['background']]
        if 'credentials' in panel:
            require('background' not in panel and isinstance(panel['credentials'],list) and len(panel['credentials'])==2,'Invalid academic credentials')
            item['credentials']=[]
            for j,credential in enumerate(panel['credentials']):
                fields(credential,{'eyebrow','degree','institution','year','crest_light','crest_dark'},'Academic credential')
                require(type(credential['year']) is int and 1900<=credential['year']<=2100,'Invalid credential year')
                require(credential['crest_light'] in {'ufv_crest','puc_crest_light'} and credential['crest_dark'] in {'ufv_crest','puc_crest_dark'},'Invalid credential crest')
                values={k:ref(f'{prefix}.credential.{j}.{k}',credential[k]) for k in ('eyebrow','degree','institution')}
                values.update(year=credential['year'],crest_light=media[credential['crest_light']],crest_dark=media[credential['crest_dark']])
                item['credentials'].append(values)
        panels.append(item)
    # Vector paths are inert geometric data; not code. Serialize using shared safe helper.
    outlines=data['outlines']
    labels = {value for key in ('cta.line1', 'cta.line2') for value in data['copy'][key].values()}
    require(isinstance(outlines, dict) and set(outlines) == labels, 'CTA outline labels must match localized copy')
    for label,shape in outlines.items():
        fields(shape,{'d','width','focus'},'CTA outline')
        require(isinstance(shape['d'],str) and all(isinstance(shape[k],(int,float)) and shape[k]>0 for k in ('width','focus')),'Invalid CTA geometry')
    return {'landing':{'copy':copy,'hero_specialties':hero_specialties,'projects':projects,'selected':selected,'collections':filters,'areas':[{'value':domain['id'],'label':areas[domain['id']]} for domain in domains if domain['id'] in areas],'about':panels,'media':media,'contact':data['contact'],'outlines':Markup(inert_json(outlines))}}

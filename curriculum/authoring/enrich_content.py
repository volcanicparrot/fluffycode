"""Enrich original courses with precise source-topic locators and authored reading provenance."""
import hashlib
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ORIGINAL_FOUNDATIONS={'kotlin','dart','haskell','scala','rust','ruby','erlang','elixir'}
TERMS={
1:('install','run','compil','variable','operator','basic type','getting started','get started'),
2:('condition','control','loop','iteration','recurs','comparison','boolean'),
3:('function','procedure','scope','parameter','return value','decomposition','methods'),
4:('array','list','map','slice','tuple','diction','vector','matri','hash','set'),
5:('class','object','interface','struct','enum','abstraction','pattern','protocol','algebraic','multiple dispatch'),
6:('file','input','output','import','export','error','exception','async','channel','json','i/o'),
7:('test','debug','exception','error','verification','reproducib','law'),
}
KIND_TERMS={
'markup':{1:('head','body','document','title','semantic'),2:('heading','text','list','link'),3:('image','alt','table','caption'),4:('form','input','label','field','validation'),5:('form','input','label'),6:('link','image','url','path'),7:('semantic','access','validation')},
'style':{1:('selector','cascad','inherit','specificity'),2:('box','width','height','overflow','siz'),3:('flex','grid','media','responsive'),4:('custom propert','variable','pseudo','focus','color'),5:('flex','grid','custom propert'),6:('focus','animation','transition','motion','pseudo'),7:('debug','contrast','access','responsive')},
'query':{1:('select','query','relation','table'),2:('group','aggregate','null','having'),3:('join','subquery','cte'),4:('constraint','key','insert','update','delete','transaction'),5:('normaliz','schema','constraint','key'),6:('transaction','rollback','commit'),7:('transaction','constraint','query')},
'hardware-description':{1:('combinational','verilog'),2:('arithmetic','width','bit'),3:('combinational','verilog'),4:('sequential','register','clock'),5:('finite-state','state machine','fsm'),6:('sequential','timing','simulation'),7:('timing','simulation','test')},
'assembly':{1:('register','instruction','assembly'),2:('label','branch','symbol'),3:('memory','data','load','address'),4:('procedure','stack','call'),5:('macro','data','register'),6:('procedure','stack','simulat'),7:('trace','simulat','assembly')},
}

def observed_readings(course,unit,sources):
    n=unit['order']
    if n==8: return [] # capstone is original, not misattributed to upstream
    terms=KIND_TERMS.get(course['language_kind'],{}).get(n,TERMS[n])
    readings=[]
    for sid in course['source_ids']:
        source=sources[sid]
        headings=source.get('headings',source.get('topic_coverage',[]))
        def topic_matches(heading,term):
            if term in ('set','map'):
                return re.search(r'\b'+re.escape(term)+r's?\b',heading.lower()) is not None
            return re.search(r'\b'+re.escape(term),heading.lower()) is not None
        matches=[h for h in headings if any(topic_matches(h,t) for t in terms)]
        # A header match is observed navigation evidence, not proof of complete body review.
        if matches:
            readings.append({'source_id':sid,'source_url':source['url'],'selector_type':'observed_heading_or_topic','selectors':matches[:8],'selector':'; '.join(matches[:8]),'media':'text_and_code_only','coverage':'observed_navigation_topics; body/runtime completeness remains as source record states'})
    # A verified whole interactive course route can serve as a reading index without claiming
    # the single inspected sample covered unrelated topics.
    if not readings:
        for sid in course['source_ids']:
            source=sources[sid]
            if source.get('source_index_url'):
                readings.append({'source_id':sid,'source_url':source['url'],'selector_type':'verified_course_index','selectors':[],'selector':f"Written curriculum index: locate {unit['title'].lower()}; one inspected sample does not establish complete topic coverage.",'media':'text_and_code_only','coverage':'source_index_only; original note/project provide course contract'})
                break
    return readings

def enrich(course,sources):
    path=ROOT/'foundations'/f"{course['id']}.md"
    authored=course['id'] in ORIGINAL_FOUNDATIONS and path.is_file()
    course['original_foundation']=None
    if authored:
        body=path.read_text(encoding='utf-8')
        anchors=[int(x) for x in re.findall(r'^## Milestone (\d+)\s*$',body,re.M)]
        if anchors!=list(range(1,9)):
            raise ValueError(f"{path.name}: require ordered Milestone1–8 teaching chapters")
        course['original_foundation']={'path':f"foundations/{course['id']}.md",'authorship':'original_fluffycode_teaching','sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'chapter_count':8,'content_status':'written_explanations_examples_exercises','runtime_verified':False}
        course['release_readiness']='editorial_and_runtime_review_required'
        course['source_coverage_note']='Provider source is supplemental only. Original written foundations now supply all eight milestone explanations, examples and exercises; provider coverage has not been upgraded or reattributed. Runtime and publication review remain separate.'
    for unit in course['milestones']:
        unit['lessons'][0]['reading_assignments']=observed_readings(course,unit,sources)
        for lesson in unit['lessons'][1:]: lesson['reading_assignments']=[]
        unit['original_reading']=None
        if authored:
            original=dict(course['original_foundation'])
            original['section']=f"milestone-{unit['order']}"
            original['media']='text_and_code_only'
            unit['original_reading']=original
            unit['lessons'][0]['original_reading']=original
            unit['source_mapping_status']='Original complete written chapter assigned; external headings are supplemental reading only.'
        elif unit['lessons'][0]['reading_assignments']:
            unit['source_mapping_status']='Assigned source headings/topics observed in inspected navigation; source-specific scope/legacy caveats still apply.'
        else:
            unit['source_mapping_status']='Original activity/teaching note; no matching external topic claimed. Consult broader source only as optional reference.'
    return course

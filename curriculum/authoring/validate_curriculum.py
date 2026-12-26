"""Validate content/data consistency, write provenance index and package material.
This does NOT run learner programs, upstream code, compilers, browsers or graders.
"""
import hashlib
import json
import re
import zipfile
from pathlib import Path
from urllib.parse import urlparse
from course_specs import PROFILES
from build_curriculum import language_id

ROOT=Path(__file__).resolve().parents[1]
WORKSPACE=ROOT.parent
checks=[]
def check(condition,label):
    checks.append({'check':label,'passed':bool(condition)})
def load(path): return json.loads(path.read_text(encoding='utf-8'))
def dump(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

catalog=load(ROOT/'data/catalog.json')
source_doc=load(ROOT/'data/sources.json')
sources=source_doc['sources']
byid={s['id']:s for s in sources}
algorithm_labs={lab['id']:lab for lab in load(ROOT/'data/algorithm-labs.json')['labs']}
courses=catalog['courses']
check(len(byid)==len(sources),'Source IDs unique')
check(len({c['id'] for c in courses})==len(courses),'Course IDs unique')
check(catalog['selection_model']=='independent_language_courses','Language choice, not career-track choice')
check(catalog['media_policy']=='no_video_audio_transcripts','No-video policy declared')
check(catalog['source_reuse_mode']=='link_only','Source reuse is link-only')
ids=set(); mcount=lcount=pcount=qcount=0
for c in courses:
    cp=ROOT/c['data_path']; gp=ROOT/c['guide_path']
    check(cp.exists() and gp.exists(),c['id']+': data and readable guide exist')
    d=load(cp)
    check(len(d.get('competency_map',[]))==8,c['id']+': competency map covers every milestone')
    check(len(d.get('syntax_reference',{}).get('constructs',[]))==3,c['id']+': original syntax reference has contextual examples')
    check(d.get('checker_support',{}).get('full_course_automated') is False,c['id']+': incomplete runtime coverage is explicit')
    check(len(d.get('portfolio_projects',[]))==3,c['id']+': three additional portfolio contracts')
    for project in d.get('portfolio_projects',[]):
        check(project['id'] not in ids,project['id']+': stable unique portfolio ID');ids.add(project['id'])
        check(sum(item['points'] for item in project['rubric'])==100,project['id']+': rubric totals100')
        check(len(project['acceptance_cases'])>=2,project['id']+': at least normal and boundary fixture')
    check(d['id']==c['id'],c['id']+': catalog/data identity matches')
    check(d['runtime_verified'] is False,c['id']+': no false runtime verification claim')
    check(len(d['milestones'])==8,c['id']+': eight ordered milestones')
    check(len(d['milestones'])==c['milestone_count'],c['id']+': milestone count matches catalog')
    check(all(s in byid and byid[s].get('eligible') for s in d['source_ids']),c['id']+': only eligible sources assigned')
    check(any(c['id'] in [language_id(x) for x in byid[s]['languages']] for s in d['source_ids']),c['id']+': actual language-source evidence exists')
    supp=all(byid[s].get('topical_scope')=='supplemental' for s in d['source_ids'])
    check((d['coverage_tier']=='supplemental_only')==supp,c['id']+': source-depth label accurate')
    original=d.get('original_foundation')
    if supp:
        expected_readiness='editorial_and_runtime_review_required' if original else 'foundation_expansion_required'
        check(d['release_readiness']==expected_readiness,c['id']+': readiness reflects original material without upgrading provider')
    if original:
        fp=ROOT/original['path']
        check(fp.is_file(),c['id']+': original foundation file exists')
        foundation_text=fp.read_text(encoding='utf-8')
        check(hashlib.sha256(fp.read_bytes()).hexdigest()==original['sha256'],c['id']+': original foundation hash matches')
        chapters=re.split(r'^## Milestone \d+\s*$',foundation_text,flags=re.M)[1:]
        chapter_numbers=[int(x) for x in re.findall(r'^## Milestone (\d+)\s*$',foundation_text,re.M)]
        check(chapter_numbers==list(range(1,9)),c['id']+': complete ordered original chapters1–8')
        check(len(foundation_text.split())>=1200,c['id']+': substantial original teaching, not one-line placeholders')
        for n,chapter in enumerate(chapters,1):
            check('```' in chapter,c['id']+f': original chapter{n} has code example')
            check('exercise' in chapter.lower(),c['id']+f': original chapter{n} has an explicit exercise')
            check('debug' in chapter.lower() or 'misconception' in chapter.lower(),c['id']+f': original chapter{n} has error/misconception guidance')
    for n,u in enumerate(d['milestones'],1):
        mcount+=1; pcount+=1
        check(u['order']==n,c['id']+f': milestone{n} order')
        if n==4 and d['language_kind'] in ('programming','shell'):
            lab=u.get('algorithm_lab',{})
            contract=algorithm_labs.get(lab.get('contract_id'),{})
            check(lab.get('required') is True and len(contract.get('cases',[]))>=6 and (ROOT/lab.get('guide_path','missing')).is_file(),u['id']+': required search tradeoff lab has boundary cases and a readable guide')
            check(lab.get('id') in d['competency_map'][n-1]['required_evidence'],u['id']+': search lab participates in competency evidence')
        expected=[] if n==1 else [f"{c['id']}-m{n-1:02d}"]
        check(u['prerequisite_milestone_ids']==expected,u['id']+': linear prerequisites valid')
        check(len(u['lessons'])==3,u['id']+': three session modes')
        check(len(u['checkpoint'])==5,u['id']+': five independent checkpoint tasks')
        check(sum(q['points'] for q in u['checkpoint'])==100,u['id']+': checkpoint totals100')
        check(sum(x['points'] for x in u['project']['rubric'])==100,u['id']+': project rubric totals100')
        check(len(u['project']['acceptance_cases'])>=1,u['id']+': project has observable acceptance cases')
        check((ROOT/u['project']['fixture_contract_path']).is_file(),u['id']+': shared fixture contract resolves')
        check(u['mastery_gate']['project_min_score']==80 and u['mastery_gate']['retrieval_min_percent']==80,u['id']+': mastery threshold consistent')
        check(u['mastery_gate']['grader_status']=='checker_core_requires_sandbox_adapter',u['id']+': checker core and deployment requirements explicit')
        check(len({l['practice']['kind'] for l in u['lessons']})==3,u['id']+': three distinct exercise modes')
        check('debug_fault' in u['lessons'][2],u['id']+': seeded debug contract is explicit')
        check(u['lessons'][2]['debug_fault'].get('expected')!=u['lessons'][2]['debug_fault'].get('mutant_result'),u['id']+': named mutant differs from correct result')
        if u['order']>=5:
            check('syntax for' not in u['lessons'][0]['objective'],u['id']+': later design objective is not mislabeled syntax')
        if original:
            check(u.get('original_reading',{}).get('section')==f'milestone-{n}',u['id']+': original chapter section matches milestone')
            check(u['lessons'][0].get('original_reading',{}).get('sha256')==original['sha256'],u['id']+': lesson retains original reading hash')
        for nodeid in [u['id'],u['project']['id']]+[q['id'] for q in u['checkpoint']]+[l['id'] for l in u['lessons']]:
            check(nodeid not in ids,nodeid+': globally unique stable ID'); ids.add(nodeid)
        qcount+=len(u['checkpoint'])
        for j,l in enumerate(u['lessons'],1):
            lcount+=1
            check(l['order']==j,l['id']+': lesson order')
            check(bool(l['objective'] and l['instruction'] and l['practice']['prompt']),l['id']+': instruction/objective/practice nonempty')
            check(bool(l['practice']['cases']),l['id']+': practice has oracle cases')
            check(all('expected' in x for x in l['practice']['cases']),l['id']+': each practice case has expected result')
            for r in l['reading_assignments']:
                check(r['source_id'] in byid and byid[r['source_id']].get('eligible'),l['id']+': reading source exists and is eligible')
                check(r['media']=='text_and_code_only',l['id']+': no video reading assigned')
                if r['selector_type']=='observed_heading_or_topic':
                    s=byid[r['source_id']]
                    known=s.get('headings',s.get('topic_coverage',[]))
                    check(bool(r['selectors']) and all(h in known for h in r['selectors']),l['id']+': assigned headings observed in source')
                else:
                    check(r['selector_type']=='verified_course_index' and bool(byid[r['source_id']].get('source_index_url')),l['id']+': index-only assignment explicitly supported')
    check(c['lesson_count']==sum(len(u['lessons']) for u in d['milestones']),c['id']+': session count matches catalog')
    check(c['project_count']==len(d['milestones']),c['id']+': project count matches catalog')
for s in sources:
    check(s['reuse_mode']=='link_only' and s['content_copied'] is False,s['id']+': no source content redistribution')
    check(urlparse(s['url']).scheme=='https',s['id']+': HTTPS source URL')
    if s.get('eligible'):
        check(bool(s.get('non_video_evidence')),s['id']+': non-video evidence recorded')
        check(not any(x in s['url'].lower() for x in ('youtube.com','youtu.be','/video-','/video_')),s['id']+': primary resource is not a video URL')
gaps=load(ROOT/'data/inventory-gaps.json')
check(not gaps['unmapped_verified_languages'],'Every verified eligible catalog language has an authored profile')
check(gaps['global_inventory_exhaustive'] is False,'Historical inventory incompleteness disclosed')
# Concrete corrections verified during human/agent review.
sql=load(ROOT/'data/courses/sql.json')
check('transfer' in sql['milestones'][5]['project']['title'].lower(),'SQL transaction project is transfer, not unsupported overlap claim')
check('total600' in json.dumps(sql['milestones'][5]['project']['acceptance_cases']),'SQL transfer oracle checks conservation')
sql_fault=sql['milestones'][5]['lessons'][2]['debug_fault']
check('zero rows' in sql_fault['mutation'] and 'No SQL statement raises an ERROR' in sql_fault['mutation'],'SQL rollback mutant distinguishes zero-row update from statement ERROR')
solidity=load(ROOT/'data/courses/solidity.json')
solidity_functions=solidity['milestones'][2]
check(solidity_functions['project']['title']=='Signed fixed-point temperature toolkit','Solidity required functions project uses a native fixed-point contract')
check('hundredths' in solidity_functions['lessons'][1]['practice']['prompt'] or 'scaled-integer' in solidity_functions['lessons'][1]['practice']['prompt'],'Solidity implementation practice explains units')
check(all('absolute_tolerance' not in case for case in solidity_functions['project']['acceptance_cases']),'Solidity fixtures use exact integer results')
beta=load(ROOT/'data/courses/beta-assembly.json')
check('sum30,count5' in json.dumps(beta['milestones'][7]['project']['acceptance_cases']),'Beta five-word capstone has five-word oracle')
verilog=load(ROOT/'data/courses/verilog.json')
check('RED,GREEN,GREEN,YELLOW,RED,RED' in json.dumps(verilog['milestones'][7]['project']['acceptance_cases']),'Verilog timing oracle matches fixture contract')
python=load(ROOT/'data/courses/python.json')
check(len(python['milestones'][0]['project']['acceptance_cases'])==3,'First arithmetic milestone covers the three nonnegative literal fixtures')
for language in ('python','javascript'):
    course=load(ROOT/f'data/courses/{language}.json')
    for unit in course['milestones'][:4]:
        check(unit['project'].get('runner_contract',{}).get('protocol')=='json_function_v1',f'{language} {unit["id"]}: partial behavior runner is explicitly versioned')
        check(unit['project'].get('evaluation_status')=='partial_behavior_adapter; standalone_presentation_and_transfer_require_review',f'{language} {unit["id"]}: behavior does not silently award full project mastery')
# Materialize the known generated report destination before first-run link checks.
dump(ROOT/'validation/report.json',{'status':'running','scope':'Content checks in progress; final result written below.'})

eligible=[s for s in sources if s.get('eligible')]
index=['# Verified written/code source register\n','Link-only source metadata. No provider lesson bodies or code are reproduced. Headings/topic descriptions are navigation metadata and source-evidence summaries. Source download/runtime verification is explicitly limited. See [rights](<SOURCES-AND-RIGHTS.md>) and [coverage gaps](<data/inventory-gaps.json>).\n']
for s in eligible:
    index += [f"## {s['id']}\n",f"[{s['title']}]({s['url']}) — {s['provider']}\n",'**Attribution:** '+str(s.get('author',', '.join(s.get('instructors',[])) or 'See source page'))+'\n','**Languages:** '+', '.join(s['languages'])+'\n','**Observed non-video evidence:** '+s['non_video_evidence']+'\n','**Coverage:** '+s.get('topical_scope',s.get('level','course/section metadata'))+'\n']
    for url in s.get('material_urls',[]): index.append(f'- [Written/code material index]({url})\n')
    if s.get('sample_challenge_url'): index.append(f"- [Inspected sample written challenge]({s['sample_challenge_url']}) — sample proves mechanism, not entire v9 coverage.\n")
    topics=s.get('headings',s.get('topic_coverage',[]))
    index.append('**Observed topics:** '+ '; '.join(topics)+'\n')
    if s.get('cautions'): index.append('**Cautions:** '+ ' '.join(s['cautions'])+'\n')
    if s.get('verification_status'): index.append('**Verification limits:** '+s['verification_status']+'\n')
(ROOT/'SOURCE-REGISTER.md').write_text('\n'.join(index),encoding='utf-8')

# Portable course schema; structural validator above deliberately documents its own checks.
schema={'$schema':'https://json-schema.org/draft/2020-12/schema','title':'FluffyCode course content v1','type':'object','required':['schema_version','id','title','language_kind','toolchain_target','preparation','source_ids','coverage_tier','release_readiness','runtime_verified','milestones','completion_policy'],'properties':{'schema_version':{'const':'1.0.0'},'id':{'type':'string','pattern':'^[a-z][a-z0-9-]*$'},'title':{'type':'string','minLength':1},'language_kind':{'enum':['programming','markup','style','query','shell','assembly','hardware-description']},'source_ids':{'type':'array','minItems':1,'uniqueItems':True,'items':{'type':'string'}},'coverage_tier':{'enum':['supplemental_only','substantial_written_anchor']},'release_readiness':{'enum':['foundation_expansion_required','editorial_and_runtime_review_required']},'runtime_verified':{'const':False},'milestones':{'type':'array','minItems':8,'maxItems':8,'items':{'type':'object','required':['id','order','title','prerequisite_milestone_ids','lessons','checkpoint','project','mastery_gate'],'properties':{'order':{'type':'integer','minimum':1,'maximum':8},'lessons':{'type':'array','minItems':3,'maxItems':3,'items':{'type':'object','required':['id','order','title','mode','objective','instruction','reading_assignments','retrieval','practice','completion']}},'checkpoint':{'type':'array','minItems':5,'maxItems':5},'project':{'type':'object','required':['id','title','brief','fixture_contract_path','acceptance_cases','deliverables','critical_constraints','rubric','evaluation_status']}}}}}}
schema['required'].append('original_foundation')
schema['properties']['original_foundation']={'anyOf':[{'type':'null'},{'type':'object','required':['path','authorship','sha256','chapter_count','content_status','runtime_verified'],'properties':{'path':{'type':'string'},'authorship':{'const':'original_fluffycode_teaching'},'sha256':{'type':'string','pattern':'^[0-9a-f]{64}$'},'chapter_count':{'const':8},'runtime_verified':{'const':False}}}]}
schema['required'] += ['competency_map','syntax_reference','checker_support','portfolio_projects']
schema['properties'].update({'competency_map':{'type':'array','minItems':8,'maxItems':8},'syntax_reference':{'type':'object','required':['constructs','explanation','scope','runtime_verified']},'checker_support':{'type':'object','required':['syntax','behavior','full_course_automated']},'portfolio_projects':{'type':'array','minItems':3,'maxItems':3}})
dump(ROOT/'data/course.schema.json',schema)
# Local Markdown destinations, not remote link health, are checked after generation.
for p in ROOT.rglob('*.md'):
    body=p.read_text(encoding='utf-8')
    for match in re.finditer(r'\]\(<([^>]+)>\)',body):
        dest=match.group(1).split('#')[0]
        if dest and not urlparse(dest).scheme:
            check((p.parent/dest).exists(),str(p.relative_to(ROOT))+': local link '+dest)
failures=[x for x in checks if not x['passed']]
report={'status':'pass' if not failures else 'fail','checks_run':len(checks),'checks_passed':len(checks)-len(failures),'failure_count':len(failures),'failures':failures,'counts':{'courses':len(courses),'milestones':mcount,'projects':pcount,'guided_sessions':lcount,'checkpoint_questions':qcount,'eligible_sources':len(eligible),'source_records_including_ineligible':len(sources),'supplemental_only_courses':sum(c['coverage_tier']=='supplemental_only' for c in courses),'original_foundation_courses':sum(bool(c.get('original_foundation')) for c in courses),'original_foundation_chapters':sum(c.get('original_foundation',{}).get('chapter_count',0) if c.get('original_foundation') else 0 for c in courses),'foundation_material_missing':gaps['foundation_material_missing']},'scope':'Structural/content consistency and local link checks; not executable learner grading, formal exhaustive JSON Schema execution or runtime/browser/compiler/source-download validation.','content_pack_complete':not failures and not gaps['foundation_material_missing'] and not gaps['unmapped_verified_languages'],'global_language_inventory_exhaustive':False,'release_ready':False,'review_corrections':['Supplemental-only choices visibly flagged','Early arithmetic has no untaught rejection requirement','SQL transfer cases exercise conservation and rollback','Beta capstone five-word fixture matches brief','Verilog exact clock sequence matches shared fixture','Per-project shared fixture links added'],'remaining_gaps':gaps['remaining_release_work']}
dump(ROOT/'validation/report.json',report)
if failures:
    print(json.dumps(failures,indent=2)); raise SystemExit(1)
files=sorted(p for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name!='manifest.json')
manifest={'schema_version':'1.0.0','root':'curriculum','entries':[{'path':p.relative_to(ROOT).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files],'excluded':['__pycache__','manifest self-hash','external source content and videos']}
dump(ROOT/'validation/manifest.json',manifest)
archive=WORKSPACE/'fluffycode-learning-materials.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in files+[ROOT/'validation/manifest.json']:
        z.write(p,'curriculum/'+p.relative_to(ROOT).as_posix())
    z.write(WORKSPACE/'LICENSE','LICENSE')
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert all(not x.startswith('/') and '..' not in Path(x).parts for x in z.namelist())
print(f'PASS {len(checks)} structural/content checks; {len(courses)} courses, {mcount} projects, {lcount} sessions, {qcount} checkpoint tasks, {len(eligible)} eligible sources.')
print(f'Archive: {archive.name} ({archive.stat().st_size} bytes); no app or external course content bundled.')

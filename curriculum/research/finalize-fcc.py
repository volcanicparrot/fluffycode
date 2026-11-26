import urllib.request,json,re
from lxml import html
from pathlib import Path
P=Path('curriculum/research/fcc-discovery.json')
data=json.loads(P.read_text(encoding='utf-8'))
req=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'CurriculumResearch/1.0'}),timeout=25).read()
for language,slug in [('java','the-java-handbook'),('cpp','the-c-plus-plus-programming-language'),('javascript','the-complete-javascript-handbook-f26b2c71719c'),('css','the-css-handbook-a-handy-guide-to-css-for-developers-b56695917d11')]:
 url='https://www.freecodecamp.org/news/'+slug+'/'
 try:
  tree=html.fromstring(req(url)); article=tree.xpath('//article')[0]; h=article.xpath('.//h1')[0]
  a=article.xpath('.//a[contains(@href,"/author/")]')
  headings=[' '.join(t.itertext()).strip() for t in article.xpath('.//h2|.//h3')]
  row={'id':'fcc-'+language+'-'+slug,'languages':[language],'title':h.text_content().strip(),'url':url,'author':a[0].text_content().strip() if a else None,'headings':headings[:90],'status':'verified','code_blocks':len(article.xpath('.//pre')),'prose_characters':sum(len(p.text_content()) for p in article.xpath('.//p')),'non_video_evidence':'HTTP200; inspected written article headings, prose, and code blocks; no video resource included.','verified_date':'2026-11-24','eligible':True,'topical_scope':'full-language-foundation'}
  if row['code_blocks']<3:row.update(eligible=False,topical_scope='supplemental',status='limited-written-depth-review')
 except Exception as e:row={'id':'fcc-'+language+'-'+slug,'languages':[language],'url':url,'status':'retrieval-failed','error':str(e),'eligible':False,'topical_scope':'unknown'}
 data['resources'].append(row); print(language,row['status'],row.get('title'),flush=True)
 P.write_text(json.dumps(data,indent=2),encoding='utf-8')
blocks=[('html','basic-html-and-html5','Responsive Web Design: HTML','responsive-web-design-v9'),('css','basic-css','Responsive Web Design: CSS','responsive-web-design-v9'),('javascript','basic-javascript','JavaScript interactive curriculum','javascript-v9'),('sql','lecture-working-with-sql','Relational Databases: SQL','relational-databases-v9'),('bash','lecture-understanding-bash-scripting','Relational Databases: Bash','relational-databases-v9')]
for lang,block,title,route in blocks:
 index='https://api.github.com/repos/freeCodeCamp/freeCodeCamp/contents/curriculum/challenges/english/blocks/'+block+'?ref=main'
 try:
  files=json.loads(req(index)); selected=next(f for f in files if f['name'].endswith('.md'))
  md=req(selected['download_url']).decode('utf-8')
  inspected_title=re.search(r'^title:\s*(.+)$',md,re.M)
  row={'id':'fcc-'+lang+'-interactive','languages':[lang],'title':title,'url':'https://www.freecodecamp.org/learn/'+route+'/','author':'freeCodeCamp.org contributors','headings':[inspected_title.group(1) if inspected_title else selected['name']],'status':'verified','eligible':True,'topical_scope':'full-language-foundation','non_video_evidence':'Official README identifies interactive lessons/workshops/labs/reviews/quizzes. Inspected source index and one Markdown instructional challenge; source-index validation, not a live runtime test or full challenge inventory.','source_index_url':index,'sample_challenge_url':selected['html_url'],'sample_raw_url':selected['download_url'],'sample_markers':[k for k in ['# --description--','# --instructions--','# --hints--','# --seed--','# --questions--'] if k in md],'verified_date':'2026-11-24'}
 except Exception as e:row={'id':'fcc-'+lang+'-interactive','languages':[lang],'url':index,'status':'retrieval-failed','error':str(e),'eligible':False,'topical_scope':'unknown'}
 data['resources'].append(row);print(lang,row['status'],row.get('headings'),flush=True)
 P.write_text(json.dumps(data,indent=2),encoding='utf-8')
for r in data['resources']:
 r.setdefault('eligible',r['status']=='verified')
 r.setdefault('topical_scope','supplemental' if r['languages'][0] in ['kotlin','dart','haskell','scala'] else ('full-language-foundation' if r['status']=='verified' else 'unknown'))
 if r['id']=='fcc-solidity-learn-solidity-handbook':
  r.update(status='verified',eligible=True,topical_scope='full-language-foundation',non_video_evidence='Manual HTTP200 article inspection confirms 29 written topic sections with inline code, HTML table code examples and images. Optional video links are excluded.',editorial_caveats=['Older Solidity version references and obsolete Ethereum test-network names; verify against a pinned current toolchain.','Some source statements are incorrect (for example int8 range); author original corrected instruction, do not reproduce source code untested.'])
 if r['languages'][0] in ['kotlin','dart','haskell','scala'] and r['status']=='verified':r['topical_scope']='supplemental'
 if r['languages'][0]=='html' and r['id']=='fcc-html-the-html-handbook':r['title']='The HTML Handbook – Learn HTML for Beginners'
data['licensing']={'software':'BSD-3-Clause does not blanket-license curricular content.','curriculum':'Current official README separately identifies learning resources under curriculum as copyright freeCodeCamp.org; no explicit blanket redistribution permission observed.','news':'Articles credited to individual authors; do not assume repository software license covers news articles.','recommended_use':'Link and metadata plus original lesson/project writing. Obtain permission before reproducing source prose, prompts, tests, assets or code beyond a separately verified permitted scope.','verified_url':'https://raw.githubusercontent.com/freeCodeCamp/freeCodeCamp/main/README.md'}
data['coverage_limits']=['Selected-source catalog, not every historical freeCodeCamp article or every language.','Live interactive runtime and entire challenge inventory were not tested.','Some supplemental tutorials do not cover language fundamentals; do not advertise source-complete courses from them alone.','Some news articles link optional videos; those links are explicitly not assigned as learning resources.']
P.write_text(json.dumps(data,indent=2),encoding='utf-8')
print('FINAL',len(data['resources']),sum(r['eligible'] for r in data['resources']),flush=True)

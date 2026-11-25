import urllib.request,json
req=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'CurriculumResearch/1.0'}),timeout=25).read()
rows=json.loads(req('https://api.github.com/repos/freeCodeCamp/freeCodeCamp/contents/curriculum/challenges/english/blocks'))
for key in ['html','css','javascript','sql','bash']:
 print(key)
 for row in [r for r in rows if key in r['name']][:12]:print(row['name'],row['url'])

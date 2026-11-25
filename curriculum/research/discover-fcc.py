import urllib.request,json,re,datetime
from lxml import html
from pathlib import Path
BASE='https://www.freecodecamp.org/news/'
items=[('go','go-beginners-handbook'),('go','learn-golang-handbook'),('ruby','a-brief-introduction-to-ruby'),('java','java-programming-language-handbook'),('cpp','the-c-plus-plus-handbook'),('csharp','learn-csharp-book'),('csharp','classes-in-c-sharp-handbook-with-examples'),('typescript','learn-typescript-beginners-guide'),('kotlin','kotlin-programming-basics-for-beginners'),('swift','the-swift-handbook'),('dart','learn-command-line-interface-cli-development-with-dart-from-zero-to-a-fully-published-developer-tool'),('haskell','haskell-programming-language-introduction'),('scala','an-introduction-to-law-testing-in-scala-4243d72272f9'),('elixir','an-animated-introduction-to-elixir'),('solidity','learn-solidity-handbook'),('bash','bash-scripting-tutorial-linux-shell-script-and-command-line-for-beginners'),('sql','the-sql-handbook'),('html','the-html-handbook'),('css','the-css-handbook'),('javascript','the-javascript-handbook'),('python','the-python-handbook'),('php','the-php-handbook'),('c','the-c-beginners-handbook')]
results=[]
for language,slug in items:
 url=BASE+slug+'/'
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'CurriculumResearch/1.0'}),timeout=20) as resp:
   body=resp.read();status=resp.status;final=resp.url
  tree=html.fromstring(body)
  article=tree.xpath('//article')[0] if tree.xpath('//article') else tree
  title=' '.join(tree.xpath('//h1//text()')).strip()
  headings=[' '.join(h.itertext()).strip() for h in article.xpath('.//h2|.//h3')]
  author=tree.xpath('//meta[@name="author"]/@content')
  if not author: author=[' '.join(a.itertext()).strip() for a in article.xpath('.//a[contains(@href,"/author/")]')]
  paragraphs=[p.text_content().strip() for p in article.xpath('.//p')]
  row={'id':'fcc-'+language+'-'+slug,'languages':[language],'title':title,'url':final,'author':author[0] if author else None,'headings':headings[:90],'status':'verified','code_blocks':len(article.xpath('.//pre')),'prose_characters':sum(map(len,paragraphs)),'embedded_video_count':len(article.xpath('.//iframe[contains(@src,"youtube") or contains(@src,"vimeo")]')),'non_video_evidence':'Fetched HTTP 200 HTML; inspected article headings, prose length, and preformatted code blocks. Video embeds are not curriculum resources.','verified_date':'2026-11-24'}
  if row['code_blocks']<3 or row['prose_characters']<2500: row['status']='limited-written-depth-review'
 except Exception as e: row={'id':'fcc-'+language+'-'+slug,'languages':[language],'url':url,'status':'retrieval-failed','error':str(e),'verified_date':'2026-11-24'}
 results.append(row)
 Path('curriculum/research/fcc-discovery.json').write_text(json.dumps({'scope':'Selected written freeCodeCamp news articles, not an exhaustive publication or language inventory. Link and metadata only; no article prose or code reproduced.','resources':results},indent=2),encoding='utf-8')
 print(language,row['status'],row.get('title',''),row.get('code_blocks',0),flush=True)

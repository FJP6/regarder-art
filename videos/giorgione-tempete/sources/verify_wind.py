"""Bibliographic checks; retains only metadata, no full third-party publications."""
import urllib.request,urllib.parse,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
queries={
'openlibrary':'https://openlibrary.org/search.json?'+urllib.parse.urlencode({'q':'Giorgione Tempesta Wind','limit':3}),
'archive':'https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':'title:(Giorgione Tempesta) AND creator:(Wind)','output':'json','rows':3}),
'crossref':'https://api.crossref.org/works?'+urllib.parse.urlencode({'query.bibliographic':'Edgar Wind Giorgione Tempesta 1969','rows':3}),
}
results={}
for k,u in queries.items():
 try:
  x=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'RegarderArt-research/1.0'}),timeout=20))
  if k=='openlibrary':x=[{z:v.get(z) for z in ['title','author_name','first_publish_year','key']} for v in x.get('docs',[])]
  elif k=='archive':x=x.get('response',{}).get('docs',[])
  else:x=[{z:v.get(z) for z in ['title','author','DOI','URL','published']} for v in x.get('message',{}).get('items',[])]
  results[k]=x
 except Exception as e:results[k]={'error':str(e)}
(R/'credits/wind-bibliographie.json').write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n');print(json.dumps(results,ensure_ascii=False)[:5000])

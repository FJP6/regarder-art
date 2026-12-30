from acquire import get,C
import concurrent.futures,re,json
urls={
'giotto-page.html':'https://commons.wikimedia.org/wiki/File:Giotto_-_Scrovegni_-_-20-_-_Flight_into_Egypt.jpg',
'giotto-wiki.html':'https://en.wikipedia.org/wiki/Flight_into_Egypt',
'wind-jstor.html':'https://www.jstor.org/stable/750279',
}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:r=list(pool.map(get,urls.items()))
for x in r:print(x)
for name in ['giotto-page','giotto-wiki']:
 p=C/(name+'.html')
 if p.exists():
  s=p.read_text();print(name,[x[:300] for x in re.findall(r'(?:href|src)="([^"]+)"',s) if 'Giotto' in x or 'giotto' in x][:15])
(C/'acquisition-check.json').write_text(json.dumps(r,indent=2))

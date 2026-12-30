from acquire import get,R,C,A
import json,concurrent.futures,urllib.parse,urllib.request,re
urls={
'giotto-page.html':'https://commons.wikimedia.org/wiki/File:Giotto_di_Bondone_-_No._20_Scenes_from_the_Life_of_Christ:_4._Flight_into_Egypt_-_WGA09205.jpg',
'giotto-institution.html':'https://www.cappelladegliscrovegni.it/index.php/it/',
'wind-research.html':'https://www.google.com/search?q='+urllib.parse.quote('Edgar Wind Tempest columns Fortitude Charity Fortune'),
'giotto-wga.html':'https://www.wga.hu/html/g/giotto/padova/3christ/chris04.html',
'accademia-dates.html':'https://cultura.gov.it/comunicato/gallerie-dellaccademia-di-venezia-lopera-de-giorno-la-tempesta-di-giorgione-sala-viii',
}
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:r=list(pool.map(get,urls.items()))
for x in r:print(x)
(C/'acquisition-more.json').write_text(json.dumps(r,indent=2))
for name in ['giotto','piero']:
 p=C/(name+'-page.html')
 if p.exists():
  s=p.read_text();m=re.search(r'<div class="fullImageLink"[^>]*>\s*<a href="([^"]+)"',s)
  if m:print(get((name+'.jpg',m.group(1).replace('&amp;','&'))))

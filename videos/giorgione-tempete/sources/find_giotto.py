from acquire import get,C
import urllib.parse,json
u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode({'action':'query','format':'json','list':'search','srsearch':'Giotto Flight into Egypt','srnamespace':6,'srlimit':8})
print(get(('giotto-search.html',u)))
p=C/'giotto-search.html'
if p.exists():
 x=json.loads(p.read_text());print([r['title'] for r in x.get('query',{}).get('search',[])])
print(get(('giotto-wga.jpg','https://www.wga.hu/art/g/giotto/padova/3christ/chris04.jpg')))
print(get(('wind-secondary.html','https://zebrart.it/wp-content/uploads/2015/10/Giorgione-La-Tempesta-analisi.pdf')))

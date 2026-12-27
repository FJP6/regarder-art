import urllib.request, urllib.parse, json, pathlib, concurrent.futures
ROOT=pathlib.Path(__file__).parent
queries={'castelfranco':'Giorgione Castelfranco altarpiece','laura':'Giorgione Laura','tempete':'Giorgione tempest','philosophes':'Giorgione three philosophers','vieille':'Giorgione old woman','venus':'Giorgione sleeping Venus','bellini':'Giovanni Bellini Saint Francis desert','joconde':'Mona Lisa Louvre','urbino':'Titian Venus Urbino','concert':'Titian pastoral concert','venise':'Jacopo Barbari Venice 1500','portrait':'Giorgione self portrait David','botticelli':'Botticelli portrait young woman'}
def get(item):
 key,q=item
 p={'action':'query','format':'json','generator':'search','gsrsearch':q,'gsrnamespace':6,'gsrlimit':5,'prop':'imageinfo','iiprop':'url|extmetadata|size'}
 u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p)
 try:
  data=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'RegarderArtEditorial/1.0'}),timeout=45))
  (ROOT/'sources'/('commons-'+key+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
  return key,[(x['title'],x['imageinfo'][0]['width'],x['imageinfo'][0]['height'],x['imageinfo'][0].get('extmetadata',{}).get('LicenseShortName',{}).get('value')) for x in data.get('query',{}).get('pages',{}).values()]
 except Exception as e:return key,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
 for x in pool.map(get,queries.items()):print(x)

"""Read-only source acquisition. Preserves responses and records failures, never invents licences."""
from pathlib import Path
import urllib.request,json,hashlib,concurrent.futures
R=Path(__file__).resolve().parents[1]; A=R/'sources/assets'; C=R/'credits'
UA={'User-Agent':'RegarderArt-research/1.0 (educational art capsule)'}
urls={
'bebas.ttf':'https://raw.githubusercontent.com/google/fonts/main/ofl/bebasneue/BebasNeue-Regular.ttf',
'OFL-BebasNeue.txt':'https://raw.githubusercontent.com/google/fonts/main/ofl/bebasneue/OFL.txt',
'tempete-page.html':'https://commons.wikimedia.org/wiki/File:Giorgione,_The_tempest.jpg',
'tempete.jpg':'https://upload.wikimedia.org/wikipedia/commons/f/fa/Giorgione%2C_The_tempest.jpg',
'giotto-page.html':'https://commons.wikimedia.org/wiki/File:Giotto_-_Scrovegni_-_-18-_-_Flight_into_Egypt.jpg',
'piero-page.html':'https://commons.wikimedia.org/wiki/File:Piero,_Double_portrait_of_the_Dukes_of_Urbino_03.jpg',
'leonardo-page.html':'https://commons.wikimedia.org/wiki/File:Mona_Lisa,_by_Leonardo_da_Vinci,_from_C2RMF_retouched.jpg',
'accademia.html':'https://www.gallerieaccademia.it/opera/la-tempesta/',
'uffizi.html':'https://www.uffizi.it/en/artworks/the-duke-and-duchess-of-urbino-federico-da-montefeltro-and-battista-sforza',
'louvre.html':'https://collections.louvre.fr/ark:/53355/cl010062370',
'scrovegni.html':'https://www.cappelladegliscrovegni.it/index.php/it/il-ciclo-pittorico/la-fuga-in-egitto',
'settis.html':'https://www.doc.mode.unibo.it/documenti/tempesta',
'wind.html':'https://en.wikipedia.org/wiki/The_Tempest_(painting)',
'fiche-fr.html':'https://regarder-art.fr/giorgione.html',
'fiche-en.html':'https://regarder-art.fr/en/giorgione.html',
}
def get(kv):
 name,url=kv
 try:
  r=urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=45); data=r.read()
  dest=(A if name.endswith(('.ttf','.jpg','.txt')) else C)/name;dest.write_bytes(data)
  return {'file':str(dest.relative_to(R)),'url':url,'resolved_url':r.url,'status':r.status,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
 except Exception as e:return {'file':name,'url':url,'error':str(e)}
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool: results=list(pool.map(get,urls.items()))
 (C/'acquisition.json').write_text(json.dumps(results,indent=2,ensure_ascii=False))
 for x in results: print(x['file'],x.get('status',x.get('error')),x.get('bytes',''))

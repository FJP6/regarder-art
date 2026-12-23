from pathlib import Path
import hashlib, urllib.request, json
from urllib.parse import quote
R=Path(__file__).resolve().parent
FILES={
 'michelange-visage.jpg': "'David' by Michelangelo FI Acca JBS 102.jpg",
 'michelange-detail.jpg': "'David' by Michelangelo JBU07.JPG",
 'michelange-entier.jpg': "'David' by Michelangelo Fir JBU003.jpg",
 'donatello.jpg': 'David, Donatello, ca. 1440, Bargello Florenz-01.jpg',
 'verrocchio.jpg': 'David Verrocchio 01.JPG',
 'sixtine.jpg': 'Michelangelo Buonarroti 025.jpg',
}
for dest,name in FILES.items():
 n=name.replace(' ','_');h=hashlib.md5(n.encode()).hexdigest()
 url='https://upload.wikimedia.org/wikipedia/commons/'+h[0]+'/'+h[:2]+'/'+quote(n)
 if not (R/dest).exists():
  req=urllib.request.Request(url,headers={'User-Agent':'RegarderArtProduction/1.0'})
  (R/dest).write_bytes(urllib.request.urlopen(req,timeout=60).read())
 print(dest,(R/dest).stat().st_size,flush=True)
(R/'download-manifest.json').write_text(json.dumps(FILES,ensure_ascii=False,indent=2))

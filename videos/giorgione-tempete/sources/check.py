"""Checks phase-2 geometry, immutable text, authentic asset hashes and GIF timing."""
import json,sys,hashlib,subprocess
from pathlib import Path
from PIL import Image,ImageColor
from render import R,A,O,BOXES,frise,BLUE,font
checks=[]
def check(name,ok,detail=''):checks.append({'check':name,'passed':bool(ok),'detail':detail})
for lang in ['FR','EN']:
 p=R/f'vignettes/Giorgione-Vignette-{lang}.jpg';im=Image.open(p)
 check('JPEG '+lang,im.format=='JPEG' and im.size==(1080,1920))
 for name,t in [('intro',1),('giotto',3),('piero',6),('leonardo',9),('giorgione',12),('promotion',15),('credits',18)]:
  BOXES.clear();im=frise(lang,t);boxes=BOXES.copy()
  check(f'texte dans écran {lang}/{name}',all(0<=b['box'][0] and b['box'][2]<=1080 and 0<=b['box'][1] and b['box'][3]<=1920 for b in boxes))
  essential=[b for b in boxes if b['box'][0]>=210]
  check(f'zone sûre {lang}/{name}',all(100<=b['box'][0] and b['box'][2]<=850 and 180<=b['box'][1] and b['box'][3]<=1500 for b in essential))
  collisions=[]
  for i,a in enumerate(essential):
   x1,y1,x2,y2=a['box']
   for b in essential[i+1:]:
    xx1,yy1,xx2,yy2=b['box']
    if max(x1,xx1)<min(x2,xx2) and max(y1,yy1)<min(y2,yy2)+8:collisions.append((a['text'],b['text']))
  check(f'écart rectangles >=8px {lang}/{name}',not collisions,str(collisions))
 script=(R/f'sources/{lang.lower()}/scenario.txt').read_text().splitlines();plan=json.loads((R/f'sources/{lang.lower()}/decoupage.json').read_text())
 check('texte intégral '+lang,' '.join(script)==' '.join(s['text'] for s in plan if s['text']))
 check('deux lignes maximum '+lang,all(len(s.get('lines',[]))<=2 for s in plan))
 check('durée cible '+lang,plan[-1]['end']<=100,str(plan[-1]['end']))
 check('pause après centre '+lang,any(s['text']=='' and s['display_seconds']==2.5 for s in plan))
# Full-height line during every demo frame, including transitions and promotion.
bg=ImageColor.getrgb(BLUE);bad=[]
for n in range(200):
 im=frise('FR',n/10)
 if any(im.getpixel((62,y))==bg for y in range(1920)):bad.append(n)
check('axe continu 1920px / 200 états',not bad,str(bad))
gif=Image.open(O/'Demonstration-echelle.gif');duration=0
for n in range(gif.n_frames):gif.seek(n);duration+=gif.info.get('duration',0)
check('démo 20 secondes',duration==20000,str(duration)+' ms')
check('Bebas Neue authentique',font(64,True).getname()[0]=='Bebas Neue',str(font(64,True).getname()))
check('Caveat Bold authentique',font(64).getname()[0]=='Caveat' and b'Bold' in font(64).get_variation_names())
for d in json.loads((R/'credits/inventaire.json').read_text()):
 check('source intègre '+d['artist'],hashlib.sha256((R/d['file']).read_bytes()).hexdigest()==d['sha256'])
check('aucun export final avant accord',json.loads((R/'controle/validation.json').read_text()).get('approved') or (not list((R/'capsules').glob('*.mp4')) and not list((R/'frises').glob('*.mp4'))))
out={'phase':2,'results':checks,'passed':sum(c['passed'] for c in checks),'failed':[c for c in checks if not c['passed']],'final_ffprobe':'not applicable — no final MP4 before approval'}
(R/'controle/qa-previews.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print(json.dumps({k:v for k,v in out.items() if k!='results'},ensure_ascii=False,indent=2))
sys.exit(bool(out['failed']))

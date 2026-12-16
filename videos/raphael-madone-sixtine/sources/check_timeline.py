import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent));import render as r
original=r.txt;boxes=[]
def checked(im,xy,s,n,col=r.WHITE,anchor='mt'):
 layer=r.stamp(s,n,col);x,y=xy;x=round(x-layer.width/2) if anchor=='mt' else round(x-layer.width);boxes.append((s,(x,round(y),x+layer.width,round(y)+layer.height)))
 return original(im,xy,s,n,col,anchor)
r.txt=checked
fails=[]
for lang in range(2):
 for frame in range(600):
  t=frame/30
  boxes.clear();r.timeline(t,lang)
  for i,(a,aa) in enumerate(boxes):
   for b,bb in boxes[i+1:]:
    separated=aa[2]+8<=bb[0] or bb[2]+8<=aa[0] or aa[3]+8<=bb[1] or bb[3]+8<=aa[1]
    if not separated:fails.append(dict(lang=lang,time=t,a=a,b=b,box_a=aa,box_b=bb))
  if t in [0,2.7,5.7,8.7,11.7,14.7,17.7]:r.timeline(t,lang).save(r.ROOT/f'controle/frise-actuelle-{lang}-{t}.jpg',quality=92)
(r.ROOT/'controle/intersections-frise.json').write_text(json.dumps(dict(minimum_gap=8,failures=fails),ensure_ascii=False,indent=2));print(fails)
assert not fails

"""Arcimboldo V2 timeline: blue stage, continuously moving gold axis, serif dates; separate school and adult editions."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import math,sys,subprocess as sp
import numpy as np
R=Path(__file__).resolve().parents[1];W,H=1080,1920
BG=(12,24,44); GOLD=(225,185,112); IVORY=(255,248,231); BGIM=Image.new('RGB',(W,H),BG)
D=R/'reproductions';
FILES={'raphael':D/'anges-raphael/madone-sixtine.jpg','angels':D/'anges-raphael/deux-anges.jpg','bening':D/'adoration-mages/nga-mages.jpg'}
IM={k:Image.open(p).convert('RGB') for k,p in FILES.items()}
F='/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf'; FI=F.replace('Regular','Italic');
if not Path(F).exists():F='/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf';FI=F.replace('Regular','Italic')
@lru_cache(None)
def font(n,i=False):return ImageFont.truetype(FI if i else F,n)
def tx(d,xy,s,n,col=IVORY,mw=670,anchor='lt',italic=False):
 while font(n,italic).getlength(s)>mw:n-=1
 d.text(xy,s,font=font(n,italic),fill=col,anchor=anchor,stroke_width=0)
def ease(x):x=max(0,min(1,x));return x*x*(3-2*x)
# Fit portraits to the full 9:16 frame when possible; landscape Bening is shown in its entirety.
def art(k,cx,cy,z=1,ys=770):
 p=IM[k];a,b=p.size;s=min(W/a,H/b)*z
 ox=cx*a-W/2/s;oy=cy*b-ys/s
 if a*s>=W:ox=max(0,min(a-W/s,ox))
 else:ox=(a-W/s)/2
 if b*s>=H:oy=max(0,min(b-H/s,oy))
 return p.transform((W,H),Image.Transform.AFFINE,(1/s,0,ox,0,1/s,oy),Image.Resampling.BILINEAR,fillcolor=BG)
@lru_cache(None)
def veil():
 yy=np.linspace(0,1,H)[:,None];xx=np.linspace(0,1,W)[None,:]; bottom=np.clip((yy-.55)/.30,0,1);bottom=bottom*bottom*(3-2*bottom)*235;left=(1-np.clip(xx/.20,0,1))**1.7*145; a=np.maximum(bottom,left).astype('uint8');im=Image.new('RGBA',(W,H),BG);im.putalpha(Image.fromarray(a));return im
CHILD=[(1513,'1512–1513','1512–1513','Raphaël','Raphael','La Madone Sixtine','The Sistine Madonna','Tu nous reconnais ?','Do you recognise us?','raphael'),(1525,'Vers 1525','c. 1525','Simon Bening','Simon Bening','L’Adoration des mages','The Adoration of the Magi','Une histoire de Noël\ndans les pages d’un livre !','A Christmas story\nin the pages of a book!','bening')]
ADULT_DATA=[(1530,'Vers 1530','c. 1530','Le Corrège','Correggio','La Nuit','The Holy Night','La lumière divine.','Divine light.','correggio'),(1613,'1612–1614','1612–1614','Le Greco','El Greco','L’Adoration des bergers','The Adoration of the Shepherds','La lumière en mouvement.','Light in motion.','greco'),(1646,'Vers 1645–1648','c. 1645–1648','Georges de La Tour','Georges de La Tour','Le Nouveau-Né','The Newborn Child','La lumière intime.','Intimate light.','tour')]
def artwork(k,t):
 if k=='raphael':
  a=art(k,.5,.5,1.08,800);b=art('angels',.5,.5,1.02,810)
  return Image.blend(a,b,ease((t-2.6)/1.4))
 return art(k,*{'bening':(.5,.5,1.02+.04*ease(t/7),795),'correggio':(.56,.53,1.31,850),'greco':(.5,.54,1.12,850),'tour':(.59,.51,1.63,830)}[k])
def frame(t,lang,mode):
 data=CHILD if mode=='child' else ADULT_DATA
 bounds=[8,13,20] if mode=='child' else [6,14,22,30]
 first=bounds[0];duration=bounds[-1]; opening=t<first
 im=BGIM.copy();cursor=840
 if opening:
  u=ease((t-3.8)/(first-3.8));year=2026+(data[0][0]-2026)*u;scale=2.07+(5.9-2.07)*u;cy=295+(cursor-295)*u
 else:
  i=max(0,min(len(data)-1,next((i for i in range(len(data)) if bounds[i]<=t<bounds[i+1]),len(data)-1)));r=data[i];local=t-bounds[i];u=ease(local/1.35);year=(data[i-1][0] if i else r[0])+(r[0]-(data[i-1][0] if i else r[0]))*u;scale=5.9;cy=cursor
  pic=artwork(r[-1],local);prev=artwork(data[i-1][-1],bounds[i]-bounds[i-1]) if i else BGIM
  im=Image.blend(prev,pic,u); im=Image.alpha_composite(im.convert('RGBA'),veil()).convert('RGB')
 d=ImageDraw.Draw(im);x=119;top=250;bottom=1480
 d.line((x,top,x,bottom),fill=GOLD,width=2)
 for yr in range(1300,2031,10):
  y=cy+(year-yr)*scale
  if top+6<=y<=bottom-3 and yr!=2020:
   major=yr%(100 if scale<3 else 50)==0;d.line((x-(26 if major else 13),y,x,y),fill=GOLD,width=2)
   if major and abs(y-cy)>45 and yr<2026:tx(d,(x+18,y),str(yr),30,IVORY,110,'lm')
 # mark actual work dates and dots in chronological geometry, with labels only if spaced.
 for q in data:
  y=cy+(year-q[0])*scale
  if top<y<bottom and abs(y-cy)>14:
   d.ellipse((x-6,y-6,x+6,y+6),fill=GOLD)
 d.ellipse((x-10,cy-10,x+10,cy+10),fill=GOLD)
 if opening:
  # identical reference placement – no current-year label.
  if t<4:tx(d,(158,295),('Vous êtes ici','You are here')[lang],49,GOLD,600,'lm')
  tx(d,(530,815),('Remonter\nle temps','Back in time')[lang].split('\n')[0],75,IVORY,630,'mm',True)
  if lang==0:tx(d,(530,901),'le temps',75,IVORY,630,'mm',True)
 else:
  tx(d,(246,1110),r[1+lang],115,GOLD,650)
  tx(d,(246,1243),r[3+lang],66,IVORY,630)
  tx(d,(246,1320),r[5+lang],52,IVORY,640,italic=True)
  lines=r[7+lang].split('\n')
  for j,l in enumerate(lines):tx(d,(246,1394+j*49),l,47,GOLD,650,italic=True)
 if t>duration-.65:im=Image.blend(im,BGIM,ease((t-duration+.65)/.65))
 return im

def run(mode):
 duration=20 if mode=='child' else 30;out=R if mode=='child' else R/'adult';out.mkdir(exist_ok=True)
 for lang,code in enumerate(['fr','en']):
  proof=Image.new('RGB',(270*5,480));times=([1,5.5,9.3,12.4,17.5] if mode=='child' else [1,5,10,18,26])
  for j,t in enumerate(times):proof.paste(frame(t,lang,mode).resize((270,480)),(270*j,0))
  pp=R/'apercus'/f'frise-{mode}-{code}.jpg';proof.save(pp,quality=91)
  if '--proofs' in sys.argv:continue
  cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-threads','2','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(out/f'frise-noel-{code}.mp4')]
  p=sp.Popen(cmd,stdin=sp.PIPE)
  for n in range(duration*30):p.stdin.write(frame(n/30,lang,mode).tobytes())
  p.stdin.close();assert p.wait()==0;print(mode,code,'ok',flush=True)
if __name__=='__main__':
 run('child')

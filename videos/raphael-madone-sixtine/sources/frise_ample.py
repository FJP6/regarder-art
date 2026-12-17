"""Full-height years: a candidate, pending explicit approval of these previews."""
from pathlib import Path
from functools import lru_cache
from PIL import Image,ImageDraw
import math,json,sys
import render as ref
R=ref.ROOT;OUT=R/'apercus/frise-ample';OUT.mkdir(parents=True,exist_ok=True)
W,H=1080,1920;AXIS=237;CURSOR=800;SCALE=45
checks=[]
@lru_cache(None)
def label(s,n,col):return ref.stamp(s,n,col)
def text(im,y,s,n=52,col=ref.WHITE):
 p=label(s,n,col);x=round(567-p.width/2);box=(x,y,x+p.width,y+p.height)
 assert x>=285 and box[2]<=850 and y>=280 and box[3]<=1370,(s,box)
 checks.append((s,box));im.paste(p,(x,y),p)
def wrapped(im,y,s,n=48,col=ref.WHITE):
 words=s.split();lines=[];line=''
 for word in words:
  candidate=(line+' '+word).strip()
  if label(candidate,n,col).width>535 and line:lines.append(line);line=word
  else:line=candidate
 lines.append(line)
 assert len(lines)<=2,(s,lines)
 for i,line in enumerate(lines):text(im,y+i*60,line,n,col)
def current(t):
 if t<2:return 2026+(ref.years[0]-2026)*ref.ease(t/2)
 for i in range(4):
  a=2+3*i
  if a<=t<a+3:return ref.years[max(0,i-1)]+(ref.years[i]-ref.years[max(0,i-1)])*ref.ease((t-a)/1.4)
 return ref.years[-1]
def frame(t,lang):
 im=Image.new('RGB',(W,H),ref.BG);d=ImageDraw.Draw(im);yr=current(t)
 # The axis and its graduations bleed to the top and bottom; main information remains safe.
 d.line((AXIS,0,AXIS,H),fill=ref.BLUE,width=3)
 first=math.floor(yr-(H-CURSOR)/SCALE)-2;last=math.ceil(yr+CURSOR/SCALE)+2
 for value in range(first,last+1):
  y=CURSOR-(value-yr)*SCALE
  if -70<=y<=H+70:
   major=value%5==0;d.line((AXIS-(30 if major else 11),y,AXIS,y),fill=ref.BLUE,width=3 if major else 2)
   # No present year in the opening. Historical graduations travel across the full window.
   if major and value<2020:
    p=label(str(value),56,ref.BLUE);x=205-p.width;y0=round(y-p.height/2);im.paste(p,(x,y0),p)
 d.ellipse((AXIS-24,CURSOR-24,AXIS+24,CURSOR+24),fill=ref.BG,outline=ref.GOLD,width=4);d.ellipse((AXIS-13,CURSOR-13,AXIS+13,CURSOR+13),fill=ref.GOLD)
 text(im,290,'Regarder l’Art',70,ref.GOLD)
 text(im,385,['Voyage dans le temps','A Journey Through Time'][lang],47)
 if t<2:text(im,755,['Nous sommes ici','You are here'][lang],66,ref.GOLD)
 elif t<14:
  i=min(3,int((t-2)/3));col=ref.GOLD if i==3 else ref.WHITE
  p=ref.thumb(i,550,480);xx=285+(557-p.width)//2;yy=480+(480-p.height)//2;im.paste(p,(xx,yy))
  alpha=ref.ease((t-(2+3*i))/.45)
  if alpha<1:
   region=im.crop((285,480,842,960));im.paste(Image.blend(Image.new('RGB',region.size,ref.BG),region,alpha),(285,480))
  name='Raphael' if i==3 and lang else ref.names[i]
  text(im,990,name,60,col)
  date=['Vers ','c. '][lang]+('1512–1513' if i==3 else '1440–1450' if i==0 else str(int(ref.years[i])))
  text(im,1070,date,51,col);wrapped(im,1140,ref.titles[lang][i],48,col)
  sources=['San Marco · Gleb Simonov','National Gallery · WGA','Offices / Uffizi · Commons','Dresde · Google Arts & Culture']
  text(im,1260,sources[i],36,ref.BLUE)
  text(im,1310,['Domaine public · PD-Art','Public domain · PD-Art'][lang],36,ref.BLUE)
 elif t<17:
  p=ref.arts[3];detail=p.crop((round(p.width*.29),round(p.height*.08),round(p.width*.66),round(p.height*.37)));detail.thumbnail((550,480));im.paste(detail,(285+(557-detail.width)//2,480+(480-detail.height)//2))
  text(im,990,['Découvrez Raphaël sur','Discover Raphael at'][lang],56,ref.GOLD)
  text(im,1090,'regarder-art.fr',78)
  wrapped(im,1230,['Apprendre à voir, oser regarder.','Learn to see, dare to look.'][lang],44,ref.BLUE)
 else:
  text(im,530,['Crédits','Credits'][lang],82,ref.GOLD)
  for i,s in enumerate(['San Marco','National Gallery','Offices / Uffizi','Dresde / Dresden']):text(im,680+i*80,s,50)
  text(im,1050,'Commons · Google Arts & Culture',35,ref.BLUE)
  text(im,1120,['Domaine public · PD-Art','Public domain · PD-Art'][lang],40,ref.BLUE)
  text(im,1240,'regarder-art.fr',74,ref.GOLD)
 d.line((285,1360,842,1360),fill=ref.BLUE,width=4);d.line((285,1360,285+557*min(1,t/20),1360),fill=ref.GOLD,width=5)
 return im

def proofs():
 results=[]
 for l,lang in enumerate(['FR','EN']):
  sheet=Image.new('RGB',(360*4,640*2),ref.BG)
  for i,t in enumerate([0,2.8,5.8,8.8,11.8,15.2,18.3]):
   x=frame(t,l);x.save(OUT/f'{lang}-{i}.jpg',quality=92);x.thumbnail((360,640));sheet.paste(x,((i%4)*360,(i//4)*640))
  sheet.save(OUT/f'Planche-{lang}.jpg',quality=92)
  for i in range(600):
   checks.clear();frame(i/30,l)
   for j,(a,aa) in enumerate(checks):
    for b,bb in checks[j+1:]:
     assert aa[2]+8<=bb[0] or bb[2]+8<=aa[0] or aa[3]+8<=bb[1] or bb[3]+8<=aa[1],(l,i,a,b,aa,bb)
  results.append(dict(lang=lang,frames=600,text_intersections='passed',axis_vertical_span=[0,1920],pixels_per_year=SCALE,travel_1445_1470=25*SCALE,cursor=[AXIS,CURSOR]))
 (OUT/'controles.json').write_text(json.dumps(results,indent=2))
if __name__=='__main__':
 proofs()
 if '--render' in sys.argv:ref.render(lambda t:[frame(t,l) for l in range(2)],[OUT/f'Frise-{l}.mp4' for l in ['FR','EN']],20,(540,960))
 if '--final' in sys.argv:
  if not (R/'VALIDATION-FRISE-AMPLE.txt').exists():raise SystemExit('Validation explicite des nouveaux aperçus requise.')
  ref.render(lambda t:[frame(t,l) for l in range(2)],[R/f'Frise-chronologique-{l}.mp4' for l in ['FR','EN']],20)

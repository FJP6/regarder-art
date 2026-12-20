"""Christmas adaptation of the Giotto/Arcimboldo V2 timeline: golden vertical axis, dates, titles and slowly moving originals."""
from render import *
# Keep the timeline’s original serif typography, independently of capsule captions.
FONT='/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf'
if not Path(FONT).exists(): FONT='/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
from functools import lru_cache
import numpy as np
IVORY='#fff9e8'; GOLD='#e8bd72'; BG='#100f10'
DATA=[(1530,'Vers 1530','c. 1530','Le Corrège','Correggio','La Nuit','The Holy Night','La lumière divine.','Divine light.'),
(1613,'1612–1614','1612–1614','Le Greco','El Greco','L’Adoration des bergers','The Adoration of the Shepherds','La lumière en mouvement.','Light in motion.'),
(1646,'Vers 1645–1648','c. 1645–1648','Georges de La Tour','Georges de La Tour','Le Nouveau-Né','The Newborn Child','La lumière intime.','Intimate light.')]
@lru_cache(None)
def ff(n):return ImageFont.truetype(FONT,n)
def tx(d,xy,string,n=55,color=IVORY,maxw=775,anchor='lt'):
 while d.textlength(string,font=ff(n))>maxw:n-=1
 d.text(xy,string,font=ff(n),fill=color,anchor=anchor,stroke_width=0)
@lru_cache(None)
def veil():
 a=np.zeros((H,W),np.uint8)
 for y in range(H):
  a[y,:]=round(240*ease((y-830)/580))
 for x in range(220):
  a[:,x]=np.maximum(a[:,x],round(135*(1-x/220)**1.5))
 im=Image.new('RGBA',(W,H),(15,13,13));im.putalpha(Image.fromarray(a));return im
def artwork(i,t):
 centers=[(.58,.50,1.42),(.50,.56,1.15),(.60,.57,2.4)]
 cx,cy,z=centers[i];return view(i,cx,cy,z*(1+.035*ease((t-3-4*i)/4)))
def timeline(t,lang):
 opening=t<3;i=max(0,min(2,int((t-3)//4)))
 if opening: im=Image.new('RGB',(W,H),BG)
 else:
  im=artwork(i,t); fade=ease((t-(3+4*i))/.65)
  if fade<1:im=Image.blend(Image.new('RGB',(W,H),BG) if i==0 else artwork(i-1,t),im,fade)
  im=Image.alpha_composite(im.convert('RGBA'),veil()).convert('RGB')
 d=ImageDraw.Draw(im);x=125;top=250;bottom=1480; cursor=760
 d.line((x,top,x,bottom),fill=GOLD,width=2)
 if opening:
  u=ease((t-.8)/2.2); y0=295+(cursor-295)*u; year=2026+(1530-2026)*u; scale=1.65+3.1*u
 else:
  k=DATA[i][0]; old=DATA[i-1][0] if i else 1530; u=ease((t-(3+4*i))/.75);year=old+(k-old)*u;scale=4.75;y0=cursor
 for yr in range(1300,2030,10):
  y=y0+(year-yr)*scale
  if top+6<y<bottom-6:
   major=yr%50==0;d.line((x-(26 if major else 13),y,x,y),fill=GOLD,width=2)
   if major and abs(y-y0)>55:tx(d,(x+18,y),str(yr),24,IVORY,95,'lm')
 d.ellipse((x-10,y0-10,x+10,y0+10),fill=GOLD)
 if opening:
  tx(d,(158,290),['Vous êtes ici','You are here'][lang],50,GOLD,600)
  tx(d,(515,775),['Remonter le temps','Back in time'][lang],72,IVORY,740,'mm')
 else:
  r=DATA[i]
  tx(d,(250,1130),r[1+lang],95,GOLD,650)
  tx(d,(250,1245),r[3+lang],60,IVORY,650)
  tx(d,(250,1315),r[5+lang],48,IVORY,650)
  tx(d,(250,1385),r[7+lang],42,GOLD,650)
 if t>14.45:im=Image.blend(im,Image.new('RGB',(W,H),BG),ease((t-14.45)/.55))
 return im
if __name__=='__main__':
 for lang,code in enumerate(['fr','en']):
  sheet=Image.new('RGB',(270*4,480))
  for j,t in enumerate([1,4.8,8.8,12.8]):sheet.paste(timeline(t,lang).resize((270,480)),(j*270,0))
  sheet.save(R/'controle'/f'frise-{code}-planche.jpg',quality=92)
  if '--proofs' in sys.argv:continue
  p=sp.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-threads','2','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',str(R/f'frise-noel-{code}.mp4')],stdin=sp.PIPE)
  for n in range(450):p.stdin.write(timeline(n/30,lang).tobytes())
  p.stdin.close();assert p.wait()==0;print(code,'ok',flush=True)

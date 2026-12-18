"""One 20-second journey, four authentic frescoes at 1305. Silent.
Run --preview; use --final only after the user approves both language previews.
"""
from pathlib import Path
from datetime import date
from functools import lru_cache
import json,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1];M=json.loads((R/'sources/frise.json').read_text())
BG='#132E44';GOLD='#FFD183';BLUE='#C2D8ED';WHITE='white'
S=1 if '--final' in sys.argv else .5
SIZE=(round(1080*S),round(1920*S))
def ease(u):
 u=max(0,min(1,u));return u*u*u*(10+u*(-15+6*u))
@lru_cache(None)
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',max(1,round(n*S)))
def text(im,xy,s,n,col=WHITE,anchor='mt',maxw=700):
 d=ImageDraw.Draw(im)
 while d.textlength(s,font=font(n))>maxw*S:n-=1
 d.text(tuple(round(v*S) for v in xy),s,font=font(n),fill=col,anchor=anchor)
@lru_cache(None)
def pic(path):
 p=Image.open(R/path).convert('RGB');p.thumbnail((round(280*S),round(260*S)),Image.Resampling.LANCZOS);return p
@lru_cache(None)
def panel(lang,section):
 im=Image.new('RGB',SIZE,BG)
 if section=='works':
  text(im,(500,375),'1305',96,GOLD);text(im,(500,490),['Giotto · un même cycle','Giotto · one fresco cycle'][lang],34)
  for i,w in enumerate(M['works']):
   x=255+(i%2)*300;y=565+(i//2)*345;p=pic(w['image'])
   im.paste(p,(round((x+140)*S-p.width/2),round(y*S+(260*S-p.height)/2)))
   lines=w[['title_fr','title_en'][lang]].split('\n');assert len(lines)<=2
   for j,l in enumerate(lines):text(im,(x+140,y+272+j*40),l,31,maxw=285)
  text(im,(500,1295),['Humaniser le sacré','Humanising the sacred'][lang],42,GOLD)
 elif section=='credits':
  lines=[['Sources des images','Trois reproductions : Commons','Domaine public · PD-Art','La Rencontre : Jörgens.Mi / Wikipedia','CC BY-SA 3.0 · recadrage','Adaptation : CC BY-SA 4.0'],['Image sources','Three reproductions: Commons','Public domain · PD-Art','The Meeting: Jörgens.Mi / Wikipedia','CC BY-SA 3.0 · cropped','Adaptation: CC BY-SA 4.0']][lang]
  for j,l in enumerate(lines):text(im,(500,500+j*120),l,42 if j==0 else 31,GOLD if j in [0,5] else WHITE,maxw=650)
  text(im,(500,1260),'commons.wikimedia.org',28,BLUE,maxw=650)
 else:
  text(im,(500,720),'regarder-art.fr',66,GOLD,maxw=650)
  for j,l in enumerate([['Apprendre à voir,','oser regarder.'],['Learn to see,','dare to look.']][lang]):text(im,(500,940+j*85),l,46)
 return im

def frame(t,lang):
 im=Image.new('RGB',SIZE,BG)
 if t<6:
  opening=im.copy();text(opening,(500,620),['Nous sommes ici','You are here'][lang],52,GOLD)
  text(opening,(500,850),['Remonter le temps','Back in time'][lang],48)
  im=Image.blend(im,opening,1-ease((t-5)/1))
 elif t<14:im=Image.blend(im,panel(lang,'works'),min(ease((t-6)/1.5),ease((14-t)/.8)))
 elif t<17:im=Image.blend(im,panel(lang,'credits'),min(ease((t-14)/.3),ease((17-t)/.3)))
 else:im=Image.blend(im,panel(lang,'site'),ease((t-17)/.4))
 text(im,(475,280),'Regarder l’Art',54,GOLD)
 d=ImageDraw.Draw(im);x,y=150,650
 d.line(tuple(round(v*S) for v in (x,400,x,1390)),fill=BLUE,width=max(1,round(2*S)))
 current=date.today().year+(1305-date.today().year)*ease((t-3)/3)
 for year in range(900,2001,25):
  yy=y+(current-year)*1.3
  if 425<yy<1365:
   d.line(tuple(round(v*S) for v in (x-15,yy,x,yy)),fill=BLUE,width=1)
   if year%100==0 and t<6:text(im,(178,yy),str(year),24,BLUE,'lm',68)
 if t>=6:text(im,(178,y),'1305',24,GOLD,'lm',68)
 d.ellipse(tuple(round(v*S) for v in (x-12,y-12,x+12,y+12)),fill=GOLD)
 return im
if __name__=='__main__':
 assert len(M['works'])==4,'Four selected photographs required'
 for w in M['works']:
  assert all(w.get(k) for k in ['image','title_fr','title_en','credit','source','licence'])
  assert (R/w['image']).is_file()
 for l,lang in enumerate(['FR','EN']):
  out=R/f'Frise chronologique {lang}.mp4' if S==1 else R/f'apercus/Frise-apercu-{lang}.mp4'
  p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{SIZE[0]}x{SIZE[1]}','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-threads','2','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
  for n in range(600):p.stdin.write(frame(n/30,l).tobytes())
  p.stdin.close();assert p.wait()==0
  sheet=Image.new('RGB',(SIZE[0]*4,SIZE[1]),BG)
  for i,t in enumerate([1,9,15.5,19]):sheet.paste(frame(t,l),(i*SIZE[0],0))
  sheet.save(R/f'apercus/Frise-planche-{lang}.jpg',quality=92)
  print(out,flush=True)

"""Depuis le répertoire V2, lancer python animer_frise.py."""
from pathlib import Path
import math,sys,os,subprocess
from functools import lru_cache
from PIL import Image,ImageDraw
BASE=Path(__file__).resolve().parent
os.chdir(BASE.parent)
sys.path.insert(0,str(BASE.parent))
import frise as f
from frise import B,I,C,dates,text
from datetime import date
FPS=30
LENGTH=46
PRESENT=date.today().year
W,H=1080,1920
X,Y=129,726
dark=Image.new('RGB',(W,H),B)
# La graduation animée est composée séparément, à partir des cartons approuvés.
f.axis=lambda p,k:None
orig_text=f.text
def attribution(p,x,y,s,*args,**kw):
 if s=='Google Art Project · Wikimedia Commons':s='Wikimedia Commons · Regarder l’Art'
 orig_text(p,x,y,s,*args,**kw)
f.text=attribution
card=lru_cache(None)(f.card)
def ease(x):
 x=min(1.,max(0.,x))
 return x*x*(3-2*x)
def fade(a,b,t):return ease((t-a)/(b-a))
def positions(t):
 q=fade(2.55,5.25,t)
 scale=8.6**fade(3.1,5.25,t)
 focus=dates[0]+(PRESENT-dates[0])*(1-q)/scale
 for j,mid in enumerate((12,20,28)):
  focus+=(dates[j+1]-dates[j])*fade(mid-1,mid+1,t)
 # Le plus petit écart est de douze ans et demi.
 scale+=4.4*(fade(18.5,19.65,t)-fade(20.35,21.5,t))
 return focus,scale
@lru_cache(None)
def label(year):
 a=Image.new('RGBA',(120,60))
 text(a,5,30,str(year),37,I,110,True)
 return a
def axis(p,t):
 focus,scale=positions(t)
 d=ImageDraw.Draw(p)
 d.line((X,300,X,1360),'#e6d9ba',3)
 for year in range(800,1901,25):
  y=round(Y+(focus-year)*scale)
  if not (305<=y<=1358):continue
  d.line((X-9,y,X+9,y),I,2)
  if year%100==0 and t<4.2:
   opacity=(1-fade(3.4,4,t))*fade(305,346,y)*fade(1375,1353,y)
   a=label(year)
   p.paste(a,(X+31,y-30),a.getchannel('A').point(lambda k:round(k*opacity)))
 for dt in dates:
  y=round(Y+(focus-dt)*scale)
  if 305<=y<=1340 and t>2.65:
   r=round(8*fade(2.65,3.2,t))
   if r:d.ellipse((X-r,y-r,X+r,y+r),fill=C)
 d.ellipse((X-20,Y-20,X+20,Y+20),fill=B,outline=C,width=3)
 d.ellipse((X-11,Y-11,X+11,Y+11),fill=C)
def render(t,en):
 if t>=36:
  a=card(4,en);b=card(5,en)
  if t<36.4:return Image.blend(dark,a,fade(36,36.4,t))
  if t<40.75:return a
  if t<41:return Image.blend(a,dark,fade(40.75,41,t))
  if t<41.25:return Image.blend(dark,b,fade(41,41.25,t))
  return b
 if t<4:
  p=Image.blend(dark,card(-1,en),fade(0,.35,t)*(1-fade(2.3,2.95,t)))
 else:
  j=int((t-4)//8)
  a=4+j*8
  u=fade(a,a+.84,t)*(1-fade(a+7.16,a+8,t))
  p=card(j,en).copy() if u>=1 else Image.blend(dark,card(j,en),u)
 axis(p,t)
 if t>35.55:p=Image.blend(p,dark,fade(35.55,36,t))
 return p
def still(t):
 return next((a for a,b in [(.4,2.3),(5.3,11),(13,18.5),(21.5,27),(29,35.15),(36.45,40.7),(41.3,46)] if a<=t<=b),None)
def export(en,lang):
 name=BASE/('Frise-'+lang+'.mp4')
 cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-c:v','libx264','-threads','3','-preset','veryfast','-crf','16','-maxrate','8500k','-bufsize','17000k','-movflags','+faststart',str(name)]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 prev=None
 for i in range(LENGTH*FPS):
  t=i/FPS;hold=still(t)
  if hold is None or hold!=prev:data=render(t,en).tobytes()
  proc.stdin.write(data);prev=hold
  if i%300==0:print(lang,i,flush=True)
 proc.stdin.close()
 assert proc.wait()==0
if __name__=='__main__':
 for en,lang in enumerate(('FR','EN')):
  if 'test' in sys.argv:
   sheet=Image.new('RGB',(1125,1200))
   for j,t in enumerate((1,3.2,3.9,4.6,7,11.55,12.42,15,19.43,20.55,23,28.52,32,38,43)):
    sheet.paste(render(t,en).resize((225,400)),((j%5)*225,(j//5)*400))
   sheet.save(BASE/('test-'+lang+'.jpg'),quality=92)
  else:export(en,lang)

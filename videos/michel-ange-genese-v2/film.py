from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import sys,subprocess,math
W,H=1080,1920
ink='#100f0e'; gold='#e6c286'; ivory='#fff6e3'
def blank():return Image.new('RGB',(W,H),ink)
pics=[Image.open('sources/'+p+'.jpg').convert('RGB') for p in ['lumiere','astres','eaux','creation-adam']]
def ease(x):
 x=min(1,max(0,x));return x*x*(3-2*x)
from PIL import ImageFilter
@lru_cache(None)
def font(n):
 f=ImageFont.truetype('sources/caveat.ttf',n)
 f.set_variation_by_name('Bold')
 return f
@lru_cache(None)
def caption(s):
 for n in range(76,43,-1):
  f=font(n)
  if max(f.getlength(l) for l in s.split('/'))>708:continue
  pos=(475,52 if '/' in s else 40)
  a=Image.new('RGBA',(W,300));d=ImageDraw.Draw(a)
  boxes=[d.textbbox((475,pos[1]+j*(f.getmetrics()[0]+9)),l,font=f,anchor='ma') for j,l in enumerate(s.split('/'))]
  if len(boxes)>1 and boxes[1][1]-boxes[0][3]<8:continue
  kw=dict(text=s.replace('/','\n'),font=f,anchor='ma',align='center',spacing=9)
  d.multiline_text((477,pos[1]+3),fill=(0,0,0,235),stroke_width=3,**kw)
  a=a.filter(ImageFilter.GaussianBlur(5))
  ImageDraw.Draw(a).multiline_text(pos,fill='white',stroke_width=1,stroke_fill=(25,25,20,160),**kw)
  x,y,r,b=a.getbbox()
  if x>=100 and y>=20 and r<=850 and b<=260:return a
 raise ValueError(s)
def crop(i,w,h,u,v,z):
 p=pics[i];a=min(p.width,p.height*w/h)/z;b=a*h/w
 x=max(0,min(p.width-a,u*p.width-a/2));y=max(0,min(p.height-b,v*p.height-b/2))
 return p.resize((w,h),Image.Resampling.BILINEAR,box=(x,y,min(x+a,p.width),min(y+b,p.height)))
def shade(im,top,bot):
 mask=Image.new('L',(1,H));mask.putdata([int(255*.96*ease((y-top)/(bot-top))) for y in range(H)])
 im.paste(ink,(0,0,W,H),mask.resize((W,H)))
def shot(i,t):
 if not i:
  k=ease(t/40);im=blank();im.paste(crop(0,W,1358,.52-.02*k,.76-.26*k,1.16-.16*k));shade(im,1120,1360)
  return im
 im=blank()
 if i==1:
  k=ease((t-39)/25);p=crop(i,W,1358,.704-.487*k,.484,1.04)
 elif i==2:
  k=ease((t-63)/10);p=crop(i,W,1358,.502+.026*k,.493,1.34+.055*k)
 else:
  k=ease((t-72)/17);p=crop(i,W,1358,.189+.194*k,.5-.026*k,1.002+.058*k)
 im.paste(p)
 shade(im,1120,1360)
 return im
rows=[l.strip().split('|') for l in open('plan.txt')]
def film(t):
 i=sum(t>=b for b in [40,64,72]);im=shot(i,t)
 for j,b in enumerate([40,64,72]):
  if abs(t-b)<1.2:
   other=shot(j+1 if i==j else j,t)
   im=Image.blend(im,other,ease((1.2-abs(t-b))/2.4))
 if t<4:im=Image.blend(blank(),im,ease(t/4))
 if t>96:im=Image.blend(im,Image.new("RGB",im.size),ease((t-96)/3.96))
 for lang in range(2):
  out=im.copy()
  for start,end,*s in rows:
   a=ease((t-float(start))/.42)*ease((float(end)-t)/.45)
   if a:
    layer=caption(s[lang]);out.paste(layer,(0,1170),layer.getchannel('A').point(lambda x:x*a))
  yield out
def render(fn,name,length):
 pipes=[subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-c:v','libx264','-threads','2','-preset','veryfast','-crf','16','-movflags','+faststart',name+'-'+l+'.mp4'],stdin=subprocess.PIPE) for l in ['FR','EN']]
 for n in range(length*30):
  if n%300==0:print(n,flush=True)
  for p,im in zip(pipes,fn(n/30)):p.stdin.write(im.tobytes())
 for p in pipes:p.stdin.close();assert p.wait()==0
if __name__=='__main__':render(film,'Capsule-artistique',100)

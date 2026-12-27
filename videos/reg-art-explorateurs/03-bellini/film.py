from PIL import Image,ImageDraw,ImageFilter,ImageFont
from functools import lru_cache
import sys,math,subprocess,csv,os
from pathlib import Path
from frise import ff
from bisect import bisect_right
ROOT=Path('sources')
LANG=['FR','EN']
W,H=1080,1920
gold='#ffd890';ivory='#fff9ee'
lines=[l.strip().split('|') for l in open('recit.txt',encoding='utf8')]
# Each path is expressed in the 3000 px reference view.
# time, camera centre x, y, field width
paths=[
('vue-ensemble','François et la lumière',[(0,1854,1565,520),(9.3,1780,1734,970),(17.9,662,1140,1000)]),
('prairie','Du pré au bec du héron',[(17.1,630,1231,555),(19,630,1231,555),(22.55,738,1242,335),(27.2,478,1251,549),(28.9,478,1251,549),(32.85,370,1300,275),(35.65,367,1305,266)]),
('vue-ensemble','Retour vers la main',[(34.35,1745,1747,895),(39.8,1580,1932,479),(41.2,1575,1945,454)]),
('rochers','Dans la fissure',[(40.2,1579,1980,430),(43.5,1570,1972,417),(47.96,1579,2073,179),(51.8,1579,2065,148),(55.2,1551,1994,378)]),
('vue-ensemble','Les deux abris',[(54.15,1551,1994,378),(60.7,1726,1847,812),(66.2,1690,1890,770),(70.75,1678,1914,752)]),
('Anges','Les deux explorateurs',[(69.6,0,0,0),(75,0,0,0)])]
switches=[(17.1,17.9),(34.35,35.65),(40.2,41.2),(54.15,55.2),(69.6,70.75)]
# Keep the transitions between scales on the same detail.
paths[0][2][-1]=(17.9,630,1231,555)
paths[2][2][-2:]=[(40.2,1579,1980,430),(41.2,1579,1980,430)]
paths[3][2][-1]=(55.2,1551,1994,378)
def sm(a):
 a=min(1,max(0,a));return a*a*(3-2*a)
def camera(j,t):
 ks=paths[j][2]
 k=min(len(ks)-2,max(0,bisect_right([x[0] for x in ks],t)-1))
 a,b=ks[k:k+2];u=sm((t-a[0])/(b[0]-a[0]))
 x,y,w=[l+(r-l)*u for l,r in zip(a[1:],b[1:])]
 h=w*16/9
 y=min(2626-h/2,max(y,10+h/2))
 return x-w/2,y-h/2,x+w/2,y+h/2
@lru_cache(None)
def source(n):
 p=Image.open(ROOT/(n+'.jpg')).convert('RGB')
 return p
@lru_cache(None)
def layer(s,big=False):
 ls=s.split('/')
 for size in range(84 if big else 77,39,-1):
  font=ff(size)
  if max(font.getlength(l) for l in ls)<714:break
 im=Image.new('RGBA',(900,300));d=ImageDraw.Draw(im)
 for y,l in zip([103,206] if len(ls)==2 else [151],ls):
  d.text((475,y+4),l,font=font,anchor='mm',fill='black',stroke_width=6)
 im=im.filter(ImageFilter.GaussianBlur(6))
 for y,l in zip([103,206] if len(ls)==2 else [151],ls):
  ImageDraw.Draw(im).text((475,y),l,font=font,anchor='mm',fill=gold if big else ivory,stroke_width=1,stroke_fill='#251d1680')
 return im
@lru_cache(None)
def finale(en):
 p=Image.new('RGB',(W,H),'#10263a')
 a=source('Anges').resize((1080,427),Image.Resampling.LANCZOS)
 p.paste(a,(0,553))
 d=ImageDraw.Draw(p)
 for y,s,z,c in [(318,'Reg’Art Explorateurs',78,gold),(437,'Giovanni Bellini · St. Francis in the Desert' if en else 'Giovanni Bellini · Saint François dans le désert',48,ivory),(1114,'Open your eyes,' if en else 'Ouvre les yeux,',76,ivory),(1212,'art is full of hidden treasures!' if en else 'l’art cache des trésors !',61,ivory),(1340,'regarder-art.fr',57,gold)]:
  while ff(z).getlength(s)>755:z-=1
  d.text((475,y),s,font=ff(z),anchor='mm',fill=c)
 return p
def view(j,t):
 n=paths[j][0]
 if n=='Anges':return None
 im=source(n)
 x,y,k={'vue-ensemble':(0,0,1),'prairie':(50,720,5),'rochers':(1150,1590,10)}[n]
 box=tuple((a-b)*k for a,b in zip(camera(j,t),(x,y,x,y)))
 assert min(box)>=0 and box[2]<=im.width+.1 and box[3]<=im.height+.1,(n,box)
 return im.resize((W,H),Image.Resampling.BILINEAR,box=box)
@lru_cache(None)
def shade(q):
 mask=Image.new('L',(1,780));mask.putdata([round(167*sm(i/280)*sm((780-i)/370)*q/30) for i in range(780)])
 return mask.resize((1080,780))
def frame(t):
 j=sum(t>=b for a,b in switches)
 p=view(j,t)
 final=0
 if j<5:
  a,b=switches[j]
  if t>a:
   u=sm((t-a)/(b-a))
   if j==4:final=u
   else:p=Image.blend(p,view(j+1,t),u)
 if p is not None:
  
  if t<.24:p=Image.blend(Image.new('RGB',p.size,'#102133'),p,.6+.4*sm(t/.24))
 row=None
 for r in lines:
  a,b=map(float,r[:2])
  if a<=t<b:
   row=r;alpha=sm((t-a)/.33)*sm((b-t)/.4)
   break
 if row:p.paste('#060d16',(0,931,W,1711),shade(round(30*alpha)))
 for en in range(2):
  if j==5:q=finale(en)
  else:
   q=p.copy()
   if row:
    txt=layer(row[2+en],row==lines[0] or row==lines[10])
    q.paste(txt,(0,1124),txt.getchannel('A').point(lambda k:round(k*alpha)))
   if final:q=Image.blend(q,finale(en),final)
  yield q
def proof():
 for en in range(2):
  with open('controle/Textes-'+LANG[en]+'.csv','w') as f:
   writer=csv.writer(f);writer.writerow(['s','texte','x0','y0','x1','y1'])
   for r in lines:
    x,y,a,b=layer(r[2+en],r in (lines[0],lines[10])).getchannel('A').point(lambda i:255 if i>92 else 0).getbbox()
    writer.writerow([r[0],r[2+en],x,y+1124,a,b+1124])
    if not (x>=90 and a<=860 and y+1124>=1160 and b+1124<=1390):print(r[2+en],x,y+1124,a,b+1124)
 for t in range(2250):
  for j,(n,_,ks) in enumerate(paths[:5]):
   if ks[0][0]<=t/30<=ks[-1][0]:
    x,y,r,b=camera(j,t/30)
    a,c,d,e={'vue-ensemble':(0,0,3000,2632),'prairie':(50,720,1050,1780),'rochers':(1150,1590,1850,2390)}[n]
    assert x>=a and y>=c and r<=d and b<=e,(n,t/30,x,y,r,b)
 sheets=[Image.new('RGB',(1125,1600)) for l in LANG]
 for j,t in enumerate([2.5,7,12,16,19,22,26,29.3,33,37,41,44,47.5,51,55,60,64,68,71,74]):
  for en,q in enumerate(frame(t)):
   sheets[en].paste(q.resize((225,400)),((j%5)*225,(j//5)*400))
   if t==2.5:q.save('Vignette-'+LANG[en]+'.jpg',quality=95)
   if t==51 and not en:q.save('controle/Detail-lapin.jpg',quality=95)
 for l,p in zip(LANG,sheets):p.save('controle/Plans-'+l+'.jpg',quality=93)
if __name__=='__main__':
 if len(sys.argv)==1:proof()
 else:
  procs=[subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-c:v','libx264','-threads','2','-preset','veryfast','-crf','17','-maxrate','8200k','-bufsize','16400k','-movflags','+faststart','Bellini-'+l+'.mp4'],stdin=subprocess.PIPE) for l in LANG]
  for n in range(2250):
   if n%300==0:print(n,flush=True)
   for pipe,q in zip(procs,frame(n/30)):pipe.stdin.write(q.tobytes())
  for proc in procs:proc.stdin.close();assert proc.wait()==0

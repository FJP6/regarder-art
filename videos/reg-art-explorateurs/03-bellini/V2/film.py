from PIL import Image,ImageDraw,ImageFilter,ImageFont
from functools import lru_cache
import sys,math,subprocess,csv,os
from pathlib import Path
@lru_cache(None)
def ff(n):
 f=ImageFont.truetype('../sources/caveat.ttf',n)
 f.set_variation_by_name('Bold')
 return f
from bisect import bisect_right
ROOT=Path('../sources')
LANG=['FR','EN']
W,H=1080,1920
gold='#ffd890';ivory='#fff9ee'
lines=[l.strip().split('|') for l in open('recit.txt',encoding='utf8')]
# Each path is expressed in the 3000 px reference view.
# time, camera centre x, y, field width
paths=[
('vue-ensemble','François face à la lumière',[(0,1854,1565,520),(5.7,1780,1734,970)]),
('tableau','Vue intégrale',[(4.7,0,0,0),(11.5,0,0,0)]),
('prairie','De l’âne au berger, puis au héron',[(10.6,612,1232,565),(14.6,612,1232,565),(18.7,741,1288,323),(20,741,1288,323),(24.5,418,1175,487),(28.4,352,1131,362),(30.7,352,1131,362),(34.5,371,1253,455),(38.4,357,1332,245),(41.1,358,1333,238)]),
('eau','Le filet d’eau et l’oiseau',[(40.3,219,2000,409),(43.2,178,2126,311),(47.9,134,2254,183),(51.1,129,2300,111),(52.5,129,2300,111)]),
('tableau','Retour au tableau entier',[(51.6,0,0,0),(57.6,0,0,0)]),
('vue-ensemble','Retour près de François',[(56.8,1770,1730,1000),(63.1,1690,1860,813),(66.2,1579,1979,433),(66.8,1579,1979,433)]),
('rochers','Révélation sous la main',[(66.2,1579,1979,433),(66.8,1579,1979,433),(68.9,1579,2065,153),(71.1,1579,2065,145)]),
('Anges','Les deux explorateurs',[(70.35,0,0,0),(75,0,0,0)])]
switches=[(4.7,5.7),(10.6,11.5),(40.3,41.1),(51.6,52.5),(56.8,57.6),(66.2,66.8),(70.35,71.1)]
@lru_cache(None)
def wide():
 im=Image.new('RGB',(1080,1920),'#10263a')
 im.paste(source('vue-ensemble').resize((1080,948),Image.Resampling.LANCZOS),(0,300))
 ImageDraw.Draw(im).text((475,237),'Giovanni Bellini',font=ff(69),anchor='mm',fill=gold)
 return im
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
 p=Image.open((Path('.') if n=='eau' else ROOT)/(n+'.jpg')).convert('RGB')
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
 if n=='tableau':return wide().copy()
 im=source(n)
 x,y,k={'vue-ensemble':(0,0,1),'eau':(5,1590,6),'prairie':(50,720,5),'rochers':(1150,1590,10)}[n]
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
 if j<7:
  a,b=switches[j]
  if t>a:
   u=sm((t-a)/(b-a))
   if j==6:final=u
   else:p=Image.blend(p,view(j+1,t),u)
 if p is not None:
  
  if t<.24:p=Image.blend(Image.new('RGB',p.size,'#102133'),p,.6+.4*sm(t/.24))
 row=None
 for r in lines:
  a,b=map(float,r[:2])
  if a<=t<b:
   row=r;alpha=sm((t-a)/.33)*sm((b-t)/.4)
   break
 top=1124
 if row:
  if row in (lines[1],lines[10]):top=1176
  else:
   if row in (lines[9],lines[-1]):top=270
   p.paste('#060d16',(0,top-193,W,top+587),shade(round(30*alpha)))
 for en in range(2):
  if j==7:q=finale(en)
  else:
   q=p.copy()
   if row:
    txt=layer(row[2+en],row==lines[0] or row==lines[-1])
    q.paste(txt,(0,top),txt.getchannel('A').point(lambda k:round(k*alpha)))
   if final:q=Image.blend(q,finale(en),final)
  yield q
def poster(en):
 p=source('vue-ensemble').resize((1080,1920),Image.Resampling.LANCZOS,box=(1120,830,2056,2494))
 m=Image.new("L",(1,H));m.putdata([int(194*sm((940-y)/520)) for y in range(H)])
 p.paste('#07192a',(0,0,W,H),m.resize(p.size))
 d=ImageDraw.Draw(p)
 for y,word,z,color in [(331,'Reg’Art Explorateurs',56,gold),(492,'Can you spot' if en else 'Mais où est donc',109,ivory),(647,'the rabbit?' if en else 'le lapin ?',157,gold)]:
  while ff(z).getlength(word)>745:z-=1
  d.text((475,y),word,font=ff(z),anchor='mm',fill=color,stroke_width=2,stroke_fill='#162331')
 return p
def proof():
 for en in range(2):
  poster(en).save('Vignette-'+LANG[en]+'.jpg',quality=96,subsampling=0)
  with open('controle/Textes-'+LANG[en]+'.csv','w') as f:
   writer=csv.writer(f);writer.writerow(['s','texte','x0','y0','x1','y1'])
   for r in lines:
    top=270 if r in (lines[9],lines[-1]) else 1176 if r in (lines[1],lines[10]) else 1124
    x,y,a,b=layer(r[2+en],r in (lines[0],lines[-1])).getchannel('A').point(lambda i:255 if i>92 else 0).getbbox()
    writer.writerow([r[0],r[2+en],x,y+top,a,b+top])
    assert x>=90 and a<=860 and y+top>=250 and b+top<=1395,(r[2+en],x,y+top,a,b+top)
 for t in range(2250):
  for j,(n,_,ks) in enumerate(paths):
   if n in ('tableau','Anges'):continue
   if ks[0][0]<=t/30<=ks[-1][0]:
    x,y,r,b=camera(j,t/30)
    a,c,d,e={'eau':(5,1590,535,2420),'vue-ensemble':(0,0,3000,2632),'prairie':(50,720,1050,1780),'rochers':(1150,1590,1850,2390)}[n]
    assert x>=a and y>=c and r<=d and b<=e,(n,t/30,x,y,r,b)
 sheets=[Image.new('RGB',(1125,1600)) for l in LANG]
 for j,t in enumerate([2.5,7,13,16,19,23,26,29.3,33,38.5,42,46,49,55,59,63,66.5,69,72,0]):
  for en,q in enumerate(frame(t)):
   if j==19:q=poster(en)
   sheets[en].paste(q.resize((225,400)),((j%5)*225,(j//5)*400))
 for l,p in zip(LANG,sheets):p.save('controle/Plans-'+l+'.jpg',quality=93)
if __name__=='__main__':
 if len(sys.argv)==1:proof()
 else:
  procs=[subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-c:v','libx264','-threads','2','-preset','superfast','-crf','17','-maxrate','8200k','-bufsize','16400k','-movflags','+faststart','Bellini-'+l+'.mp4'],stdin=subprocess.PIPE) for l in LANG]
  for n in range(2250):
   if n%300==0:print(n,flush=True)
   for pipe,q in zip(procs,frame(n/30)):pipe.stdin.write(q.tobytes())
  for proc in procs:proc.stdin.close();assert proc.wait()==0

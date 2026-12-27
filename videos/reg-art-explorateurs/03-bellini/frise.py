from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import math
from pathlib import Path
C='#ffcf80';I='#fff5df';B='#10151b'
root=Path('sources')
pics=['Bellini','Anges','Bening','Arcimboldo']
@lru_cache(None)
def ff(n,serif=False,italic=False):
 if serif:return ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-'+('Italic' if italic else 'Regular')+'.ttf',n)
 f=ImageFont.truetype('sources/caveat.ttf',n);f.set_variation_by_name('Bold');return f
def text(p,x,y,s,size,color=I,width=652,serif=False,it=False,center=False):
 while ff(size,serif,it).getlength(s)>width:size-=1
 f=ff(size,serif,it)
 d=ImageDraw.Draw(p);d.text((x,y),s,font=f,fill=color,anchor='mm' if center else 'lm',stroke_width=1,stroke_fill='#0c131d')
def grad(p):
 mask=Image.new('L',(270,480))
 mask.putdata([int(255*min(.98,.05+.78*max(0,min(1,(y-187)/101))+.64*max(0,1-x/72)**1.5)) for y in range(480) for x in range(270)])
 p.paste((7,13,22),(0,0,1080,1920),mask.resize(p.size))
dates=[1477,1512.5,1525,1590]
def axis(p,k):
 d=ImageDraw.Draw(p)
 focus=(dates+[2020])[k]
 scale=1 if k==-1 else 8.6
 x=129; y=726
 d.line((x,300,x,1360),'#e6d9ba',3)
 for i in range(-95,100):
  yy=round(y+(focus-i*25)*scale)
  if yy<305 or yy>1350:continue
  if k==-1 and i*25>1900:continue
  d.line((x-9,yy,x+9,yy),I,2)
  if k==-1 and i%4==0:text(p,x+36,yy,str(i*25),37,I,110,True)
 for j,dt in enumerate(dates):
  yy=round(y+(focus-dt)*scale)
  if 305<=yy<=1340 and k!=-1:d.ellipse((x-8,yy-8,x+8,yy+8),fill=C)
 d.ellipse((x-20,y-20,x+20,y+20),fill=B,outline=C,width=3)
 d.ellipse((x-11,y-11,x+11,y+11),fill=C)
@lru_cache(None)
def bg(k):
 im=Image.open(root/(pics[k]+'.jpg'))
 x,y,w=[(1800,1760,900),(1240,657,734),(2730,1990,1050),(1120,1380,1510)][k]
 if k==1:
  w=785;x=1250;y=702
 h=w*16/9
 x=min(im.width-w,max(0,x-w/2));y=min(im.height-h,max(0,y-h/2))
 p=im.resize((1080,1920),Image.Resampling.LANCZOS,box=(x,y,x+w,y+h));grad(p);return p
def card(k,en):
 def tr(a,b):return b if en else a
 p=Image.new('RGB',(1080,1920),B)
 if k==-1:
  axis(p,k)
  text(p,217,725,tr('Vous êtes ici','You are here'),64,C,605,True)
  text(p,313,905,tr('Remonter','Back in'),84,I,535,True,True)
  text(p,313,999,tr('le temps','time'),84,I,535,True,True)
 elif k<4:
  p=bg(k).copy();axis(p,k)
  date=['1476–1478','1512–1513','1525','1590'][k]
  text(p,198,1000,tr('vers','c.'),53,C,430,True,True)
  text(p,194,1090,date,118,C,676,True)
  text(p,198,1213,['Giovanni Bellini',tr('Raphaël','Raphael'),'Simon Bening','Giuseppe Arcimboldo'][k],75,I)
  text(p,198,1310,[tr('Saint François dans le désert','St. Francis in the Desert'),tr('La Madone Sixtine · détail','Sistine Madonna · detail'),tr('L’Adoration des mages','The Adoration of the Magi'),tr('Le Jardinier','The Gardener')][k],56,C,660,True,True)
 else:
  text(p,471,350,tr('Crédits','Credits'),77,C,720,True,False,True)
  for j,(artist,place,src) in enumerate([('Giovanni Bellini','The Frick Collection, New York','Google Art Project · Wikimedia Commons'),(tr('Raphaël','Raphael'), 'Gemäldegalerie Alte Meister, '+tr('Dresde','Dresden'),'Wikimedia Commons · Raffael 051'),('Simon Bening','National Gallery of Art, Washington','Woodner Collection · CC0'),('Giuseppe Arcimboldo','Museo Civico Ala Ponzone, '+tr('Crémone','Cremona'),'Wikimedia Commons · Arcimboldo Vegetables')][(k-4)*2:(k-3)*2]):
   yy=590+j*345
   text(p,475,yy,artist,68,C,750,False,False,True)
   text(p,475,yy+95,place,50,I,760,False,False,True)
   text(p,475,yy+167,src,45,I,760,False,False,True)
  text(p,475,1300,tr('Reproductions du domaine public','Public domain reproductions'),48,C,739,True,True,True)
 return p
if __name__=='__main__':
 for en,lang in enumerate(['FR','EN']):
  a=Image.new('RGB',(1456,1302),'#203349')
  for j,k in enumerate([-1,0,1,2,3,4,5]):
   p=card(k,en);p.save('controle/Frise-%s-%d.jpg'%(lang,j),quality=91)
   a.paste(p.resize((351,624)),(5+363*(j%4),9+(j//4)*646))
  for j,s in enumerate(['Reg’Art','Explorateurs','Bellini','FR · EN']):
   text(a,1266,835+67*j,s,51,C if j<2 else I,340,False,False,True)
  a.save('controle/Apercu-Frise-'+lang+'.jpg',quality=93)

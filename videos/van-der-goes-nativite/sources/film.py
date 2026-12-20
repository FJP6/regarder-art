"""Rendus validés : python -B sources/film.py [--frise|--capsule|--planches].
Sans option : les quatre MP4. Contrôles muets sans texte hors du dépôt.
Coordonnées caméra dans la reproduction originale 1800 × 1507, sans retouche.
"""
from pathlib import Path
import csv,json,sys,subprocess,math
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFilter,ImageFont
import frise
ROOT=Path(__file__).resolve().parents[1]
W,H,FPS=1080,1920,30
DURATION=125
painting=Image.open(ROOT/'reproductions/van-der-goes.jpg').convert('RGB')
assert painting.size==(1800,1507)
# Surface neutre précalculée : le rééchantillonnage reste isotrope et sous-pixel.
canvas=Image.new('RGB',(5000,6500),(12,15,17));canvas.paste(painting,(1600,2000))
KEYS=[(0,1450,650,1100),(12,1460,640,1080),
 (16,1600,370,700),(20,1670,250,450),(23,1660,270,480),
 (28,1160,910,1500),(33,1000,1110,1250),
 (39,470,1310,1750),(45,420,1350,1700),
 (50,830,1250,1700),(55,1320,1250,1150),(59,1300,1260,1120),
 (65,810,1420,980),(72,790,1425,800),(78,790,1425,780),
 (83,865,1430,720),(90,870,1430,700),
 (96,970,1400,950),(103,970,1400,960),
 (108,1050,1240,1200),(113,1000,1200,1800),(125,900,1200,3200)]
ROWS=list(csv.DictReader((ROOT/'documents/tableau-chronometre-capsule.csv').open()))

def smooth(u):
 u=max(0,min(1,u));return u*u*u*(10+u*(-15+6*u))

def camera_values(t):
 # Hermite cubique : vitesse continue, les clés ne dépendent pas des phrases.
 t=max(0,min(125,t))
 i=next((i for i in range(len(KEYS)-1) if KEYS[i][0]<=t<=KEYS[i+1][0]),len(KEYS)-2)
 a,b=KEYS[i:i+2];u=(t-a[0])/(b[0]-a[0]);dt=b[0]-a[0]
 out=[]
 for k in range(1,4):
  def velocity(j):
   if j in [0,len(KEYS)-1]:return 0
   # Tension douce pour limiter les excursions entre deux motifs.
   return .55*(KEYS[j+1][k]-KEYS[j-1][k])/(KEYS[j+1][0]-KEYS[j-1][0])
  out.append((2*u**3-3*u*u+1)*a[k]+(u**3-2*u*u+u)*dt*velocity(i)+(-2*u**3+3*u*u)*b[k]+(u**3-u*u)*dt*velocity(i+1))
 return out

def camera(t):
 cx,cy,ch=camera_values(t);cw=ch*W/H
 return canvas.resize((W,H),Image.Resampling.BICUBIC,box=(1600+cx-cw/2,2000+cy-ch/2,1600+cx+cw/2,2000+cy+ch/2))

@lru_cache(None)
def font(n):
 f=ImageFont.truetype(str(ROOT/'sources/caveat.ttf'),n);f.set_variation_by_name('Bold');return f

CHECKS=[]
@lru_cache(None)
def caption(s):
 words=s.split();d=ImageDraw.Draw(Image.new('RGBA',(W,H)))
 for n in range(76,53,-1):
  f=font(n)
  options=[' '.join(words)] if f.getlength(' '.join(words))<=708 else [ ' '.join(words[:i])+'\n'+' '.join(words[i:]) for i in range(1,len(words)) ]
  options=[o for o in options if max(f.getlength(l) for l in o.split('\n'))<=708]
  options.sort(key=lambda o:abs(f.getlength(o.split('\n')[0])-f.getlength(o.split('\n')[-1])))
  if not options:continue
  s2=options[0];pos=(475,1210)
  im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
  kw=dict(text=s2,font=f,anchor='ma',align='center',spacing=9)
  d.multiline_text((477,1213),fill=(0,0,0,235),stroke_width=3,**kw)
  im=im.filter(ImageFilter.GaussianBlur(5))
  ImageDraw.Draw(im).multiline_text(pos,fill='white',stroke_width=1,stroke_fill=(25,25,20,160),**kw)
  box=im.getbbox()
  if box[0]>=100 and box[1]>=1190 and box[2]<=850 and box[3]<=1430:
   CHECKS.append(dict(original=s,affiche=s2,size=n,bbox=box,ancre=pos));return im
 raise ValueError(('Texte hors des marges',s))

mask=Image.new('L',(1,H));mask.putdata([round(150*math.exp(-((y-1300)/145)**4)) for y in range(H)])
mask=mask.resize((W,H));shade=Image.new('RGB',(W,H),(0,0,0))

def frame(t,l,base=None):
 im=camera(t) if base is None else base.copy()
 for row in ROWS:
  a,b=float(row['debut_s']),float(row['fin_s'])
  if a<=t<b:
   alpha=smooth((t-a)/.28)*smooth((b-t)/.28)
   layer=caption(row[['FR','EN'][l]])
   im=Image.composite(shade,im,mask.point(lambda p:round(p*alpha)))
   im.paste(layer,(0,0),layer.getchannel('A').point(lambda p:round(p*alpha)))
   break
 return im

def encoder(path,size=(W,H),crf='19'):
 return subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}','-r','30','-i','-',
  '-an','-vf','scale=out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-threads','2','-crf',crf,
  '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)

def finish(p):
 p.stdin.close();assert p.wait()==0

def render_capsule():
 for r in ROWS:
  for l in ['FR','EN']:caption(r[l])
 pipes=[encoder(ROOT/f'Capsule artistique {lang}.mp4') for lang in ['FR','EN']]
 # Fichier de contrôle, pas un cinquième MP4 livré.
 silent=encoder('/workspace/van-der-goes-sans-textes.mov',(540,960),'23')
 def images(n):
  t=n/FPS;base=camera(t)
  return [frame(t,l,base).tobytes() for l in [0,1]]+[base.resize((540,960),Image.Resampling.LANCZOS).tobytes()]
 with ThreadPoolExecutor(max_workers=4) as pool:
  for begin in range(0,DURATION*FPS,8):
   for n,outputs in zip(range(begin,min(begin+8,DURATION*FPS)),pool.map(images,range(begin,min(begin+8,DURATION*FPS)))):
    for p,data in zip(pipes+[silent],outputs):p.stdin.write(data)
    if n%300==0:print('Capsules',round(n/FPS),flush=True)
 for p in pipes+[silent]:finish(p)
 (ROOT/'controle/typographie-capsule.json').write_text(json.dumps(CHECKS,ensure_ascii=False,indent=2))
 (ROOT/'controle/camera.json').write_text(json.dumps(KEYS,indent=2))

def render_frise():
 for l,lang in enumerate(['FR','EN']):
  p=encoder(ROOT/f'Frise chronologique {lang}.mp4')
  for n in range(600):p.stdin.write(frise.frame(n/30,l).tobytes())
  finish(p);print('Frise',lang,flush=True)

def planches():
 times=[2,20,30,43,56,70,85,98,110,124]
 for l,lang in enumerate(['FR','EN']):
  for with_text in [True,False]:
   board=Image.new('RGB',(1800,1360),(12,15,17));d=ImageDraw.Draw(board)
   for j,t in enumerate(times):
    im=frame(t,l) if with_text else camera(t)
    if with_text:im.save(ROOT/f'controle/Film-{lang}-{t:03}s.png')
    board.paste(im.resize((360,640),Image.Resampling.LANCZOS),(360*(j%5),680*(j//5)))
    d.text((360*(j%5)+10,680*(j//5)+640),str(t)+' s',font=font(30),fill='white')
   board.save(ROOT/f'controle/Film-{lang}-{"textes" if with_text else "sans-textes"}.jpg',quality=94)
  im=camera(4);im=Image.composite(shade,im,mask)
  d=ImageDraw.Draw(im)
  for text,y,n in [('Hugo van der Goes',1180,80),(['Le sacré dans','The sacred in'][l],1290,72),(['le quotidien','everyday life'][l],1375,72)]:
   d.text((475,y),text,font=font(n),fill='white',anchor='mm',stroke_width=2,stroke_fill=(0,0,0))
  im.save(ROOT/f'Vignette-{lang}.jpg',quality=96,subsampling=0)
 # Planche sociale complémentaire pour les capsules, texte visible et motif délicat.
 board=Image.new('RGB',(1080,960),'#132E44')
 for j,(t,l) in enumerate([(43,0),(70,1),(85,0)]):
  im=frame(t,l);d=ImageDraw.Draw(im)
  for box in [(0,0,1080,250),(900,400,1080,1600),(0,1450,1080,1920)]:d.rectangle(box,fill='#3E3E3E')
  d.rectangle((100,1190,850,1430),outline='#50FFB4',width=4)
  for y in [700,890,1080]:d.ellipse((953,y,1023,y+70),outline='white',width=4)
  board.paste(im.resize((360,640)),(360*j,0))
 d=ImageDraw.Draw(board)
 d.text((45,720),'Capsules : chaussure / fleurs / verre',font=font(50),fill='white')
 d.text((45,800),'Vert : bloc de textes fixe — gris : interfaces',font=font(43),fill='white')
 board.save(ROOT/'controle/Capsule-marges-interfaces.jpg',quality=95)

if __name__=='__main__':
 args=sys.argv[1:]
 if not args or '--planches' in args:planches()
 if not args or '--capsule' in args:render_capsule()
 if not args or '--frise' in args:render_frise()

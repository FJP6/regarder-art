"""Frise de Regarder l’Art, modèle Arcimboldo V2.
Échelle temporelle sur la verticale entière, peintures en plein écran recadrées
sans déformation, dates à grande taille, fond bleu. Exports MP4 muets FR et EN.
Python Pillow, NumPy et ffmpeg (libx264). Utiliser --layout original, tableaux ou arcimboldo.
"""
from pathlib import Path
from functools import lru_cache
import argparse, json, math, subprocess as sp, sys, hashlib
from PIL import Image,ImageDraw,ImageFont
import numpy as np
W,H,FPS=1080,1920,30
BLUE=(19,46,68); GOLD=(255,209,131); IVORY=(255,248,232); PALE=(235,235,219)
R=Path(__file__).resolve().parents[1]
FONT='/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf'; ITALIC=FONT.replace('Regular','Italic')
if not Path(FONT).exists(): FONT='/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'; ITALIC=FONT.replace('Regular','Italic')
@lru_cache(None)
def ft(n,italic=False):return ImageFont.truetype(ITALIC if italic else FONT,n)
def tx(d,xy,s,n,col=IVORY,mw=800,anchor='lt',italic=False,stroke=0):
 while ft(n,italic).getlength(s)>mw and n>22:n-=1
 d.text(xy,s,font=ft(n,italic),fill=col,anchor=anchor,stroke_width=stroke,stroke_fill=(8,15,21))
def ease(x):x=max(0,min(1,x));return x*x*(3-2*x)
# année de position, libellé complet et cartouche approximatif (distinct si nécessaire).
# Cadrage au centre du sujet principal, échelle 1 = remplissage du canevas.
DATA=[(1478,'1478',True,'Hugo van der Goes','Hugo van der Goes','L’Adoration des bergers','The Adoration of the Shepherds','Le sacré dans le quotidien.','The sacred in everyday life.','van-der-goes.jpg',(.55,.50,1.0),(.57,.53,1.035)),(1530,'1530',True,'Corrège','Correggio','La Nuit','The Holy Night','L’enfant devient lumière.','The child becomes light.','correge.jpg',(.57,.50,1.0),(.58,.52,1.03)),(1613,'1612–1614',False,'Le Greco','El Greco','L’Adoration des bergers','The Adoration of the Shepherds','La lumière spirituelle.','Spiritual light.','greco.jpg',(.50,.50,1.0),(.50,.51,1.025)),(1646.5,'1645–1648',True,'Georges de La Tour','Georges de La Tour','Le Nouveau-Né','The Newborn Child','La lumière de l’intimité.','The light of intimacy.','la-tour.jpg',(.49,.50,1.0),(.50,.51,1.018))]
PIC=[Image.open(R/'reproductions'/a[9]).convert('RGB') for a in DATA]
BKG=Image.new('RGB',(W,H),BLUE)
@lru_cache(None)
def veil():
 yy=np.linspace(0,1,H)[:,None];xx=np.linspace(0,1,W)[None,:]
 # Dégradé local bleu profond, sans bande noire ni modification des couleurs du fichier source.
 bottom=np.clip((yy-.49)/.48,0,1);bottom=bottom*bottom*(3-2*bottom)*232
 left=(1-np.clip(xx/.205,0,1))**1.25*148
 im=Image.new('RGBA',(W,H),BLUE);im.putalpha(Image.fromarray(np.maximum(bottom,left).astype('uint8')));return im

def picture(i,u):
 a=PIC[i];sw,sh=a.size;s0=DATA[i][10];s1=DATA[i][11];q=ease(u);cx,cy,z=[x+(y-x)*q for x,y in zip(s0,s1)];s=max(W/sw,H/sh)*z
 ox=max(0,min(sw-W/s,cx*sw-W/(2*s)));oy=max(0,min(sh-H/s,cy*sh-H/(2*s)))
 # Pas de fond visible, pas de déformation, interpolation bilinéaire des reproductions.
 return a.transform((W,H),Image.Transform.AFFINE,(1/s,0,ox,0,1/s,oy),Image.Resampling.BILINEAR)

def layout(name):
 if name=='arcimboldo':return 4,8,0,0
 if name=='tableaux':return 2,4.5,0,0
 return 2,3,3,3

def axes(im,year,scale,cy,show_here=False,l=0):
 d=ImageDraw.Draw(im);x=112;top=25;bot=1895;d.line((x,top,x,bot),fill=GOLD,width=2)
 if scale<3.1:major,minor=100,10
 elif scale<6.0:major,minor=50,10
 elif scale<13:major,minor=25,5
 elif scale<25:major,minor=10,2
 else:major,minor=5,1
 for yr in range(1200,2031,minor):
  y=cy+(year-yr)*scale
  if y<top+2 or y>bot-2:continue
  ismajor=yr%major==0;length=27 if ismajor else 12
  d.line((x-length,y,x,y),fill=PALE if ismajor else GOLD,width=2 if ismajor else 1)
  if ismajor and abs(y-cy)>36 and not any(abs(y-(cy+(year-q[0])*scale))<30 for q in DATA):tx(d,(x+18,y),str(yr),30,PALE,105,'lm',stroke=1)
 for r in DATA:
  y=cy+(year-r[0])*scale
  if top+6<y<bot-6 and abs(y-cy)>15:
   d.ellipse((x-6,y-6,x+6,y+6),fill=GOLD)
   tx(d,(x+18,y),r[1][:4],28,GOLD,95,'lm',stroke=1)
 d.ellipse((x-11,cy-11,x+11,cy+11),fill=GOLD,outline=IVORY,width=2)
 if show_here:tx(d,(x+35,cy),('Vous êtes ici','You are here')[l],55,IVORY,710,'lm',True)

def scene(t,l,mode):
 intro,slot,cta,cred=layout(mode);end=intro+slot*len(DATA);total=end+cta+cred
 if t<intro:
  im=BKG.copy();u=ease((t-intro*.28)/(intro*.72));year=2026+(DATA[0][0]-2026)*u;scale=2.5*(7.6/2.5)**u;cy=285+(825-285)*u;axes(im,year,scale,cy,l=l,show_here=t<intro*.55)
  d=ImageDraw.Draw(im)
  a=('Remonter','Back in')[l];b=('le temps','time')[l]
  tx(d,(545,825),a,86,IVORY,650,'mm',True);tx(d,(545,922),b,86,IVORY,650,'mm',True)
  return im
 if t<end:
  i=min(len(DATA)-1,int((t-intro)/slot));local=(t-intro)-i*slot;u=local/slot;r=DATA[i];fade=min(.72,slot*.22);v=ease(local/fade)
  im=picture(i,u)
  if i and local<fade:im=Image.blend(picture(i-1,1),im,v)
  elif i==0 and local<fade:im=Image.blend(BKG,im,v)
  im=Image.alpha_composite(im.convert('RGBA'),veil()).convert('RGB')
  year=(DATA[i-1][0] +(r[0]-DATA[i-1][0])*v) if i else r[0];axes(im,year,7.6,825,l=l)
  d=ImageDraw.Draw(im);x=218
  # Année principale blanche et très grande (180 px), verso du modèle Arcimboldo.
  if r[2]:tx(d,(x,1138),('VERS','C.')[l],33,GOLD,700)
  tx(d,(x,1185),r[1],184,IVORY,755,stroke=1)
  tx(d,(x,1390),r[3+l],64,IVORY,755,stroke=1)
  tx(d,(x,1465),r[5+l],49,IVORY,755,italic=True,stroke=1)
  tx(d,(x,1530),r[7+l],45,GOLD,755,italic=True,stroke=1)
  return im
 # Le lien et les crédits d’origine restent dans la version 20 s approuvée.
 im=BKG.copy();d=ImageDraw.Draw(im)
 if t<end+cta:
  tx(d,(540,550),('Regards croisés','Art in Dialogue')[l],73,IVORY,880,'mm');tx(d,(540,695),('La Nativité','The Nativity')[l],110,GOLD,875,'mm');tx(d,(540,840),('Une scène, huit regards','One scene, eight perspectives')[l],60,IVORY,850,'mm');tx(d,(540,1010),('Explorez le dossier','Explore the collection')[l],60,IVORY,850,'mm');tx(d,(540,1120),('regarder-art.fr/nativite.html','regarder-art.fr/en/nativite.html')[l],55,GOLD,880,'mm');tx(d,(540,1345),('Apprendre à voir, oser regarder.','Learn to see, dare to look.')[l],53,IVORY,880,'mm',True)
 else:
  tx(d,(540,485),('Crédits','Credits')[l],95,GOLD,850,'mm');rows=[('Offices · SKD · Prado · Rennes','Uffizi · SKD · Prado · Rennes')[l],'The Yorck Project · Klut / Estel · Prado','Wikimedia Commons',('Reproductions : domaine public','Reproductions: public domain')[l],'Regarder l’Art']
  for j,s in enumerate(rows):tx(d,(540,690+j*125),s,51,GOLD if j==4 else IVORY,880,'mm')
 return im

def run(mode,out,preview=False):
 intro,slot,cta,cred=layout(mode);dur=intro+slot*len(DATA)+cta+cred;out.mkdir(parents=True,exist_ok=True)
 ts=[.5]+[intro+slot*i+min(1.7,slot*.55) for i in range(len(DATA))]+([intro+slot*4+1,intro+slot*4+cta+1] if cta else [])
 for l,lang in enumerate(['FR','EN']):
  board=Image.new('RGB',(216*len(ts),384),BLUE)
  for j,t in enumerate(ts):board.paste(scene(t,l,mode).resize((216,384),Image.Resampling.LANCZOS),(216*j,0))
  board.save(out/f'Frise-{lang}-planche.jpg',quality=92)
  if preview:continue
  path=out/f'Frise chronologique {lang}.mp4'
  p=sp.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-threads','3','-crf','20','-maxrate','2400k','-bufsize','4800k','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=sp.PIPE)
  for n in range(round(dur*FPS)):
   p.stdin.write(scene(n/FPS,l,mode).tobytes())
  p.stdin.close();assert p.wait()==0;print(lang,'ok',flush=True)
  info=json.loads(sp.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(path)]));v=info['streams'][0];assert (v['width'],v['height'],v['codec_name'],v['pix_fmt'],v['r_frame_rate'])==(1080,1920,'h264','yuv420p','30/1');assert len(info['streams'])==1;assert abs(float(info['format']['duration'])-dur)<.04
  assert sp.run(['ffmpeg','-v','error','-xerror','-i',str(path),'-f','null','-']).returncode==0
  (out/f'verification-frise-{lang}.json').write_text(json.dumps({'codec':'h264','resolution':[W,H],'fps':FPS,'duration':dur,'audio':False,'decode':'OK','sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'layout':mode,'plein_ecran':True,'axe_vertical':[25,1895]},indent=2))
# Interface conservée pour sources/film.py.
def frame(t,l):return scene(t,l,'original')

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--layout',choices=['original','tableaux','arcimboldo'],default='original');p.add_argument('--out',type=Path,default=R);p.add_argument('--preview',action='store_true');a=p.parse_args();run(a.layout,a.out,a.preview)

from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageStat
from pathlib import Path
from functools import lru_cache
import json,subprocess,sys,math
ROOT=Path(__file__).resolve().parents[1]; A=ROOT/'sources/assets'
W,H,FPS=1080,1920,30
BG='#132E44'; GOLD='#FFD183'; BLUE='#C2D8ED'; WHITE='#fffdf5'
@lru_cache(None)
def font(n):
 f=ImageFont.truetype(str(A/'caveat.ttf'),n);f.set_variation_by_name('Bold');return f
paint=Image.open(A/'painting.jpg').convert('RGB');paint.thumbnail((3000,4075),Image.Resampling.LANCZOS)
# Coordinates are fractions of original image; height is a fraction of image height.
# Camera and text tracks are independent; quintic interpolation preserves C2 continuity.
keys=[(0,.52,.985,.74),(10,.53,.98,.77),(20,.5,.67,1.31),(25,.51,.65,1.17),(30,.48,.245,.52),(33,.30,.73,1.08),(38,.26,.79,1.12),(43,.80,.405,.56),(52,.85,.39,.56),(60,.5,.67,1.31),(66,.32,.49,.9),(71,.19,.29,.45),(76,.5,.67,1.31),(79,.5,.67,1.31),(85,.52,.985,.74),(90,.52,.985,.74)]
rows=[
(0,5,'Vous connaissez certainement\nces deux petits anges.','You probably recognise\nthese two little angels.'),
(5,10,'À la Renaissance,\non les appelle des putti.','In Renaissance art,\nthey are known as putti.'),
(10,15,'Mais connaissez-vous le tableau\nauquel ils appartiennent ?','But do you know the painting\nthey belong to?'),
(15,21,'Les rideaux s’ouvrent\nsur une apparition.','The curtains open\nonto a heavenly vision.'),
(21,27,'Marie avance dans les nuages,\nportant l’Enfant Jésus.','Mary steps through the clouds,\ncarrying the Christ Child.'),
(27,33,'Leurs regards sérieux contrastent\navec l’insouciance des putti.','Their solemn expressions contrast\nwith the carefree putti.'),
(33,39,'À gauche, saint Sixte,\nun pape martyr du IIIe siècle.','On the left, Saint Sixtus,\na third-century martyred pope.'),
(39,44,'À droite, sainte Barbe,\nreconnaissable à sa tour.','On the right, Saint Barbara,\nrecognisable by her tower.'),
(44,49,'Selon la tradition, son père\nl’aurait enfermée dans une tour.','According to tradition, her father\nimprisoned her in a tower.'),
(49,54,'Elle refuse ensuite\nde renoncer à sa foi.','She later refuses\nto renounce her faith.'),
(54,59,'Ces deux saints sont vénérés\ndans une église de Plaisance.','Both saints were venerated\nin a church in Piacenza.'),
(59,64,'Raphaël peint cette toile\npour son maître-autel : San Sisto.','Raphael painted this work\nfor its high altar: San Sisto.'),
(64,69,'Saint Sixte désigne les fidèles.\nMarie semble avancer vers eux.','Saint Sixtus gestures to the faithful.\nMary seems to approach them.'),
(69,74,'Regardez les nuages :\ndes visages apparaissent.','Look closely at the clouds:\nfaces begin to emerge.'),
(74,77,'Raphaël ne peint pas\nseulement une vision.','Raphael does more\nthan paint a vision.'),
(77,80,'Il nous invite à y assister.','He invites us to witness it.'),
(80,85,'Les deux putti ont été ajoutés\nà la fin de la réalisation.','The two putti were added\ntowards the end of the painting process.'),
(85,90,'Ajoutés en dernier…\ndevenus les premiers dans nos mémoires.','Added last…\nyet the first we remember.')]
# Split long ending to retain reference-size lettering, same timing in both languages.
rows[-1:]=[(85,87.1,'Ajoutés en dernier…','Added last…'),(87.1,90,'devenus les premiers\ndans nos mémoires.','yet the first\nwe remember.')]
# Shared subdivisions preserve visual timing and readability across languages.
expanded=[]
for a,b,fr,en in rows:
 if max(len(fr),len(en))>55:
  halves=[]
  for text in [fr,en]:
   words=text.replace('\n',' ').split();k=len(words)//2
   halves.append((' '.join(words[:k]),' '.join(words[k:])))
  m=(a+b)/2
  expanded.extend([(a,m,halves[0][0],halves[1][0]),(m,b,halves[0][1],halves[1][1])])
 else:expanded.append((a,b,fr,en))
rows=expanded
checks=[]
def ease(u):
 u=max(0,min(1,u));return u*u*u*(10+u*(-15+6*u))
def cam(t):
 for a,b in zip(keys,keys[1:]):
  if a[0]<=t<=b[0]:
   u=ease((t-a[0])/(b[0]-a[0]));cx,cy,ch=[a[i]+u*(b[i]-a[i]) for i in (1,2,3)];break
 else:cx,cy,ch=keys[-1][1:]
 sh=ch*paint.height;sw=sh*W/H;scale=sh/H
 return paint.transform((W,H),Image.Transform.AFFINE,(scale,0,cx*paint.width-sw/2,0,scale,cy*paint.height-sh/2),Image.Resampling.BICUBIC,fillcolor='#100f0e')
@lru_cache(None)
def caption(s):
 words=s.replace('\n',' ').split(); d=ImageDraw.Draw(Image.new('RGB',(W,H)))
 for size in range(76,57,-1):
  f=font(size)
  opts=[s] if max(d.textlength(l,font=f) for l in s.split('\n'))<=690 else []
  opts+=[' '.join(words[:i])+'\n'+' '.join(words[i:]) for i in range(1,len(words))]
  opts=[x for x in opts if len(x.split('\n'))<=2 and max(d.textlength(l,font=f) for l in x.split('\n'))<=690]
  opts=[x for x in opts if sum(d.textbbox((0,0),l,font=f,anchor='lt')[3] for l in x.split('\n'))+12*(len(x.split('\n'))-1)<=170]
  if opts:
   s=min(opts,key=lambda x:abs(len(x.split('\n')[0])-len(x.split('\n')[-1])));break
 else:raise ValueError(('Split caption required',s))
 layer=Image.new('RGBA',(W,H));d=ImageDraw.Draw(layer);ys=[];y=1222 if '\n' in s else 1210;bs=[]
 for line in s.split('\n'):
  ys.append(y);box=d.textbbox((475,y),line,font=f,anchor='mt');bs.append(box);y=box[3]+12
 for line,y in zip(s.split('\n'),ys):d.text((477,y+3),line,font=f,fill=(0,0,0,235),anchor='mt',stroke_width=3)
 layer=layer.filter(ImageFilter.GaussianBlur(5));d=ImageDraw.Draw(layer)
 for line,y in zip(s.split('\n'),ys):d.text((475,y),line,font=f,fill=WHITE,anchor='mt',stroke_width=1,stroke_fill=(25,25,20,160))
 box=layer.getbbox();assert box[0]>=100 and box[1]>=1190 and box[2]<=850 and box[3]<=1430,(s,box)
 if len(bs)>1:assert bs[1][1]-bs[0][3]>=8,(s,bs)
 checks.append(dict(text=s,size=size,bbox=box,line_boxes=bs,anchor=[475,1210]));return layer
# Long English revelation needs successive blocks, same visual timing in both languages.

veil=Image.new('L',(1,H));veil.putdata([round(255*.5*math.exp(-((y-1300)/145)**4)) for y in range(H)]);veil=veil.resize((W,H))
def film(t):
 im=cam(t);out=[]
 for lang in range(2):
  x=im.copy()
  for a,b,*ss in rows:
   # 0.3 seconds of observation at each entry; longer pause on clouds.
   start=a+(.65 if a==69 else .3);stop=b-.18
   if start<=t<stop:
    alpha=min(1,(t-start)/.25,(stop-t)/.25);lay=caption(ss[lang]);v=veil.point(lambda v:int(v*alpha))
    x.paste('#000000',(0,0,W,H),v);x.paste(lay,(0,0),lay.getchannel('A').point(lambda v:int(v*alpha)))
  if t>89:x=Image.blend(x,Image.new('RGB',(W,H)),ease(t-89))
  out.append(x)
 return out
arts=[Image.open(A/(s+'.jpg')).convert('RGB') for s in ['angelico','uccello','botticelli','painting']]
for p in arts:p.thumbnail((1500,2000),Image.Resampling.LANCZOS)
years=[1445,1470,1495,1512.5]
names=['Fra Angelico','Paolo Uccello','Sandro Botticelli','Raphaël']
titles=[['L’Annonciation','Saint Georges et le dragon','La Calomnie d’Apelle','La Madone Sixtine'],['The Annunciation','Saint George and the Dragon','The Calumny of Apelles','The Sistine Madonna']]
credits=['San Marco · Gleb Simonov / Commons','National Gallery · WGA / Commons','Offices / Uffizi · Commons','Dresde / Dresden · Google Arts & Culture']
@lru_cache(None)
def stamp(s,n,col):
 f=font(n);d=ImageDraw.Draw(Image.new('RGBA',(1,1)));box=d.textbbox((0,0),s,font=f,anchor='lt');layer=Image.new('RGBA',(box[2]+2,box[3]+2));ImageDraw.Draw(layer).text((0,0),s,font=f,fill=col,anchor='lt');return layer

def txt(im,xy,s,n,col=WHITE,anchor='mt'):
 layer=stamp(s,n,col);x,y=xy
 x=round(x-layer.width/2) if anchor=='mt' else round(x-layer.width)
 y=round(y);assert x>=100 and y>=280 and x+layer.width<=850 and y+layer.height<=1370,(s,(x,y,layer.size))
 im.paste(layer,(x,y),layer)
@lru_cache(None)
def thumb(i,w,h):
 p=arts[i].copy();p.thumbnail((w,h),Image.Resampling.LANCZOS);return p

def pic(im,i,box):
 p=thumb(i,box[2]-box[0],box[3]-box[1]);im.paste(p,(box[0]+(box[2]-box[0]-p.width)//2,box[1]+(box[3]-box[1]-p.height)//2))
def timeline(t,lang):
 im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
 txt(im,(475,290),'Regarder l’Art',80,GOLD)
 txt(im,(475,390),['Voyage dans le temps','A Journey Through Time'][lang],60)
 # Fixed cursor at (237,754); date graduations scroll with constant scale 12px/year.
 current=1600-(1600-years[0])*ease(t/2) if t<2 else years[-1]
 for i in range(4):
  a=2+i*3
  if a<=t<a+3:
   prev=years[max(0,i-1)];current=prev+(years[i]-prev)*ease((t-a)/.5);break
 d.line((237,470,237,1020),fill=BLUE,width=2)
 for yr in range(1400,1621):
  y=754-(yr-current)*12
  if 485<y<1005:
   d.line((237-(18 if yr%10==0 else 7),y,237,y),fill=BLUE,width=2)
   if yr%10==0 and t>=2:txt(im,(205,y-18),str(yr),38,BLUE,'rt')
 d.ellipse((216,733,258,775),outline=GOLD,width=4);d.ellipse((225,742,249,766),fill=GOLD)
 if t<2:
  txt(im,(520,720),['Nous sommes ici','You are here'][lang],66,GOLD)
 elif t<14:
  i=min(3,int((t-2)/3));col=GOLD if i==3 else WHITE
  pic(im,i,(285,495,842,1015))
  alpha=ease((t-(2+i*3))/.35)
  if alpha<1:
   region=im.crop((285,495,842,1015));im.paste(Image.blend(Image.new('RGB',region.size,BG),region,alpha),(285,495))
  nm='Raphael' if i==3 and lang else names[i]
  date=(['Vers ','c. '][lang])+('1512–1513' if i==3 else '1440–1450' if i==0 else str(int(years[i])))
  txt(im,(475,1050),nm+' · '+date,52,col)
  txt(im,(475,1130),titles[lang][i],54,col)
  txt(im,(475,1230),credits[i],36,BLUE)
  txt(im,(475,1280),['Domaine public · PD-Art','Public domain · PD-Art'][lang],36,BLUE)
 elif t<17:
  # Site screen uses the same fixed axis/cursor, with a large authentic detail.
  p=arts[3];crop=p.crop((int(p.width*.26),int(p.height*.83),int(p.width*.78),p.height));crop.thumbnail((540,430));im.paste(crop,(295,540))
  txt(im,(475,1020),['Découvrez Raphaël sur','Discover Raphael at'][lang],64,GOLD)
  txt(im,(475,1110),'regarder-art.fr',84)
  txt(im,(475,1240),['Apprendre à voir, oser regarder.','Learn to see, dare to look.'][lang],52,BLUE)
 else:
  txt(im,(520,570),['Reproductions authentiques','Authentic reproductions'][lang],54,GOLD)
  for j,s in enumerate(['San Marco · National Gallery','Offices / Uffizi · Dresde / Dresden','Commons · Google Arts & Culture', ['Domaine public · PD-Art','Public domain · PD-Art'][lang]]):txt(im,(520,710+j*85),s,44,WHITE)
  txt(im,(475,1180),'regarder-art.fr',84,GOLD)
 d.line((108,1350,842,1350),fill=BLUE,width=4);d.line((108,1350,108+734*min(1,t/20),1350),fill=GOLD,width=5)
 return im

def render(fn,paths,duration,size=(W,H)):
 quality=['-crf','19'] if paths[0].name.startswith('Capsule-artistique') else ['-crf','21','-maxrate','7M','-bufsize','14M']
 pipes=[subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast',*quality,'-threads','2','-pix_fmt','yuv420p','-movflags','+faststart',str(p)],stdin=subprocess.PIPE) for p in paths]
 for n in range(duration*30):
  for p,im in zip(pipes,fn(n/30)):
   if im.size!=size:im=im.resize(size,Image.Resampling.LANCZOS)
   p.stdin.write(im.tobytes())
  if n%300==0:print(n/30,duration,flush=True)
 for p in pipes:p.stdin.close();assert p.wait()==0

def previews():
 for l,lang in enumerate(['FR','EN']):
  sheet=Image.new('RGB',(270*5,480*math.ceil(len(rows)/5)))
  for j,(a,b,*_) in enumerate(rows):
   im=film((a+b)/2)[l];im.save(ROOT/f'controle/artistique-{lang}-{j:02}.jpg',quality=90);im.thumbnail((270,480));sheet.paste(im,((j%5)*270,(j//5)*480))
  sheet.save(ROOT/f'controle/planche-{lang}.jpg',quality=90)
  for t in [0,3.8,6.8,9.8,12.8,15.5,18.5]:timeline(t,l).save(ROOT/f'controle/frise-{lang}-{t}.jpg',quality=90)
  im=cam(0);s=['Vous connaissez\nces deux petits anges ?','Do you recognise\nthese two little angels?'][l];lay=caption(s);im.paste('#000000',(0,0,W,H),veil);im.paste(lay,(0,0),lay);im.save(ROOT/f'Vignette-{lang}.jpg',quality=95)
  proof=timeline(12.8,l);d=ImageDraw.Draw(proof,'RGBA');d.rectangle((880,0,1080,H),fill=(0,0,0,160));d.rectangle((0,1390,1080,H),fill=(0,0,0,160));d.rectangle((100,280,850,1370),outline='#35e68b',width=4)
  for y in [700,850,1000,1150]:d.ellipse((950,y,1000,y+50),outline='white',width=4)
  d.text((70,1500),'Regarder l’Art — interface simulée',font=font(48),fill='white');proof.save(ROOT/f'controle/Marges-{lang}.jpg',quality=92)
 (ROOT/'controle/texte-rectangles.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2))
 (ROOT/'sources/montage.json').write_text(json.dumps(dict(fps=FPS,duration=90,keys=keys,texts=rows),ensure_ascii=False,indent=2))
if __name__=='__main__':
 previews()
 if '--film' in sys.argv:render(film,[ROOT/f'Capsule-artistique-{l}.mp4' for l in ['FR','EN']],90)
 if '--frise-preview' in sys.argv:render(lambda t:[timeline(t,l) for l in range(2)],[ROOT/f'apercus/Frise-{l}.mp4' for l in ['FR','EN']],20,(540,960))
 if '--frise-final' in sys.argv:
  if not (ROOT/'VALIDATION-FRISE.txt').exists():raise SystemExit('Validation explicite de Jérôme requise avant export définitif.')
  render(lambda t:[timeline(t,l) for l in range(2)],[ROOT/f'Frise-chronologique-{l}.mp4' for l in ['FR','EN']],20)

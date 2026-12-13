from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageStat
import json,subprocess,sys,math
R=Path(__file__).resolve().parent.parent; A=R/'sources/assets'; C=R/'controle'
W,H,FPS=1080,1920,30
BG=(16,21,21); GOLD='#dfc17d'; WHITE='#ffffff'
art=Image.open(A/'bronze.jpg').convert('RGB')
def font(n):
 f=ImageFont.truetype(str(A/'caveat.ttf'),n);f.set_variation_by_name('Bold');return f
keys=[(0,1591,1571,5657),(3,1591,1571,5657),(10,1591,1200,3300),(17,1750,1350,2900),(25,1600,2200,3600),(31,900,2300,2400),(38,580,2070,2500),(45,2380,2100,2600),(53,1600,1700,4200),(62,1591,1571,5657),(65,1591,1571,5657)]
def camera(t):
 for a,b in zip(keys,keys[1:]):
  if a[0]<=t<=b[0]:
   u=(t-a[0])/(b[0]-a[0]);u=u**3*(10+u*(-15+6*u));cx,cy,ch=[a[i]+(b[i]-a[i])*u for i in range(1,4)];break
 sc=ch/H;cw=sc*W
 return art.transform((W,H),Image.Transform.AFFINE,(sc,0,cx-cw/2,0,sc,cy-ch/2),Image.Resampling.BICUBIC,fillcolor=BG)
texts={
'fr':[(0,7,'Ce bronze semble ouvrir\nun espace immense.'),(7,14,'Pourtant, le relief y est\npresque imperceptible.'),(14,18,'Donatello utilise la perspective'),(18,22,'pour creuser l’espace.'),(22,29,'Les personnages semblent\nsurgir du bronze.'),(29,36,'Un serviteur présente\nla tête de Jean-Baptiste.'),(36,43,'Hérode recule\ndevant cette vision.'),(43,50,'Les gestes propagent l’effroi\ndans toute la scène.'),(50,58,'L’épaisseur du relief\norganise notre regard.'),(58,61.5,'Donatello ne sculpte plus\nseulement des corps.'),(61.5,65,'Il sculpte l’espace.')],
'en':[(0,7,'This bronze seems to open up\na vast space.'),(7,14,'Yet its relief\nis barely perceptible.'),(14,18,'Donatello uses perspective'),(18,22,'to create depth.'),(22,29,'The figures seem to emerge\nfrom the bronze.'),(29,36,'A servant presents the head\nof John the Baptist.'),(36,43,'Herod recoils at the sight.'),(43,50,'Gestures spread horror\nthroughout the scene.'),(50,58,'The depth of the relief\nguides our gaze.'),(58,61.5,'Donatello no longer\nsculpts bodies alone.'),(61.5,65,'He sculpts space.')]}
checks=[];layers={}
for lang,rows in texts.items():
 layers[lang]=[]
 for a,b,s in rows:
  im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
  for n in range(76,49,-1):
   f=font(n);box=d.multiline_textbbox((475,1210),s,font=f,anchor='ma',align='center',spacing=8,stroke_width=1)
   if box[0]>=120 and box[1]>=1198 and box[2]<=830 and box[3]<=1422:break
  else:raise ValueError(s)
  d.multiline_text((477,1213),s,font=f,anchor='ma',align='center',spacing=8,fill=(0,0,0,255),stroke_width=2)
  im=im.filter(ImageFilter.GaussianBlur(4));d=ImageDraw.Draw(im)
  d.multiline_text((475,1210),s,font=f,anchor='ma',align='center',spacing=8,fill=WHITE,stroke_width=1,stroke_fill=(25,25,20,180))
  bb=im.getbbox();assert bb[0]>=100 and bb[1]>=1190 and bb[2]<=850 and bb[3]<=1430,(s,bb)
  checks.append(dict(lang=lang,start=a,end=b,text=s,size=n,anchor=[475,1210],bbox=bb))
  layers[lang].append((a,b,im.crop((0,1050,W,1570))))
mask=Image.new('L',(1,520));mask.putdata([round(255*math.exp(-((y+1050-1300)/145)**4)) for y in range(520)]);mask=mask.resize((W,520))
def frame(t,lang,base=None):
 im=(camera(t) if base is None else base).copy()
 for a,b,layer in layers[lang]:
  if a<=t<b:
   # White type stays fully visible; diffuse veil responds to local luminance.
   reg=im.crop((0,1050,W,1570)).convert('RGBA');lum=ImageStat.Stat(reg.convert('L').crop((100,140,850,380))).mean[0]
   strength=max(.30,min(.72,(lum-25)/165))
   veil=Image.new('RGBA',reg.size);veil.putalpha(mask.point(lambda x:round(x*strength)))
   reg=Image.alpha_composite(Image.alpha_composite(reg,veil),layer);im.paste(reg.convert('RGB'),(0,1050));break
 return im
layout=[]
def timeline(lang):
 im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
 blocks=[]
 def text(x,y,s,n,col=WHITE):
  b=d.multiline_textbbox((x,y),s,font=font(n),spacing=2)
  assert b[0]>=100 and b[1]>=280 and b[2]<=850 and b[3]<=1370,(s,b)
  for old in blocks:
   assert b[2]+8<=old[0] or old[2]+8<=b[0] or b[3]+8<=old[1] or old[3]+8<=b[1],(s,b,old)
  blocks.append(b);d.multiline_text((x,y),s,font=font(n),fill=col,spacing=2);layout.append(dict(lang=lang,text=s,size=n,bbox=b))
 d.line((210,360,210,1200),fill='#687270',width=3)
 names=['Donatello','Lippi','Antonello','Michel-Ange' if lang=='fr' else 'Michelangelo']
 comments=['Sculpter l’espace','Humaniser le sacré','Faire entrer\nle spectateur','Donner corps\nau divin'] if lang=='fr' else ['Sculpting space','Humanising the sacred','Bringing the\nviewer in','Giving the divine\na body']
 for i,(year,top,file) in enumerate(zip([1427,1465,1475,1511],[300,570,840,1110],['bronze','lippi','antonello','michelange'])):
  col=GOLD if i==0 else WHITE;y=360+(year-1427)*9
  d.ellipse((204,y-6,216,y+6),fill=col);d.line((216,y,230,top+90),fill=col,width=2)
  text(100,y-20,str(year),32,col)
  pic=Image.open(A/(file+'.jpg')).convert('RGB');pic.thumbnail((135,150),Image.Resampling.LANCZOS);im.paste(pic,(235+(135-pic.width)//2,top+20+(150-pic.height)//2))
  text(390,top+8,names[i],48,col);text(390,top+69,comments[i],38,col)
 return im
frises={l:timeline(l) for l in texts}
for l,im in frises.items():im.save(R/f'frise-{l}.png')
(R/'plans-textes.json').write_text(json.dumps(dict(source='sources/assets/bronze.jpg',source_size=art.size,camera_keys=keys,interpolation='quintic smoothstep; champ vertical, centre source en pixels; largeur=hauteur*9/16',captions=checks,timeline=layout),ensure_ascii=False,indent=2))
# Full-resolution and mobile proof of each displayed text, plus each timeline.
for l,rows in texts.items():
 for i,(a,b,s) in enumerate(rows):
  im=frame((a+b)/2,l)
  for w,h in [(1080,1920),(324,576),(360,640)]:
   p=C/f'{w}x{h}';p.mkdir(exist_ok=True,parents=True);im.resize((w,h),Image.Resampling.LANCZOS).save(p/f'{l}-{i+1:02}.jpg',quality=95)
 for w,h in [(1080,1920),(324,576),(360,640)]:frises[l].resize((w,h),Image.Resampling.LANCZOS).save(C/f'{w}x{h}'/f'frise-{l}.jpg',quality=95)
 sheet=Image.new('RGB',(324*4,576*3),BG)
 for i in range(len(rows)):
  sheet.paste(Image.open(C/'324x576'/f'{l}-{i+1:02}.jpg'),((i%4)*324,(i//4)*576))
 sheet.paste(frises[l].resize((324,576)),(3*324,2*576));sheet.save(C/f'planche-{l}.jpg',quality=95)
if '--proofs' in sys.argv:sys.exit()
def encoder(path):
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-an','-c:v','libx264','-preset','fast','-crf','19','-profile:v','high','-level','4.1','-pix_fmt','yuv420p','-threads','2','-movflags','+faststart',str(path)]
 return subprocess.Popen(cmd,stdin=subprocess.PIPE)
ps={l:encoder(R/f'festin-herode-donatello-{l}-65s.mp4') for l in texts}
for i in range(65*FPS):
 t=i/FPS;base=camera(t)
 for l,p in ps.items():p.stdin.write(frame(t,l,base).tobytes())
 if i%150==0:print(f'{t:.0f}/65s',flush=True)
for p in ps.values():p.stdin.close();assert p.wait()==0
for l,im in frises.items():
 p=encoder(R/f'frise-{l}-7s.mp4');data=im.tobytes()
 for _ in range(7*FPS):p.stdin.write(data)
 p.stdin.close();assert p.wait()==0

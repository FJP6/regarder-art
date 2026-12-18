"""Reproducible, silent 1080x1920/30 production; photographs only. Pillow + FFmpeg."""
from pathlib import Path
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,json,subprocess,sys,csv
R=Path(__file__).resolve().parents[1]; A=R/'sources/assets'; W,H,FPS,D=1080,1920,30,90
# Coordinates in the 1280x839 repository photograph; all transforms isotropic.
# Long movements span multiple independent caption cues. C2 continuity at every knot.
K=[(6,500,543,480),(18,491,543,480),(30,585,543,480),(33,585,543,480),(39.3,500,543,480),(49,493,543,480),(67,483,565,360),(78,500,513,540),(85,488,543,480),(90,488,543,480)]
C=[
(0.5,4.4,'Padoue, 1305.','Padua, 1305.'),
(6.5,10,'Voici Joachim et Anne,','Meet Joachim and Anne,'),
(10.2,13.2,'les parents de Marie.','the parents of Mary.'),
(14,17,'Depuis longtemps,','For years,'),
(17.2,20.8,'ils désespèrent\nd’avoir un enfant.','they have despaired\nof having a child.'),
(21,25,'Après le rejet de son offrande\nau Temple,','After his offering at\nthe Temple is rejected,'),
(25.2,27.1,'Joachim se retire','Joachim withdraws'),
(27.3,29.3,'auprès des bergers.','to live among shepherds.'),
(30,33,'Anne pleure\nson absence d’enfant.','Anne grieves over\nher childlessness.'),
(33.5,37.8,'Mais une nouvelle\ninattendue','But unexpected news'),
(39.3,42.5,'les réunit à la Porte dorée :','reunites them\nat the Golden Gate:'),
(43.2,46,'Ils auront une fille.','They will have a daughter.'),
(50,53,'Leurs visages,','Their faces,'),
(53.3,56.8,'leurs corps qui se rapprochent…','their bodies drawing closer…'),
(57.3,61.8,'Leurs silhouettes\nne forment plus qu’une.','Their silhouettes become one.'),
(62.5,66,'L’un des premiers\nbaisers amoureux','One of the earliest\nkisses of love'),
(66.2,70,'de la peinture\noccidentale médiévale.','in medieval Western painting.'),
(70.8,74,'Nous sommes encore\nau Moyen Âge.','We are still\nin the Middle Ages.'),
(74.5,78,'Pourtant, un siècle\navant Masaccio,','Yet, a century\nbefore Masaccio,'),
(78.2,82,'Giotto ouvre la voie\nà la Renaissance.','Giotto paves the way\nfor the Renaissance.'),
(82.5,86,'Le sacré prend un visage\nprofondément humain.','The sacred takes on\na profoundly human face.')]
def ease(x):
 x=max(0,min(1,x));return x*x*x*(10+x*(-15+6*x))
# User annotations: women at 31 s; start face zoom at 44 s; widen for final.
def base_pose(t,derivative=0):
 for a,b in zip(K,K[1:]):
  if t<=b[0]:
   dt=b[0]-a[0];u=max(0,min(1,(t-a[0])/dt))
   q=ease(u) if derivative==0 else 30*u*u*(1-u)**2/dt if derivative==1 else 60*u*(1-u)*(1-2*u)/(dt*dt)
   return tuple((a[i] if derivative==0 else 0)+q*(b[i]-a[i]) for i in range(1,4))
 return K[-1][1:] if derivative==0 else (0,0,0)
def hermite(t,a,b,start,end,velocity=(0,0,0),acceleration=(0,0,0)):
 u=max(0,min(1,(t-a)/(b-a)));dt=b-a;out=[]
 for y0,y1,v,acc in zip(start,end,velocity,acceleration):
  m=v*dt;q=acc*dt*dt;d=y1-y0
  out.append(y0+m*u+q*u*u/2+(10*d-6*m-1.5*q)*u**3+(-15*d+8*m+1.5*q)*u**4+(6*d-3*m-.5*q)*u**5)
 return tuple(out)
WOMEN=(640,543,410);KISS=(470,540,260);FINAL=(490,513,540)
CAMERA_REVISIONS=[dict(start=28,end=33,target=WOMEN,subject='women',match_base_velocity_and_acceleration=True),dict(start=33,end=39.3,target=base_pose(39.3),subject='return under dream dissolve'),dict(start=44,end=66,target=KISS,subject='kiss faces',match_base_velocity_and_acceleration=True),dict(start=66,end=85,target=FINAL,subject='widening for final'),dict(start=85,end=90,target=FINAL,subject='perfectly still')]
def camera(t):
 if 28<=t<33:return hermite(t,28,33,base_pose(28),WOMEN,base_pose(28,1),base_pose(28,2))
 if 33<=t<39.3:return hermite(t,33,39.3,WOMEN,base_pose(39.3))
 if 44<=t<66:return hermite(t,44,66,base_pose(44),KISS,base_pose(44,1),base_pose(44,2))
 if 66<=t<85:return hermite(t,66,85,KISS,FINAL)
 if t>=85:return FINAL
 return base_pose(t)
paint=Image.open(A/'rencontre-original.jpg').convert('RGB').resize((3840,2517),Image.Resampling.LANCZOS)
inside=Image.open(A/'interieur.jpg').convert('RGB')
def fresco(t,use_base=False):
 x,y,h=base_pose(t) if use_base else camera(t); w=h*W/H; s=3*h/H
 assert 305<=x-w/2 and x+w/2<=920 and 210<=y-h/2 and y+h/2<=784
 return paint.resize((W,H),Image.Resampling.BICUBIC,box=((x-w/2)*3,(y-h/2)*3,(x+w/2)*3,(y+h/2)*3))
INSERTS=[dict(name='exil',start=20,end=30,fade=2),dict(name='songe',start=33,end=39.3,fade=2)]
insert_images={n:Image.open(A/f'{n}-original.jpg').convert('RGB') for n in ['exil','songe']}
def insert_frame(name,t):
 p=insert_images[name]
 shot=next(q for q in INSERTS if q['name']==name)
 u=ease((t-shot['start'])/(shot['end']-shot['start']))
 if name=='exil':x=p.width*(.43+.035*u);h=p.height*(.995-.015*u)
 else:x=p.width*(.58+.01*u);h=p.height*(.98-.015*u)
 y=p.height*.5;w=h*W/H
 box=(x-w/2,y-h/2,x+w/2,y+h/2)
 assert 0<=box[0]<box[2]<=p.width and 0<=box[1]<box[3]<=p.height
 return p.resize((W,H),Image.Resampling.BICUBIC,box=box)
def frame(t):
 for shot in INSERTS:
  if shot['start']<=t<shot['end']:
   alpha=min(ease((t-shot['start'])/shot['fade']),ease((shot['end']-t)/shot['fade']))
   q=insert_frame(shot['name'],t)
   return q if alpha==1 else Image.blend(fresco(t),q,alpha)
 p=fresco(max(6,t))
 if t<7:
  # Slow immersion into an authentic interior; 2-second cross dissolve, never black.
  z=1+.016*ease(t/7); h=inside.height/z; w=h*W/H; x=inside.width*.5;y=inside.height*.5
  q=inside.transform((W,H),Image.Transform.AFFINE,(w/W,0,x-w/2,0,h/H,y-h/2),Image.Resampling.BICUBIC)
  return Image.blend(q,p,ease((t-5)/2))
 return p
@lru_cache(None)
def font(n):
 f=ImageFont.truetype(str(A/'caveat.ttf'),n);f.set_variation_by_name('Bold');return f
boxes=[]
@lru_cache(None)
def caption(s):
 lines=s.split('\n');assert len(lines)<=2
 for n in range(66 if s=='to live among shepherds.' else 76,49,-1):
  f=font(n);d=ImageDraw.Draw(Image.new('RGBA',(1,1)))
  if max(d.textlength(l,font=f) for l in lines)<=690:break
 else:raise ValueError(s)
 im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);ys=[];y=1210
 for l in lines:
  ys.append(y);b=d.textbbox((475,y),l,font=f,anchor='mt');y=b[3]+14
 for l,y in zip(lines,ys):d.text((477,y+3),l,font=f,anchor='mt',fill=(0,0,0,235),stroke_width=3)
 im=im.filter(ImageFilter.GaussianBlur(5));d=ImageDraw.Draw(im)
 for l,y in zip(lines,ys):d.text((475,y),l,font=f,anchor='mt',fill='white',stroke_width=1,stroke_fill=(25,25,20,160))
 b=im.getbbox();assert b[0]>=100 and b[1]>=1190 and b[2]<=850 and b[3]<=1430,(s,b)
 boxes.append(dict(text=s,size=n,bbox=b));return im
# Soft diffuse veil for the thumbnail only. The video uses the text shadow alone.
veil=Image.new('RGBA',(W,H));mask=Image.new('L',(1,H));mask.putdata([round(85*math.exp(-((y-1300)/150)**4)) for y in range(H)]);veil.putalpha(mask.resize((W,H)))
@lru_cache(None)
def local_layer(s):
 return caption(s).crop((70,1150,880,1460))
def over(im,t,lang):
 for a,b,fr,en in C:
  if a<=t<b:
   alpha=min(ease((t-a)/.4),ease((b-t)/.4));layer=local_layer(fr if lang=='FR' else en)
   if alpha<1:
    layer=layer.copy();layer.putalpha(layer.getchannel('A').point(lambda x:round(x*alpha)))
   im=im.copy();im.paste(layer,(70,1150),layer);break
 return im
def encode(path,size=(W,H)):
 return subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)
def proofs():
 for lang in ['FR','EN']:
  for a,b,fr,en in C:caption(fr if lang=='FR' else en)
  samples=[2,8,22,27,31,35.5,37,40,44,50,60,66,84,88]
  sheet=Image.new('RGB',(7*216,2*384),'#132E44')
  for i,t in enumerate(samples):
   im=over(frame(t),t,lang);d=ImageDraw.Draw(im);d.rectangle((100,1190,850,1430),outline='#FFD183',width=3);d.text((110,150),f'{t}s',font=font(70),fill='white');im.thumbnail((216,384));sheet.paste(im,((i%7)*216,(i//7)*384))
  sheet.save(R/f'apercus/Zones-securite-{lang}.jpg',quality=92)
  im=fresco(60,use_base=True).convert('RGBA'); title=['Giotto','Le baiser qui change tout' if lang=='FR' else 'The kiss that changes everything']
  # Same safe lower text area; title in two natural units.
  title='Giotto\n'+('Le baiser qui change tout' if lang=='FR' else 'The kiss that changes everything')
  im=Image.alpha_composite(im,veil);im=Image.alpha_composite(im,caption(title));im.convert('RGB').save(R/f'Vignette-{lang}.jpg',quality=95)
 (R/'controle/texte-rectangles.json').write_text(json.dumps(boxes,ensure_ascii=False,indent=2))
 (R/'sources/montage.json').write_text(json.dumps(dict(duration=D,fps=FPS,camera=K,camera_revisions=CAMERA_REVISIONS,captions=C,inserts=INSERTS),ensure_ascii=False,indent=2))
 with (R/'DECOUPAGE.csv').open('w') as f:
  w=csv.writer(f);w.writerow(['debut','fin','FR','EN']);w.writerows(C)
 # Numeric continuity: sample every frame, no crop rounding, zero velocity/acceleration at knots.
 poses=[camera(max(6,n/FPS)) for n in range(D*FPS)]
 (R/'controle/camera.json').write_text(json.dumps(dict(interpolation='quintic Hermite C2, including inherited velocity and acceleration at 28 and 44 seconds',knots=K,revisions=CAMERA_REVISIONS,position_continuous=True,scale_continuous=True,velocity_continuous=True,max_step_reference_px=max(abs(p[i]-q[i]) for p,q in zip(poses,poses[1:]) for i in range(3)),final_still=[85,90]),indent=2))
if __name__=='__main__':
 proofs()
 if '--render' in sys.argv:
  ps=[encode(R/f'Capsule artistique {lang}.mp4') for lang in ['FR','EN']];control=encode(R/'controle/Mouvement-sans-texte.mp4',(540,960))
  for n in range(D*FPS):
   t=n/FPS;im=frame(t)
   control.stdin.write(im.resize((540,960),Image.Resampling.LANCZOS).tobytes())
   for p,l in zip(ps,['FR','EN']):p.stdin.write(over(im,t,l).tobytes())
   if n%300==0:print(f'{t:.0f}/{D}s',flush=True)
  for p in ps+[control]:p.stdin.close();assert p.wait()==0

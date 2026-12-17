"""Circuit approved by Jérôme: Mary and Jesus, clouds, Sixtus, putti, Barbara, Mary and Jesus."""
from pathlib import Path
import sys,json,subprocess,math,time
import numpy as np
from scipy.interpolate import PchipInterpolator
from PIL import Image,ImageDraw
import render as ref
R=ref.ROOT; A=ref.A; W,H=1080,1920
keys=[(0, 0.48, 0.22, 0.52), (8, 0.48, 0.22, 0.52), (19, 0.3, 0.34, 0.72), (31, 0.25, 0.56, 0.72), (40, 0.32, 0.78, 0.72), (51, 0.52, 0.96, 0.72), (63, 0.78, 0.68, 0.72), (73, 0.76, 0.44, 0.72), (83, 0.48, 0.22, 0.52), (90, 0.48, 0.22, 0.52)]
curves=[PchipInterpolator([k[0] for k in keys],[k[j] for k in keys]) for j in (1,2,3)]
rows=[(4, 10, 'Marie porte Jésus,\nson enfant.', 'Mary carries Jesus,\nher child.'), (10, 16, 'Leurs regards sont graves.\nVers qui vient-elle ?', 'Their expressions are solemn.\nWho is she approaching?'), (16, 24, 'Les rideaux dévoilent\nun ciel peuplé de visages.', 'The curtains reveal\na sky filled with faces.'), (28, 35, 'Le pape saint Sixte tend la main\nvers les fidèles.', 'Saint Sixtus, a pope, gestures\ntowards the faithful.'), (35, 42, 'Devant cette peinture d’autel,\nils levaient les yeux.', 'Before this altarpiece,\nthey would look up.'), (48, 53, 'Plus bas, deux enfants ailés\ns’appuient sur le rebord.', 'Below, two winged children\nlean on the ledge.'), (53, 58, 'Les putti ont été peints\nà la fin de la réalisation.', 'The putti were painted\nat the very end.'), (63, 67, 'Sainte Barbe baisse les yeux.\nUne tour rappelle son histoire.', 'Saint Barbara lowers her eyes.\nA tower recalls her story.'), (67, 71, 'Selon la tradition, son père\nl’y aurait enfermée.', 'According to tradition,\nher father imprisoned her there.'), (71, 75, 'Elle refusa de renier sa foi.', 'She refused to renounce her faith.'), (75, 79, 'Dans cette église,\non vénérait Sixte et Barbe.', 'In that church,\nboth saints were venerated.'), (79, 83, 'Marie semble venir\nà votre rencontre.', 'Mary seems to be coming\ntowards you.')]
P=R/'controle/circuit';P.mkdir(exist_ok=True)
def state(t):return [float(c(t)) for c in curves]
def camera(t,size=(W,H)):
 cx,cy,ch=state(t);p=ref.paint;scale=ch*p.height/size[1];cw=ch*p.height*W/H
 return p.transform(size,Image.Transform.AFFINE,(scale,0,cx*p.width-cw/2,0,scale,max(0,cy*p.height-ch*p.height/2)),Image.Resampling.BICUBIC,fillcolor='#100f0e')
# Full local caption strip, independent from the camera. Same typography and safety bounds.
y0,y1=1070,1550
layers={}
for lang in range(2):
 for _,_,*ss in rows:
  s=ss[lang];glyph=ref.caption(s).crop((0,y0,W,y1));back=Image.new('RGBA',(W,y1-y0));back.putalpha(ref.veil.crop((0,y0,W,y1)));layers[s]=Image.alpha_composite(back,glyph)
empty=Image.new('RGBA',(W,y1-y0))
def overlay(t,lang):
 for a,b,*ss in rows:
  start=a+(.9 if a==31 else .45);stop=b-.25
  if start<=t<stop:
   alpha=min(1,(t-start)/.35,(stop-t)/.35);x=layers[ss[lang]]
   if alpha<1:x=x.copy();x.putalpha(x.getchannel('A').point(lambda v:round(v*alpha)))
   return x
 return empty

def preview_frame(t,lang):
 x=camera(t);lay=overlay(t,lang);x.paste(lay,(0,y0),lay)
 if t>89:x=Image.blend(x,Image.new('RGB',(W,H)),ref.ease(t-89))
 return x

def proofs():
 for l,lang in enumerate(['FR','EN']):
  sheet=Image.new('RGB',(270*5,480*math.ceil(len(rows)/5)))
  for i,(a,b,*_) in enumerate(rows):
   x=preview_frame((a+b)/2,l);x.save(P/f'{lang}-{i:02}.jpg',quality=92);x.thumbnail((270,480));sheet.paste(x,((i%5)*270,(i//5)*480))
  sheet.save(P/f'Planche-{lang}.jpg',quality=92)
  for w,h in [(360,640),(324,576)]:preview_frame(68,l).resize((w,h)).save(P/f'Barbe-{lang}-{w}.jpg',quality=92)
  x=preview_frame(68,l);d=ImageDraw.Draw(x,'RGBA');d.rectangle((880,0,1080,H),fill=(0,0,0,150));d.rectangle((0,1450,1080,H),fill=(0,0,0,150));d.rectangle((100,1190,850,1430),outline='#35e68b',width=4);x.save(P/f'Marges-{lang}.jpg',quality=92)
 (P/'textes-rectangles.json').write_text(json.dumps(ref.checks,ensure_ascii=False,indent=2))
 (R/'sources/montage-circuit.json').write_text(json.dumps(dict(duration=90,fps=30,keys=keys,texts=rows,interpolation='PCHIP, monotone between anchors',route='Marie-Jésus > rideaux-nuées > Sixte > putti > Barbe-tour > Marie-Jésus',return_to_putti=False,opening_and_ending_faces=True,silent_observation=[[0,4],[24,28],[42,48],[58,63],[83,90]]),ensure_ascii=False,indent=2))

def expr(curve):
 # FFmpeg expression, evaluated at the output frame number / 30.
 tail=str(float(curve(90)))
 for i in reversed(range(len(curve.x)-1)):
  a,b=curve.x[i:i+2];u=f'(on/30-{a:.9f})';co=curve.c[:,i];pol=f'((({co[0]:.12f}*{u}+{co[1]:.12f})*{u}+{co[2]:.12f})*{u}+{co[3]:.12f})';tail=f'if(lt(on,{b*30:.9f}),{pol},{tail})'
 return tail

def render(lang,preview=False):
 # A portrait canvas preserves aspect ratio; only its authentic painting region is sampled.
 canvas=R/'sources/assets/camera-revision.png'
 if not canvas.exists():
  p=ref.paint.copy();bg=Image.new('RGB',(3996,7104),'#100f0e');bg.paste(p,(498,0));bg.save(canvas)
 cx,cy,ch=[expr(c) for c in curves];zoom=f'7104/(4074*({ch}))';xx=f'498+3000*({cx})-iw/zoom/2';yy=f'4074*({cy})-ih/zoom/2'
 dims=(540,960) if preview else (1080,1920);name=('apercus/Circuit-artistique-' if preview else 'Capsule-artistique-')+['FR','EN'][lang];out=R/(name+('.mp4' if preview else '.tmp'))
 cam=f"zoompan=z='{zoom}':x='{xx}':y='{yy}':d=2700:s=1080x1920:fps=30"
 filt=f'[0:v]{cam}[painting];[painting][1:v]overlay=0:{y0}:shortest=1,fade=t=out:st=89:d=1'
 if preview:filt+=',scale=540:960'
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(canvas),'-f','rawvideo','-pix_fmt','rgba','-s',f'1080x{y1-y0}','-r','30','-i','-','-filter_complex_threads','1','-filter_complex',filt,'-an','-t','90','-c:v','libx264','-preset','veryfast','-crf','21','-maxrate','7M','-bufsize','14M','-threads','2','-pix_fmt','yuv420p','-movflags','+faststart','-f','mp4',str(out)]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(2700):
  proc.stdin.write(overlay(i/30,lang).tobytes())
  if i%600==0:print(['FR','EN'][lang],i/30,flush=True)
 proc.stdin.close();assert proc.wait()==0
 if not preview:out.replace(R/(name+'.mp4'))
 print(out,'completed',flush=True)
if __name__=='__main__':
 if '--proofs' in sys.argv:proofs()
 if '--preview' in sys.argv:
  for l in range(2):render(l,True)
 if '--render' in sys.argv:
  for l in range(2):render(l)

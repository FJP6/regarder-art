from pathlib import Path
import math, json, subprocess as sp, sys, bisect
from PIL import Image, ImageDraw, ImageFont
R=Path(__file__).resolve().parents[1]
W,H,FPS=1080,1920,30
BG=(12,24,44); GOLD=(231,193,127); IVORY=(255,250,231)
D=R/'reproductions'
FILES={'star':'voyage-rois-mages/louvre-mages.jpg','magi':'adoration-mages/nga-mages.jpg','land':'paysages/nga-paysage.jpg','sheep':'annonce-bergers/annonce-bergers.jpg','nat':'nativite/met-miniature.jpg','book':'nativite/met-livre-ouvert.jpg','flower':'bordures-florales/met-bordures.jpg','raphael':'anges-raphael/madone-sixtine.jpg','angels':'anges-raphael/deux-anges.jpg'}
IM={k:Image.open(D/v).convert('RGB') for k,v in FILES.items()}
BLACK=Image.new('RGB',(W,H),BG)
def ease(x):x=max(0,min(1,x));return x*x*(3-2*x)
# x/y: original image focus, z: multiplier of fit-to-width (not invented image content), yscreen: target vertical focal position.
# Camera moves within reproductions; pans retain real proportions; original colours are untouched.
SHOTS=[
(0,7,'flower',(.75,.77,4.8,680),(.75,.72,5.1,680),'Il était une fois Noël…','Once Upon a Christmas…',1440,97),
(7,14,'star',(.40,.16,1.50,650),(.36,.14,1.67,650),'Une étoile brillait si fort\ndans le ciel','A star shone so brightly\nin the sky',1425,75),
(14,21,'star',(.75,.49,1.65,780),(.72,.60,1.50,780),'que trois rois décidèrent\nde la suivre.','that three kings decided\nto follow it.',1435,75),
(21,26,'land',(.53,.43,1.42,780),(.58,.47,1.65,780),'Ils traversèrent\ndes montagnes','They travelled\nover mountains',1420,75),
(26,31,'land',(.58,.47,1.65,780),(.53,.64,1.8,775),'et des villages.','and through villages.',1420,75),
(31,35,'sheep',(.63,.43,1.03,745),(.73,.54,1.55,725),'','',1450,75),
(35,39,'sheep',(.73,.54,1.55,725),(.73,.54,1.55,725),'Et toi, combien de moutons\ncomptes-tu ?','And you, how many sheep\ncan you count?',1460,83),
(39,43,'sheep',(.73,.54,1.55,725),(.73,.54,1.55,725),'','',1450,75),
(43,49,'star',(.66,.32,1.33,710),(.52,.20,1.18,720),'Mais où les conduisait-elle ?','But where was the star\nleading them?',1400,80),
(49,57,'nat',(.5,.48,1.0,780),(.52,.55,1.16,800),'Dans une petite étable,\nun bébé venait de naître.','In a little stable,\na baby had just been born.',1410,75),
(57,63,'nat',(.52,.55,1.16,800),(.44,.84,2.6,720),'Il s’appelait Jésus.','His name was Jesus.',1410,75),
(63,69,'nat',(.44,.84,2.6,720),(.5,.59,1.14,780),'Marie et Joseph, ses parents,\nveillaient sur lui,','Mary and Joseph, his parents,\nwatched over him,',1410,72),
(69,75,'magi',(.68,.65,2.65,770),(.68,.65,3.10,770),'entourés des animaux\nde la crèche.','surrounded by the animals\nin the stable.',1400,75),
(75,83,'magi',(.74,.67,2.8,780),(.48,.62,1.78,850),'Lorsque les trois rois\ndécouvrirent l’enfant,','When the three kings\nfound the child,',1435,75),
(83,90,'magi',(.48,.62,1.78,850),(.43,.69,3.0,780),'ils lui offrirent leurs\nplus beaux trésors.','they offered him\ntheir finest treasures.',1420,75),
(90,94,'magi',(.43,.69,3.0,780),(.50,.50,1.3,800),'Il y a 500 ans,','500 years ago,',1400,88),
(94,98,'magi',(.50,.50,1.3,800),(.50,.50,1.0,810),'Simon Bening\na raconté cette histoire','Simon Bening\ntold this story',1410,83),
(98,102,'book',(.36,.49,1.55,810),(.50,.50,1.0,820),'dans les pages d’un livre.','in the pages of a book.',1400,77),
(102,105,'book',(.76,.80,5.0,690),(.75,.76,5.3,690),'Avec ses pinceaux,','With his brushes,',1400,77),
(105,109,'book',(.75,.76,5.3,690),(.76,.42,5.5,690),'ses fleurs et ses mille couleurs,','his flowers and\na thousand colours,',1420,75),
(109,113,'magi',(.50,.50,1.16,820),(.50,.50,1.0,820),'il nous a transmis\ntoute la magie de Noël.','he passed on to us\nall the magic of Christmas.',1420,75),
(113,120,'angels',(.50,.50,1.0,770),(.50,.50,1.04,770),'Joyeux Noël,\nles petits explorateurs !','Merry Christmas,\nlittle explorers!',1330,97),
]
def view(k,x,y,z,ys):
 p=IM[k];a,b=p.size;s=min(W/a,H/b)*z
 # Preserve original aspect ratio. Adjust focus to stay inside the source when it fills frame.
 ox=x*a-W/2/s;oy=y*b-ys/s
 if a*s>=W:ox=max(0,min(a-W/s,ox))
 else:ox=(a-W/s)/2
 # no artificial background, use original dark blue stage outside the reproduction
 if b*s>=H:oy=max(0,oy) if k=='nat' and z>1.3 else max(0,min(b-H/s,oy))
 return p.transform((W,H),Image.Transform.AFFINE,(1/s,0,ox,0,1/s,oy),Image.Resampling.BILINEAR,fillcolor=BG)
def shot_frame(i,t):
 a,b,k,s,e,*_=SHOTS[i];q=ease((t-a)/(min(3,b-a) if i==11 else min(4,b-a) if i in (10,17) else b-a)); vals=[x+(y-x)*q for x,y in zip(s,e)];im=view(k,*vals)
 if k=='sheep' and i in (6,):
  # The painted angel duo appears on an exterior navy field, not on the original sheep.
  im2=Image.new('RGB',(W,H),BG); im2.paste(im.crop((0,0,W,1100)),(0,0)); ang=IM['angels'].copy();ang.thumbnail((510,210),Image.Resampling.LANCZOS);im2.paste(ang,((W-ang.width)//2,1110));im=im2
 if i in (0,18,19):
  stage=Image.new('RGB',(W,H),BG);stage.paste(im.crop((0,0,W,1240)),(0,0));im=stage
 if k=='angels':
  d=ImageDraw.Draw(im);f=font(62);d.text((540,1070),'Reg’Art Explorateurs',font=f,fill=GOLD,anchor='mm',stroke_width=1,stroke_fill=BG)
 return im

def frame(t):
 i=max(0,min(len(SHOTS)-1,bisect.bisect_right([x[0] for x in SHOTS],t)-1));a,b,k,*_=SHOTS[i]; im=shot_frame(i,t)
 if i==0:return Image.blend(BLACK,im,ease(t/1.5))
 if i in (6,7):dur=.5
 elif i in (8,9,12,17,18,20,21,2,3,5):dur=1.5 if i!=21 else 2
 elif i==13:dur=.9
 else:dur=0
 if dur and t-a<dur:im=Image.blend(shot_frame(i-1,a-.001),im,ease((t-a)/dur))
 if t>118.8:im=Image.blend(im,BLACK,ease((t-118.8)/1.2))
 return im
FONT=str(R/'sources/caveat.ttf')
def font(n):
 f=ImageFont.truetype(FONT,n);f.set_variation_by_name('Bold');return f
def stamp(t):
 n=round(t*100);return f'{n//360000}:{(n//6000)%60:02}:{(n//100)%60:02}.{n%100:02}'
def format_caption(s,n):
 lines=s.splitlines()
 while n>62 and max(font(n).getlength(x) for x in lines)>765:n-=1
 if max(font(n).getlength(x) for x in lines)>765:
  words=s.split(); c=[' '.join(words[:i])+'\n'+' '.join(words[i:]) for i in range(1,len(words))]; c.sort(key=lambda t:max(font(n).getlength(x) for x in t.splitlines()));s=c[0]
 return s,n

def prepare():
 (R/'sources/configuration-camera.json').write_text(json.dumps(SHOTS,ensure_ascii=False,indent=2))
 for lang,col in [('fr',5),('en',6)]:
  script='''[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: Default,Caveat,76,&H00E7FAFF,&H00FFFFFF,&H002C180C,&H80000000,-1,0,0,0,100,100,0,0,1,1.8,2.4,2,90,170,450,1\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'''
  for i,q in enumerate(SHOTS):
   s=q[col];a,b=q[:2];y,n=q[-2:]
   if not s:continue
   s,n=format_caption(s,n);s=s.replace('\n',r'\N');start=a+(1.4 if i==0 else .7 if i in [3,5,8,9,12,17,20,21] else .15);end=b-(.8 if i==21 else .18)
   style=f'{{\\an2\\pos(495,{y})\\fs{round(n*1.17)}\\fad(500,500)}}'
   script+=f'Dialogue: 0,{stamp(start)},{stamp(end)},Default,,0,0,0,,{style}{s}\n'
  (R/'sources'/f'{lang}.ass').write_text(script)
 for code,i in [('fr',5),('en',6)]:
  (R/f'scenario-{"montage-fr" if code=="fr" else "en"}.txt').write_text('\n\n'.join(q[i] for q in SHOTS if q[i])+'\n')
 (R/'scenario-original-fr.txt').write_text('\n\n'.join(q[5] for i,q in enumerate(SHOTS) if q[5] and i!=6)+'\n')

def encode():
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-filter_complex_threads','2','-filter_complex',f'[0:v]split=2[a][b];[a]ass={R}/sources/fr.ass:fontsdir={R}/sources[fr];[b]ass={R}/sources/en.ass:fontsdir={R}/sources[en]']
 for lang in ['fr','en']:
  cmd+=['-map',f'[{lang}]','-an','-c:v','libx264','-preset','veryfast','-threads','3','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',str(R/f'explorateurs-noel-{lang}.mp4')]
 p=sp.Popen(cmd,stdin=sp.PIPE)
 for n in range(3600):
  p.stdin.write(frame(n/30).tobytes())
  if n%300==0:print(f'Capsule {n//30}s / 120s',flush=True)
 p.stdin.close();assert p.wait()==0
if __name__=='__main__':
 prepare()
 if '--proofs' not in sys.argv:encode()

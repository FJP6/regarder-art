from pathlib import Path
import math, json, subprocess as sp, sys, bisect
from PIL import Image, ImageDraw, ImageFont
R=Path(__file__).resolve().parents[1]
W,H,FPS=1080,1920,30
F=['Correggio_-_The_Holy_Night_-_Google_Art_Project.webp','oeuvre-5.webp','oeuvre-7.webp']
IM=[Image.open(R/'sources'/f).convert('RGB') for f in F]
BLACK=Image.new('RGB',(W,H),(9,8,7))
# Keyframes: time, normalized centre, scale relative to whole-image fit.
CAM=[
[(0,.50,.50,1),(5,.52,.49,1.35),(10,.62,.51,1.9),(15,.60,.49,2.1),(19,.34,.40,2.2),(22,.34,.40,2.23),(29,.60,.51,2.12)],
[(30,.36,.57,1.88),(35,.48,.56,1.2),(39,.51,.66,1.28),(44,.50,.59,1.7),(47,.35,.55,2),(50,.46,.41,1.45),(54,.52,.22,1.65),(56,.52,.25,1.5),(62,.5,.5,1.01)],
[(63,.5,.5,1),(68,.42,.50,1.85),(72,.40,.48,2.3),(76,.48,.30,1.8),(81,.64,.40,1.95),(89,.61,.43,2.0),(94,.54,.56,2.5),(99,.53,.60,3.0)]]
ROWS=[
(0,6,'C’est la nuit de Noël,\nune lumière apparaît.','It is Christmas night.\nA light appears.',1360),
(6,11,'Elle ne vient ni du ciel,\nni d’une flamme.','It comes neither from heaven\nnor from a flame.',1380),
(11,17,'C’est l’enfant lui-même\nqui illumine les visages.','It is the child himself\nwho lights up their faces.',1380),
(17,23,'Éblouie par cette lumière,\nune femme porte la main à ses yeux.','Dazzled by the light,\na woman raises her hand to her eyes.',1390),
(23,30,'Le Corrège donne une forme visible\nau mystère de la naissance du Christ.','Correggio gives visible form\nto the mystery of Christ’s birth.',1390),
(30,36,'Près d’un siècle plus tard,\nLe Greco reprend cette même lumière.','Nearly a century later,\nEl Greco returns to this same light.',1390),
(36,40,'Tout semble en mouvement.','Everything seems to move.',1370),
(40,45,'Les corps s’allongent,\nles couleurs s’embrasent.','Bodies stretch,\ncolours burst into flame.',1390),
(45,49,'Les mains expriment l’émerveillement.','Hands express wonder.',1360),
(49,56,'Au-dessus des bergers,\nles anges sont emportés\ndans un tourbillon céleste.','Above the shepherds,\nangels are swept up\nin a heavenly whirlwind.',1410),
(56,63,'La terre et le ciel\nse rejoignent autour d’un enfant.','Earth and heaven\ncome together around a child.',1390),
(63,68,'Chez Georges de La Tour,\ntout devient silencieux.','With Georges de La Tour,\neverything falls silent.',1390),
(68,73,'Une main dissimule la flamme\nd’une bougie.','A hand conceals\nthe flame of a candle.',1390),
(73,77,'La lumière effleure les visages.','Light gently touches their faces.',1390),
(77,82,'Une femme contemple son enfant.','A woman gazes at her child.',1390),
(82,90,'Est-ce la Vierge Marie\nou une mère comme tant d’autres ?','Is this the Virgin Mary,\nor a mother like so many others?',1390),
(90,94,'Le peintre laisse planer le mystère.','The painter leaves\nthe mystery unresolved.',1390),
(94,100,'Le sacré rejoint alors\nce que l’humanité a de plus intime.','The sacred meets\nwhat is most intimate in humanity.',1390),
(100,106,'Trois regards.\nUne même lumière.','Three visions.\nOne light.',1390),
(106,114,'De l’éblouissement au silence,\nla peinture nous invite à contempler\nle mystère d’une naissance.','From dazzling light to silence,\npainting invites us to contemplate\nthe mystery of a birth.',1410),
(114,120,'Regarder l’Art vous souhaite\nun merveilleux Noël.','Regarder l’Art wishes you\na wonderful Christmas.',1020)]
def smooth(x):x=max(0,min(1,x));return x*x*(3-2*x)
def ease(x):return smooth(x)
def view(i,cx,cy,z):
 p=IM[i]; a,b=p.size; scale=min(W/a,H/b)*z; nw,nh=a*scale,b*scale
 cx=max(W/2,min(nw-W/2,cx*nw)) if nw>=W else nw/2
 cy=max(H/2,min(nh-H/2,cy*nh)) if nh>=H else nh/2
 return p.transform((W,H),Image.Transform.AFFINE,(1/scale,0,(cx-W/2)/scale,0,1/scale,(cy-H/2)/scale),Image.Resampling.BILINEAR,fillcolor=(9,8,7))
def camera(i,t):
 k=CAM[i]; j=max(0,min(len(k)-2,bisect.bisect_right([q[0] for q in k],t)-1)); a,b=k[j],k[j+1]; u=ease((t-a[0])/(b[0]-a[0]))
 return view(i,*[a[m]+(b[m]-a[m])*u for m in range(1,4)])
def frame(t):
 if t<30:
  im=camera(0,t);return Image.blend(BLACK,im,ease(t/2.5)) if t<2.5 else im
 if t<63:
  im=camera(1,t);return Image.blend(camera(0,29),im,ease((t-30)/2)) if t<32 else im
 if t<100:
  im=camera(2,t);return Image.blend(camera(1,62),im,ease((t-63)/2.5)) if t<65.5 else im
 targets=[(0,.60,.52,3.0),(1,.35,.57,2.7),(2,.53,.60,3.0)]
 if t<106:
  i=min(2,int((t-100)//2)); a=view(*targets[i]); p=camera(2,99) if i==0 else view(*targets[i-1])
  return Image.blend(p,a,ease((t-(100+2*i))/0.8))
 if t<114:
  a=view(2,.53,.60,3+.1*ease((t-106)/8))
  return Image.blend(a,BLACK,ease((t-111.5)/2.5)) if t>111.5 else a
 return BLACK
def stamp(t):
 n=round(t*100);return f'{n//360000}:{(n//6000)%60:02}:{(n//100)%60:02}.{n%100:02}'
FONT=str(R/'sources/caveat.ttf')
def font(n):
 f=ImageFont.truetype(FONT,n);f.set_variation_by_name('Bold');return f
def format_caption(text):
 words=text.split(); existing=text.splitlines()
 for fs in range(76,51,-1):
  if max(font(fs).getlength(x) for x in existing)<=700:
   return text,fs
 for fs in range(76,53,-1):
  f=font(fs)
  cand=[' '.join(words[:i])+'\n'+' '.join(words[i:]) for i in range(1,len(words)) if max(f.getlength(' '.join(words[:i])),f.getlength(' '.join(words[i:])))<=700 and words[i-1] not in ('Le','El','la','le','une','un','the','a','de','du','d’un','d’une','of','to','se')]
  if cand:
   cand.sort(key=lambda t: abs(f.getlength(t.splitlines()[0])-f.getlength(t.splitlines()[-1])))
   return cand[0],fs
 for fs in range(76,51,-1):
  f=font(fs)
  opts=[' '.join(words[:i])+'\n'+' '.join(words[i:j])+'\n'+' '.join(words[j:]) for i in range(1,len(words)-1) for j in range(i+1,len(words))]
  opts=[q for q in opts if max(f.getlength(l) for l in q.splitlines())<=700]
  if opts:
   opts.sort(key=lambda t: max(f.getlength(l) for l in t.splitlines())-min(f.getlength(l) for l in t.splitlines()))
   return opts[0],fs
 raise ValueError(text)
def prepare():
 (R/'sources'/'plans.json').write_text(json.dumps({'camera':CAM,'captions':ROWS},ensure_ascii=False,indent=2))
 for lang,col in [('fr',2),('en',3)]:
  (R/f'scenario-{lang}.txt').write_text('\n\n'.join(r[col] for r in ROWS))
  h='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Caveat,76,&H00FFFFFF,&H00FFFFFF,&H0012100E,&H80000000,-1,0,0,0,100,100,0,0,1,1.5,2.5,2,100,230,490,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
  for j,r in enumerate(ROWS):
   a,b,fr,en,y=r; st=a+(.9 if j in [5,11] else 1.6 if j==0 else .30);end=b-.2; text,fs=format_caption(r[col]); fs=round(fs*1.22); y=(1435 if j==9 else 1385) if j<20 else 1020
   txt=text.replace('\n',r'\N')
   h+=f'Dialogue: 0,{stamp(st)},{stamp(end)},Default,,0,0,0,,{{\\an2\\pos(475,{y})\\fs{fs}\\fad(400,400)}}{txt}\n'
  (R/'sources'/f'{lang}.ass').write_text(h)
def encode():
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-filter_complex_threads','2','-filter_complex',f"[0:v]split=2[a][b];[a]ass={R}/sources/fr.ass:fontsdir={R}/sources[fr];[b]ass={R}/sources/en.ass:fontsdir={R}/sources[en]"]
 for lang in ['fr','en']:
  cmd+=['-map',f'[{lang}]','-an','-c:v','libx264','-preset','veryfast','-threads','3','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',str(R/f'capsule-noel-{lang}.mp4')]
 p=sp.Popen(cmd,stdin=sp.PIPE)
 for n in range(3600):
  p.stdin.write(frame(n/30).tobytes())
  if n%300==0:print(f'Capsule {n//30}s / 120s',flush=True)
 p.stdin.close();assert p.wait()==0
if __name__=='__main__':
 prepare()
 if '--proofs' not in sys.argv:encode()

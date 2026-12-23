"""Production David. Python 3 + Pillow + numpy + ffmpeg. Aucun service génératif.
Modèle graphique : sources de la capsule Noël 2026 du même dépôt.
Exports muets. Les frises restent dans apercus/ jusqu'à validation humaine.
"""
from pathlib import Path
from functools import lru_cache
import json, math, subprocess as sp, sys, bisect, os
import numpy as np
from PIL import Image,ImageOps,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1]; S=R/'sources'; W,H,FPS=1080,1920,30
(S/'.cache').mkdir(exist_ok=True)
(S/'fonts.conf').write_text('<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd"><fontconfig><dir>'+str(S)+'</dir><cachedir>'+str(S/'.cache')+'</cachedir></fontconfig>')
os.environ['FONTCONFIG_FILE']=str(S/'fonts.conf')
os.environ['XDG_CACHE_HOME']=str(S/'.cache')
BLUE=(19,46,68); GOLD=(255,209,131); IVORY=(255,248,232)
FILES=['michelange-visage.jpg','michelange-entier.jpg','michelange-detail.jpg','sixtine.jpg','donatello.jpg','verrocchio.jpg']
IM=[ImageOps.exif_transpose(Image.open(S/f)).convert('RGB') for f in FILES]
@lru_cache(None)
def font(n):
 f=ImageFont.truetype(str(S/'caveat.ttf'),n);f.set_variation_by_name('Bold');return f

def smooth(x):
 x=max(0,min(1,x));return x*x*(3-2*x)

def wrap(s,n=84,width=740):
 lines=[];line=''
 for word in s.split():
  q=(line+' '+word).strip()
  if font(n).getlength(q)>width and line:lines.append(line);line=word
  else:line=q
 if line:lines.append(line)
 return lines

def layout(s,n=84,width=740,lines=4):
 while len(wrap(s,n,width))>lines and n>60:n-=2
 a=wrap(s,n,width);assert len(a)<=lines,(s,a)
 return a,n

def txt(im,s,x,y,n=76,col=IVORY,width=740,anchor='lt'):
 d=ImageDraw.Draw(im)
 while font(n).getlength(s)>width:n-=1
 d.text((x,y),s,font=font(n),fill=col,anchor=anchor,stroke_width=1,stroke_fill=(12,22,30))

def view(i,cx,cy,z):
 p=IM[i];a,b=p.size;s=min(W/a,H/b)*z
 nw,nh=a*s,b*s
 cx=max(W/2,min(nw-W/2,cx*nw)) if nw>=W else nw/2
 cy=max(H/2,min(nh-H/2,cy*nh)) if nh>=H else nh/2
 return p.transform((W,H),Image.Transform.AFFINE,(1/s,0,(cx-W/2)/s,0,1/s,(cy-H/2)/s),Image.Resampling.BILINEAR,fillcolor=BLUE)

# Scripts fournis, paragraphes identiques dans les deux langues.
SCRIPT={l:(R/f'scenario-{l}.txt').read_text().strip().split('\n\n') for l in ['fr','en']}
assert len(SCRIPT['fr'])==len(SCRIPT['en'])==30
weights=[max(2.4,max(len(' '.join(SCRIPT[l][i].split())) for l in SCRIPT)/18+.45) for i in range(30)]
D=[x*118.5/sum(weights) for x in weights]; B=[0]
for d in D:B.append(B[-1]+d)
# Séquences : récit biblique 0..11, corps 12..13, fresque 14..17,
# Donatello 18..21, Verrocchio 22..25, conclusion 26..29.
SEQ=[0,12,14,18,22,26,30]

def phase(t):return min(5,max(0,bisect.bisect_right([B[x] for x in SEQ],t)-1))
def cam(keys,u):
 j=min(len(keys)-2,max(0,bisect.bisect_right([a[0] for a in keys],u)-1));a,b=keys[j:j+2]
 v=smooth((u-a[0])/(b[0]-a[0]));return [a[k]+(b[k]-a[k])*v for k in range(1,4)]

def scene(t):
 k=phase(t);a,b=B[SEQ[k]],B[SEQ[k+1]];u=max(0,min(1,(t-a)/(b-a)))
 if k==0:
  # Visage puis découverte du buste et de la fronde, recul continu.
  im=view(0,*cam([(0,.46,.30,3.8),(.12,.46,.30,3.72),(1,.49,.43,1.48)],u))
 elif k==1:
  # Regard -> torse -> main droite. Photo de détail authentique.
  if u<.48:
   im=view(0,*cam([(0,.49,.43,1.48),(1,.31,.70,2.1)],u/.48))
  elif u<.82:
   im=view(2,*cam([(0,.17,.50,1.95),(1,.17,.54,2.1)],(u-.48)/.34))
   if u<.54:im=Image.blend(view(0,.31,.70,2.1),im,smooth((u-.48)/.06))
  else:
   im=view(1,.50,.5,1.2)
   if u<.9:im=Image.blend(view(2,.17,.54,2.1),im,smooth((u-.82)/.08))
 elif k==2:
  im=view(3,*cam([(0,.5,.5,1),(.08,.5,.5,1),(.38,.52,.5,1.8),(1,.52,.46,1.92)],u))
 elif k==3:
  im=view(4,*cam([(0,.5,.43,1.28),(.26,.51,.73,1.65),(.57,.44,.49,1.95),(1,.52,.20,2.6)],u))
 elif k==4:
  im=view(5,*cam([(0,.52,.46,1.34),(.5,.58,.30,2.1),(1,.55,.20,3.3)],u))
 else:
  i=max(26,min(29,bisect.bisect_right(B,t)-1));v=(t-B[i])/D[i]
  if i==26:
   im=view(4,.5,.43,1.28) if v<.5 else view(5,.52,.46,1.34)
   if .5<=v<.65:im=Image.blend(view(4,.5,.43,1.28),im,smooth((v-.5)/.15))
  elif i==27:
   im=view(3,.52,.46,1.8)
   if t-B[27]<.65:im=Image.blend(view(5,.52,.46,1.34),im,smooth((t-B[27])/.65))
  else:
   im=view(0,.46,.30,3.7+.1*smooth((t-B[28])/(120-B[28])))
   if t-B[28]<.65:im=Image.blend(view(3,.52,.46,1.8),im,smooth((t-B[28])/.65))
 # Fondu entre œuvres, 0,7 s ; maintien du regard final et respiration de 1,5 s.
 if k in [2,3,4,5] and t-a<.7:
  prev={2:(1,.5,.5,1.2),3:(3,.52,.46,1.92),4:(4,.52,.20,2.6),5:(5,.55,.20,3.3)}[k]
  im=Image.blend(view(*prev),im,smooth((t-a)/.7))
 return im

def ass_time(t):
 c=round(t*100);return f'{c//360000}:{c//6000%60:02}:{c//100%60:02}.{c%100:02}'
def prepare():
 plan=[]
 for l in SCRIPT:
  h='''[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: Default,Caveat,84,&H00FFFFFF,&H00FFFFFF,&H001E160C,&H80000000,-1,0,0,0,100,100,0,0,1,1.5,2.5,2,110,230,490,1\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'''
  for i,s in enumerate(SCRIPT[l]):
   lines,n=layout(s);text=r'\N'.join(lines)
   a=B[i]+(.15 if i else 0);b=B[i+1]-.12
   y=600 if i==19 else 1440
   h+=f'Dialogue: 0,{ass_time(a)},{ass_time(b)},Default,,0,0,0,,{{\\an2\\pos(480,{y})\\fs{n}\\fad(150,150)}}{text}\n'
  ref=('Récit biblique — Premier livre de Samuel, 17','Biblical narrative — First Book of Samuel, 17')[l=='en']
  # Référence sur deux lignes, loin des légendes et des zones d'interface.
  rr=r'\N'.join(wrap(ref,42,720))
  h+=f'Dialogue: 0,{ass_time(B[3])},{ass_time(B[4])},Default,,0,0,0,,{{\\an8\\pos(480,220)\\fs42\\fad(300,300)}}{rr}\n'
  (S/f'{l}.ass').write_text(h)
  plan.append({'language':l,'words':len(' '.join(SCRIPT[l]).split()),'duration_seconds':120,'audio':False,'captions':[{'start':round(B[i],3),'end':round(B[i+1],3),'text':s} for i,s in enumerate(SCRIPT[l])]})
 (S/'plans.json').write_text(json.dumps({'capsules':plan,'sequences':[{'sequence':k+1,'start':round(math.ceil(B[SEQ[k]]*FPS)/FPS,3),'end':120 if k==5 else round(math.ceil(B[SEQ[k+1]]*FPS)/FPS,3)} for k in range(6)],'frise':{'opening':[0,2],'Donatello':[2,5.5],'Verrocchio':[5.5,9],'Michelangelo marble':[9,12.5],'Sistine':[12.5,16],'credits':[16,20],'greetings':[20,25]}},ensure_ascii=False,indent=2))

@lru_cache(None)
def veil():
 yy=np.linspace(0,1,H)[:,None];a=np.clip((yy-.55)/.22,0,1)*145
 im=Image.new('RGBA',(W,H),(9,20,30));im.putalpha(Image.fromarray(np.broadcast_to(a,(H,W)).astype('uint8')));return im

def shaded(im):return Image.alpha_composite(im.convert('RGBA'),veil()).convert('RGB')

def capsule_encode():
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-filter_complex_threads','2','-filter_complex',f'[0:v]split=2[a][b];[a]ass={S}/fr.ass:fontsdir={S}[fr];[b]ass={S}/en.ass:fontsdir={S}[en]']
 for l in SCRIPT:cmd+=['-map',f'[{l}]','-an','-c:v','libx264','-preset','superfast','-threads','3','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(R/f'david-capsule-{l}.mp4')]
 p=sp.Popen(cmd,stdin=sp.PIPE)
 for n in range(120*FPS):
  p.stdin.write(shaded(scene(n/FPS)).tobytes())
  if n%(FPS*10)==0:print('capsules',n/FPS,'/120',flush=True)
 p.stdin.close();assert p.wait()==0

def compact_capsules():
 # Limite les fichiers de diffusion volumineux, sans réduire la définition.
 for lang in SCRIPT:
  path=R/f'david-capsule-{lang}.mp4'
  if not path.exists() or path.stat().st_size<=75*1024**2:continue
  out=S/'.cache'/f'david-capsule-{lang}-compact.mp4'
  sp.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(path),'-map','0:v:0','-an','-c:v','libx264','-preset','veryfast','-threads','2','-crf','20','-maxrate','5000k','-bufsize','10000k','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],check=True)
  assert out.stat().st_size<80*1024**2
  out.replace(path)
  print('compact',lang,'OK',flush=True)

def upgrade_donatello_caption():
 start=math.ceil(B[19]*FPS);end=math.ceil(B[20]*FPS)
 vf=f'[0:v]setpts=PTS+{start},split=2[a][b];[a]ass={S}/fr.ass:fontsdir={S},setpts=N[fr];[b]ass={S}/en.ass:fontsdir={S},setpts=N[en]'
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-filter_complex_threads','2','-filter_complex',vf]
 for lang in SCRIPT:cmd+=['-map',f'[{lang}]','-an','-c:v','libx264','-preset','superfast','-threads','2','-crf','18','-pix_fmt','yuv420p',str(S/'.cache'/f'caption-patch-{lang}.mp4')]
 p=sp.Popen(cmd,stdin=sp.PIPE)
 for n in range(start,end):p.stdin.write(shaded(scene(n/FPS)).tobytes())
 p.stdin.close();assert p.wait()==0
 for lang in SCRIPT:
  path=R/f'david-capsule-{lang}.mp4';patch=S/'.cache'/f'caption-patch-{lang}.mp4';out=S/'.cache'/f'caption-fixed-{lang}.mp4'
  vf=f'[0:v]split=2[a][c];[a]trim=end_frame={start},setpts=PTS-STARTPTS[a1];[1:v]setpts=N/(30*TB)[b1];[c]trim=start_frame={end},setpts=PTS-STARTPTS[c1];[a1][b1][c1]concat=n=3:v=1:a=0,setpts=N/(30*TB)[v]'
  sp.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(path),'-i',str(patch),'-filter_complex_threads','2','-filter_complex',vf,'-map','[v]','-an','-c:v','libx264','-preset','veryfast','-threads','2','-crf','20','-maxrate','5000k','-bufsize','10000k','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],check=True)
  out.replace(path);print('caption et diffusion',lang,'OK',flush=True)

def normalize_capsule_clocks():
 for lang in SCRIPT:
  path=R/f'david-capsule-{lang}.mp4';out=S/'.cache'/f'clock-{lang}.mp4'
  info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]));n=int(info['streams'][0]['nb_frames']);assert 3598<=n<=3600
  vf=f'setpts=N/(30*TB),tpad=stop_mode=clone:stop={3600-n}'
  sp.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(path),'-vf',vf,'-frames:v','3600','-r','30','-fps_mode','cfr','-an','-c:v','libx264','-preset','veryfast','-threads','2','-crf','20','-maxrate','5000k','-bufsize','10000k','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],check=True)
  out.replace(path);print('cadence',lang,'OK',flush=True)

DATES=[1440,1470,1502.5,1510];LABELS=['1440','1470','1501–1504','1508–1512'];ART=[4,5,1,3]

def axis(im,year,scale=12):
 d=ImageDraw.Draw(im);x=110;y0=815
 d.line((x,25,x,1895),fill=GOLD,width=2)
 for yr in range(1300,2031,5):
  y=y0+(year-yr)*scale
  if 30<y<1890:
   d.line((x-(26 if yr%25==0 else 12),y,x,y),fill=GOLD,width=2)
   if yr%25==0 and abs(y-y0)>40:txt(im,str(yr),130,y,32,width=100,anchor='lm')
 d.ellipse((99,804,121,826),fill=GOLD)

@lru_cache(None)
def frise_art(i):
 return frise_picture(i,1)

def frise_picture(i,u):
 cx,cy,z=[(.5,.43,1.28),(.52,.46,1.34),(.5,.5,1.24),(.52,.5,1.8)][i]
 return shaded(view(ART[i],cx,cy+.025*u,z))

def frise(t,l):
 im=Image.new('RGB',(W,H),BLUE)
 if t<2:
  year=2027+(1440-2027)*smooth((t-1)/1);axis(im,year,2.5+9.5*smooth(t-1))
  if t<1:txt(im,('Vous êtes ici','You are here')[l],210,815,70,width=700,anchor='lm')
  txt(im,('Remonter le temps','Back in time')[l],480,1100,84,width=700,anchor='mm')
 elif t<16:
  i=min(3,int((t-2)/3.5));u=(t-2-i*3.5)/3.5
  # Vue immersive ; panoramique vertical dans la photographie, sans bande ajoutée.
  im=frise_picture(i,u)
  if i and u<.15:
   prev=frise_art(i-1)
   im=Image.blend(prev,im,smooth(u/.15))
  offset=round(80*u)
  year=DATES[i] if i==0 else DATES[i-1]+(DATES[i]-DATES[i-1])*smooth(u/.30)
  axis(im,year)
  txt(im,LABELS[i],220,1130-offset,144,width=740)
  if i in [0,1]:txt(im,('VERS','C.')[l],220,1080-offset,42,col=GOLD)
  artist=['Donatello','Andrea del Verrocchio',('Michel-Ange','Michelangelo')[l],('Michel-Ange','Michelangelo')[l]][i]
  txt(im,artist,220,1320-offset,70,width=630)
  txt(im,('David et Goliath','David and Goliath')[l] if i==3 else 'David',220,1400-offset,58,width=630)
 elif t<20:
  txt(im,'regarder-art.fr',480,360,104,width=740,anchor='mm')
  rows=['PHOTOGRAPHIES · COMMONS' if not l else 'PHOTOGRAPHS · COMMONS','Jörg Bittner Unna · CC BY 3.0 / BY-SA 4.0','Rufus46 · CC BY-SA 3.0','Miguel Hermoso Cuesta · CC BY-SA 4.0','The Yorck Project · Domaine public' if not l else 'The Yorck Project · Public domain','creativecommons.org/licenses/by-sa/4.0/','Recadrages et mouvements de caméra' if not l else 'Crops and camera movements']
  for j,s in enumerate(rows):txt(im,s,480,650+j*90,46,width=740,anchor='mm')
  txt(im,'https://regarder-art.fr',480,1320,62,width=740,anchor='mm')
  signature=(('Comprendre la Renaissance,','une œuvre à la fois.'),('Understanding the Renaissance,','one artwork at a time.'))[l]
  for j,line in enumerate(signature):txt(im,line,480,1400+j*50,40,width=740,anchor='mm')
 else:
  # Rupture claire après les crédits ; écran de vœux indépendant.
  rows=(['Que cette nouvelle année','soit celle de l’audace','et de la découverte.','Belle année 2027.'],['May the new year','bring courage and discovery.','Happy New Year 2027.'])[l]
  txt(im,'Regarder l’Art',480,440,82,width=800,anchor='mm')
  for j,s in enumerate(rows[:-1]):txt(im,s,480,800+j*100,74,width=800,anchor='mm')
  txt(im,rows[-1],480,1250,98,col=GOLD,width=740,anchor='mm')
  ImageDraw.Draw(im).line((360,1450,720,1450),fill=GOLD,width=2)
  if t<20.35:im=Image.blend(Image.new('RGB',(W,H),BLUE),im,smooth((t-20)/.35))
 return im

@lru_cache(None)
def static_card(t,l):return frise(t,l)

def frise_encode():
 for l,lang in enumerate(SCRIPT):
  p=sp.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-threads','3','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(R/'apercus'/f'david-frise-voeux-{lang}-apercu.mp4')],stdin=sp.PIPE)
  for n in range(25*FPS):
   t=n/FPS;im=static_card(18,l) if 16<=t<20 else static_card(23,l) if t>=20.35 else frise(t,l)
   p.stdin.write(im.tobytes())
   if n%(FPS*5)==0:print('frise',lang,n/FPS,'/25',flush=True)
  p.stdin.close();assert p.wait()==0

def proofs():
 for l,lang in enumerate(SCRIPT):
  board=Image.new('RGB',(270*6,480),BLUE)
  for j,t in enumerate([1,B[12]+1,B[14]+3,B[18]+5,B[22]+5,117]):
   im=shaded(scene(t));idx=min(29,bisect.bisect_right(B,t)-1);lines,n=layout(SCRIPT[lang][idx]);d=ImageDraw.Draw(im)
   for q,s in enumerate(reversed(lines)):d.text((480,(600 if idx==19 else 1440)-q*n),s,font=font(n),anchor='ms',fill='white',stroke_width=2,stroke_fill=(12,22,30))
   board.paste(im.resize((270,480)),(j*270,0))
  board.save(R/'controle'/f'capsule-{lang}-planche.jpg',quality=92)
  board=Image.new('RGB',(270*7,480),BLUE)
  for j,t in enumerate([.5,3.5,7,10.5,14,18,23]):board.paste(frise(t,l).resize((270,480)),(j*270,0))
  board.save(R/'controle'/f'frise-{lang}-planche.jpg',quality=92)
  im=shaded(view(0,.46,.30,3.5));title=('LE COURAGE\nFACE AU GÉANT','COURAGE IN THE\nFACE OF A GIANT')[l]
  txt(im,'DAVID',480,1180,120,width=740,anchor='mm')
  for j,s in enumerate(title.splitlines()):txt(im,s,480,1340+j*110,86,width=740,anchor='mm')
  txt(im,'Regarder l’Art',480,1630,56,width=740,anchor='mm');im.save(R/f'vignette-{lang}.jpg',quality=95)
if __name__=='__main__':
 prepare()
 if '--proofs' in sys.argv:proofs()
 if '--capsules' in sys.argv:
  capsule_encode();compact_capsules()
 if '--compact' in sys.argv:compact_capsules()
 if '--normalize-clocks' in sys.argv:normalize_capsule_clocks()
 if '--upgrade-donatello-caption' in sys.argv:upgrade_donatello_caption()
 if '--frises-apercus' in sys.argv:frise_encode()

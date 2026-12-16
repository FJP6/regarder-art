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
# Artistic camera and narration are maintained in revision.py.
checks=[]
def ease(u):
 u=max(0,min(1,u));return u*u*u*(10+u*(-15+6*u))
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

if __name__=='__main__':
 if '--film' in sys.argv:
  import revision
  revision.proofs()
  for l in range(2):revision.render(l)
 elif '--frise-preview' in sys.argv:
  render(lambda t:[timeline(t,l) for l in range(2)],[ROOT/f'apercus/Frise-{l}.mp4' for l in ['FR','EN']],20,(540,960))
 elif '--frise-final' in sys.argv:
  if not (ROOT/'VALIDATION-FRISE.txt').exists():raise SystemExit('Validation explicite requise.')
  render(lambda t:[timeline(t,l) for l in range(2)],[ROOT/f'Frise-chronologique-{l}.mp4' for l in ['FR','EN']],20)
 else:print('Use --film, --frise-preview or --frise-final. Artistic proofs: revision.py --proofs')

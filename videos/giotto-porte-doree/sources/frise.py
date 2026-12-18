"""Arcimboldo V2 timeline layout, recoloured navy blue, adapted to Giotto.
Four authentic full-bleed frescoes; one historical journey; 20 seconds, silent.
--preview: 540x960. --final: 1080x1920, only after explicit preview approval.
"""
from pathlib import Path
from functools import lru_cache
from datetime import date
import math,json,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1];A=R/'sources/assets';M=json.loads((R/'sources/frise.json').read_text())
S=1.5 if '--final' in sys.argv else .75
W,H=round(720*S),round(1280*S);FPS,D=30,20
NAVY='#132E44';GOLD='#FFD183';IVORY='#FFF9E8';BLUE='#C2D8ED'
# Reference measurements in the 720x1280 Arcimboldo V2 film.
AXIS_X=96;AXIS_TOP=112;AXIS_BOTTOM=1090;CURSOR_Y=595
CHANGES=[7,9.5,12];CROSSFADE=1.5
PHOTO_KEYS=[(.64,.98),(.425,.90),(.64,550/744),(.28,.88)]
photos=[Image.open(R/w['image']).convert('RGB') for w in M['works']]
def ease(u):
 u=max(0,min(1,u));return u*u*u*(10+u*(-15+6*u))
def xy(a):return tuple(round(v*S) for v in a)
@lru_cache(None)
def font(n,style='regular'):
 fn={'regular':'LiberationSerif-Regular.ttf','italic':'LiberationSerif-Italic.ttf','sans':'DejaVuSans.ttf'}[style]
 return ImageFont.truetype(str(A/fn),max(1,round(n*S)))
def text(im,pos,s,n,col=IVORY,style='regular',anchor='lt',maxw=420):
 d=ImageDraw.Draw(im)
 while d.textlength(s,font=font(n,style))>maxw*S:n-=1
 d.text(xy(pos),s,font=font(n,style),fill=col,anchor=anchor)
def blank():return Image.new('RGB',(W,H),NAVY)

def photo(i,t):
 p=photos[i];start=[3.5]+CHANGES;u=ease((t-start[i])/3.5)
 cx,hf=PHOTO_KEYS[i];hh=p.height*hf/(1+.012*u);ww=hh*720/1280
 x=p.width*cx;y=p.height-hh/2
 box=(x-ww/2,y-hh/2,x+ww/2,y+hh/2)
 assert 0<=box[0]<box[2]<=p.width and 0<=box[1]<box[3]<=p.height,(i,box,p.size)
 return p.resize((W,H),Image.Resampling.BICUBIC,box=box)

# Soft, diffuse dressing. The central painted faces retain the source colours.
left=Image.new('L',(W,1));left.putdata([round(95*max(0,1-(x/S)/180)**1.5) for x in range(W)]);left=left.resize((W,H))
lower=Image.new('L',(1,H));lower.putdata([round(215*ease(((y/S)-650)/480)) for y in range(H)]);lower=lower.resize((W,H))
foot=Image.new('L',(1,H));foot.putdata([round(255*ease(((y/S)-1060)/220)) for y in range(H)]);foot=foot.resize((W,H))
@lru_cache(None)
def veil_layer(kind):
 p=Image.new('RGBA',(W,H),NAVY if kind in ['left','foot'] else '#000000');p.putalpha({'left':left,'lower':lower,'foot':foot}[kind]);return p

def background(t):
 if t<3.5:return blank()
 i=sum(t>=a for a in CHANGES)
 im=photo(i,t)
 if i and t<CHANGES[i-1]+CROSSFADE:im=Image.blend(photo(i-1,t),im,ease((t-CHANGES[i-1])/CROSSFADE))
 im=im.convert('RGBA')
 for kind in ['left','lower','foot']:im=Image.alpha_composite(im,veil_layer(kind))
 im=im.convert('RGB')
 if t<4.5:im=Image.blend(blank(),im,ease((t-3.5)))
 if t>15:im=Image.blend(im,blank(),.83*ease((t-15)/.55))
 return im

def timeline(im,t,lang):
 d=ImageDraw.Draw(im);q=ease((t-2.5)/2);scale=1.1+7.9*q
 now=date.today().year;target_y=206+(now-1305)*1.1;target_y+=(CURSOR_Y-target_y)*q
 d.line(xy((AXIS_X,AXIS_TOP,AXIS_X,AXIS_BOTTOM)),fill=GOLD,width=max(1,round(1*S)))
 for year in range(900,now+1,5):
  yy=target_y-(year-1305)*scale
  if not AXIS_TOP+10<yy<AXIS_BOTTOM-10:continue
  a=1 if year%20==0 else q
  if a<=.01:continue
  col=tuple(round(b+(g-b)*a) for b,g in zip((19,46,68),(255,209,131)))
  length=30 if year%100==0 else 21 if year%25==0 and q>.5 else 14
  d.line(xy((AXIS_X-length,yy,AXIS_X,yy)),fill=col,width=max(1,round(S)))
  label=year%100==0 or (year%50==0 and q>.9)
  if label and year!=now and abs(yy-target_y)>46:text(im,(124,yy-12),str(year),24,IVORY,'sans',maxw=95)
 # The current-era point is only an opening marker, with no printed present year.
 if t<2.75:
  yy=target_y-(now-1305)*scale
  if AXIS_TOP<yy<AXIS_BOTTOM:d.ellipse(xy((AXIS_X-11,yy-11,AXIS_X+11,yy+11)),fill=GOLD)
 if t<4.8:
  if AXIS_TOP<target_y<AXIS_BOTTOM:
   d.ellipse(xy((AXIS_X-10,target_y-10,AXIS_X+10,target_y+10)),fill=GOLD)
   text(im,(124,target_y-17),'1305',36,GOLD,maxw=120)
 if t>=2.5:
  d.ellipse(xy((AXIS_X-11,CURSOR_Y-11,AXIS_X+11,CURSOR_Y+11)),fill=GOLD)
 if t>=15:text(im,(124,CURSOR_Y-14),'1305',32,GOLD,maxw=110)

def opening(t,lang):
 p=Image.new('RGBA',(W,H));text(p,(132,188),['Nous sommes ici','You are here'][lang],38,GOLD,'italic',maxw=515)
 for j,l in enumerate([['Remonter','le temps'],['Back in','time']][lang]):text(p,(370,498+j*66),l,54,IVORY,'italic','mt',440)
 return p

def information(t,lang):
 p=Image.new('RGBA',(W,H));text(p,(140,850),'1305',118,IVORY,maxw=250)
 text(p,(140,960),'Giotto',42)
 i=sum(t>=a+.75 for a in CHANGES)
 s=M['works'][i][['title_fr','title_en'][lang]].replace('\n',' ')
 title=Image.new('RGBA',(W,H));text(title,(140,1020),s,34,GOLD,'italic',maxw=420)
 # Titles change gently midway through the photographic cross dissolve.
 alpha=1
 for a in CHANGES:
  mid=a+.75
  if mid-.22<=t<mid:alpha=ease((mid-t)/.22)
  elif mid<=t<mid+.25:alpha=ease((t-mid)/.25)
 if alpha<1:title.putalpha(title.getchannel('A').point(lambda v:round(v*alpha)))
 p=Image.alpha_composite(p,title)
 for j,line in enumerate([['Humaniser','le sacré'],['Humanising','the sacred']][lang]):text(p,(415,872+j*31),line,27,GOLD,'italic',maxw=145)
 return p

def ending(t,lang):
 p=Image.new('RGBA',(W,H))
 if t<17:
  text(p,(140,755),['Sources des images','Image sources'][lang],36,GOLD,maxw=420)
  lines=[['Wikimedia Commons · PD-Art','Jörgens.Mi / Wikipedia · CC BY-SA 3.0','Adaptation : CC BY-SA 4.0'],['Wikimedia Commons · PD-Art','Jörgens.Mi / Wikipedia · CC BY-SA 3.0','Adaptation: CC BY-SA 4.0']][lang]
  for j,s in enumerate(lines):text(p,(140,835+j*68),s,27,IVORY,'sans',maxw=420)
 else:
  text(p,(140,825),'regarder-art.fr',48,GOLD,maxw=420)
  for j,s in enumerate([['Apprendre à voir,','oser regarder.'],['Learn to see,','dare to look.']][lang]):text(p,(140,945+j*52),s,35,IVORY,'italic',maxw=420)
 return p

def frame(t,lang):
 im=background(t).convert('RGBA')
 if t<3.5:
  p=opening(t,lang);p.putalpha(p.getchannel('A').point(lambda v:round(v*(1-ease((t-2.5)/.6)))));im=Image.alpha_composite(im,p)
 if 4.5<=t<15.2:
  p=information(t,lang);alpha=min(ease((t-4.5)/.35),ease((15.2-t)/.35));p.putalpha(p.getchannel('A').point(lambda v:round(v*alpha)));im=Image.alpha_composite(im,p)
 if t>=15:
  p=ending(t,lang);alpha=ease((t-15)/.3) if t<17 else ease((t-17)/.3)
  if t<17:alpha=min(alpha,ease((17-t)/.25))
  p.putalpha(p.getchannel('A').point(lambda v:round(v*alpha)));im=Image.alpha_composite(im,p)
 im=im.convert('RGB');timeline(im,t,lang);return im

if __name__=='__main__':
 assert len(M['works'])==4
 if '--final' in sys.argv and M.get('status')!='approved':raise SystemExit('Explicit approval of the revised previews is required before final export.')
 for lang in [0,1]:
  code=['FR','EN'][lang];sheet=Image.new('RGB',(W*6,H),NAVY)
  for i,t in enumerate([1,5.7,8.8,11.3,14,18.5]):sheet.paste(frame(t,lang),(i*W,0))
  sheet.save(R/f'apercus/Frise-planche-{code}.jpg',quality=93)
 if '--proofs' not in sys.argv:
  for lang in [0,1]:
   code=['FR','EN'][lang];out=R/f'Frise chronologique {code}.mp4' if S==1.5 else R/f'apercus/Frise-apercu-{code}.mp4'
   p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-threads','2','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
   for n in range(D*FPS):p.stdin.write(frame(n/FPS,lang).tobytes())
   p.stdin.close();assert p.wait()==0;print(out,flush=True)

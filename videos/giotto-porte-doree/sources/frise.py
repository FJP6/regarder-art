"""20-second independent timeline. Requires four selected, credited photographs.
--preview creates 540x960 FR/EN drafts. --final only after explicit user approval.
No music. One backward journey, then four frescoes at the same historical date.
"""
from pathlib import Path
from datetime import date
import json,sys,subprocess,math
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1];M=json.loads((R/'sources/frise.json').read_text())
BG='#132E44';GOLD='#FFD183';BLUE='#C2D8ED';WHITE='white'
def ease(u):
 u=max(0,min(1,u));return u*u*u*(10+u*(-15+6*u))
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',n)
def text(im,xy,s,n,col=WHITE,anchor='mt',maxw=700):
 d=ImageDraw.Draw(im)
 while d.textlength(s,font=font(n))>maxw:n-=1
 d.text(xy,s,font=font(n),fill=col,anchor=anchor)
def frame(t,lang,works):
 im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
 text(im,(475,280),'Regarder l’Art',54,GOLD)
 # The cursor never moves. Historical ticks scroll below it during one journey.
 x,y=150,650;d.line((x,400,x,1390),fill=BLUE,width=2)
 now=date.today().year;u=ease((t-3)/3);current=now+(1305-now)*u;scale=.9+4*u
 for yr in range(1100,2001,25):
  yy=y+(current-yr)*scale
  if 420<yy<1380:
   d.line((x-15,yy,x,yy),fill=BLUE,width=2)
   if yr%100==0:text(im,(x-24,yy),str(yr),26,BLUE,'rm',95)
 d.ellipse((x-12,y-12,x+12,y+12),fill=GOLD)
 if t<6:
  text(im,(500,620),['Nous sommes ici','You are here'][lang],52,GOLD)
  text(im,(500,850),['Remonter le temps','Back in time'][lang],48)
 elif t<14:
  text(im,(500,390),'1305',96,GOLD)
  for i,w in enumerate(works):
   xx=265+(i%2)*292;yy=540+(i//2)*345
   p=Image.open(R/w['image']).convert('RGB');p.thumbnail((275,240),Image.Resampling.LANCZOS)
   im.paste(p,(xx+(275-p.width)//2,yy+(240-p.height)//2))
   title=w[['title_fr','title_en'][lang]]
   # Titles fit exactly two lines at most; use user-approved line breaks.
   lines=title.split('\n');assert len(lines)<=2
   for j,line in enumerate(lines):text(im,(xx+137,yy+252+j*37),line,29,maxw=275)
  text(im,(500,1265),['Humaniser le sacré','Humanising the sacred'][lang],42,GOLD)
 elif t<17:
  text(im,(500,490),['Photographies','Photographs'][lang],48,GOLD)
  for i,w in enumerate(works):text(im,(500,610+i*130),w['credit'],30,maxw=620)
  text(im,(500,1210),['Sources dans le dossier joint','Sources in the production folder'][lang],28,BLUE,maxw=620)
 else:
  text(im,(500,720),'regarder-art.fr',66,GOLD,maxw=650)
  for j,line in enumerate([['Apprendre à voir,','oser regarder.'],['Learn to see,','dare to look.']][lang]):text(im,(500,940+j*85),line,46)
 return im
if __name__=='__main__':
 works=M['works']
 if len(works)!=4:raise SystemExit('En attente des titres, fichiers et crédits des quatre fresques. Aucun export de frise créé.')
 for w in works:
  for k in ['image','title_fr','title_en','credit','source','licence']:assert w.get(k),k
  assert (R/w['image']).is_file()
 final='--final' in sys.argv
 size=(1080,1920) if final else (540,960)
 for l,lang in enumerate(['FR','EN']):
  out=R/f'Frise chronologique {lang}.mp4' if final else R/f'apercus/Frise-apercu-{lang}.mp4'
  p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-threads','2','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
  for n in range(600):p.stdin.write(frame(n/30,l,works).resize(size,Image.Resampling.LANCZOS).tobytes())
  p.stdin.close();assert p.wait()==0

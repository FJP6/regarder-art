from pathlib import Path
import subprocess as sp,json,csv
from PIL import Image,ImageChops
for l in ['FR','EN']:
 f='Bellini-'+l+'.mp4'
 stream=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
 assert len(stream)==1
 v=stream[0]
 assert (v['width'],v['height'],v['r_frame_rate'],v['codec_name'],v['pix_fmt'],v['nb_frames'],float(v['duration']))==(1080,1920,'30/1','h264','yuv420p','2250',75.)
 with open('controle/Textes-'+l+'.csv') as h:
  rows=list(csv.reader(h))[1:]
  for r in rows:
   x,y,a,b=map(int,r[2:])
   assert 100<=x<a<=850 and 310<=y<b<=1390
 print(f,len(rows),flush=True)
 samples=[2.5,7,13,16,19,23,26,29.3,33,38.5,42,46,49,55,59,63,65,66.5,69.8,73]
 filt='select='+'+'.join('eq(n\\,%d)'%round(i*30) for i in samples)+',scale=324:576:flags=lanczos,tile=5x4'
 sp.run(['ffmpeg','-y','-loglevel','error','-xerror','-threads','2','-i',f,'-vf',filt,'-frames:v','1','-q:v','2','controle/Film-'+l+'-324.jpg'],check=True)
 sp.run(['ffmpeg','-y','-loglevel','error','-xerror','-threads','2','-i',f,'-vf','fps=1/3,scale=180:320,tile=5x5','-frames:v','1','-q:v','2','controle/Continuite-'+l+'.jpg'],check=True)
 ss=Image.open('controle/Film-'+l+'-324.jpg')
 im=Image.new('RGB',(1080,640))
 for j,k in enumerate([12,15,18]):
  a=k%5*324;b=k//5*576
  im.paste(ss.crop((a,b,a+324,b+576)).resize((360,640)),(360*j,0))
 from PIL import ImageDraw
 d=ImageDraw.Draw(im,'RGBA')
 for i in range(3):
  x=360*i
  for rect in [(0,0,359,65),(295,66,359,467),(0,468,359,639)]:
   u,top,r,b=rect;d.rectangle((u+x,top,r+x,b),fill=(0,12,30,123))
  for j in range(4):d.ellipse((x+316,246+60*j,x+339,269+60*j),outline='#ffffff',width=2)
  for yy,w in [(511,124),(537,241),(562,178)]:d.line((x+26,yy,x+26+w,yy),fill=(248,248,255,190),width=4)
 im.save('controle/Marges-'+l+'.jpg',quality=91)
 with open('controle/Verification-'+l+'.json','w') as fp:json.dump({k:v[k] for k in ['codec_name','width','height','duration','color_space','r_frame_rate','nb_frames','pix_fmt']},fp,indent=2)
 for key,sec in [('Ensemble',8),('Oiseau',50.9),('Question',62.8),('Lapin',69.7)]:
  sp.run(['ffmpeg','-y','-loglevel','error','-ss',str(sec),'-threads','2','-i',f,'-frames:v','1','-q:v','2','controle/'+key+'-'+l+'.jpg'],check=True)
 assert Image.open('Vignette-'+l+'.jpg').size==(1080,1920)
 assert len(rows)==13
 r=[row for row in rows if any(word in row[1].lower() for word in ('lapin','rabbit'))]
 assert len(r)==1 and float(r[0][0])==61.15

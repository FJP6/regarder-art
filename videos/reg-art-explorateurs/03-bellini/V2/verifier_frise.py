from animer_frise import BASE,LENGTH,FPS,X,Y,C,render,positions,dates,Image,ImageDraw
from PIL import ImageChops,ImageStat
from pathlib import Path
import subprocess as sp,json
target=BASE/'controle'
target.mkdir(exist_ok=True)
samples=[1.6,3.55,7,11.63,15,19.5,23,27.7,31,38.5,43.5]
for k,t in enumerate((7,15,23,31)):
 assert abs(positions(t)[0]-dates[k])<.001
for en,lang in enumerate(('FR','EN')):
 path=BASE/('Frise-'+lang+'.mp4')
 meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',path]))['streams']
 assert len(meta)==1
 m=meta[0]
 assert (m['width'],m['height'],m['codec_name'],m['pix_fmt'],m['r_frame_rate'],int(m['nb_frames']),float(m['duration']))==(1080,1920,'h264','yuv420p','30/1',LENGTH*FPS,LENGTH)
 frames=[round(t*FPS) for t in samples]
 filt="select="+'+'.join('eq(n\\,%d)'%i for i in frames)
 pr=sp.Popen(['ffmpeg','-loglevel','error','-xerror','-threads','2','-i',path,'-vf',filt,'-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
 thumb=Image.new('RGB',(4*270,3*480),'#10263a')
 margin=Image.new('RGB',(360*4,640))
 errs=[]
 for j,i in enumerate(frames):
  q=Image.frombytes('RGB',(1080,1920),pr.stdout.read(1080*1920*3))
  diff=ImageChops.difference(render(i/FPS,en),q)
  err=round(sum(ImageStat.Stat(diff).mean)/3,3)
  assert err<6,(i,err)
  errs.append(err)
  if i<35*FPS:
   r,g,b=q.getpixel((X,Y))
   assert r>215 and g>165 and b<175,(i,r,g,b)
  thumb.paste(q.resize((270,480),Image.Resampling.LANCZOS),(270*(j%4),480*(j//4)))
  if j in (0,2,6,8):
   tile=q.resize((360,640),Image.Resampling.LANCZOS)
   d=ImageDraw.Draw(tile,'RGBA')
   for box in [(0,0,359,65),(295,66,359,467),(0,468,359,639)]:d.rectangle(box,fill=(0,12,30,155))
   for n in range(4):d.ellipse((316,246+60*n,339,269+60*n),outline='#ffffff',width=2)
   for yy,w in [(511,124),(537,241),(562,178)]:d.line((26,yy,26+w,yy),fill=(248,248,255,190),width=4)
   margin.paste(tile,(360*(0,2,6,8).index(j),0))
 assert pr.stdout.read()==b'' and pr.wait()==0
 thumb.paste(Image.open(BASE/('Vignette-'+lang+'.jpg')).resize((270,480)),(810,960))
 thumb.save(target/('Frise-'+lang+'-plans.jpg'),quality=94)
 margin.save(target/('Frise-'+lang+'-marges.jpg'),quality=94)
 log={k:m[k] for k in ['codec_name','width','height','duration','color_space','r_frame_rate','nb_frames','pix_fmt']}
 log.update(frames=frames,mean_absolute_pixel_differences=errs)
 (target/('Frise-'+lang+'-verification.json')).write_text(json.dumps(log,indent=2))
 print(lang,log,flush=True)

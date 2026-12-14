from film import *
from pathlib import Path
import numpy as np,json
for p in sorted(Path('.').glob('*.mp4')):
 if not p.name.startswith(("Capsule-artistique-","Frise-")):continue
 info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]))
 v=info['streams'][0];fr=p.name.startswith('Frise')
 assert (v['width'],v['height'],v['codec_name'],v['pix_fmt'],v['r_frame_rate'])==(1080,1920,'h264','yuv420p','30/1')
 assert int(v['nb_frames'])==(1200 if fr else 3000)
 Path('controle/'+p.stem+'.json').write_text(json.dumps(info,indent=2))
 times=[90,270,450,630,810,1050] if fr else [round(15*(float(a)+float(b))) for a,b,*_ in rows]
 grid=Image.new('RGB',(324*(3 if fr else 5),576*(2 if fr else 5)))
 proc=subprocess.Popen(['ffmpeg','-v','error','-xerror','-threads','2','-i',str(p),'-vf','scale=360:640','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
 diff=[];old=None
 for n in range(int(v['nb_frames'])):
  raw=proc.stdout.read(360*640*3);im=Image.frombytes('RGB',(360,640),raw)
  if n in times:
   j=times.index(n);w=3 if fr else 5;grid.paste(im.resize((324,576)),(324*(j%w),576*(j//w)))
  a=np.asarray(im.convert('L'),dtype='int16')[140:380,::2]
  if old is not None:diff.append(np.abs(a-old).mean())
  old=a
 assert proc.wait()==0
 print(p,max(diff),np.argmax(diff)/30,flush=True)
 np.savetxt('controle/'+p.stem+'.csv',diff,fmt='%.5f')
 grid.save('controle/'+p.stem+'.jpg',quality=94)
 subprocess.run(['ffmpeg','-loglevel','error','-y','-ss','21' if fr else '95.9','-i',str(p),'-frames:v','1','controle/'+p.stem+'.png'],check=True)

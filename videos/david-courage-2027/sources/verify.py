from pathlib import Path
import subprocess as sp,json,hashlib
from PIL import Image
R=Path(__file__).resolve().parents[1]
checks=[]
paths=list(R.glob('david-capsule-*.mp4'))+list((R/'apercus').glob('*.mp4'))
assert len(paths)==4, 'Attendre la fin des quatre rendus'
for p in paths:
 data=json.loads(sp.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(p)]));v=data['streams'][0];dur=float(data['format']['duration']);expected=120 if 'capsule' in p.name else 25
 assert len(data['streams'])==1 and v['codec_type']=='video'
 assert (v['width'],v['height'],v['codec_name'],v['pix_fmt'],v['r_frame_rate'])==(1080,1920,'h264','yuv420p','30/1')
 assert abs(dur-expected)<.001
 assert int(v['nb_frames'])==expected*30
 sp.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True)
 checks.append({'file':str(p.relative_to(R)),'duration_seconds':dur,'width':1080,'height':1920,'fps':30,'video_frames':int(v['nb_frames']),'audio_tracks':0,'full_decode':'OK','bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
 for t in ([1,51,61,79,98,117] if expected==120 else [0.5,3.5,7,10.5,14,18,23]):
  sp.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',str(t),'-i',str(p),'-frames:v','1',str(R/'controle'/f'{p.stem}-{t}.jpg')],check=True)
images=[]
for p in (R/'sources').glob('*.jpg'):
 im=Image.open(p);im.verify();images.append({'file':p.name,'size':im.size,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(R/'controle/verification.json').write_text(json.dumps({'videos':checks,'sources':images,'frises_status':'APERÇUS — validation explicite requise','no_final_timeline_exports':not any(R.glob('david-frise-voeux-*.mp4'))},ensure_ascii=False,indent=2))
print(json.dumps(checks,indent=2))

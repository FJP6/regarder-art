from pathlib import Path
import json,subprocess as sp,hashlib
results={}
for lang in ['fr','en']:
 for name,n in [('frise',450),('capsule',3600)]:
  p=Path(f'{name}-noel-{lang}.mp4')
  info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))
  s,=info['streams']
  assert (s['codec_name'],s['width'],s['height'],s['pix_fmt'],s['avg_frame_rate'],int(s['nb_frames']),float(s['duration']))==('h264',1080,1920,'yuv420p','30/1',n,n/30)
  sp.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',p,'-f','null','-'],check=True)
  results[p.name]=dict(frames=n,seconds=n/30,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size)
  print(p,'OK',flush=True)
Path('verification.json').write_text(json.dumps(results,indent=2)+'\n')

import json,subprocess as sp
from pathlib import Path
for l in ['FR','EN']:
 p='Capsule-complete-'+l+'.mp4'
 data=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',p]))
 Path('controle/'+p[:-4]+'.json').write_text(json.dumps(data,indent=2))
 v=data['streams'][0]
 print(l,v['start_time'],v['duration'],v['nb_frames'],data['format']['duration'],flush=True)
 assert (v['width'],v['height'],v['r_frame_rate'],v['nb_frames'],float(v['start_time']),float(data['format']['duration']))==(1080,1920,'30/1','4200',0,140)
 sp.run(['ffmpeg','-xerror','-v','error','-ss','96','-i',p,'-vf','select=eq(n\\,66)+eq(n\\,110)+eq(n\\,135)+eq(n\\,320)+eq(n\\,500)+eq(n\\,710)+eq(n\\,940)+eq(n\\,1180),scale=270:480,tile=4x2','-fps_mode','passthrough','-frames:v','1','-y','controle/'+p[:-4]+'.jpg'],check=True)

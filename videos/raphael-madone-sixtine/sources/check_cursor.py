from pathlib import Path
import subprocess,json,numpy as np
R=Path(__file__).resolve().parents[1];out=[]
for lang in ['FR','EN']:
 p=R/f'Frise-chronologique-{lang}.mp4';raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-vf','crop=80:80:197:714','-f','rawvideo','-pix_fmt','rgb24','-']);frames=np.frombuffer(raw,np.uint8).reshape((-1,80,80,3));centres=[]
 for frame in frames:
  m=(frame[:,:,0]>200)&(frame[:,:,1]>150)&(frame[:,:,2]<170);yy,xx=np.where(m);assert len(xx)>200;centres.append((float(xx.mean()),float(yy.mean())))
 a=np.array(centres);drift=float(np.max(np.ptp(a,axis=0)));assert drift<1,(lang,drift)
 out.append(dict(lang=lang,frames=len(frames),cursor_original_xy=[237,754],centroid_drift_pixels=drift,result='passed'))
(R/'controle/curseur-fixe.json').write_text(json.dumps(out,indent=2));print(out)

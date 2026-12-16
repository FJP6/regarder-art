from pathlib import Path
import subprocess
R=Path(__file__).resolve().parents[1]
for lang in ['FR','EN']:
 p=R/f'Capsule-artistique-{lang}.mp4';tmp=R/f'Capsule-{lang}.tmp'
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(p),'-an','-c:v','libx264','-preset','veryfast','-crf','21','-maxrate','7M','-bufsize','14M','-threads','2','-pix_fmt','yuv420p','-movflags','+faststart','-f','mp4',str(tmp)],check=True)
 assert tmp.stat().st_size<95_000_000
 tmp.replace(p)
 print(lang,'optimisé',flush=True)

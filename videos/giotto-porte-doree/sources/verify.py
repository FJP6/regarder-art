from pathlib import Path
import subprocess,json,hashlib
R=Path(__file__).resolve().parents[1]
checks=[]
for lang in ['FR','EN']:
 p=R/f'Capsule artistique {lang}.mp4'
 j=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]))
 v=j['streams'][0]
 assert (v['width'],v['height'],v['r_frame_rate'],v['pix_fmt'],v['codec_name'])==(1080,1920,'30/1','yuv420p','h264')
 assert len(j['streams'])==1 and abs(float(j['format']['duration'])-90)<.04
 subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','null','-'],check=True)
 checks.append(dict(file=p.name,full_decode='passed',width=1080,height=1920,fps=30,duration=90,codec='h264',pixel_format='yuv420p',audio=False,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
(R/'controle/verification-technique.json').write_text(json.dumps(checks,indent=2))
files=sorted(p for p in R.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt' and p.suffix!='.log' and '__pycache__' not in p.parts and 'intermediaires' not in p.parts)
(R/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(R)}\n' for p in files))
print(json.dumps(checks,indent=2))

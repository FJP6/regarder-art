"""Contrôle déterministe des exports ; n'altère aucun média."""
from pathlib import Path
import subprocess,json,hashlib,sys
from PIL import Image
R=Path(__file__).resolve().parents[1]
expected={f'{kind} {lang}.mp4':n for kind,n in [('Capsule artistique',3750),('Frise chronologique',600)] for lang in ['FR','EN']}
assert {p.name for p in R.rglob('*.mp4')}==set(expected),'Il faut exactement quatre MP4 de livraison'
report={}
for name,count in expected.items():
 p=R/name
 data=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(p)]))
 assert len(data['streams'])==1
 s=data['streams'][0]
 assert (s['codec_name'],s['pix_fmt'],s['width'],s['height'],s['r_frame_rate'])==('h264','yuv420p',1080,1920,'30/1')
 assert int(s['nb_read_frames'])==count
 assert abs(float(data['format']['duration'])-count/30)<.01
 report[name]={'images':count,'duree_s':count/30,'format':'H.264 / yuv420p / 1080 × 1920 / 30 i/s','pistes_audio':0,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'octets':p.stat().st_size}
 print(name,'OK',flush=True)
for lang in ['FR','EN']:
 p=R/f'Vignette-{lang}.jpg';im=Image.open(p)
 assert im.format=='JPEG' and im.size==(1080,1920)
 report[p.name]={'dimensions':im.size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
for item in json.loads((R/'controle/reproductions-sha256.json').read_text()):
 assert hashlib.sha256((R/'reproductions'/item['fichier']).read_bytes()).hexdigest()==item['sha256']
for item in json.loads((R/'controle/typographie-capsule.json').read_text()):
 x,y,r,b=item['bbox'];assert x>=100 and y>=1190 and r<=850 and b<=1430
 assert len(item['affiche'].splitlines())<=2 and item['ancre']==[475,1210]
 assert item['affiche'].split()==item['original'].split()
(R/'controle/exports-verifies.json').write_text(json.dumps(report,indent=2,ensure_ascii=False))
print('Vignettes, reproductions et marges : OK')

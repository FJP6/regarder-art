import json,subprocess,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[1]
results=[]
for p in list(R.glob('*.mp4'))+list((R/'apercus').glob('*.mp4')):
 d=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]));v=next(s for s in d['streams'] if s['codec_type']=='video');duration=float(d['format']['duration']);preview=p.parent.name=='apercus'
 assert p.stat().st_size<95_000_000, ('Fichier trop lourd pour GitHub',p)
 assert v['codec_name']=='h264' and v['pix_fmt']=='yuv420p' and v['r_frame_rate']=='30/1'
 assert (v['width'],v['height'])==((540,960) if preview else (1080,1920))
 assert not any(s['codec_type']=='audio' for s in d['streams'])
 assert duration<=20 if 'Frise' in p.name else abs(duration-90)<.04
 subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','null','-'],check=True,stdout=subprocess.DEVNULL)
 results.append(dict(file=str(p.relative_to(R)),duration=duration,width=v['width'],height=v['height'],fps=30,codec='h264',pixel_format='yuv420p',audio=False,decode='passed',sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
for p in R.glob('Vignette-*.jpg'):
 from PIL import Image
 assert Image.open(p).size==(1080,1920)
boxes=json.loads((R/'controle/texte-rectangles.json').read_text())
for x in boxes:
 a,b,c,d=x['bbox'];assert a>=100 and b>=1190 and c<=850 and d<=1430
 for q,z in zip(x['line_boxes'],x['line_boxes'][1:]):assert z[1]-q[3]>=8
(R/'controle/verification-technique.json').write_text(json.dumps(dict(videos=results,caption_blocks=len(boxes),caption_minimum_gap=8,thumbnail_dimensions='1080x1920',note='Quatre exports définitifs ; ce contrôle technique ne remplace pas la lecture consignée séparément.'),indent=2))
print(json.dumps(results,indent=2))

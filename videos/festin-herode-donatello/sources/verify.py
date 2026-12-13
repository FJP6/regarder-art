from pathlib import Path
from PIL import Image,ImageDraw
from fractions import Fraction
import json,subprocess,hashlib
R=Path(__file__).resolve().parent.parent;C=R/'controle'
j=json.loads((R/'plans-textes.json').read_text());report={}
def run(cmd):return subprocess.check_output(cmd)
def separated(a,b,m=8):return a[2]+m<=b[0] or b[2]+m<=a[0] or a[3]+m<=b[1] or b[3]+m<=a[1]
for x in j['captions']:
 b=x['bbox'];assert 100<=b[0] and 1190<=b[1] and b[2]<=850 and b[3]<=1430
 assert x['anchor']==[475,1210] and len(x['text'].splitlines())<=2
for lang in ['fr','en']:
 elems=[x['bbox'] for x in j['timeline'] if x['lang']==lang]
 for top,file in zip([300,570,840,1110],['bronze','lippi','antonello','michelange']):
  im=Image.open(R/'sources/assets'/f'{file}.jpg');im.thumbnail((135,150));x=235+(135-im.width)//2;y=top+20+(150-im.height)//2;elems.append([x,y,x+im.width,y+im.height])
 for i,a in enumerate(elems):
  assert a[0]>=100 and a[1]>=280 and a[2]<=850 and a[3]<=1370
  for b in elems[i+1:]:assert separated(a,b),('collision',a,b)
for lang in ['fr','en']:
 for typ,dur in [('festin-herode-donatello',65),('frise',7)]:
  f=R/f'{typ}-{lang}-{dur}s.mp4';data=json.loads(run(['ffprobe','-v','error','-count_frames','-show_format','-show_streams','-of','json',str(f)]));report[f.name]=data
  assert len(data['streams'])==1
  v=data['streams'][0];assert v['codec_name']=='h264' and v['pix_fmt']=='yuv420p'
  assert (v['width'],v['height'])==(1080,1920)
  assert Fraction(v['r_frame_rate'])==30 and Fraction(v['avg_frame_rate'])==30
  assert int(v['nb_read_frames'])==dur*30 and float(data['format']['duration'])==dur
  # Decode every frame; no concealed decoding error may pass.
  subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(f),'-f','null','-'],check=True)
  moments=[(x['start']+x['end'])/2 for x in j['captions'] if x['lang']==lang] if dur==65 else [3.5]
  sheet=Image.new('RGB',(324*4,576*3),(16,21,21))
  for i,t in enumerate(moments):
   dest=C/'mp4-1080x1920';dest.mkdir(exist_ok=True)
   name=f'{lang}-{i+1:02}.png' if dur==65 else f'frise-{lang}.png'
   out=dest/name
   run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(f),'-frames:v','1',str(out)])
   im=Image.open(out)
   for w,h in [(324,576),(360,640)]:
    p=C/f'mp4-{w}x{h}';p.mkdir(exist_ok=True);im.resize((w,h),Image.Resampling.LANCZOS).save(p/name)
   sheet.paste(im.resize((324,576)),((i%4)*324,(i//4)*576))
  if dur==65:sheet.save(C/f'mp4-planche-{lang}.jpg',quality=95)
(C/'ffprobe.json').write_text(json.dumps(report,indent=2))
(C/'verification.json').write_text(json.dumps(dict(captions=len(j['captions']),timeline_texts=len(j['timeline']),safe_zones=True,anchor=[475,1210],max_lines=2,collision_margin=8,collision_free=True,full_decode='passed',durations=[65,65,7,7],frames=[1950,1950,210,210],fps=30,resolution=[1080,1920],audio_streams=0,font_sha256=hashlib.sha256((R/'sources/assets/caveat.ttf').read_bytes()).hexdigest()),indent=2))
(R/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(R)}\n' for f in sorted(R.rglob('*')) if f.is_file() and f.name!='SHA256SUMS.txt' and f.suffix not in ['.pyc']))
print('PASS: 4 MP4, 4320 frames decoded, geometry and 8px gaps verified')

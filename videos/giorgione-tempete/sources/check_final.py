"""Verify actual encoded files, decode every frame, inspect all timeline axis pixels."""
from pathlib import Path
import subprocess as sp,json,hashlib,sys
import numpy as np
from PIL import Image,ImageDraw
from render import R,font,W,H
CHECKS=[];META={}
def check(name,ok,detail=''):CHECKS.append({'check':name,'passed':bool(ok),'detail':detail})
def raw_frames(cmd,nbytes):
 p=sp.Popen(cmd,stdout=sp.PIPE,stderr=sp.PIPE)
 while True:
  buf=p.stdout.read(nbytes)
  if not buf:break
  if len(buf)!=nbytes:raise RuntimeError('Truncated decoded frame')
  yield buf
 assert p.wait()==0,p.stderr.read().decode()
for kind in ['capsules','frises']:
 for lang in ['FR','EN']:
  base='Tempete' if kind=='capsules' else 'Frise';path=R/kind/f'Giorgione-{base}-{lang}.mp4'
  check('fichier '+path.name,path.is_file());assert path.is_file()
  j=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)]));META[path.name]=j
  v=next(s for s in j['streams'] if s['codec_type']=='video');duration=float(j['format']['duration'])
  check('codec / format '+path.name,v['codec_name']=='h264' and v['pix_fmt']=='yuv420p' and (v['width'],v['height'])==(W,H) and v['r_frame_rate']=='30/1')
  check('durée '+path.name,duration<=(20 if kind=='frises' else 100),str(duration))
  check('silence '+path.name,not any(s['codec_type']=='audio' for s in j['streams']))
  check('taille GitHub '+path.name,path.stat().st_size<100*1024*1024,str(path.stat().st_size))
  # Decode every frame at reduced size, check continuity, corruption and black bands.
  cmd=['ffmpeg','-hide_banner','-loglevel','error','-i',str(path),'-vf','scale=108:192','-pix_fmt','rgb24','-f','rawvideo','-']
  count=0;bad=[];samples=[]
  for buf in raw_frames(cmd,108*192*3):
   x=np.frombuffer(buf,np.uint8).reshape((192,108,3));row=x.mean(axis=(1,2))
   if np.any(row<3):bad.append(count)
   count+=1
  check('décodage complet '+path.name,count==int(v['nb_frames']),str(count)+' frames')
  check('aucune bande noire '+path.name,not bad,str(bad[:10]))
  if kind=='frises':
   cmd=['ffmpeg','-hide_banner','-loglevel','error','-i',str(path),'-vf','crop=2:1920:62:0','-pix_fmt','rgb24','-f','rawvideo','-']
   n=0;bad=[];minimum=999
   for buf in raw_frames(cmd,2*1920*3):
    arr=np.frombuffer(buf,np.uint8).reshape((1920,2,3));light=arr.mean(axis=(1,2));minimum=min(minimum,float(light.min()))
    if np.any(light<80):bad.append(n)
    n+=1
   check('axe 1920px sur les 600 images '+lang,n==600 and not bad,'min RGB light '+str(round(minimum,2))+'; bad '+str(bad[:10]))
  # Storyboard extracted from encoded output, not synthetic proof images.
  frames=[1,3,6,9,12,15,18] if kind=='frises' else [2,10,16,30,45,57,70,duration-1]
  sheet=Image.new('RGB',(360*4,640*2),'#132E44')
  for i,t in enumerate(frames):
   data=sp.check_output(['ffmpeg','-hide_banner','-loglevel','error','-ss',str(t),'-i',str(path),'-frames:v','1','-vf','scale=360:640','-f','rawvideo','-pix_fmt','rgb24','-'])
   im=Image.frombytes('RGB',(360,640),data);sheet.paste(im,(i%4*360,i//4*640))
  sheet.save(R/f'controle/Encode-{base}-{lang}-plans.jpg',quality=95)
for lang in ['fr','en']:
 rows=json.loads((R/f'sources/{lang}/decoupage.json').read_text());source=(R/f'sources/{lang}/scenario.txt').read_text().splitlines()
 check('texte intégral '+lang,' '.join(source)==' '.join(r['text'] for r in rows if r['text']))
 boxes=[];errors=[]
 for r in rows:
  if not r.get('text'):continue
  for i,line in enumerate(r['lines']):
   d=ImageDraw.Draw(Image.new('RGB',(1080,1920)));b=d.textbbox((475,1210+i*90),line,font=font(r['font_px']),anchor='mt')
   boxes.append({'text':line,'box':b})
   if not (100<=b[0] and b[2]<=850 and 1190<=b[1] and b[3]<=1430):errors.append((line,b))
 check('zone narration '+lang,not errors,str(errors))
 (R/f'controle/rectangles-capsule-{lang}.json').write_text(json.dumps(boxes,ensure_ascii=False,indent=2)+'\n')
check('validation explicite',json.loads((R/'controle/validation.json').read_text())['approved'])
(R/'controle/ffprobe-final.json').write_text(json.dumps(META,indent=2)+'\n')
out={'passed':sum(c['passed'] for c in CHECKS),'failed':[c for c in CHECKS if not c['passed']],'results':CHECKS}
(R/'controle/qa-final.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='results'},ensure_ascii=False,indent=2));sys.exit(bool(out['failed']))

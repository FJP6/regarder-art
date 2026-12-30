"""Final production, authorized by controle/validation.json. No sound generation.
Usage: python sources/produce.py [capsule-fr|capsule-en|frise-fr|frise-en|all]
Preserves the approved text and cover/timeline design, renders only four requested MP4s.
"""
from pathlib import Path
import sys,json,math,subprocess as sp,bisect,csv
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFilter,ImageChops,ImageOps
from render import R,A,W,H,art,font,smooth,frise_scene,axis,BOXES
FPS=30
V=json.loads((R/'controle/validation.json').read_text())
assert V.get('approved') and V.get('final_exports_authorized'),'Explicit human approval required'
PAINT=art('tempete');SW,SH=PAINT.size;FULL=(SW/2,SH/2,W/SW)
BG=ImageOps.fit(PAINT,(W,H),method=Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(80))
BG=Image.blend(BG,Image.new('RGB',(W,H),'#132E44'),.16)

def param(cx,cy,h):
 s=H/h;vx=W/s;vy=H/s
 x=max(vx/2,min(SW-vx/2,cx*SW)) if vx<SW else SW/2
 y=max(vy/2,min(SH-vy/2,cy*SH)) if vy<SH else SH/2
 return (x,y,s)

def project(p):
 cx,cy,s=p;return [round(cx-W/(2*s),3),round(cy-H/(2*s),3),round(cx+W/(2*s),3),round(cy+H/(2*s),3)]

@lru_cache(maxsize=3)
def view(p):
 cx,cy,s=p
 if p==FULL:
  im=BG.copy();z=PAINT.resize((W,round(SH*s)),Image.Resampling.LANCZOS);im.paste(z,(0,round(H/2-z.height/2)));return im
 # A single uniform scale preserves proportions at every intermediate frame.
 if SW*s>=W and SH*s>=H:
  return PAINT.transform((W,H),Image.Transform.AFFINE,(1/s,0,cx-W/(2*s),0,1/s,cy-H/(2*s)),Image.Resampling.BILINEAR)
 im=BG.copy();z=PAINT.resize((round(SW*s),round(SH*s)),Image.Resampling.BILINEAR)
 im.paste(z,(round(W/2-cx*s),round(H/2-cy*s)));return im

def keys_for(rows):
 groups={}
 for r in rows:
  if 'sentence' in r:groups.setdefault(r['sentence'],[]).append(r)
 # Deliberately long camera passages; no visual effects or animated figures.
 target={0:param(.58,.27,1650),1:param(.58,.27,1850),2:param(.78,.68,2300),3:param(.2,.7,2500),4:param(.50,.62,2800),5:FULL,6:FULL,7:FULL,8:param(.58,.27,2400),9:param(.5,.53,3200),10:FULL,11:FULL,12:FULL,13:FULL,14:FULL,15:FULL,16:param(.5,.50,2900),17:param(.5,.43,3100),18:FULL,19:FULL,20:FULL,21:FULL,22:FULL,23:FULL}
 keys=[(0,param(.58,.27,1500))]
 for i,rs in groups.items():
  start=rs[0]['start'];end=rs[-1]['end']
  if i==9:
   # Observe mother / columns / storm in a broad, slowly moving crop.
   span=end-start
   keys.extend([(start+span*.32,param(.67,.59,3200)),(start+span*.68,param(.39,.55,3200)),(end,target[i])])
  else:keys.append((end,target[i]))
  if i==15:keys.append((end+2.5,FULL))
 keys.append((rows[-1]['end'],FULL))
 return keys

def camera(keys,t):
 j=min(len(keys)-2,max(0,bisect.bisect_right([x[0] for x in keys],t)-1));a,b=keys[j:j+2]
 u=smooth((t-a[0])/(b[0]-a[0])) if b[0]>a[0] else 1
 cx,cy,s=tuple(a[1][k]+(b[1][k]-a[1][k])*u for k in range(3))
 # Clamp at every interpolated frame, not only at camera keyframes.
 if SW*s>=W:cx=max(W/(2*s),min(SW-W/(2*s),cx))
 if SH*s>=H:cy=max(H/(2*s),min(SH-H/(2*s),cy))
 return (cx,cy,s)

@lru_cache(None)
def caption(lines,size):
 im=Image.new('RGBA',(750,220));d=ImageDraw.Draw(im)
 for i,line in enumerate(lines):d.text((375,i*90+20),line,font=font(size),fill='white',anchor='mt')
 return im
SHADE=Image.new('L',(870,320));d=ImageDraw.Draw(SHADE);d.ellipse((70,45,800,285),fill=26);SHADE=SHADE.filter(ImageFilter.GaussianBlur(45))

def overlay(im,row,t):
 if not row.get('text'):return im
 alpha=min(1,max(0,(t-row['start'])/.3),max(0,(row['end']-t)/.3))
 if alpha<=0:return im
 im=im.copy();patch=im.crop((40,1150,910,1470));mask=SHADE.point(lambda x:round(x*alpha));patch=Image.composite(Image.new('RGB',patch.size,'black'),patch,mask);im.paste(patch,(40,1150))
 layer=caption(tuple(row['lines']),row['font_px'])
 if alpha<1:layer=layer.copy();layer.putalpha(layer.getchannel('A').point(lambda x:round(x*alpha)))
 im.paste(layer,(100,1190),layer)
 return im

def encoder(path):
 return sp.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-threads','2','-crf','20','-maxrate','5500k','-bufsize','11000k','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=sp.PIPE)

def capsule(lang):
 rows=json.loads((R/f'sources/{lang}/decoupage.json').read_text());keys=keys_for(rows);starts=[r['start'] for r in rows]
 # Final screen-level instructions record actual coordinates and a common camera path.
 # Caveat has overhanging glyphs: measure ink bounds, not only advance widths.
 measure=ImageDraw.Draw(Image.new('RGB',(W,H)))
 for r in rows:
  if not r.get('text'):continue
  size=r['font_px']
  while size>50:
   boxes=[measure.textbbox((475,1210+i*90),line,font=font(size),anchor='mt') for i,line in enumerate(r['lines'])]
   if all(100<=b[0] and b[2]<=850 and 1190<=b[1] and b[3]<=1430 for b in boxes):break
   size-=1
  r['font_px']=size
 for r in rows:
  r['camera_initial']={'center_scale':camera(keys,r['start']),'viewport_xyxy':project(camera(keys,r['start']))}
  r['camera_final']={'center_scale':camera(keys,max(r['start'],r['end']-1/FPS)),'viewport_xyxy':project(camera(keys,max(r['start'],r['end']-1/FPS)))}
  r['composition']='uniform scale; authentic blurred background only outside painting'
  r['transition']='continuous camera path, quintic easing; narration fade 0.3s'
  r['crop_initial_xyxy']=r['camera_initial']['viewport_xyxy'];r['crop_final_xyxy']=r['camera_final']['viewport_xyxy']
  r['movement']='hold' if r['camera_initial']['center_scale']==r['camera_final']['center_scale'] else 'slow pan / zoom'
  r['start_timecode']=tc(r['start']);r['end_timecode']=tc(r['end'])
 (R/f'sources/{lang}/decoupage.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 with (R/f'sources/{lang}/decoupage.csv').open('w') as f:
  fields=['start_timecode','end_timecode','text','source','crop_initial_xyxy','crop_final_xyxy','movement','transition','display_seconds','music'];w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore',lineterminator='\n');w.writeheader();w.writerows(rows)
 (R/f'sources/{lang}/camera.json').write_text(json.dumps({'fps':30,'curve':'6u^5-15u^4+10u^3','source_size':[SW,SH],'keys':keys,'caption_anchor':[475,1210],'caption_zone':[100,1190,850,1430],'audio':'none; music can be added by Jérôme'},indent=2)+'\n')
 path=R/f'capsules/Giorgione-Tempete-{lang.upper()}.mp4';p=encoder(path);count=round(rows[-1]['end']*FPS)
 for n in range(count):
  t=n/FPS;r=rows[max(0,bisect.bisect_right(starts,t)-1)];im=overlay(view(camera(keys,t)),r,t)
  p.stdin.write(im.tobytes())
  if n%300==0:print(path.name,f'{n/FPS:.0f}/{count/FPS:.2f}s',flush=True)
 p.stdin.close();assert p.wait()==0;print('DONE',path.name,path.stat().st_size,flush=True)

def tc(t):
 f=round(t*FPS);return f'{f//108000:02}:{f//1800%60:02}:{f//30%60:02}:{f%30:02}'

@lru_cache(None)
def timeline_static(lang,index):
 return frise_scene(lang,[1,3,6,9,12,15,18][index])

def timeline_frame(lang,t):
 bounds=[0,2,5,8,11,14,17,20];i=min(6,bisect.bisect_right(bounds,t)-1);im=timeline_static(lang,i).copy()
 b=bounds[i+1]
 if i<6 and b-.9<=t<b:im=Image.blend(im,timeline_static(lang,i+1),smooth((t-b+.9)/.9))
 BOXES.clear();axis(im,t);return im

def timeline(lang):
 path=R/f'frises/Giorgione-Frise-{lang.upper()}.mp4';p=encoder(path)
 for n in range(600):
  im=timeline_frame(lang.upper(),n/FPS);p.stdin.write(im.tobytes())
  if n%150==0:print(path.name,n/FPS,'/20s',flush=True)
 p.stdin.close();assert p.wait()==0;print('DONE',path.name,path.stat().st_size,flush=True)

if __name__=='__main__':
 job=sys.argv[1] if len(sys.argv)>1 else 'all'
 if job=='all':
  for l in ['fr','en']:capsule(l)
  for l in ['fr','en']:timeline(l)
 elif job.startswith('capsule-'):capsule(job[-2:])
 elif job.startswith('frise-'):timeline(job[-2:])
 else:raise SystemExit('Unknown job')

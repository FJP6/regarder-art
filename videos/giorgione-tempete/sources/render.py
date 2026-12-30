"""Phase 2 only: authentic-image previews, JPEG covers, full-height timeline GIF.
No generative imagery; no music. Final encoding deliberately gated on human review.
Run from any directory: python sources/render.py
"""
from pathlib import Path
from functools import lru_cache
import json, math, csv, shutil
from PIL import Image,ImageOps,ImageDraw,ImageFont,ImageFilter
R=Path(__file__).resolve().parents[1]; A=R/'sources/assets'; O=R/'apercus'
W,H=1080,1920
BLUE='#132E44';GOLD='#FFD183';SECOND='#C2D8ED';WHITE='#FFFFFF';IVORY='#FFF8EA'
BOXES=[]
@lru_cache(None)
def font(n,cover=False):
 f=ImageFont.truetype(str(A/('bebas.ttf' if cover else 'caveat.ttf')),n)
 if not cover:f.set_variation_by_name('Bold')
 return f
@lru_cache(None)
def art(name):return ImageOps.exif_transpose(Image.open(A/(name+'.jpg'))).convert('RGB')
def smooth(u):
 u=max(0,min(1,u));return u*u*u*(10+u*(-15+6*u))
def text(im,s,x,y,n=64,fill=WHITE,cover=False,center=False,tracking=0):
 d=ImageDraw.Draw(im);f=font(n,cover)
 width=d.textlength(s,font=f)+max(0,len(s)-1)*tracking
 if center:x-=width/2
 if tracking:
  x0=x
  for c in s:d.text((x,y),c,font=f,fill=fill,anchor='lt');x+=d.textlength(c,font=f)+tracking
  b=(x0,y,x,y+n)
 else:
  b=d.textbbox((x,y),s,font=f,anchor='lt');d.text((x,y),s,font=f,fill=fill,anchor='lt')
 BOXES.append({'text':s,'box':list(b),'font_px':n})
 return b
def lines(s,n,width,cover=False):
 out=[];line=''
 for word in s.split():
  q=(line+' '+word).strip()
  if font(n,cover).getlength(q)>width and line:out.append(line);line=word
  else:line=q
 if line:out.append(line)
 return out
def block(im,s,x,y,n=64,width=610,fill=WHITE,cover=False,gap=18):
 for i,l in enumerate(lines(s,n,width,cover)):text(im,l,x,y+i*(n+gap),n,fill,cover)
def contain(im,p,box):
 x,y,w,h=box;z=ImageOps.contain(p,(w,h),Image.Resampling.LANCZOS);im.paste(z,(x+(w-z.width)//2,y+(h-z.height)//2))
def cover(lang):
 im=ImageOps.fit(art('tempete'),(W,H),centering=(.5,.4)).filter(ImageFilter.GaussianBlur(100));im=Image.blend(im,Image.new('RGB',(W,H),'#182B2B'),.60)
 # Full authentic composition remains visible, unwarped, without frame or black bars.
 p=ImageOps.contain(art('tempete'),(W,1210),Image.Resampling.LANCZOS)
 mask=Image.new('L',p.size,255)
 for yy in range(p.height):
  alpha=round(255*min(1,yy/45,(p.height-1-yy)/45));ImageDraw.Draw(mask).line((0,yy,p.width,yy),fill=max(0,alpha))
 im.paste(p,((W-p.width)//2,505),mask)
 text(im,'GIORGIONE',540,180,60,IVORY,True,True,tracking=10)
 text(im,'L’ÉNIGME' if lang=='FR' else 'THE ENIGMA',540,275,208 if lang=='FR' else 178,IVORY,True,True)
 for i,l in enumerate(['QUI EST LE','VÉRITABLE HÉROS ?'] if lang=='FR' else ['WHO IS','THE REAL HERO?']):
  text(im,l,540,1740+i*67,62,IVORY,True,True)
 im.save(R/f'vignettes/Giorgione-Vignette-{lang}.jpg',quality=96,subsampling=0)
 im.resize((324,576),Image.Resampling.LANCZOS).save(O/f'Vignette-{lang}-324.jpg',quality=95)
 return im
DATES=[1305,1473.5,1503,1507]
NAMES=[['Giotto','Piero della Francesca','Léonard de Vinci','Giorgione'],['Giotto','Piero della Francesca','Leonardo da Vinci','Giorgione']]
TITLES=[['La Fuite en Égypte','Les ducs d’Urbino','La Joconde','La Tempête'],['The Flight into Egypt','The Duke and Duchess of Urbino','Mona Lisa','The Tempest']]
LABELS=[['Vers 1305','Vers 1472–1475','À partir de 1503','Vers 1506–1508'],['c. 1305','c. 1472–1475','From 1503','c. 1506–1508']]
LESSONS=[['Le paysage accompagne le récit.','Le paysage ouvre l’espace.','Le paysage dialogue avec la figure.','Le paysage devient protagoniste.'],['Landscape supports the story.','Landscape opens up space.','Landscape interacts with the figure.','Landscape becomes the protagonist.']]
def year_at(t):
 # 8px/year: 168.5y = 1348px, 4y = 32px. No equal date spacing.
 if t<2:return 1305
 for i in range(1,4):
  b=2+3*i
  if t<b-.9:return DATES[i-1]
  if t<b:return DATES[i-1]+(DATES[i]-DATES[i-1])*smooth((t-b+.9)/.9)
 return DATES[-1]
def axis(im,t):
 d=ImageDraw.Draw(im);year=year_at(t);x=62;fixed_y=330
 # Line is painted AFTER every scene and transition. Inclusive endpoints 0..1919.
 d.line((x,0,x,H-1),fill=SECOND,width=3)
 lo=math.floor((year-fixed_y/8)/5)*5;hi=math.ceil((year+(H-fixed_y)/8)/5)*5
 for yr in range(lo,hi+1,5):
  y=round(fixed_y+(yr-year)*8)
  if 0<=y<H:
   main=yr%25==0;d.line((x-14 if main else x-8,y,x+16 if main else x+8,y),fill=GOLD if main else SECOND,width=3 if main else 2)
   if main and 170<=y<=1500 and abs(y-fixed_y)>62:text(im,str(yr),90,y-18,38,SECOND)
 d.ellipse((x-11,fixed_y-11,x+11,fixed_y+11),fill=GOLD)
 d.line((x+12,fixed_y,210,fixed_y),fill=GOLD,width=2)
def frise_scene(lang,t):
 en=lang=='EN';l=int(en);im=Image.new('RGB',(W,H),BLUE)
 if t<2:
  text(im,'You are here' if en else 'Nous sommes ici',240,285,70,GOLD)
  block(im,'Back in time' if en else 'Remonter le temps',240,630,86)
  block(im,'Four ways to look at landscape' if en else 'Quatre regards sur le paysage',240,880,66)
 elif t<14:
  k=min(3,int((t-2)//3));p=art(['giotto','piero','leonardo','tempete'][k])
  text(im,LABELS[l][k],240,245,65,GOLD)
  contain(im,p,(240,420,610,720))
  block(im,NAMES[l][k],240,1180,64)
  block(im,TITLES[l][k],240,1280,52)
  block(im,LESSONS[l][k],240,1370,48)
 elif t<17:
  block(im,'NEW ARTIST PROFILE' if en else 'NOUVELLE FICHE ARTISTE',240,260,58,fill=GOLD)
  text(im,'Giorgione',240,500,108)
  block(im,'Discover his new artist profile and explore his paintings.' if en else 'Découvrez sa nouvelle fiche et explorez ses œuvres.',240,740,64)
  text(im,'regarder-art.fr',240,1170,64,GOLD)
  block(im,'Learn to see, dare to look.' if en else 'Apprendre à voir, oser regarder.',240,1350,54)
 else:
  text(im,'Image credits' if en else 'Crédits des images',240,270,72,GOLD)
  for i,s in enumerate(['Giotto · Cappella Scrovegni','Piero · Uffizi / WGA','Leonardo · Louvre / C2RMF','Giorgione · Accademia']):text(im,s,240,530+i*115,43)
  block(im,'Public domain · Wikimedia Commons' if en else 'Domaine public · Wikimedia Commons',240,1050,46)
  text(im,'regarder-art.fr',240,1280,66,GOLD)
  block(im,'Learn to see, dare to look.' if en else 'Apprendre à voir, oser regarder.',240,1420,50)
 return im
def frise(lang,t):
 im=frise_scene(lang,t)
 for boundary in [2,5,8,11,14,17]:
  if boundary-.9 <= t < boundary:
   u=(t-boundary+.9)/.9
   im=Image.blend(im,frise_scene(lang,boundary+.01),smooth(u))
   break
 axis(im,t)
 return im

def safety(im,name):
 im=im.copy();d=ImageDraw.Draw(im)
 d.rectangle((100,180,850,1540),outline='#39FF9A',width=4)
 d.rectangle((100,1190,850,1430),outline=GOLD,width=3)
 text(im,'ZONE TEXTE / TEXT SAFE',120,1550,36,GOLD)
 im.save(O/f'Marges-{name}.jpg',quality=94)
 # Separate illustrative UI masks, not a claim of permanent platform specs.
 for platform,top,bottom,right in [('Instagram',220,1570,900),('Facebook',210,1570,900),('TikTok',200,1500,880),('YouTube',180,1530,900)]:
  p=im.convert('RGBA');mask=Image.new('RGBA',p.size);g=ImageDraw.Draw(mask)
  for b in [(0,0,W,top),(0,bottom,W,H),(right,top,W,bottom)]:g.rectangle(b,fill=(220,40,65,90))
  p=Image.alpha_composite(p,mask).convert('RGB');text(p,platform+' — simulation indicative',100,70,42)
  p.resize((360,640),Image.Resampling.LANCZOS).save(O/f'UI-{name}-{platform}.jpg',quality=94)
def crop_rect(cx,cy,h):
 iw,ih=art('tempete').size;w=h*9/16
 x=max(0,min(iw-w,cx*iw-w/2));y=max(0,min(ih-h,cy*ih-h/2))
 return [round(x,2),round(y,2),round(x+w,2),round(y+h,2)]
CAM=[(.58,.27,1650),(.58,.27,1750),(.78,.68,2100),(.19,.7,2300),(.5,.7,2400),(.5,.6,2700),(.5,.7,2800),(.4,.65,2800),(.58,.27,2100),(.5,.62,3200),(.5,.55,3500),(.5,.5,3624),(.5,.5,3624),(.25,.68,3000),(.75,.68,3000),(.5,.5,3624),(.5,.49,3000),(.5,.41,3000),(.5,.5,3624),(.5,.5,3624),(.5,.5,3624),(.5,.5,3624),(.5,.5,3624),(.5,.5,3624)]
def tc(t):
 f=round(t*30);return f'{f//108000:02}:{f//1800%60:02}:{f//30%60:02}:{f%30:02}'
def plan():
 report={};out=[]
 for lang in ['fr','en']:
  sentences=(R/f'sources/{lang}/scenario.txt').read_text().strip().splitlines();screens=[];t=0
  for i,s in enumerate(sentences):
   ls=lines(s,70,750);chunks=[' '.join(ls[j:j+2]) for j in range(0,len(ls),2)]
   overrides={2:['Pourtant, cette femme allaite tranquillement son enfant','et nous regarde.'],9:['D’autres voient dans cette mère une allégorie de la Charité,','dans les colonnes la Force','et dans l’orage les caprices de la Fortune.'],18:['Au début du XVIe siècle, à Venise,','Giorgione donne au paysage une importance nouvelle.'],23:['Et si, depuis cinq siècles, nous cherchions dans les personnages','ce qu’il fallait regarder dans le paysage ?']}
   if lang=='fr' and i in overrides:chunks=overrides[i]
   for j,chunk in enumerate(chunks):
    size=70
    while len(lines(chunk,size,750))>2 and size>64:size-=2
    assert len(lines(chunk,size,750))<=2,(chunk,size)
    # Comfortable minimum, includes 300ms soft fade at both ends.
    duration=max(2.2,len(chunk)/17+.6,len(chunk.split())/2.7+.6)
    frames=math.ceil(duration*30);duration=frames/30
    start=crop_rect(*CAM[max(0,i-1)]);end=crop_rect(*CAM[i])
    if i==15:start=end=[0,0,*art('tempete').size]
    a=[round(x+(y-x)*smooth(j/len(chunks)),2) for x,y in zip(start,end)]
    b=[round(x+(y-x)*smooth((j+1)/len(chunks)),2) for x,y in zip(start,end)]
    if i>=18 or i==15:a=b=[0,0,*art('tempete').size]
    row={'start':round(t,3),'end':round(t+duration,3),'start_timecode':tc(t),'end_timecode':tc(t+duration),'text':chunk,'lines':lines(chunk,size,750),'font_px':size,'source':'sources/assets/tempete.jpg','composition':'full artwork contained over blurred authentic background' if i>=18 or i==15 else 'crop fills vertical screen', 'source_size':list(art('tempete').size),'crop_initial_xyxy':a,'crop_final_xyxy':b,'movement':'hold' if i>=18 or i==15 else 'slow pan / zoom','curve':'smootherstep 6u^5-15u^4+10u^3 across entire sentence; screen subinterval '+str(j)+'/'+str(len(chunks)),'transition':'continuous camera; text fade 0.3s in/out','display_seconds':round(duration,3),'music':'no embedded music; '+('contemplation' if i>20 else 'revelation' if i>11 else 'mystery'),'sentence':i}
    screens.append(row);t+=duration
   if i==15:
    screens.append({'start':round(t,3),'end':round(t+2.5,3),'text':'','source':'sources/assets/tempete.jpg','crop_initial_xyxy':end,'crop_final_xyxy':end,'movement':'hold','curve':'none','transition':'none','display_seconds':2.5,'music':'breathing space, no effects'});t+=2.5
  screens.append({'start':round(t,3),'end':round(t+2.5,3),'text':'','source':'sources/assets/tempete.jpg','crop_initial_xyxy':[0,0,*art('tempete').size],'crop_final_xyxy':[0,0,*art('tempete').size],'movement':'hold','curve':'none','transition':'none','display_seconds':2.5,'music':'quiet unresolved ending'});t+=2.5
  (R/f'sources/{lang}/decoupage.json').write_text(json.dumps(screens,ensure_ascii=False,indent=2))
  fields=['start','end','text','source','crop_initial_xyxy','crop_final_xyxy','movement','curve','transition','display_seconds','music']
  with (R/f'sources/{lang}/decoupage.csv').open('w') as f:
   w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore',lineterminator='\n');w.writeheader();w.writerows(screens)
  assert ' '.join(s['text'] for s in screens if s['text'])==' '.join(sentences)
  report[lang]={'duration_readable_seconds':round(t,2),'target_max_seconds':100,'within_target':t<=100,'screens':len(screens),'words':len(' '.join(sentences).split())}
  # Anchored narration demonstration using actual crop, no overlaid top/middle captions.
  row=screens[2];rect=row['crop_initial_xyxy'];im=art('tempete').crop(rect).resize((W,H),Image.Resampling.LANCZOS)
  d=ImageDraw.Draw(im)
  for j,line in enumerate(row['lines']):text(im,line,475,1210+j*90,row['font_px'],center=True)
  im.save(O/f'Capsule-texte-{lang.upper()}.jpg',quality=95);safety(im,'Capsule-'+lang.upper())
 (R/'controle/lisibilite.json').write_text(json.dumps(report,indent=2))
 print(report)
if __name__=='__main__':
 plan()
 for l in ['FR','EN']:
  BOXES.clear();cover(l)
  for name,t in [('intro',1),('giotto',3),('piero',6),('leonardo',9),('giorgione',12),('promotion',15),('credits',18)]:
   BOXES.clear();im=frise(l,t);im.save(O/f'Frise-{l}-{name}.png')
   (R/f'controle/rectangles-{l}-{name}.json').write_text(json.dumps(BOXES,ensure_ascii=False,indent=2))
   if name in ['giorgione','promotion','credits']:safety(im,'Frise-'+l+'-'+name)
  sheet=Image.new('RGB',(360*4,640*2),BLUE)
  for i,name in enumerate(['intro','giotto','piero','leonardo','giorgione','promotion','credits']):
   p=Image.open(O/f'Frise-{l}-{name}.png');sheet.paste(p.resize((360,640),Image.Resampling.LANCZOS),(i%4*360,i//4*640))
  sheet.save(O/f'Apercu-Frise-{l}.jpg',quality=95)
 # One animated demonstration; no extra MP4 variant.
 frames=[]
 for n in range(200):
  im=frise('FR',n/10).resize((360,640),Image.Resampling.LANCZOS)
  frames.append(im.quantize(colors=128))
 frames[0].save(O/'Demonstration-echelle.gif',save_all=True,append_images=frames[1:],duration=100,loop=0,disposal=2)
 (R/'controle/echelle.json').write_text(json.dumps({'axis_x':62,'y_start':0,'y_last_pixel':1919,'height_pixels':1920,'fixed_marker_y':330,'pixels_per_year':8,'giotto_to_piero_pixels':(1473.5-1305)*8,'leonardo_to_giorgione_pixels':(1507-1503)*8,'dates':[1305,1473.5,1503,1507],'state':'preview / date ranges awaiting editorial decision'},indent=2))

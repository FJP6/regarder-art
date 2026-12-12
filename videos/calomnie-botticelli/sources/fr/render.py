from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageStat
from concurrent.futures import ThreadPoolExecutor
import math, json, subprocess, sys, os
from pathlib import Path

ROOT=Path(__file__).parent
A=ROOT.parent/'assets'
W,H,FPS=1080,1920,30
BG=(18,27,24)
GOLD='#dfc17d'
WHITE='#fffdf5'
painting=Image.open(A/'painting.jpg').convert('RGB')

def font(size, script=False, bold=False):
    p=A/'caveat.ttf' if script else Path('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf')
    f=ImageFont.truetype(str(p),size)
    if script:
        try:f.set_variation_by_name('Bold')
        except Exception:pass
    return f

# Camera coordinates refer to the unmodified 2048 × 1371 source.
# Quintic easing keeps position, speed and acceleration continuous at anchors.
keys=[
 (0,1640,580,300),(4,1650,585,330),(11,1720,680,960),
 (16,1720,620,720),(22,1510,720,850),
 (28,1210,820,960),(34,1090,740,820),
 (40,1100,1000,742),(45,880,1070,590),
 (49,490,900,942),(53,305,810,1080),
 (58,260,650,900),(70,1024,685.5,2048*16/9),(73,1024,685.5,2048*16/9)]

texts=[
 (0.5,5.1,'Pourquoi ces oreilles d’âne ?',1210),
 (5.6,10.7,'Elles symbolisent l’incapacité\ndu roi à bien juger.',1210),
 (11.4,17.2,'L’Ignorance et le Soupçon\nlui parlent à l’oreille.',1210),
 (17.7,21.7,'Il condamne sans écouter.',1210),
 (22.4,28.0,'La Calomnie prend les traits\nd’une belle femme.',1210),
 (28.5,33.7,'La Fraude et la Tromperie\nla parent.',1210),
 (34.4,39.6,'Au sol, un innocent\nimplore la justice.',1210),
 (40.1,44.7,'Personne ne semble l’écouter.',1210),
 (45.4,51.2,'Seul le Repentir se tourne\nvers la Vérité.',1210),
 (51.7,57.7,'Nue, elle lève un doigt\nvers le ciel.',1210),
 (58.5,65.0,'Vers 1495, Botticelli réinvente\nun tableau perdu de l’Antiquité.',1210),
 (65.5,72.7,'Il donne un corps aux idées\npour montrer comment naît l’injustice.',1210)]

# Add fourteen observation seconds; retain seven seconds of timeline and
# reserve six seconds for the complete on-screen credits (100 seconds total).
old_boundaries=[0,11,22,34,45,58,73]
new_boundaries=[0,14,27,41,54,70,87]
def retime(t):
    for a,b,c,d in zip(old_boundaries,old_boundaries[1:],new_boundaries,new_boundaries[1:]):
        if a<=t<=b:return c+(t-a)*(d-c)/(b-a)
    return t
keys=[(retime(t),cx,cy,ch) for t,cx,cy,ch in keys]
texts=[(retime(a),retime(b),s,1210) for a,b,s,y in texts]

# Common conservative interface-safe area for the two end screens.
END_SAFE=(100,280,850,1370)
layout_checks=[]
def checked_text(draw,xy,s,f,fill,anchor=None,screen='timeline'):
    box=draw.textbbox(xy,s,font=f,anchor=anchor)
    assert box[0]>=100 and box[1]>=280 and box[2]<=850 and box[3]<=1370, (s,box)
    layout_checks.append({'screen':screen,'text':s,'bbox':list(box),'font_size':f.size})
    draw.text(xy,s,font=f,fill=fill,anchor=anchor)

def centered(draw,xy,s,f,fill,screen='timeline'):
    checked_text(draw,xy,s,f,fill,'mt',screen)

def checked_comment(draw,xy,s,fill):
    f=font(38)
    words=s.split()
    if draw.textlength(s,font=f)<=520:displayed=s
    else:
        variants=[' '.join(words[:i])+'\n'+' '.join(words[i:]) for i in range(1,len(words))]
        variants=[v for v in variants if max(draw.textlength(line,font=f) for line in v.split('\n'))<=520]
        assert variants, s
        displayed=min(variants,key=lambda v:abs(draw.textlength(v.split('\n')[0],font=f)-draw.textlength(v.split('\n')[-1],font=f)))
    box=draw.multiline_textbbox(xy,displayed,font=f,anchor='la',spacing=8)
    assert box[0]>=100 and box[1]>=280 and box[2]<=850 and box[3]<=1370,(s,box)
    layout_checks.append({'screen':'timeline','text':s,'displayed':displayed,'bbox':list(box),'font_size':38})
    draw.multiline_text(xy,displayed,font=f,fill=fill,anchor='la',spacing=8)

def ending():
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    eye=Image.open(A/'eye.webp').convert('RGB');eye.thumbnail((200,95),Image.Resampling.LANCZOS)
    im.paste(eye,((950-eye.width)//2,280))
    centered(d,(475,395),'REGARDER L’ART',font(32,bold=True),WHITE)
    d.line((435,440,515,440),fill=GOLD,width=5)
    centered(d,(475,465),'Au fil de la Renaissance',font(60,script=True),WHITE)
    # Date ticks remain exactly proportional (13 pixels/year).
    # Labels occupy separate spacious rows, connected to the true date ticks.
    d.line((278,570,278,1275),fill='#66716a',width=4)
    rows=[(1460,'Piero della Francesca','Construire l’espace',550),
          (1465,'Fra Filippo Lippi','Humaniser le sacré',735),
          (1495,'Sandro Botticelli','Donner un corps aux idées',930),
          (1511,'Michel-Ange','Donner corps au divin',1130)]
    for year,name,comment,label_y in rows:
        tick_y=590+(year-1460)*13; col=GOLD if year==1495 else WHITE
        d.line((278,tick_y,300,label_y+24),fill=col,width=2)
        radius=9 if year==1495 else 5
        d.ellipse((278-radius,tick_y-radius,278+radius,tick_y+radius),fill=col)
        checked_text(d,(258,tick_y-10),f'Vers {year}',font(31),col,'rt')
        checked_text(d,(315,label_y),name,font(43,bold=True),col)
        checked_comment(d,(315,label_y+60),comment,col if year==1495 else '#bdc5be')
    centered(d,(475,1320),'Retrouvez les autres capsules',font(50,script=True),WHITE)
    return im

end=ending();end.save(ROOT/'frise-finale.png')

def credit_screen():
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    eye=Image.open(A/'eye.webp').convert('RGB');eye.thumbnail((400,190),Image.Resampling.LANCZOS)
    im.paste(eye,((950-eye.width)//2,330))
    centered(d,(475,650),'Crédits',font(84,script=True),GOLD,screen='credits')
    centered(d,(475,820),'La Calomnie d’Apelle',font(49,bold=True),WHITE,screen='credits')
    centered(d,(475,910),'Sandro Botticelli · vers 1495',font(35),WHITE,screen='credits')
    centered(d,(475,975),'Galerie des Offices, Florence',font(32),'#bdc5be',screen='credits')
    d.line((365,1040,585,1040),fill=GOLD,width=2)
    centered(d,(475,1075),'MUSIQUE',font(25,bold=True),GOLD,screen='credits')
    centered(d,(475,1120),'‘The Illusionist’ by Scott Buckley',font(39),WHITE,screen='credits')
    centered(d,(475,1185),'released under CC-BY 4.0',font(33),WHITE,screen='credits')
    centered(d,(475,1245),'www.scottbuckley.com.au',font(33),WHITE,screen='credits')
    centered(d,(475,1320),'REGARDER L’ART',font(38,bold=True),WHITE,screen='credits')
    return im


credits=credit_screen();credits.save(ROOT/'credits.png')

for i,a in enumerate(layout_checks):
    for b in layout_checks[i+1:]:
        if a['screen']!=b['screen']:continue
        x1,y1,x2,y2=a['bbox'];u1,v1,u2,v2=b['bbox']
        assert not (x1<u2+8 and x2+8>u1 and y1<v2+8 and y2+8>v1), ('Text collision',a,b)


def camera(t):
    for a,b in zip(keys,keys[1:]):
        if a[0]<=t<=b[0]:
            u=(t-a[0])/(b[0]-a[0]);u=u*u*u*(10+u*(-15+6*u))
            cx,cy,ch=[a[i]+(b[i]-a[i])*u for i in range(1,4)];break
    else:cx,cy,ch=keys[-1][1:]
    cw=ch*W/H
    # All exploration frames fill the viewport with authentic painting pixels.
    if t<70:
        cx=max(cw/2,min(2048-cw/2,cx));cy=max(ch/2,min(1371-ch/2,cy))
    scale=ch/H
    return painting.transform((W,H),Image.Transform.AFFINE,(scale,0,cx-cw/2,0,scale,cy-ch/2),Image.Resampling.BICUBIC,fillcolor=BG)

# Fixed caption block: x=100..850, y=1190..1430. Keep Caveat Bold.
CAPTION_SAFE=(100,1190,850,1430)
CAPTION_POSITION=(475,1210)
caption_checks=[]
layers=[]
for index,(start,stop,s,y) in enumerate(texts):
    words=s.replace('\n',' ').split()
    measure=ImageDraw.Draw(Image.new('RGBA',(W,H)))
    candidates=[]
    for size in range(76,49,-1):
        f=font(size,script=True)
        single=' '.join(words)
        if measure.textlength(single,font=f)<=708:
            candidates=[single]
        else:
            options=[' '.join(words[:i])+'\n'+' '.join(words[i:]) for i in range(1,len(words))]
            options=[t for t in options if max(measure.textlength(l,font=f) for l in t.split('\n'))<=708]
            candidates=sorted(options,key=lambda t:abs(measure.textlength(t.split('\n')[0],font=f)-measure.textlength(t.split('\n')[-1],font=f)))
        if not candidates:continue
        displayed=candidates[0]
        layer=Image.new('RGBA',(W,H));d=ImageDraw.Draw(layer)
        d.multiline_text((477,1213),displayed,font=f,fill=(0,0,0,235),anchor='ma',align='center',spacing=9,stroke_width=3)
        layer=layer.filter(ImageFilter.GaussianBlur(5));d=ImageDraw.Draw(layer)
        d.multiline_text(CAPTION_POSITION,displayed,font=f,fill=WHITE,anchor='ma',align='center',spacing=9,stroke_width=1,stroke_fill=(25,25,20,160))
        box=layer.getbbox()  # Includes the complete shadow, not only the glyphs.
        if box and box[0]>=100 and box[1]>=1190 and box[2]<=850 and box[3]<=1430:break
    else:raise ValueError(('Caption cannot fit',s))
    caption_checks.append({'phrase':index+1,'start':start,'end':stop,'text':s,'displayed':displayed,'font':'Caveat Bold','size':size,'anchor':list(CAPTION_POSITION),'bbox_including_shadow':list(box)})
    layers.append((start,stop,layer))

# Move the same adaptive diffuse veil with its caption, keeping its animation.
veil=Image.new('RGBA',(W,H),(0,0,0,0))
mask=Image.new('L',(1,H)); values=[]
for y in range(H):
    if y<1070 or y>1550:v=0
    elif y<1190:v=(y-1070)/120
    elif y<1430:v=1
    else:v=(1550-y)/120
    values.append(round(255*max(0,min(1,v))))
mask.putdata(values);mask=mask.resize((W,H))
ROI=(0,1070,W,1550)
roi_mask=mask.crop(ROI)
roi_layers=[(a,b,layer.crop(ROI)) for a,b,layer in layers]

def frame(t, base=None):
    if t>=94:return credits.copy()
    if t>=87:return end.copy()
    im=(camera(t) if base is None else base).copy()
    for start,stop,layer in roi_layers:
        if start<=t<stop:
            alpha=min(1,(t-start)/.35,(stop-t)/.35)
            lum=ImageStat.Stat(im.convert('L').crop(CAPTION_SAFE).resize((1,1))).mean[0]
            strength=max(0,min(.66,(lum-45)/200))*alpha
            region=im.crop(ROI).convert('RGBA')
            if strength>0:
                dark=Image.new('RGBA',region.size,(0,0,0,0))
                dark.putalpha(roi_mask.point(lambda a:int(a*strength)))
                region=Image.alpha_composite(region,dark)
            if alpha<1:
                layer=layer.copy();layer.putalpha(layer.getchannel('A').point(lambda a:int(a*alpha)))
            region=Image.alpha_composite(region,layer)
            im.paste(region.convert('RGB'),(0,1070))
    return im

def previews():
    ts=[(a+b)/2 for a,b,_,_ in texts]+[90,97]
    sheet=Image.new('RGB',(270*7,480*2))
    for i,t in enumerate(ts):
        im=frame(t);im.save(ROOT/f'preview-{i+1:02}.jpg',quality=92)
        proof=im.copy();d=ImageDraw.Draw(proof)
        d.rectangle(CAPTION_SAFE if t<87 else END_SAFE,outline='#35e68b',width=3)
        proof.save(ROOT/f'safety-{i+1:02}.jpg',quality=92)
        proof.thumbnail((270,480));sheet.paste(proof,((i%7)*270,(i//7)*480))
    sheet.save(ROOT/'storyboard-safety.jpg',quality=92)
    (ROOT/'caption-safety.json').write_text(json.dumps({'caption_safe':CAPTION_SAFE,'end_screen_safe':END_SAFE,'phrases':caption_checks,'end_screens':layout_checks},ensure_ascii=False,indent=2))

if __name__=='__main__':
    previews()
    (ROOT/'montage.json').write_text(json.dumps({'fps':FPS,'duration':100,'camera':keys,'texts':texts,'music_start':74,'timeline_start':87,'credits_start':94,'caption_safe':CAPTION_SAFE,'caption_anchor':CAPTION_POSITION},ensure_ascii=False,indent=2))
    if '--previews' in sys.argv:sys.exit()
    cmd=['ffmpeg','-hide_banner','-loglevel','warning','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
         '-ss','74','-i',str(A/'music.mp3'),'-map','0:v','-map','1:a',
         '-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-threads','4',
         '-af','volume=0.85,afade=t=in:st=0:d=1.2,afade=t=out:st=92:d=8',
         '-c:a','aac','-b:a','192k','-ar','48000','-t','100','-movflags','+faststart',
         '-metadata','title=La Calomnie d’Apelle — Regarder l’Art',
         '-metadata','comment=The Illusionist by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au',str(ROOT/'calomnie-botticelli-fr-100s.mp4')]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    def frame_bytes(i):return frame(i/FPS).tobytes()
    with ThreadPoolExecutor(max_workers=3) as pool:
        for batch in range(0,100*FPS,24):
            for data in pool.map(frame_bytes,range(batch,min(batch+24,100*FPS))):
                p.stdin.write(data)
            if batch%120==0:print(f'{batch/FPS:g}/100 s',flush=True)
    p.stdin.close();sys.exit(p.wait())

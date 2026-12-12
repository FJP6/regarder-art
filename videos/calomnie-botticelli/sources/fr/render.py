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
 (0.5,5.1,'Pourquoi ces oreilles d’âne ?',1490),
 (5.6,10.7,'Elles symbolisent l’incapacité\ndu roi à bien juger.',1490),
 (11.4,17.2,'L’Ignorance et le Soupçon\nlui parlent à l’oreille.',1490),
 (17.7,21.7,'Il condamne sans écouter.',1490),
 (22.4,28.0,'La Calomnie prend les traits\nd’une belle femme.',1480),
 (28.5,33.7,'La Fraude et la Tromperie\nla parent.',1480),
 (34.4,39.6,'Au sol, un innocent\nimplore la justice.',140),
 (40.1,44.7,'Personne ne semble l’écouter.',140),
 (45.4,51.2,'Seul le Repentir se tourne\nvers la Vérité.',1490),
 (51.7,57.7,'Nue, elle lève un doigt\nvers le ciel.',1490),
 (58.5,65.0,'Vers 1495, Botticelli réinvente\nun tableau perdu de l’Antiquité.',1470),
 (65.5,72.7,'Il donne un corps aux idées\npour montrer comment naît l’injustice.',1470)]

# Add fourteen observation seconds; retain seven seconds of timeline and
# reserve six seconds for the complete on-screen credits (100 seconds total).
old_boundaries=[0,11,22,34,45,58,73]
new_boundaries=[0,14,27,41,54,70,87]
def retime(t):
    for a,b,c,d in zip(old_boundaries,old_boundaries[1:],new_boundaries,new_boundaries[1:]):
        if a<=t<=b:return c+(t-a)*(d-c)/(b-a)
    return t
keys=[(retime(t),cx,cy,ch) for t,cx,cy,ch in keys]
texts=[(retime(a),retime(b),s,1490) for a,b,s,y in texts]

def centered(draw,xy,s,f,fill):
    draw.text(xy,s,font=f,fill=fill,anchor='mt')

def ending():
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    eye=Image.open(A/'eye.webp').convert('RGB');eye.thumbnail((320,160),Image.Resampling.LANCZOS)
    im.paste(eye,((W-eye.width)//2,95))
    centered(d,(540,285),'REGARDER L’ART',font(34,bold=True),WHITE)
    d.line((500,370,580,370),fill=GOLD,width=5)
    centered(d,(540,405),'Au fil de la Renaissance',font(66,script=True),WHITE)
    # 16 px/year: gaps 80, 480, 256 px correspond to 5, 30, 16 years.
    d.line((300,600,300,1465),fill='#66716a',width=3)
    rows=[(1460,'Piero della Francesca','Construire l’espace'),
          (1465,'Fra Filippo Lippi','Humaniser le sacré'),
          (1495,'Sandro Botticelli','Donner un corps aux idées'),
          (1511,'Michel-Ange','Donner corps au divin')]
    for year,name,comment in rows:
        y=620+(year-1460)*16; col=GOLD if year==1495 else WHITE
        d.line((300,y,332,y),fill=col,width=3)
        r=9 if year==1495 else 5
        d.ellipse((300-r,y-r,300+r,y+r),fill=col)
        d.text((267,y-13),f'Vers {year}',font=font(27),fill=col,anchor='rt')
        d.text((355,y-25),name,font=font(39,bold=True),fill=col)
        d.text((355,y+25),comment,font=font(31),fill=col if year==1495 else '#bdc5be')
    d.line((430,1565,650,1565),fill='#66716a',width=2)
    centered(d,(540,1620),'Retrouvez les autres capsules',font(60,script=True),WHITE)
    centered(d,(540,1730),'REGARDER L’ART',font(43,bold=True),WHITE)
    return im

end=ending();end.save(ROOT/'frise-finale.png')

def credit_screen():
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    eye=Image.open(A/'eye.webp').convert('RGB');eye.thumbnail((400,190),Image.Resampling.LANCZOS)
    im.paste(eye,((W-eye.width)//2,470))
    centered(d,(540,1000),'Crédits',font(84,script=True),GOLD)
    centered(d,(540,1150),'La Calomnie d’Apelle',font(49,bold=True),WHITE)
    centered(d,(540,1225),'Sandro Botticelli · vers 1495',font(35),WHITE)
    centered(d,(540,1285),'Galerie des Offices, Florence',font(32),'#bdc5be')
    d.line((430,1380,650,1380),fill=GOLD,width=2)
    centered(d,(540,1440),'MUSIQUE',font(25,bold=True),GOLD)
    centered(d,(540,1510),'‘The Illusionist’ by Scott Buckley',font(39),WHITE)
    centered(d,(540,1580),'released under CC-BY 4.0',font(33),WHITE)
    centered(d,(540,1640),'www.scottbuckley.com.au',font(33),WHITE)
    centered(d,(540,1770),'REGARDER L’ART',font(38,bold=True),WHITE)
    return im

credits=credit_screen();credits.save(ROOT/'credits.png')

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

layers=[]
for start,stop,s,y in texts:
    layer=Image.new('RGBA',(W,H));d=ImageDraw.Draw(layer);f=font(76,script=True)
    # Preserve fixed line breaks; shrink only if a line exceeds safe margins.
    while max(d.textlength(line,font=f) for line in s.split('\n'))>900:
        f=font(f.size-1,script=True)
    # Discreet diffuse shadow, no panel, no title on the painting.
    d.multiline_text((542,y+3),s,font=f,fill=(0,0,0,235),anchor='ma',align='center',spacing=9,stroke_width=3)
    layer=layer.filter(ImageFilter.GaussianBlur(5));d=ImageDraw.Draw(layer)
    d.multiline_text((540,y),s,font=f,fill=WHITE,anchor='ma',align='center',spacing=9,stroke_width=1,stroke_fill=(25,25,20,160))
    layers.append((start,stop,layer))

# A diffuse local veil follows the same bottom text zone. Its strength adapts
# to the luminance beneath the words, leaving already dark backgrounds alone.
veil=Image.new('RGBA',(W,H),(0,0,0,0))
mask=Image.new('L',(1,H)); values=[]
for y in range(H):
    if y<1320 or y>1830: v=0
    elif y<1470:v=(y-1320)/150
    elif y<1690:v=1
    else:v=(1830-y)/140
    values.append(round(255*max(0,min(1,v))))
mask.putdata(values);mask=mask.resize((W,H))

def frame(t):
    if t>=94:return credits.copy()
    if t>=87:return end.copy()
    im=camera(t).convert('RGBA')
    for start,stop,layer in layers:
        if start<=t<stop:
            alpha=min(1,(t-start)/.35,(stop-t)/.35)
            lum=ImageStat.Stat(im.convert('L').crop((80,1480,1000,1690)).resize((1,1))).mean[0]
            strength=max(0,min(.66,(lum-45)/200))*alpha
            if strength>0:
                dark=veil.copy();dark.putalpha(mask.point(lambda a:int(a*strength)))
                im=Image.alpha_composite(im,dark)
            if alpha<1:
                layer=layer.copy();layer.putalpha(layer.getchannel('A').point(lambda a:int(a*alpha)))
            im=Image.alpha_composite(im,layer)
    return im.convert('RGB')

def previews():
    ts=[1,4,10,17,24,31,38,45,52,59,66,75,85,90,97]
    sheet=Image.new('RGB',(270*5,480*3))
    for i,t in enumerate(ts):
        im=frame(t);im.save(ROOT/f'preview-{t:02}.jpg',quality=90)
        im.thumbnail((270,480));sheet.paste(im,((i%5)*270,(i//5)*480))
    sheet.save(ROOT/'storyboard.jpg',quality=92)

if __name__=='__main__':
    previews()
    (ROOT/'montage.json').write_text(json.dumps({'fps':FPS,'duration':100,'camera':keys,'texts':texts,'music_start':74,'timeline_start':87,'credits_start':94},ensure_ascii=False,indent=2))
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

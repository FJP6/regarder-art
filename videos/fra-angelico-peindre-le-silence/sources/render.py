"""Silent bilingual capsule and full-canvas timeline, revised at Jérôme’s request.
Dependencies: Pillow, ffmpeg. All outputs stay inside this capsule's directory.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json, math, subprocess, sys, hashlib

ROOT=Path(__file__).resolve().parent.parent
A=ROOT/'sources/assets'
W,H,FPS=1080,1920,30
BG=(24,25,24); WHITE='#fffdf5'; GOLD='#dfc17d'
painting=Image.open(A/'painting.jpg').convert('RGB')
PW,PH=painting.size
SAFE=(100,1190,850,1430)
def font(size,script=False,bold=False):
    f=ImageFont.truetype(str(A/'caveat.ttf') if script else '/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
    if script:f.set_variation_by_name('Bold')
    return f

# Dates and wording supplied by the approved brief. Camera centres adjusted
# against the actual image; final transform preserves the complete rectangle.
segments=[
 (0,6,'Tout se joue dans un geste.','It all comes down to a gesture.'),
 (6,13,'Marie croise les bras sur sa poitrine.','Mary crosses her arms over her chest.'),
 (13,20,'L’ange Gabriel lui annonce qu’elle enfantera Jésus.','The angel Gabriel tells her she will give birth to Jesus.'),
 (20,27,'Leurs gestes se répondent.','Their gestures echo each other.'),
 (27,34,'Une colonne les sépare.','A column separates them.'),
 (34,42,'L’architecture donne un rythme à leur rencontre.','Architecture gives rhythm to their encounter.'),
 (42,49,'Fra Angelico peint cette scène dans un couvent florentin.','Fra Angelico paints this scene in a Florentine convent.'),
 (49,57,'Un lieu de passage devient un espace de méditation.','A passageway becomes a space for contemplation.'),
 (57,61,'Fra Angelico ne peint pas seulement une rencontre.','Fra Angelico paints more than an encounter.'),
 (61,65,'Il peint le silence.','He paints silence.')]
keys=[(0,.73,.40,PH/1.35),(6,.73,.48,PH/1.42),
 (13,.74,.53,PH/1.48),(20,.43,.48,PH/1.30),
 # Slow dialogue between the figures, followed by one continuous 22-second
 # reveal (39-61 s). The complete fresco then rests motionless for 4 seconds.
 (27,.50,.50,PH/1.03),(39,.62,.50,PH/1.05),
 (61,.50,.84,PW*H/W),(65,.50,.84,PW*H/W)]
def ease(u):return u*u*u*(10+u*(-15+6*u))
def camera(t):
    for a,b in zip(keys,keys[1:]):
        if a[0]<=t<=b[0]:
            u=ease((t-a[0])/(b[0]-a[0]));cx,cy,ch=[a[i]+(b[i]-a[i])*u for i in range(1,4)];break
    else:cx,cy,ch=keys[-1][1:]
    cx*=PW;cy*=PH;cw=ch*W/H
    if ch<=PH:
        cx=max(cw/2,min(PW-cw/2,cx));cy=max(ch/2,min(PH-ch/2,cy))
    else:
        # Release the vertical framing constraint continuously. Switching from
        # a clamped crop to the final offset at PH would create a visible jump.
        q=max(0,min(1,(ch-PH)/(PW*H/W-PH)))
        cy=PH/2+(cy-PH/2)*ease(q)
    scale=ch/H
    return painting.transform((W,H),Image.Transform.AFFINE,(scale,0,cx-cw/2,0,scale,cy-ch/2),Image.Resampling.BICUBIC,fillcolor=BG)

measure=ImageDraw.Draw(Image.new('RGB',(1,1)))
def wrap(s,f,width):
    words=s.split();lines=[];line=''
    for word in words:
        nxt=(line+' '+word).strip()
        if measure.textlength(nxt,font=f)>width and line:lines.append(line);line=word
        else:line=nxt
    if line:lines.append(line)
    return lines

checks={};layers={}
for lang,idx in [('FR',2),('EN',3)]:
    checks[lang]=[];layers[lang]=[]
    for n,seg in enumerate(segments):
        start,stop=seg[:2];s=seg[idx];f=font(76,True)
        if n==6:
            clauses=['Fra Angelico peint cette scène','dans un couvent florentin.'] if lang=='FR' else ['Fra Angelico paints this scene','in a Florentine convent.']
            units=[wrap(clause,f,690) for clause in clauses]
        else:
            lines=wrap(s,f,690)
            units=[lines[i:i+2] for i in range(0,len(lines),2)]
        for j,unit in enumerate(units):
            a=start+(stop-start)*j/len(units);b=start+(stop-start)*(j+1)/len(units)
            text='\n'.join(unit);pos=(475,1222 if len(unit)==2 else 1210)
            layer=Image.new('RGBA',(W,H));d=ImageDraw.Draw(layer)
            d.multiline_text((pos[0]+2,pos[1]+3),text,font=f,fill=(0,0,0,235),anchor='ma',align='center',spacing=9,stroke_width=3)
            layer=layer.filter(ImageFilter.GaussianBlur(5));d=ImageDraw.Draw(layer)
            d.multiline_text(pos,text,font=f,fill=WHITE,anchor='ma',align='center',spacing=9,stroke_width=1,stroke_fill=(25,25,20,160))
            box=layer.getbbox()
            assert box[0]>=100 and box[1]>=1190 and box[2]<=850 and box[3]<=1430,(text,box)
            assert b-a>=2.5
            checks[lang].append(dict(phrase=n+1,start=a,end=b,text=text,font='Caveat Bold',size=76,anchor=pos,bbox=box))
            # Local soft veil, independent of the painting's original colours.
            veil=Image.new('RGBA',(W,H));mask=Image.new('L',(W,H));md=ImageDraw.Draw(mask)
            md.rounded_rectangle((box[0]-35,box[1]-25,box[2]+35,box[3]+30),radius=40,fill=100)
            mask=mask.filter(ImageFilter.GaussianBlur(32));veil.putalpha(mask)
            layer=Image.alpha_composite(veil,layer)
            assert len(unit)<=2
            layers[lang].append((a,b,layer.crop((0,1050,W,1570))))

def frame(t,lang,base=None):
    im=(base if base is not None else camera(t)).copy()
    for a,b,layer in layers[lang]:
        if a<=t<b:
            alpha=min(1,(t-a)/.25,(b-t)/.25)
            if alpha<1:
                layer=layer.copy();layer.putalpha(layer.getchannel('A').point(lambda x:round(x*alpha)))
            region=Image.alpha_composite(im.crop((0,1050,W,1570)).convert('RGBA'),layer)
            im.paste(region.convert('RGB'),(0,1050));break
    return im

_timeline_module=None
def timeline(lang,visible=4):
    global _timeline_module
    if _timeline_module is None:
        import runpy
        _timeline_module=runpy.run_path(str(ROOT/'sources'/'timeline.py'))
    return _timeline_module['build_timeline'](lang,visible)

def previews():
    for lang in ['FR','EN']:
        folder=ROOT/'controles'/lang;folder.mkdir(exist_ok=True)
        sheet=Image.new('RGB',(360*5,640*math.ceil(len(checks[lang])/5)),BG)
        for i,unit in enumerate(checks[lang]):
            im=frame((unit['start']+unit['end'])/2,lang)
            im.save(folder/f'unite-{i+1:02}.png')
            for width in [324,360]:im.resize((width,width*16//9),Image.Resampling.LANCZOS).save(folder/f'unite-{i+1:02}-{width}.png')
            sheet.paste(im.resize((360,640),Image.Resampling.LANCZOS),((i%5)*360,(i//5)*640))
        sheet.save(ROOT/'controles'/f'planche-{lang}.jpg',quality=93)
        im,boxes=timeline(lang);im.save(ROOT/'apercus'/f'Frise-{lang}.png')
        for width in [324,360]:im.resize((width,width*16//9),Image.Resampling.LANCZOS).save(ROOT/'apercus'/f'Frise-{lang}-{width}.png')
        (ROOT/'controles'/f'frise-rectangles-{lang}.json').write_text(json.dumps(boxes,ensure_ascii=False,indent=2))
    (ROOT/'controles'/'texte-rectangles.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2))
    (ROOT/'sources'/'montage.json').write_text(json.dumps(dict(duration=65,fps=FPS,width=W,height=H,camera=keys,reveal=dict(start=39,end=61,hold_until=65),segments=segments,text=checks,audio='NONE — user will add music',timeline=dict(status='LIPPI_V4_REFERENCE_WITH_THUMBNAILS',safe_area=[32,64,1048,1872],duration=26,chronology=[0,10],website=[10,16],credits=[16,26],reveals=[0,1.3,2.6,3.9],final_reading_hold=5.65)),ensure_ascii=False,indent=2))

def render():
    # Shared camera calculation, two independent language encoders.
    processes=[]
    for lang in ['FR','EN']:
        cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-',
            '-map','0:v','-an','-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-pix_fmt','yuv420p',
            '-t','65','-movflags','+faststart',
            '-metadata','title='+('Fra Angelico : Peindre le silence' if lang=='FR' else 'Fra Angelico: Painting Silence'),
            '-metadata','comment=Silent export. Painting: Fra Angelico, Museo di San Marco. Reproduction: Gleb Simonov, Wikimedia Commons, Public domain.',
            str(ROOT/f'Capsule artistique {lang}.mp4')]
        processes.append((lang,subprocess.Popen(cmd,stdin=subprocess.PIPE)))
    for i in range(65*FPS):
        t=i/FPS;base=camera(t)
        for lang,p in processes:p.stdin.write(frame(t,lang,base).tobytes())
        if i%150==0:print(f'{t:g}/65 secondes',flush=True)
    for lang,p in processes:
        p.stdin.close();assert p.wait()==0,lang

def render_timelines_after_approval():
    """User approved the chronology, website and credit sequence."""
    import runpy
    ending=runpy.run_path(str(ROOT/'sources'/'ending.py'))
    ending['make_previews']()
    ending['render']()

if __name__=='__main__':
    previews()
    if '--render' in sys.argv:render()
    if '--timeline-approved' in sys.argv:render_timelines_after_approval()

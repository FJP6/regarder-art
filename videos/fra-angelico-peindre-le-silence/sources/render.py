"""Run --previews first. Timeline video deliberately requires separate approval.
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
 (27,.41,.52,PH/1.45),(34,.51,.48,PH/1.10),
 # Keep the hands above the fixed caption area during the architecture shot.
 (42,.50,.50,PH/1.03),(49,.32,.50,PH/1.05),
 (53,.50,.50,PH),(57,.50,.84,PW*H/W),
 (61,.50,.84,PW*H/W),(65,.50,.84,PW*H/W*1.012)]
def ease(u):return u*u*u*(10+u*(-15+6*u))
def camera(t):
    for a,b in zip(keys,keys[1:]):
        if a[0]<=t<=b[0]:
            u=ease((t-a[0])/(b[0]-a[0]));cx,cy,ch=[a[i]+(b[i]-a[i])*u for i in range(1,4)];break
    else:cx,cy,ch=keys[-1][1:]
    cx*=PW;cy*=PH;cw=ch*W/H
    if t<=53:
        cx=max(cw/2,min(PW-cw/2,cx));cy=max(ch/2,min(PH-ch/2,cy))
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

timeline_checks=[]
def checked(d,xy,s,f,col,anchor=None):
    box=d.textbbox(xy,s,font=f,anchor=anchor)
    assert box[0]>=108 and box[1]>=288 and box[2]<=842 and box[3]<=1362,(s,box)
    # Each text must be separated by at least 8 px from every other text.
    for other in timeline_checks:
        b=other['bbox']
        assert box[2]+8<=b[0] or b[2]+8<=box[0] or box[3]+8<=b[1] or b[3]+8<=box[1],(s,other)
    timeline_checks.append(dict(text=s,bbox=box))
    d.text(xy,s,font=f,fill=col,anchor=anchor)

def timeline(lang,visible=4):
    global timeline_checks
    timeline_checks=[]
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    title=['Comprendre la Renaissance,','une œuvre à la fois'] if lang=='FR' else ['Understanding the Renaissance,','one artwork at a time']
    for i,line in enumerate(title):checked(d,(475,288+i*57),line,font(43,True),WHITE,'mt')
    checked(d,(475,414),'Peindre le silence' if lang=='FR' else 'Painting Silence',font(55,True),GOLD,'mt')
    names=['Fra Angelico','Paolo Uccello','Andrea Mantegna','Sandro Botticelli']
    dates=['1440–1450 · ≈1445','≈1470','≈1483','≈1495']
    fr=['Faire de la perspective\nun espace de\ncontemplation','Expérimenter les lois\nde la perspective','Réinventer la représentation\ndu corps','Faire revivre les\nallégories antiques']
    en=['Use perspective to create\na space for contemplation','Experiment with the laws\nof perspective','Reinvent the depiction\nof the human body','Revive classical\nallegories']
    rows=[500,753,967,1170];years=[1445,1470,1483,1495]
    # The axis is strictly proportional (14.4 pixels per year). Callouts
    # separate label blocks from their true positions without faking dates.
    if visible>1:d.line((282,530,282,530+(years[visible-1]-1445)*14.4),fill='#66716a',width=7)
    for i,(name,year,y) in enumerate(zip(names,years,rows)):
        if i>=visible:continue
        col=GOLD if i==0 else WHITE;ay=530+(year-1445)*14.4
        d.ellipse((273,ay-9,291,ay+9),fill=col)
        d.line((282,ay,298,ay,306,y+30),fill=col,width=3)
        art=Image.open(A/f'timeline-{i}.jpg').convert('RGB');art.thumbnail((142,150),Image.Resampling.LANCZOS)
        im.paste(art,(108+(142-art.width)//2,y+25))
        checked(d,(314,y),name,font(43,bold=True),col)
        checked(d,(314,y+57),dates[i],font(31),col)
        for k,line in enumerate((fr if lang=='FR' else en)[i].split('\n')):
            checked(d,(314,y+102+k*46),line,font(36),col if i==0 else '#d3d5ce')
    return im,timeline_checks.copy()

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
    (ROOT/'sources'/'montage.json').write_text(json.dumps(dict(duration=65,fps=FPS,width=W,height=H,camera=keys,segments=segments,text=checks,timeline=dict(status='AWAITING_EXPLICIT_APPROVAL',duration_planned=10,reveals=[0,1.3,2.6,3.9],final_reading_hold=6.1)),ensure_ascii=False,indent=2))

def render():
    # Shared camera calculation, two independent language encoders.
    processes=[]
    for lang in ['FR','EN']:
        cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-',
            '-i',str(A/'music.mp3'),'-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-pix_fmt','yuv420p',
            '-af','volume=0.65,afade=t=in:st=0:d=2,afade=t=out:st=59:d=6','-c:a','aac','-b:a','192k','-ar','48000','-t','65','-movflags','+faststart',
            '-metadata','title='+('Fra Angelico : Peindre le silence' if lang=='FR' else 'Fra Angelico: Painting Silence'),
            '-metadata',"comment='Reverie' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au | Painting: Fra Angelico, Museo di San Marco. Reproduction: Gleb Simonov, Wikimedia Commons, Public domain. Music excerpt: 0-65s, fades and volume adjusted.",
            str(ROOT/f'Capsule artistique {lang}.mp4')]
        processes.append((lang,subprocess.Popen(cmd,stdin=subprocess.PIPE)))
    for i in range(65*FPS):
        t=i/FPS;base=camera(t)
        for lang,p in processes:p.stdin.write(frame(t,lang,base).tobytes())
        if i%150==0:print(f'{t:g}/65 secondes',flush=True)
    for lang,p in processes:
        p.stdin.close();assert p.wait()==0,lang

def render_timelines_after_approval():
    """Never invoke without Jérôme's explicit approval of both preview PNGs."""
    for lang in ['FR','EN']:
        stages=[timeline(lang,n)[0] for n in range(5)]
        cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-',
             '-ss','65','-i',str(A/'music.mp3'),'-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-pix_fmt','yuv420p',
             '-af','volume=0.65,afade=t=in:st=0:d=1,afade=t=out:st=8:d=2','-c:a','aac','-b:a','192k','-ar','48000','-t','10','-movflags','+faststart',
             '-metadata','title=Understanding the Renaissance — '+lang,
             '-metadata',"comment='Reverie' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au | Music excerpt 65-75s; volume and fades adjusted.",
             str(ROOT/f'Frise chronologique {lang}.mp4')]
        p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        for i in range(300):
            t=i/30;n=min(3,int(t/1.3));alpha=min(1,max(0,(t-n*1.3)/.45))
            im=Image.blend(stages[n],stages[n+1],ease(alpha)) if alpha<1 else stages[n+1]
            p.stdin.write(im.tobytes())
        p.stdin.close();assert p.wait()==0

if __name__=='__main__':
    previews()
    if '--render' in sys.argv:render()
    if '--timeline-approved' in sys.argv:render_timelines_after_approval()

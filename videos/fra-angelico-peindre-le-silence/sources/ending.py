"""Approved separate ending: 10 s chronology, 6 s website, 10 s credits.
Run --previews or --render. All changes remain in the capsule's directory.
"""
from pathlib import Path
from PIL import Image,ImageDraw
import runpy,subprocess,json,sys
m=runpy.run_path(str(Path(__file__).with_name('render.py')))
ROOT,A=m['ROOT'],m['A'];W,H=1080,1920
BG,WHITE,GOLD=m['BG'],m['WHITE'],m['GOLD']
font,timeline,ease=m['font'],m['timeline'],m['ease']
rectangles={}

def screen(lang,kind):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im);boxes=[]
    def line(y,s,size=34,script=False,bold=False,col=WHITE):
        f=font(size,script,bold);box=d.textbbox((475,y),s,font=f,anchor='mt')
        assert 108<=box[0] and box[2]<=842 and 288<=box[1] and box[3]<=1422,(s,box)
        for b in boxes:
            q=b['bbox'];assert box[2]+8<=q[0] or q[2]+8<=box[0] or box[3]+8<=q[1] or q[3]+8<=box[1],(s,b)
        boxes.append(dict(text=s,bbox=box));d.text((475,y),s,font=f,anchor='mt',fill=col)
    if kind=='site':
        eye=Image.open(A/'eye.webp').convert('RGB');eye.thumbnail((400,190),Image.Resampling.LANCZOS)
        im.paste(eye,((950-eye.width)//2,320))
        line(565,'REGARDER L’ART',42,bold=True)
        d.line((415,640,535,640),fill=GOLD,width=4)
        line(700,'Prolongez votre regard' if lang=='FR' else 'Keep looking, discover more',60,True,col=GOLD)
        lines=['La vidéo vous fait regarder une œuvre.','Le site vous invite à aller plus loin.'] if lang=='FR' else ['The video invites you to look at art.','The website takes you further.']
        for i,s in enumerate(lines):line(820+i*60,s,34)
        line(1010,'regarder-art.fr',46,bold=True)
        line(1085,'/fra-angelico.html' if lang=='FR' else '/en/fra-angelico.html',31,col='#d3d5ce')
        for i,s in enumerate(['Apprendre à voir,','oser regarder.'] if lang=='FR' else ['Learn to see,','dare to look.']):line(1220+i*65,s,53,True)
    else:
        line(300,'Crédits' if lang=='FR' else 'Credits',70,True,col=GOLD)
        line(408,'Peindre le silence' if lang=='FR' else 'Painting Silence',45,bold=True)
        line(478,'Fra Angelico · '+('vers 1440–1450' if lang=='FR' else 'c. 1440–1450'),32)
        line(532,('Fresque' if lang=='FR' else 'Fresco')+' · Museo di San Marco, Florence',30)
        line(610,('Reproduction : ' if lang=='FR' else 'Reproduction: ')+'Gleb Simonov',32)
        line(660,'Wikimedia Commons · '+('domaine public' if lang=='FR' else 'public domain'),30)
        line(740,'FRISE' if lang=='FR' else 'TIMELINE',28,bold=True,col=GOLD)
        for i,s in enumerate(['Uccello · National Gallery, '+('Londres' if lang=='FR' else 'London'),
                              'Mantegna · Pinacoteca di Brera, Milan',
                              'Botticelli · '+('Galerie des Offices, Florence' if lang=='FR' else 'Uffizi Gallery, Florence')]):line(790+i*48,s,29)
        line(944,'WGA / Wikimedia Commons · '+('domaine public' if lang=='FR' else 'public domain'),28)
        line(1025,'MUSIQUE' if lang=='FR' else 'MUSIC',28,bold=True,col=GOLD)
        line(1078,'Dust on the Score',38)
        line(1138,'cedex33 · '+('créé avec Suno' if lang=='FR' else 'created with Suno'),32)
        line(1192,'Piste fournie par l’auteur · extrait adapté' if lang=='FR' else 'Track supplied by the creator · edited excerpt',28)
        line(1300,'REGARDER L’ART',32,bold=True)
        line(1362,'regarder-art.fr',32,col=GOLD)
    rectangles[f'{kind}-{lang}']=boxes
    return im

def make_previews():
    for lang in ['FR','EN']:
        sheet=Image.new('RGB',(1080,640),BG)
        for i,(kind,im) in enumerate([('frise',timeline(lang)[0]),('site',screen(lang,'site')),('credits',screen(lang,'credits'))]):
            im.save(ROOT/'apercus'/f'{kind}-final-{lang}.png')
            for width in [324,360]:im.resize((width,width*16//9),Image.Resampling.LANCZOS).save(ROOT/'apercus'/f'{kind}-final-{lang}-{width}.png')
            sheet.paste(im.resize((360,640),Image.Resampling.LANCZOS),(i*360,0))
        sheet.save(ROOT/'controles'/f'planche-fin-{lang}.jpg',quality=94)
    (ROOT/'controles'/'fin-rectangles.json').write_text(json.dumps(rectangles,ensure_ascii=False,indent=2))
    (ROOT/'sources'/'montage-fin.json').write_text(json.dumps(dict(duration=26,fps=30,approval='Jérôme: faire les vidéos des frises à part, tableaux + site + crédits',screens=[dict(start=0,end=10,screen='chronology',reveals=[0,1.3,2.6,3.9]),dict(start=10,end=16,screen='website'),dict(start=16,end=26,screen='credits')],music=dict(file=m['MUSIC'].name,start=65,end=91,artist='cedex33',source='User upload; made with Suno')),ensure_ascii=False,indent=2))

def render():
    for lang in ['FR','EN']:
        stages=[timeline(lang,n)[0] for n in range(5)]
        site=screen(lang,'site');credits=screen(lang,'credits')
        cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-',
             '-ss','65','-i',str(m['MUSIC']),'-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-pix_fmt','yuv420p',
             '-af','volume=0.65,afade=t=in:st=0:d=1,afade=t=out:st=23:d=3','-c:a','aac','-b:a','192k','-ar','48000','-t','26','-movflags','+faststart',
             '-metadata','title='+('Comprendre la Renaissance' if lang=='FR' else 'Understanding the Renaissance')+' — '+lang,
             '-metadata','comment=Dust on the Score — cedex33, made with Suno, supplied by the user. Music excerpt 65-91s; volume and fades adjusted. Artwork reproductions: public domain; see CREDITS.md.',
             str(ROOT/f'Frise chronologique {lang}.mp4')]
        p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        for i in range(780):
            t=i/30
            if t<10:
                n=min(3,int(t/1.3));alpha=min(1,max(0,(t-n*1.3)/.45))
                im=Image.blend(stages[n],stages[n+1],ease(alpha)) if alpha<1 else stages[n+1]
            elif t<16:
                u=min(1,(t-10)/.35);im=Image.blend(stages[4],site,ease(u)) if u<1 else site
            else:
                u=min(1,(t-16)/.35);im=Image.blend(site,credits,ease(u)) if u<1 else credits
            p.stdin.write(im.tobytes())
        p.stdin.close();assert p.wait()==0
        print(lang,'26 s rendues',flush=True)

if __name__=='__main__':
    make_previews()
    if '--render' in sys.argv:render()

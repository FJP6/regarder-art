"""Aperçus uniquement. Aucun export MP4 avant validation explicite de Jérôme.
Exécution : python sources/frise.py (Pillow et ffmpeg requis).
Repère fixe, projection affine des années : y = 755 - (année-date)*4.
Les milieux des intervalles servent uniquement aux positions graphiques.
"""
from pathlib import Path
from functools import lru_cache
import json, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
W,H = 1080,1920
BLUE,GOLD,LIGHT,WHITE = '#132E44','#FFD183','#C2D8ED','#FFFFFF'
SAFE = (100,280,850,1370)
YEARS = [1478,1530,1613,1646.5]
PICS = [Image.open(ROOT/'reproductions'/f'{p}.jpg').convert('RGB') for p in ['van-der-goes','correge','greco','la-tour']]
NAMES = [['Hugo van der Goes','Corrège','Le Greco','Georges de La Tour'],['Hugo van der Goes','Correggio','El Greco','Georges de La Tour']]
DATES = [['vers 1478','vers 1530','1612–1614','vers 1645–1648'],['c. 1478','c. 1530','1612–1614','c. 1645–1648']]
TITLES = [['L’Adoration des bergers','La Nuit','L’Adoration des bergers','Le Nouveau-Né'],['The Adoration of the Shepherds','The Holy Night','The Adoration of the Shepherds','The Newborn Child']]
NOTES = [['Le sacré dans le quotidien.','L’enfant devient lumière.','La lumière spirituelle.','La lumière de l’intimité.'],['The sacred in everyday life.','The child becomes light.','Spiritual light.','The light of intimacy.']]
CHECKS = []

@lru_cache(None)
def font(size):
    f=ImageFont.truetype(str(ROOT/'sources/caveat.ttf'),size)
    f.set_variation_by_name('Bold')
    return f

def ease(u):
    u=max(0,min(1,u)); return u*u*u*(10+u*(-15+6*u))

def text(im,s,y,size=60,color=WHITE,x=475,width=740,anchor='mm'):
    d=ImageDraw.Draw(im)
    while font(size).getlength(s)>width: size-=1
    b=d.textbbox((x,y),s,font=font(size),anchor=anchor)
    assert b[0]>=100 and b[1]>=280 and b[2]<=850 and b[3]<=1370,(s,b)
    CHECKS.append({'text':s,'box':b,'size':size})
    d.text((x,y),s,font=font(size),fill=color,anchor=anchor)

def year_at(t):
    if t<2: return 1750+(1478-1750)*ease(t/2)
    i=min(3,int((t-2)/3))
    u=ease((t-(2+3*i)-2.35)/.65)
    return YEARS[i]+(YEARS[min(3,i+1)]-YEARS[i])*u

def ruler(im,t):
    d=ImageDraw.Draw(im); now=year_at(t)
    d.line((235,475,235,1045),fill=LIGHT,width=2)
    # Distances restent strictement proportionnelles, même en déplacement.
    for year in range(1300,1801):
        y=755-(year-now)*4
        if not 480<=y<=1040:continue
        length=24 if year%25==0 else 13 if year%5==0 else 6
        d.line((235-length,y,235,y),fill=LIGHT,width=2 if year%5==0 else 1)
        if year%25==0 and abs(y-755)>45:
            text(im,str(year),y,36,LIGHT,x=195,width=90,anchor='rm')
    for year in YEARS:
        y=755-(year-now)*4
        if 490<y<1035:
            d.ellipse((230,y-5,240,y+5),fill=LIGHT)
    # Le curseur ne dépend jamais du temps.
    d.ellipse((215,735,255,775),outline=GOLD,width=3)
    d.ellipse((224,744,246,766),fill=GOLD)
    stop=next((i for i,y in enumerate(YEARS) if abs(y-now)<.01),None)
    if stop is not None:
        labels=[['1478'],['1530'],['1612','–1614'],['1645','–1648']][stop]
        for j,s in enumerate(labels):
            text(im,s,755+(j-.5)*36 if len(labels)==2 else 755,43,GOLD,x=198,width=96,anchor='rm')

def heading(im,l):
    text(im,'Regarder l’Art',321,76,GOLD)
    text(im,['Voyage dans le temps','A Journey Through Time'][l],392,54)

@lru_cache(None)
def photo(i):
    return ImageOps.contain(PICS[i],(552,550),Image.Resampling.LANCZOS)

def work(im,i,l):
    text(im,DATES[l][i],455,48,GOLD,x=562,width=550)
    p=photo(i)
    im.paste(p,(285+(552-p.width)//2,505+(550-p.height)//2))
    text(im,NAMES[l][i],1120,70,GOLD)
    text(im,NOTES[l][i],1206,62)
    text(im,TITLES[l][i],1288,53,LIGHT)

def frame(t,l):
    im=Image.new('RGB',(W,H),BLUE);heading(im,l)
    if t<2:
        # Aucune année actuelle. Le voyage historique ne révèle sa date qu'à l'arrivée.
        d=ImageDraw.Draw(im);d.line((235,620,235,1030),fill=LIGHT,width=2)
        d.ellipse((220,740,250,770),fill=GOLD)
        text(im,['Nous sommes ici.','You are here.'][l],755,64,x=530,width=570)
        text(im,['Remonter le temps','Back in time'][l],920,52,LIGHT)
        if t>1.3:
            dest=Image.new('RGB',(W,H),BLUE);heading(dest,l);ruler(dest,t);work(dest,0,l)
            im=Image.blend(im,dest,ease((t-1.3)/.7))
    elif t<14:
        ruler(im,t)
        i=min(3,int((t-2)/3));work(im,i,l)
        # Fondu des reproductions pendant le déplacement continu de la règle.
        if i<3 and t>2+3*i+2.35:
            other=Image.new('RGB',(W,H),BLUE);heading(other,l);ruler(other,t);work(other,i+1,l)
            im=Image.blend(im,other,ease((t-(2+3*i+2.35))/.65))
    elif t<17:
        text(im,['Regards croisés','Art in Dialogue'][l],495,62,LIGHT)
        text(im,['La Nativité','The Nativity'][l],580,100,GOLD)
        text(im,['Une scène, huit regards','One scene, eight perspectives'][l],700,61)
        text(im,['Explorez le dossier','Explore the collection'][l],866,65)
        text(im,'regarder-art.fr/nativite.html' if l==0 else 'regarder-art.fr/en/nativite.html',976,55,GOLD)
        text(im,['Apprendre à voir, oser regarder.','Learn to see, dare to look.'][l],1200,54)
    else:
        text(im,['Crédits','Credits'][l],555,82,GOLD)
        rows=[('Offices · SKD · Prado · Rennes' if l==0 else 'Uffizi · SKD · Prado · Rennes'),
              'The Yorck Project · Klut / Estel · Prado',
              'Wikimedia Commons',
              'Reproductions : domaine public' if l==0 else 'Reproductions: public domain',
              'Regarder l’Art']
        for j,s in enumerate(rows):text(im,s,740+j*110,49,GOLD if j==4 else WHITE)
    d=ImageDraw.Draw(im);d.line((105,1355,845,1355),fill=LIGHT,width=2)
    d.line((105,1355,105+740*min(1,t/20),1355),fill=GOLD,width=5)
    return im

def main():
    times=[0.6,3,6,9,12,15.2,18.3]
    for l,lang in enumerate(['FR','EN']):
        board=Image.new('RGB',(4*360,2*680),BLUE)
        for j,t in enumerate(times):
            im=frame(t,l)
            im.save(ROOT/f'controle/Frise-{lang}-{t:04.1f}s.png')
            board.paste(im.resize((360,640),Image.Resampling.LANCZOS),(360*(j%4),680*(j//4)))
            ImageDraw.Draw(board).text((360*(j%4)+12,680*(j//4)+640),f'{t:.1f} s',fill=WHITE,font=font(27))
        board.save(ROOT/f'apercus/Frise-{lang}-planche.jpg',quality=95)
        # WebM de travail : les quatre MP4 de livraison ne sont pas créés ici.
        pipe=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-r','30','-i','-',
            '-an','-c:v','libvpx-vp9','-threads','2','-deadline','realtime','-cpu-used','6','-crf','30','-b:v','0',str(ROOT/f'apercus/Frise-{lang}-apercu.webm')],stdin=subprocess.PIPE)
        for n in range(600):
            pipe.stdin.write(frame(n/30,l).resize((540,960),Image.Resampling.LANCZOS).tobytes())
        pipe.stdin.close();assert pipe.wait()==0
    render_margins()
    (ROOT/'controle/typographie-frise.json').write_text(json.dumps(list({json.dumps(x):x for x in CHECKS}.values()),ensure_ascii=False,indent=2))

def render_margins():
    # Simulation générique des interfaces sociales, distincte du rendu.
    board=Image.new('RGB',(1080,960),BLUE)
    for j,(t,l) in enumerate([(3,0),(9,1),(18.3,1)]):
        im=frame(t,l).convert('RGBA');overlay=Image.new('RGBA',im.size);d=ImageDraw.Draw(overlay)
        d.rectangle((100,280,850,1370),outline=(80,255,180,255),width=4)
        for box in [(0,0,1080,250),(900,400,1080,1600),(0,1450,1080,1920)]:d.rectangle(box,fill=(62,62,62,255))
        for y in [700,890,1080]:d.ellipse((953,y,1023,y+70),outline='white',width=4)
        d.text((65,1640),'Profil · Description · Audio',font=font(46),fill='white')
        im=Image.alpha_composite(im,overlay).convert('RGB');board.paste(im.resize((360,640)),(360*j,0))
    d=ImageDraw.Draw(board)
    for j,s in enumerate(['Vert : zone sûre X100–850 / Y280–1370','Gris : emprises sociales indicatives','Contrôle à 360 × 640 — FR / EN / crédits']):
        d.text((50,700+j*65),s,font=font(43),fill=WHITE)
    board.save(ROOT/'controle/Frise-marges-interfaces.jpg',quality=95)

if __name__=='__main__':main()

"""Layout based on the user's Frise_Renaissance_Lippi_V4 reference.
Solid date column; aligned labels and authentic thumbnails; no callout lines.
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageChops
ROOT=Path(__file__).resolve().parent.parent
A=ROOT/'sources/assets'
W,H=1080,1920
WHITE='#eef4f5';MUTED='#b4c1c9';GOLD='#e5bb65';INK='#18242d'
background=Image.open(A/'timeline-background-reference.png').convert('RGB').resize((W,H))

def font(size,bold=False):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)

def build_timeline(lang,visible=4):
    im=background.copy();d=ImageDraw.Draw(im);boxes=[]
    def text(x,y,s,size=40,bold=False,color=WHITE,anchor='lt'):
        f=font(size,bold);box=d.textbbox((x,y),s,font=f,anchor=anchor)
        assert 32<=box[0] and 64<=box[1] and box[2]<=1048 and box[3]<=1872,(s,box)
        for old in boxes:
            b=old['bbox'];assert box[2]+8<=b[0] or b[2]+8<=box[0] or box[3]+8<=b[1] or b[3]+8<=box[1],(s,old)
        boxes.append(dict(text=s,bbox=box,size=size));d.text((x,y),s,font=f,fill=color,anchor=anchor)
    def paragraph(x,y,s,width=550,size=40,color=MUTED):
        lines=[];line='';f=font(size)
        for word in s.split():
            candidate=(line+' '+word).strip()
            if line and d.textlength(candidate,font=f)>width:lines.append(line);line=word
            else:line=candidate
        if line:lines.append(line)
        for j,s in enumerate(lines):text(x,y+j*48,s,size,color=color)

    d.rounded_rectangle((100,165,178,173),radius=4,fill=GOLD)
    title=['LA RENAISSANCE','ITALIENNE'] if lang=='FR' else ['THE ITALIAN','RENAISSANCE']
    for j,s in enumerate(title):text(100,204+j*82,s,70,True)
    text(100,395,'1420 — 1520',38,color=MUTED)
    years=[1445,1470,1483,1495]
    positions=[580+(year-1445)*18.4 for year in years]
    names=['Fra Angelico','Paolo Uccello','Andrea Mantegna','Sandro Botticelli']
    comments={
      'FR':['Faire de la perspective un espace de contemplation','Expérimenter les lois de la perspective','Réinventer la représentation du corps','Faire revivre les allégories antiques'],
      'EN':['Use perspective to create a space for contemplation','Experiment with the laws of perspective','Reinvent the depiction of the human body','Revive classical allegories']}
    if visible:
        bottom=positions[visible-1]+76
        mask=Image.new('L',(W,H));ImageDraw.Draw(mask).rounded_rectangle((72,520,248,bottom),radius=26,fill=255)
        column=Image.new('RGB',(W,H),WHITE);im.paste(column,(0,0),mask)
        gold_mask=Image.new('L',(W,H));ImageDraw.Draw(gold_mask).rectangle((72,positions[0]-45,248,positions[0]+45),fill=255)
        gold_mask=ImageChops.multiply(mask,gold_mask);im.paste(Image.new('RGB',(W,H),GOLD),(0,0),gold_mask)
        d=ImageDraw.Draw(im)
    for i,(year,y) in enumerate(zip(years,positions)):
        if i>=visible:continue
        # Date, thumbnail and artist share precisely the same row. The original
        # date spacing is proportional; no displaced labels or connectors.
        text(160,y,'≈'+str(year),40,True,INK,'mm')
        art=Image.open(A/f'timeline-{i}.jpg').convert('RGB');art.thumbnail((175,158),Image.Resampling.LANCZOS)
        ax=280+(175-art.width)//2;ay=round(y+20-art.height/2)
        assert ax+art.width<490 and ay+art.height<y+180
        im.paste(art,(ax,ay))
        text(490,y,names[i],50,True,GOLD if i==0 else WHITE,'lm')
        paragraph(490,y+48,comments[lang][i],size=40,color='#e2d6b8' if i==0 else MUTED)
    # Keep the permanent pedagogical signature while using the reference's
    # unobtrusive sans-serif footer and the user's existing site identity.
    signature=['Comprendre la Renaissance,','une œuvre à la fois'] if lang=='FR' else ['Understanding the Renaissance,','one artwork at a time']
    for j,s in enumerate(signature):text(100,1655+j*43,s,33,color=WHITE)
    text(100,1770,'REGARDER L’ART',28,color=MUTED)
    text(100,1820,'Apprendre à voir, oser regarder.' if lang=='FR' else 'Learn to see, dare to look.',28,color=MUTED)
    return im,boxes

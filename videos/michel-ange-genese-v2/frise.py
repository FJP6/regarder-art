from film import *
from PIL import ImageOps
blue='#142f43';gold='#ffd283'
dates=[1425,1445,1495,1511]
names=['Donatello','Fra Angelico','Sandro Botticelli']
titles=[['Le Festin d’Hérode','L’Annonciation de San Marco','La Calomnie d’Apelle','La Genèse • Soleil, Lune et plantes'],['The Feast of Herod','The Annunciation at San Marco','The Calumny of Apelles','Genesis • Sun, Moon and Plants']]
notes=[['Creuser l’espace dans le bronze.','Peindre le silence entre deux êtres.','Faire parler les gestes.','Donner forme à l’invisible.'],['Carving depth into bronze.','Painting the silence between two figures.','Letting gestures speak.','Giving form to the invisible.']]
images=[Image.open('sources/'+p+'.jpg').convert('RGB') for p in ['bronze','painting','botticelli-reference-original','astres','Voute']]
@lru_cache(None)
def card(i,l):
 im=Image.new('RGB',(W,H),blue);d=ImageDraw.Draw(im);boxes=[]
 def txt(t,y,size,c='white',x=475,w=736):
  while font(size).getlength(t)>w:size-=1
  f=font(size);a,b,r,h=d.textbbox((0,0),t,font=f)
  pos=(round(x-(a+r)/2),round(y-(b+h)/2));a,b,r,h=d.textbbox(pos,t,font=f)
  assert a>=100 and b>=280 and r<=850 and h<=1370,(t,a,b,r,h)
  for A,B,R,J in boxes:assert a>=R+8 or A>=r+8 or b>=J+8 or B>=h+8,t
  boxes.append((a,b,r,h));d.text(pos,t,font=f,fill=c)
 def photo(j,y,w,h):
  p=ImageOps.contain(images[j],(w,h),Image.Resampling.LANCZOS);im.paste(p,(475-p.width//2,y-p.height//2))
 if i<4:
  txt('Regarder l’Art',320,67,gold)
  txt(['Au fil de la Renaissance','Through the Renaissance'][l],398,48)
  d.line((155,465,795,465),'#9dabad',3)
  for j,dt in enumerate(dates):
   x=round(155+640*(dt-1425)/86);c=gold if i==j else 'white'
   d.ellipse((x-8,457,x+8,473),c)
   if i==j:d.ellipse((x-15,450,x+15,480),outline=c,width=2)
   txt(str(dt),515,46,c,x,98)
  photo(i,780,748,440)
  txt((names+[['Michel-Ange','Michelangelo'][l]])[i],1055,65,gold if i==3 else 'white')
  txt(titles[l][i],1135,56,gold)
  txt((['vers ','c. '][l])+['1423–1427','1440–1450','1495','1511–1512'][i],1206,45)
  txt(notes[l][i],1280,52)
 elif i==4:
  txt(['PROLONGEZ LA DÉCOUVERTE','CONTINUE YOUR DISCOVERY'][l],326,51,gold)
  txt('Regarder l’Art',427,82)
  photo(4,715,720,438)
  txt(['Explorez Michel-Ange et les secrets','Explore Michelangelo and the secrets'][l],992,51)
  txt(['de la chapelle Sixtine.','of the Sistine Chapel.'][l],1064,53)
  txt('regarder-art.fr',1175,99,gold)
  txt(['Apprendre à voir, oser regarder.','Learn to see, dare to look.'][l],1300,52)
 else:
  lines=[['Crédits','Donatello • Baptistère de Sienne','Photo MatthiasKabel • Wikimedia Commons','CC BY-SA 3.0 • Frise sous la même licence','Fra Angelico • San Marco, Florence','Gleb Simonov • Domaine public','Botticelli • Offices, Florence','Wikimedia Commons • Domaine public','Michel-Ange • Chapelle Sixtine','Regarder l’Art • Web Gallery of Art','Reproductions indiquées du domaine public'],['Credits','Donatello • Siena Baptistery','Photo MatthiasKabel • Wikimedia Commons','CC BY-SA 3.0 • Timeline under the same licence','Fra Angelico • San Marco, Florence','Gleb Simonov • Public domain','Botticelli • Uffizi, Florence','Wikimedia Commons • Public domain','Michelangelo • Sistine Chapel','Regarder l’Art • Web Gallery of Art','Reproductions listed as public domain']][l]
  for j,(t,y) in enumerate(zip(lines,[330,460,539,608,735,808,929,1003,1124,1202,1274])):
   txt(t,y,76 if not j else 52 if j in [1,4,6,8] else 44,gold if j in [0,1,4,6,8] else 'white')
 return im
def timeline(t):
 for l in range(2):
  im=card(0,l).copy()
  for j,b in enumerate([4.5,9,13.5,18,25]):
   if t>b+.36:im=card(j+1,l).copy()
   elif t>b-.36:im=Image.blend(im,card(j+1,l),ease((t-b+.36)/.72))
  if t<18:
   d=ImageDraw.Draw(im);d.line((106,1350,844,1350),'#84949f',3);d.line((106,1350,106+738*t/18,1350),gold,6)
  yield im
if __name__=='__main__':
 for l,lang in enumerate(['FR','EN']):
  a=Image.new('RGB',(972,1152))
  for j,t in enumerate([2,7,11,16,21,29]):
   p=list(timeline(t))[l];p.save(f'controle/{lang}-{j}.png');a.paste(p.resize((324,576)),(324*(j%3),576*(j//3)))
  a.save('Apercu-'+lang+'.jpg',quality=94)
 if '--final' in sys.argv:render(timeline,'Frise',34)

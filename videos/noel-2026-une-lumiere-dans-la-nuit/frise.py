from film import *
gold=(231,197,139); ivory=(255,247,229)
dates=[1530,1613,1646]
labels=[
[('vers 1530','Le Corrège','La Nuit','La lumière divine.'),('1612–1614','Le Greco','L’Adoration des bergers','La lumière en mouvement.'),('vers 1645–1648','Georges de La Tour','Le Nouveau-Né','La lumière intime.')],
[('c. 1530','Correggio','The Holy Night','Divine light.'),('1612–1614','El Greco','The Adoration of the Shepherds','Light in motion.'),('c. 1645–1648','Georges de La Tour','The Newborn','Intimate light.')]]
def write(d,x,y,s,n,color=ivory,style='Roman'):
 while d.textlength(s,font=font(n,style))>915-x:n-=1
 d.text((x,y),s,font=font(n,style),fill=color,anchor='lm')
dark=np.full((1920,1080,3),(15,15,16),np.uint8)
@lru_cache(None)
def still(j,i):
 im=Image.fromarray(dark)
 d=ImageDraw.Draw(im)
 if i<0:
  write(d,190,307,['Vous êtes ici','You are here'][j],75)
  for k,l in enumerate([['Remonter','le temps'],['Back','in time']][j]):write(d,330,823+108*k,l,98,ivory,'Italic')
 else:
  pic=Image.fromarray(art[i][:,:,::-1])
  w=[874,838,1072][i];h=round(w*pic.height/pic.width)
  pic=pic.resize((w,h),Image.Resampling.LANCZOS)
  im.paste(pic,((1080-w)//2,[50,8,194][i]))
  a=np.arange(1920)[:,None];b=np.arange(1080)[None,:]
  v=np.minimum.reduce(np.broadcast_arrays(np.clip((1280-a)/320,0,1),np.clip((b-40)/200,0,1),np.clip(a/160,0,1)))
  im=Image.composite(im,Image.fromarray(dark),Image.fromarray(np.uint8(255*v)))
  d=ImageDraw.Draw(im)
  for k,s in enumerate(labels[j][i]):write(d,182,[1150,1260,1344,1458][k],s,[98,68,60,55][k],gold if k in [0,3] else ivory,'Italic' if k==2 else 'Roman')
 return cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
def timeline(t):
 i=min(2,int((t-3)/4))
 u=ease((t-2.55-4*i)/.9) if i>=0 else 1
 zoom=ease((t-1.95)/1.5)
 scale=2.5+3*zoom+6*ease((t-6.5)/1.1)
 year=2026-496*zoom+83*ease((t-6.45)/1.1)+33*ease((t-10.45)/1.1)
 pos=307+831*zoom
 strip=Image.new('RGB',(158,1920),(16,15,15));d=ImageDraw.Draw(strip)
 end=round(1790*ease(t/.94))
 d.line((111,105,111,max(105,end)),gold,2)
 def location(y):return int(pos+(year-y)*scale)
 for y in range(1300,2100,10):
  p=location(y)
  if 110<p<end:
   r=17 if y%100==0 else 6
   d.line((111-r,p,111+r,p),gold,2)
   if y%100==0 and zoom==0 and y<=1900:d.text((95,p),str(y),font=font(31),fill=ivory,anchor='rm')
 for y in [2026]+dates:
  p=location(y)
  if 110<p<end:d.ellipse((99,p-12,123,p+12),gold)
 line=np.array(strip)[:,:,::-1]
 for j in range(2):
  f=cv2.addWeighted(still(j,i),u,still(j,i-1) if i>=0 else dark,1-u,0)
  if i<0: f=cv2.addWeighted(f,1-zoom,dark,zoom,0)
  f[:,:158]=line
  yield cv2.convertScaleAbs(f,alpha=min(ease(t/.5),ease((15-t)/.55)))
if __name__=='__main__':
 if 'test' in sys.argv:sheet(timeline,[1,2.4,3.8,5,7.6,9,11.7,13,14],'frise')
 else:render('frise',15,timeline)

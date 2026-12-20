from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np, cv2,subprocess as sp,sys
from functools import lru_cache
cv2.setNumThreads(1)
langs=['fr','en']
art=[cv2.imread('../../assets/images/regards-croises/nativite/oeuvre-%d.jpg'%i) for i in [4,5,7]]
def ease(u):
 u=min(1,max(0,u));return u*u*(3-2*u)
# time, horizontal centre, vertical centre, field width in units of 1/400 of painting width
shots=[
(0,[(0,200,273,400),(5,204,269,366),(12,235,292,157),(16,202,265,151),(21,128,220,146),(23,128,220,139),(27,234,281,169),(31,235,285,158)]),
(29,[(29,136,407,158),(34,140,398,180),(40,198,371,332),(45,176,363,205),(48,176,363,199),(52.5,192,132,215),(55.5,192,131,222),(59.7,200,356,400),(63,200,356,400)]),
(63,[(63,200,165,400),(66,200,165,351),(71,169,177,177),(76,200,163,258),(82,238,168,203),(89,236,168,196),(94,223,187,162),(99,211,198,120),(101,211,198,118)]),
(99,[(99,233,292,123),(103,231,292,113)]),
(101.5,[(101.5,134,416,130),(106,133,416,119)]),
(104.5,[(104.5,210,198,124),(114,208,198,110)])]
times=[(1.7,6),(6.6,11),(11.6,16.3),(17,22.9),(23.8,29.6),(30.6,36.4),(37,40),(40.5,44.5),(45,48.5),(51.4,55.9),(59.5,63.4),(64,67.6),(68,72.3),(72.8,76.8),(77.5,81.7),(82.6,89),(90,94),(94.4,99.6),(100,105.5),(106,113),(113.6,119.6)]
def font(n,style='Roman'):return ImageFont.truetype('/usr/share/fonts/opentype/urw-base35/P052-'+style+'.otf',n)
def card(s):
 im=Image.new('L',(900,300));d=ImageDraw.Draw(im)
 lines=[]
 for l in s.splitlines():
  if d.textlength(l,font=font(49))>805:
   w=l.split();k=min(range(1,len(w)),key=lambda i:abs(len(' '.join(w[:i]))-len(' '.join(w[i:]))))
   lines+=[' '.join(w[:k]),' '.join(w[k:])]
  else:lines.append(l)
 n=57
 while max(d.textlength(l,font=font(n)) for l in lines)>814:n-=1
 for j,l in enumerate(lines):d.text((450,150+(j-(len(lines)-1)/2)*(n+10)),l,font=font(n),anchor='mm',fill=255)
 shade=np.array(im.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6)),float)
 a=np.array(im,float)/255
 return tuple(cv2.cvtColor(x.astype('uint8'),cv2.COLOR_GRAY2BGR) for x in [(1-a)*(255-np.minimum(240,shade*1.65)),255*a])
texts=[open('scenario-'+l+'.txt').read().strip().split('\n\n') for l in langs]
cards=[[card(s) for s in ss] for ss in texts]
def view(i,t):
 keys=shots[i][1]
 for a,b in zip(keys,keys[1:]):
  if t<=b[0]:break
 u=ease((t-a[0])/(b[0]-a[0]))
 x,y,w=np.array(a[1:])*(1-u)+np.array(b[1:])*u
 src=art[i%3];r=src.shape[1]/400;z=w*r/1080
 return cv2.warpAffine(src,np.float32([[z,0,x*r-z*540],[0,z,y*r-z*960]]),(1080,1920),flags=17,borderValue=(9,9,10))
def frames(t):
 i=max(j for j,(start,_) in enumerate(shots) if start<=t)
 f=view(i,t)
 u=ease((t-shots[i][0])/ (1.5 if i>=4 else 2))
 if i and u<1:f=cv2.addWeighted(view(i-1,t),1-u,f,u,0)
 if t<2 or t>111:f=cv2.convertScaleAbs(f,alpha=min(ease(t/2),ease((114-t)/3)))
 for j,(a,b) in enumerate(times):
  if a<=t<b:
   y=810 if j==20 else (225 if j in [11] else 1250)
   roi=f[y:y+300,48:948];base=roi.copy()
   v=ease(min(t-a,b-t)/.52)
   for c in cards:
    m,ink=c[j];out=cv2.add(cv2.multiply(base,m,scale=1/255),ink)
    roi[:]=cv2.addWeighted(base,1-v,out,v,0)
    yield f
   return
 yield f;yield f
def render(name,N,func):
 ps=[sp.Popen(('ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -threads 2 -preset superfast -crf 16 -pix_fmt yuv420p -movflags +faststart '+name+'-noel-'+l+'.mp4').split(),stdin=sp.PIPE) for l in langs]
 for k in range(N*30):
  for p,f in zip(ps,func(k/30)):p.stdin.write(memoryview(f))
  if k%300==0:print(k,flush=True)
 for p in ps:p.stdin.close();assert p.wait()==0
def sheet(fn,ts,name):
 for j,l in enumerate(langs):
  ims=[cv2.resize(list(x.copy() for x in fn(t))[j],(216,384),interpolation=3) for t in ts]
  cv2.imwrite(name+'-'+l+'.jpg',np.vstack([np.hstack(ims[k:k+len(ts)//3]) for k in range(0,len(ts),len(ts)//3)]))
if __name__=='__main__':
 if 'test' in sys.argv:sheet(frames,[(a+b)/2 for a,b in times],'controle')
 else:render('capsule',120,frames)

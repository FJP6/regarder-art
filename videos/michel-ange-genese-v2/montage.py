from film import *
from pathlib import Path
import csv
starts=[0,8,16,24,32,40,48,56,64,72,80,88,95,100]
details=['Visage dans la pénombre','Voûte et défi du peintre','Torsion du torse','Bras levés','Mains contre la nuit','Soleil et Lune','Double figure','Deux instants réunis','Mains ouvertes','Buste et bras d’Adam','Bras divin','Intervalle des mains','Deux bras immobiles']
sound=['Grondement','Cordes basses','Pulsation sourde','Tension','Montée','Expansion orchestrale','Maintien','Pleine ampleur','Retrait des basses','Apaisement','Suspension','Extinction progressive','Silence']
with open('montage.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['Début s','Fin s','Fichier','Détail','Départ x y largeur hauteur (px source)','Arrivée x y largeur hauteur (px source)','Mouvement','FR','EN','Transition','Musique'])
 for j,(a,b) in enumerate(zip(starts,starts[1:])):
  i=sum(a>=t for t in (40,64,72))
  def rect(t):
   fn=shot.__globals__['crop'];result=[]
   def track(i,w,h,u,v,z):
    p=pics[i];A=min(p.width,p.height*w/h)/z;B=A*h/w
    result.extend(round(x,2) for x in [max(0,min(p.width-A,u*p.width-A/2)),max(0,min(p.height-B,v*p.height-B/2)),A,B])
    return fn(i,w,h,u,v,z)
   shot.__globals__['crop']=track
   shot(i,t);shot.__globals__['crop']=fn
   return result
  w.writerow([a,b,'sources/'+['lumiere','astres','eaux','creation-adam'][i]+'.jpg',details[j],rect(a),rect(b),['Ouverture lente vers les bras','Panoramique vers la gauche','Légère approche vers la droite','Glissement à droite et vers le haut, arrêt à 89 s'][i] if j!=12 else 'Fixe',*[' '.join(row[k].replace('/',' ') for row in rows if a<=float(row[0])<b) for k in (2,3)],{0:'Apparition 4 s',40:'Fondu 38,8–41,2',64:'Fondu 62,8–65,2',72:'Fondu 70,8–73,2',95:'Noir 96–99,96'}.get(a,'Continu'),sound[j]])
with open('controle/textes.csv','w') as f:
 w=csv.writer(f);w.writerow(['langue','début','fin','texte','x1','y1','x2','y2'])
 for start,end,*ss in rows:
  for lang,s in zip(('FR','EN'),ss):
   a,b,c,d=caption(s).getbbox();w.writerow([lang,start,end,s,a,b+1170,c,d+1170])

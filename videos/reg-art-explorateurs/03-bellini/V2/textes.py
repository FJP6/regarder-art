import csv
from film import lines,camera,paths,switches
from pathlib import Path
texts=['Ouvre les yeux, l’art cache des trésors !','Open your eyes, art is full of hidden treasures!']
for j,lang in enumerate(('FR','EN')):
 narrative='\n\n'.join(r[2+j].replace('/',' ') for r in lines)
 Path('Recit-'+lang+'.txt').write_text('Reg’Art Explorateurs  •  Giovanni Bellini\n'+['Saint François dans le désert','St. Francis in the Desert'][j]+'\n\n'+narrative+'\n\n'+texts[j]+'\nregarder-art.fr\n')
def bounds(i,t):
 if i in (1,4):return '0 0 3000 2632'
 if i==7:return 'Détail des deux anges sur fond bleu'
 return ' '.join(str(round(c,1)) for c in camera(i,t))
with open('Decoupage.csv','w',encoding='utf-8-sig',newline='') as o:
 w=csv.writer(o)
 w.writerow(['Début (s)','Fin (s)','Fichier','Détail','Cadre initial x1 y1 x2 y2 sur vue-ensemble','Cadre final x1 y1 x2 y2 sur vue-ensemble','Mouvement','Texte FR','Texte EN','Raccord','Son'])
 times=sorted({0.0,75.0}|{float(t) for r in lines for t in r[:2]}|{x for s in switches for x in s}|{z[0] for _,_,ks in paths for z in ks})
 for a,b in zip(times,times[1:]):
  mid=(a+b)/2
  row=next(([v.replace('/',' ') for v in r[2:]] for r in lines if float(r[0])<=mid<float(r[1])),['',''])
  shots=[i for i,(name,desc,ks) in enumerate(paths) if ks[0][0]<=mid<=ks[-1][0]]
  combine=lambda fn:' + '.join(fn(i) for i in shots)
  action=[]
  for i in shots:
   if i in (1,4):action.append('Vue intégrale fixe');continue
   if i==7:action.append('Générique fixe');continue
   u=camera(i,a);v=camera(i,b);dw=(v[2]-v[0])-(u[2]-u[0])
   action.append('Approche progressive' if dw<-.2 else 'Recul progressif' if dw>.2 else 'Observation')
  if 1 in shots or 4 in shots:row=['Giovanni Bellini • '+t for t in row]
  if mid>70.35:row=['Reg’Art Explorateurs • Giovanni Bellini · '+title+' • '+sig+' • regarder-art.fr' for title,sig in zip(['Saint François dans le désert','St. Francis in the Desert'],texts)]
  w.writerow([a,b,combine(lambda i:'eau.jpg' if i==3 else '../sources/'+('vue-ensemble' if i in (1,4) else paths[i][0])+'.jpg'),combine(lambda i:paths[i][1]),combine(lambda i:bounds(i,a)),combine(lambda i:bounds(i,b)),' + '.join(action),*row,'Fondu entre plans' if len(shots)>1 else 'Continu','Silence'])

from pathlib import Path
from PIL import Image,ImageDraw
import json,sys
sys.path.insert(0,str(Path(__file__).parent));import render as r
motifs=[('Putti',0,(.31,.84,.77,.99)),('Rebord',0,(.28,.978,.78,1)),('Rideaux',19,(.02,.01,.98,.29)),('Marie et ses pieds',24,(.32,.1,.67,.77)),('Visages Marie Jésus',30,(.31,.1,.58,.27)),('Saint Sixte II',36,(.04,.34,.33,.84)),('Main de Sixte',36,(.13,.46,.28,.59)),('Tiare',38,(.0,.85,.10,.99)),('Sainte Barbe',43,(.69,.34,.98,.83)),('Tour',47,(.91,.37,.96,.46)),('Visages dans les nuées',71,(.09,.20,.27,.33)),('Ensemble',78,(0,0,1,1))]
orig=Image.open(r.A/'painting.jpg');sheet=Image.new('RGB',(1200,1350),'#132E44');d=ImageDraw.Draw(sheet)
for i,(name,t,box) in enumerate(motifs):
 p=orig.crop(tuple(int(v*(orig.width if j%2==0 else orig.height)) for j,v in enumerate(box)));p.thumbnail((380,270));x=(i%3)*400;y=(i//3)*337;sheet.paste(p,(x+(400-p.width)//2,y+50));d.text((x+15,y+10),name+' · '+str(t)+'s',fill='white')
sheet.save(r.ROOT/'controle/Atlas-motifs.jpg',quality=95)
(r.ROOT/'sources/motifs.json').write_text(json.dumps(motifs,ensure_ascii=False,indent=2))
if not (r.ROOT/'CONTROLE-QUALITE.md').exists():(r.ROOT/'CONTROLE-QUALITE.md').write_text('''# Contrôle qualité — état de préparation

## Effectué
- Source Raphaël identique au JPEG Google Arts & Culture / Commons ; aucune génération, aucun changement chromatique.
- Références Calomnie (script), Michel-Ange (FR/EN et marges) et vignettes inspectées.
- Atlas des douze motifs, planches FR et EN et images de frise générés.
- Texte Caveat Bold de 68 à 76 pixels dans la zone fixe ; ancre de référence (475,1210), décalage multiligne 12 px. Deux lignes au maximum ; rectangles incluant l’ombre contrôlés. Les boîtes de lignes sont espacées d’au moins 8 px, police identique à la référence.
- Fiche anglaise répond HTTP 200, section-3 intitulée The Sistine Madonna.
- Musique absente par défaut. Aucun contrôle « avec musique » revendiqué.

## Points à terminer avant livraison définitive
- Valider les aperçus animés de frise avec Jérôme.
- Vérifier les exports artistiques complets : lecture à vitesse normale, 1080 × 1920 et tailles téléphone.
- Vérifier automatiquement les métadonnées et le décodage intégral des quatre MP4 définitifs ; durée frises <=20 s ; aucune piste audio dans les frises.
- Commit, push et vérification des six URL directes seulement après validation.

Les planches statiques ne constituent pas une preuve de visionnage intégral à vitesse normale. Les fichiers apercus/ sont des essais de validation, pas des exports définitifs. Les simulations d’interfaces sont uniquement dans controle/Marges-FR.jpg et EN.jpg.
''')
print('atlas créé')

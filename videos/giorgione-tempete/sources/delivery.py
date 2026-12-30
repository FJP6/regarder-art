"""Run after production and actual encoded-file QC. Builds delivery manifest/report."""
from pathlib import Path
import json,hashlib,datetime
from render import R
q=json.loads((R/'controle/qa-final.json').read_text());assert not q['failed'],q['failed']
meta=json.loads((R/'controle/ffprobe-final.json').read_text());files=[]
for folder in ['capsules','frises','vignettes']:
 for p in sorted((R/folder).glob('*')):
  if p.suffix not in ['.mp4','.jpg']:continue
  d={'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
  if p.name in meta:d['seconds']=float(meta[p.name]['format']['duration'])
  files.append(d)
(R/'controle/livraison.json').write_text(json.dumps({'created_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'approved':True,'files':files},ensure_ascii=False,indent=2)+'\n')
report=f'''# Rapport final — Giorgione, La Tempête

Les quatre MP4 et les deux JPEG sont produits. Validation explicite des aperçus : réponse « oui » de Jérôme dans cette conversation, enregistrée dans `validation.json` avec référence au commit de préparation.

## Contrôles techniques sur les fichiers réellement encodés

**{q['passed']} assertions réussies, aucune assertion en échec.** Résultats détaillés dans `qa-final.json` ; métadonnées ffprobe intégrales dans `ffprobe-final.json`. Tous les fichiers sont décodés entièrement pendant le contrôle.

- 1080 × 1920, 30 fps, H.264, yuv420p, MP4 avec faststart.
- Capsules : FR 99,20 s ; EN 93,00 s. Texte intégral, deux lignes au maximum, Caveat Bold, fondus de 0,3 s, centre X = 475 et haut Y = 1210.
- Frises : FR et EN 20,00 s, aucun flux audio. Le trait de l’axe est vérifié sur les 1920 pixels et sur chacune des 600 images décodées par langue, y compris les transitions et la promotion.
- Le repère reste fixe, les graduations se déplacent proportionnellement à 8 px/an. Les dates ne sont pas espacées également. Les images et leur aspect sont préservés.
- Les rectangles des textes narratifs sont vérifiés dans la zone X = 100–850, Y = 1190–1430. Les contrôles de marges, chevauchements et intervalle de 8 px des frises ont été exécutés à la préparation.
- Contrôle de décodage de toutes les images et détection de bandes noires. Planches extraites des MP4 dans `controle/Encode-*.jpg`, examinées en complément des vues pleine résolution et des simulations distinctes des quatre interfaces.
- Tous les fichiers restent sous la limite GitHub de 100 Mio. Tailles et empreintes exactes dans `livraison.json`.

## Contrôle artistique et corrections

Les quatre images sources sont des reproductions authentiques documentées, sans génération ni déformation. Le diptyque de Piero reste entier. Les couvertures validées sont conservées et utilisent la véritable Bebas Neue ; Caveat est réglée explicitement sur Bold pour les autres textes. Les licences OFL et les crédits PD-Art sont conservés.

Le montage utilise une trajectoire de caméra continue, des courbes quintiques et des passages immobiles. Les personnages restent immobiles ; aucun effet de météo, de parallaxe ou d’éclair n’est ajouté. Le paysage est révélé après les interrogations et les deux hypothèses iconographiques. Une pause sans texte de 2,5 s suit « Et au centre ? » ; les 2,5 dernières secondes sont également sans texte.

Une bordure noire ponctuelle a été repérée pendant le contrôle d’un premier rendu de travail, à une position intermédiaire de caméra. Le cadrage est désormais contraint à l’intérieur de l’image à chaque image interpolée, puis les exports ont été refaits. Les contrôles portent sur ces exports corrigés. Les raccords des couvertures et la marge TikTok EN avaient déjà été corrigés à la préparation.

## Audio et limites explicites

Les capsules sont des vidéos textuelles sans voix off et sans musique intégrée. Aucun morceau aux droits non vérifiés n’est inclus. Le prompt Suno est livré comme texte et Jérôme peut ajouter sa propre musique. Les frises restent entièrement silencieuses.

Les datations retenues dans les aperçus approuvés restent celles du brief. Les variantes institutionnelles et la réserve sur les colonnes chez Wind restent exposées dans `credits/VERIFICATION-HISTORIQUE.md`. Le prénom Edgar et la référence bibliographique de 1969 sont confirmés ; l’ouvrage original n’a pas été consulté. Cette limite n’est pas présentée comme une vérification scientifique complète.

Les liens directs FR et EN de la fiche Giorgione ont été vérifiés (HTTP 200 et contenu d’artiste), puis intégrés aux textes de publication. Les interfaces sociales sont simulées avec des masques indicatifs ; leur affichage peut varier selon appareil et version.

Aucune publication sociale. Aucune modification hors `videos/giorgione-tempete/`. Sources, polices, licences, scénarios, paramètres de caméra, scripts de rendu et de contrôle sont conservés pour la reproduction.
'''
(R/'controle/RAPPORT.md').write_text(report)
readme='''# Giorgione — L’Énigme / The Enigma

Collection : Un tableau, plusieurs regards. **Production finale après validation explicite des aperçus par Jérôme.**

## Vidéos et couvertures

- [Capsule FR](capsules/Giorgione-Tempete-FR.mp4), 99,20 s.
- [Capsule EN](capsules/Giorgione-Tempete-EN.mp4), 93,00 s.
- [Frise FR](frises/Giorgione-Frise-FR.mp4), 20,00 s, silencieuse.
- [Frise EN](frises/Giorgione-Frise-EN.mp4), 20,00 s, silencieuse.
- [Vignette FR](vignettes/Giorgione-Vignette-FR.jpg) · [EN](vignettes/Giorgione-Vignette-EN.jpg).

MP4 H.264, 1080 × 1920, 30 fps, yuv420p. Les capsules sont textuelles, sans voix off ni musique intégrée ; le prompt Suno est dans `publications/Prompt-Suno.txt`. Aucun morceau non autorisé n’est inclus.

## Dossier de livraison

- [Rapport final](controle/RAPPORT.md), [ffprobe](controle/ffprobe-final.json), [contrôles automatiques](controle/qa-final.json), [empreintes et tailles](controle/livraison.json).
- [Validation](controle/validation.json), aperçus FR/EN et démonstration de l’échelle dans `apercus/`.
- [Sources et licences](credits/SOURCES.md), [réserves historiques](credits/VERIFICATION-HISTORIQUE.md), [inventaire](credits/inventaire.json).
- [Publication FR](publications/Publication-FR.md) · [EN](publications/Publication-EN.md), textes de frises et liens directs vérifiés.
- Découpages exacts en JSON et CSV dans `sources/fr/` et `sources/en/`, avec timecodes, texte, chemin source, cadrages, trajectoires, fondus, durées et indications musicales.
- Planches extraites des fichiers encodés : `controle/Encode-*.jpg`. Contrôles pleine résolution et simulations séparées des quatre plateformes dans `apercus/`.

## Reproduction

Python 3, Pillow 13.0.0, numpy ; ffmpeg/ffprobe avec libx264. Les quatre sources authentiques et les véritables polices Caveat et Bebas Neue se trouvent dans `sources/assets/`, licences OFL incluses. Aucun service génératif n’est utilisé.

Depuis ce dossier :

```sh
python sources/produce.py all
python sources/check_final.py
python sources/delivery.py
```

Le rendu est autorisé seulement si `controle/validation.json` enregistre l’accord explicite. `produce.py` permet aussi de rendre séparément `capsule-fr`, `capsule-en`, `frise-fr` ou `frise-en`, en remplaçant le fichier final correspondant, sans créer de variante supplémentaire. Il reprend les découpages et ne réinitialise pas le texte ni les durées. Ne pas relancer l’ancien générateur d’aperçus `render.py` après le rendu sans réappliquer `produce.py` : ses plans de préparation seraient régénérés.

Échelle X = 62, Y = 0 à 1919 inclus, repère fixe Y = 330, 8 px/an. Intervalle Giotto–Piero : 1348 px ; Léonard–Giorgione : 32 px. L’axe est peint après chaque fondu pour rester visible. Les œuvres sont contenues sans déformation ; les mouvements de capsule utilisent une échelle uniforme et un fond flouté de la reproduction authentique quand le tableau entier ne remplit pas le format vertical.

Les dates et le texte du brief approuvé sont conservés. Les réserves sur les datations institutionnelles et la vérification primaire de Wind sont documentées, sans affirmation de certitude nouvelle. Aucune page publique ni fiche artiste n’a été modifiée. Aucune publication ou programmation sur les réseaux sociaux.
'''
(R/'README.md').write_text(readme)
print(json.dumps(files,indent=2))

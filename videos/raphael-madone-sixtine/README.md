# Raphaël — La Madone Sixtine

État : frises validées explicitement par Jérôme le 16 décembre 2026 ; quatre exports définitifs rendus et contrôlés. Aucune publication ou programmation sociale. Seul ce dossier est ajouté au dépôt. Aucune musique fournie pour cet épisode.

## Reproduction
Python 3 + Pillow ; ffmpeg/ffprobe avec libx264. Depuis ce dossier :

```sh
python3 sources/render.py --frise-preview
python3 sources/render.py --film
```

Les films artistiques sont rendus en 1080 × 1920, 30 fps, H.264 yuv420p, sans audio. Les deux aperçus animés de frise sont en 540 × 960 à 30 fps, 20 secondes, sans audio. Ils ne constituent pas les deux livrables définitifs.

Après validation explicite de Jérôme, conserver son texte dans VALIDATION-FRISE.txt puis exécuter :

```sh
python3 sources/render.py --frise-final
```

La livraison comporte exactement quatre MP4 à la racine : Capsule-artistique-FR.mp4, Capsule-artistique-EN.mp4, Frise-chronologique-FR.mp4, Frise-chronologique-EN.mp4. Aperçus dans apercus/, contrôles dans controle/. Pas de musique, pas d’introduction avec l’œil, pas d’écran personnel final.

## Documents
SCENARIO-FR-EN.md : texte et découpes. MOUVEMENTS.csv et sources/montage.json : caméra indépendante. MUSIQUE.md : intentions. CREDITS.md et preuves dans sources/ : licences et histoire. TEXTES-SOCIAUX-FR.md et EN : cinq réseaux. CONSEILS-PUBLICATION.md et PUBLICATIONS-CONFIRMEES.md : recommandations et sélection vérifiée. Les guides sont uniquement dans les planches de contrôle.

La validation des aperçus est consignée dans VALIDATION-FRISE.txt. Les lectures, détails visibles, contrôles et limites sont précisés dans CONTROLE-QUALITE.md. Liens directs : LIENS-DIRECTS.md. Les six URL sont vérifiées lors de la livraison.

Les exports de livraison utilisent un débit vidéo plafonné à 7 Mbit/s pour rester sous la limite GitHub de 100 Mo par fichier. Le moteur révisé encode directement à CRF 21 avec ce plafond ; aucune seconde compression nécessaire.

## Révision artistique

Voir REVISION.md. Rendu courant : `python3 sources/revision.py --proofs --render`. La commande `render.py --film` appelle le même moteur. Dépendances supplémentaires : NumPy et SciPy, versions dans sources/requirements.txt. La toile de travail camera-revision.png est recréée automatiquement à partir de la reproduction authentique ; elle est ignorée par Git.

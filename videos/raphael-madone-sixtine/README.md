# Raphaël — La Madone Sixtine

## Capsule actuelle : un circuit autour de l’apparition

Le parcours retenu par Jérôme ouvre et termine sur Marie et Jésus. Il passe par les rideaux et les nuées, Sixte, les putti sur le rebord et Barbe avec sa tour. Le film dure 90 secondes ; il commence sans texte et réserve une fin immobile sans texte, avant le fondu noir. Les versions FR et EN partagent le même montage.

Les quatre MP4 de la racine constituent la livraison actualisée : deux capsules en circuit de 90 secondes et deux frises pleine hauteur de 20 secondes. La nouvelle frise FR/EN a été validée par Jérôme ; voir VALIDATION-FRISE-AMPLE.txt.

## Reproduire

Python 3, Pillow, NumPy et SciPy (sources/requirements.txt), ffmpeg / libx264.

```sh
python3 sources/circuit.py --proofs --render
```

`python3 sources/render.py --film` appelle le même moteur. Encodage direct H.264 / yuv420p, 1080 × 1920, 30 fps, CRF 21, débit plafonné à 7 Mbit/s. Aucune piste audio : aucun morceau fourni pour cet épisode. Le fond de travail camera-revision.png est recréé à partir de la reproduction authentique et ignoré par Git. Aucune génération ni correction chromatique.

## Frise pleine hauteur validée

Aperçus : apercus/frise-ample/Frise-FR.mp4 et Frise-EN.mp4, 540 × 960 à 30 fps, 20 secondes, sans audio. Axe de 0 à 1920 px, 45 px/an et curseur fixe. Les graduations parcourent toute la hauteur à la demande de Jérôme ; les informations principales restent dans les zones de sécurité.

```sh
python3 sources/frise_ample.py --render
```

La validation des nouveaux aperçus est consignée dans VALIDATION-FRISE-AMPLE.txt. Pour reproduire les exports définitifs :

```sh
python3 sources/frise_ample.py --final
```

Les MP4 Frise-chronologique-FR/EN.mp4 de la racine sont les nouveaux exports pleine hauteur. Les essais restent dans apercus/ ; seules les quatre vidéos à la racine sont les livrables définitifs.

## Documents et contrôles

SCENARIO-FR-EN.md : texte et respirations. MOUVEMENTS.csv et sources/montage.json : caméra. REVISION.md : direction retenue. CREDITS.md : sources, licences et vérification scientifique. MUSIQUE.md : état musical. TEXTES-SOCIAUX-FR/EN.md : cinq réseaux. CONSEILS-PUBLICATION.md et PUBLICATIONS-CONFIRMEES.md : recommandations et sélection vérifiée. CONTROLE-QUALITE.md : opérations réellement effectuées. Contrôles et planches actuelles : controle/circuit/.

Seul ce dossier est modifié. Aucune publication ou programmation sociale. Les versions précédentes restent dans l’historique Git.

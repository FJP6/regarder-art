# Fra Angelico — Peindre le silence / Painting Silence

Quatre vidéos séparées, sur demande de Jérôme :

- `Capsule artistique FR.mp4` et `Capsule artistique EN.mp4` : 65 secondes chacune.
- `Frise chronologique FR.mp4` et `Frise chronologique EN.mp4` : 26 secondes chacune, avec trois parties : frise 0–10 s ; valorisation du site 10–16 s ; crédits 16–26 s.

Les quatre fichiers sont au format 1080 × 1920, 30 fps, H.264 yuv420p, MP4 faststart et AAC 48 kHz. Ils peuvent être importés séparément dans Movavi. Aucun test dans l’application propriétaire Movavi n’est revendiqué. Aucun compte social utilisé, aucune publication programmée.

## Correction du cadrage

Le dézoom commence pendant la phrase « Une colonne les sépare » (27 s) et atteint son cadrage élargi à 30 s. Gabriel, ses ailes, Marie et son siège sont visibles en entier avec la colonne. Ce cadrage est maintenu jusqu’à 49 s ; le dézoom se poursuit ensuite vers la fresque entière à 57 s. Les proportions sont conservées et les zones hors image restent neutres, sans bord généré ni modification chromatique. Le texte Caveat Bold reste à son ancre initiale, sans couvrir les gestes.

Aperçus dédiés : `apercus/Correction-30s-FR.png` et `apercus/Correction-30s-EN.png`. La présence du fond neutre dès 30 s découle du souhait de montrer les deux figures entières dans le format vertical.

## Frise, site et crédits

La demande explicite de Jérôme de rendre les frises avec les tableaux, le site puis les crédits constitue la validation de la frise précédemment présentée. Quatre reproductions authentiques, noms, dates et apports artistiques restent visibles simultanément sur l’état final de la chronologie. Axe proportionnel de 1445 à 1495, Fra Angelico doré, autres entrées ivoire ; mêmes dispositions FR/EN que les aperçus validés. Apparitions à 0 / 1,3 / 2,6 / 3,9 s, dernier fondu terminé à 4,35 s, maintien jusqu’à 10 s.

L’écran suivant utilise l’œil existant du site, le nom Regarder l’Art, l’adresse regarder-art.fr, le chemin de la fiche en français ou en anglais, et la signature « Apprendre à voir, oser regarder » / « Learn to see, dare to look ». Les crédits terminent chaque vidéo séparée. Durée totale 26 s, transitions de 0,35 s entre les trois écrans.

## Musique et sources

Musique actuelle : « Dust on the Score », métadonnées artiste cedex33, créé avec Suno, fichier fourni par Jérôme. Extraits : 0–65 s pour les capsules ; 65–91 s pour les fins. Détails et statut des justificatifs dans `CREDITS.md`. La précédente piste de Scott Buckley est conservée dans les sources historiques mais n’est plus utilisée.

- `sources/render.py --previews` : contrôles des capsules ; `--render` : rendu des capsules avec la musique fournie ; `--timeline-approved` : rendu des fins complètes.
- `sources/ending.py --previews` ou `--render` : contrôles ou rendu des fins séparées.
- `sources/replace_audio.py` : remplacement audio des capsules en conservant exactement le flux vidéo corrigé.
- `sources/verify.py` : contrôle des quatre MP4, durées et nombre d’images, codecs, faststart, crédit musical, décodage intégral, captures extraites et limitation des modifications au dossier de la capsule.
- `sources/montage.json`, `sources/montage-fin.json`, plans CSV et sous-titres SRT : texte, chronométrage et cadrages.
- `controles/planche-*.jpg`, `controles/FR/`, `controles/EN/` : toutes les unités de texte à pleine résolution et en 324 × 576 / 360 × 640. Police fixe 76 px, deux lignes maximum, durée minimale 3,5 s par unité.
- `controles/planche-fin-FR.jpg`, `controles/planche-fin-EN.jpg` et `apercus/*-final-*` : contrôle des trois écrans de fin, à pleine résolution et aux deux tailles téléphone.
- `controles/*rectangles*.json` : rectangles mesurés. Tous les textes de fin sont dans la zone sûre, avec marge de 8 px ; aucun guide incrusté dans les MP4.
- `controles/verification-mp4.json` : résultats techniques finaux, tailles, empreintes et métadonnées des quatre fichiers.

Écriture et dépôt Git strictement limités à `videos/fra-angelico-peindre-le-silence/`. Sources et licences conservées ; les pages du site et les anciennes capsules ne sont pas modifiées.

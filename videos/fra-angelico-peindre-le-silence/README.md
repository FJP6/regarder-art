# Fra Angelico — Peindre le silence / Painting Silence

Quatre vidéos séparées, sur demande de Jérôme :

- `Capsule artistique FR.mp4` et `Capsule artistique EN.mp4` : 65 secondes chacune.
- `Frise chronologique FR.mp4` et `Frise chronologique EN.mp4` : 26 secondes chacune, avec trois parties : frise 0–10 s ; valorisation du site 10–16 s ; crédits 16–26 s.

Les quatre fichiers sont au format 1080 × 1920, 30 fps, H.264 yuv420p, MP4 faststart, sans piste audio. Ils peuvent être importés séparément dans Movavi. Aucun test dans l’application propriétaire Movavi n’est revendiqué. Aucun compte social utilisé, aucune publication programmée.

## Cadrage immersif

À la demande de Jérôme, retour au plein écran autour de 30 s. De 27 à 49 s, la caméra glisse très lentement de Gabriel, à travers la colonne, vers Marie, avec un zoom d’environ 6 % seulement. Cette séquence de 22 secondes ne comporte pas d’arrêt intermédiaire ni de dézoom vers une petite reproduction sur fond neutre. Le cadre est rempli de pixels authentiques de la fresque jusqu’à 53 s. La révélation finale de l’œuvre entière reste de 57 à 65 s, avec transition de 53 à 57 s.

Aperçus : `controles/Immersion-FR.jpg`, `controles/Immersion-EN.jpg`, et `apercus/Immersion-30s-*.png`, `Immersion-38s-*.png`, `Immersion-46s-*.png`. Les anciennes adresses `Correction-30s-*` montrent désormais le cadrage immersif actuel. L’ancre et la police du texte artistique restent inchangées.

## Frise, site et crédits

La frise est agrandie sur demande explicite de Jérôme : toute la largeur et presque toute la hauteur du 9:16 sont utilisées, avec une marge physique de 32 px seulement. La précédente zone sûre TikTok est abandonnée pour cet écran. Reproductions de 240 px de large (contre 142), noms 54 px (contre 43), dates 41 px (contre 31), commentaires 46 px (contre 36). L’axe reste strictement proportionnel à 24,4 px par année, avec traits de rappel pour les blocs. Les rectangles sont contrôlés dans (32,64)–(1048,1872), avec séparation de 8 px entre textes. Quatre reproductions authentiques, noms, dates et apports artistiques restent visibles simultanément sur l’état final de la chronologie. Axe proportionnel de 1445 à 1495, Fra Angelico doré, autres entrées ivoire ; dispositions FR/EN adaptées au nouveau format agrandi. Apparitions à 0 / 1,3 / 2,6 / 3,9 s, dernier fondu terminé à 4,35 s, maintien jusqu’à 10 s.

L’écran suivant utilise l’œil existant du site, le nom Regarder l’Art, l’adresse regarder-art.fr, le chemin de la fiche en français ou en anglais, et la signature « Apprendre à voir, oser regarder » / « Learn to see, dare to look ». Les crédits terminent chaque vidéo séparée. Durée totale 26 s, transitions de 0,35 s entre les trois écrans.

## Musique et sources

**Les quatre MP4 sont muets, sans aucune piste audio.** Jérôme ajoutera lui-même la musique. Aucun crédit musical n’est inscrit dans les vidéos ni dans les légendes actuelles. Les fichiers audio reçus ou utilisés lors des versions précédentes sont conservés comme sources historiques uniquement et ne sont chargés par aucun moteur de rendu actuel.

- `sources/render.py --previews` : contrôles des capsules ; `--render` : rendu muet des capsules ; `--timeline-approved` : rendu des fins complètes.
- `sources/ending.py --previews` ou `--render` : contrôles ou rendu des fins séparées.
- `sources/strip_audio.py` : suppression de l’audio sans réencoder les images, si nécessaire ; les moteurs de rendu produisent déjà des fichiers muets.
- `sources/verify.py` : contrôle des quatre MP4, durées et nombre d’images, codecs, faststart, absence de piste audio, décodage intégral, captures extraites et limitation des modifications au dossier de la capsule.
- `sources/montage.json`, `sources/montage-fin.json`, plans CSV et sous-titres SRT : texte, chronométrage et cadrages.
- `controles/planche-*.jpg`, `controles/FR/`, `controles/EN/` : toutes les unités de texte à pleine résolution et en 324 × 576 / 360 × 640. Police fixe 76 px, deux lignes maximum, durée minimale 3,5 s par unité.
- `controles/planche-fin-FR.jpg`, `controles/planche-fin-EN.jpg` et `apercus/*-final-*` : contrôle des trois écrans de fin, à pleine résolution et aux deux tailles téléphone.
- `controles/*rectangles*.json` : rectangles mesurés. Les textes de frise utilisent le cadre agrandi ; les écrans site et crédits conservent leurs marges. Séparation minimale de 8 px entre textes ; aucun guide incrusté dans les MP4.
- `controles/verification-mp4.json` : résultats techniques finaux, tailles, empreintes et métadonnées des quatre fichiers.

Écriture et dépôt Git strictement limités à `videos/fra-angelico-peindre-le-silence/`. Sources et licences conservées ; les pages du site et les anciennes capsules ne sont pas modifiées.

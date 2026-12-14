# Fra Angelico — Peindre le silence / Painting Silence

Quatre vidéos séparées, sur demande de Jérôme :

- `Capsule artistique FR.mp4` et `Capsule artistique EN.mp4` : 65 secondes chacune.
- `Frise chronologique FR.mp4` et `Frise chronologique EN.mp4` : 26 secondes chacune, avec trois parties : frise 0–10 s ; valorisation du site 10–16 s ; crédits 16–26 s.

Les quatre fichiers sont au format 1080 × 1920, 30 fps, H.264 yuv420p, MP4 faststart, sans piste audio. Ils peuvent être importés séparément dans Movavi. Aucun test dans l’application propriétaire Movavi n’est revendiqué. Aucun compte social utilisé, aucune publication programmée.

## Cadrage méditatif

À la demande de Jérôme, l’approche du tableau entier est calme et continue : de 39 à 61 s, un seul dézoom de 22 secondes avec départ et arrivée progressifs, sans coupe ni arrêt intermédiaire. La libération du cadrage vertical est lissée lorsque le tableau cesse de remplir le 9:16, ce qui évite une secousse lors de l’apparition des marges. La fresque entière reste ensuite immobile de 61 à 65 s.

De 27 à 39 s, le mouvement lent entre Gabriel, la colonne et Marie garde le spectateur dans la peinture. Les textes restent à leur ancre initiale. La totalité de la fresque est révélée sans distorsion, sur un fond neutre discret.

Aperçus : `controles/Meditation-FR.jpg`, `controles/Meditation-EN.jpg`, et `apercus/Meditation-39s-*.png`, `Meditation-47s-*.png`, `Meditation-55s-*.png`, `Meditation-61s-*.png`. Les aperçus Immersion et Correction-30s sont actualisés sur le même montage.

## Frise issue du modèle Lippi V4

Jérôme fournit `Frise_Renaissance_Lippi_V4.mp4` et demande cette présentation avec des tableaux en miniature, sans traits décalés. La nouvelle frise reprend son fond bleu nuit, son en-tête sans empattement, sa colonne claire et pleine à coins arrondis, les dates à l’intérieur et l’entrée courante dorée. **Aucun trait de rappel, aucune ligne coudée, aucun décalage entre les dates et les noms.**

Les quatre œuvres de la capsule Fra Angelico restent représentées, dans leur ordre chronologique. Les miniatures authentiques sont placées entre la colonne des dates et les artistes, sans recadrage ni déformation. Noms 50 px, commentaires 40 px ; séparations contrôlées par rectangles avec marge de 8 px. Les positions des quatre dates sont strictement proportionnelles de 1445 à 1495, à 18,4 px par année. Le titre 1420–1520 situe la période générale, comme dans la référence.

La référence jointe est conservée dans `sources/reference-Frise_Renaissance_Lippi_V4.mp4`. Une bande sans texte au bord gauche de sa première image fournit le fond dégradé, conservé dans `sources/assets/timeline-background-reference.png`. La disposition et les textes sont construits dans `sources/timeline.py`. La signature pédagogique permanente reste dans le pied de la frise.

Les deux vidéos de fin restent séparées : frise 0–10 s, valorisation du site 10–16 s, crédits 16–26 s. Apparitions de la frise à 0 / 1,3 / 2,6 / 3,9 s, dernier fondu terminé à 4,35 s puis maintien jusqu’à 10 s. Les écrans du site et des crédits suivent la frise. Aucun son n’est ajouté.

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

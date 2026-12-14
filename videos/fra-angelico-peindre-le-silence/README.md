# Fra Angelico — Peindre le silence

Travail limité à ce dossier, depuis `FJP6/regarder-art`, branche `main`. Aucun site, ancienne capsule ou compte social modifié.

Deux capsules artistiques FR/EN, 65 secondes, 1080 × 1920, 30 fps, H.264, yuv420p, MP4 faststart et AAC stéréo. L’intro œil et l’écran final sont réservés à l’auteur et ne sont pas inclus. La frise constitue un fichier séparé.

## Validation requise

Les aperçus fixes de la frise sont dans `apercus/Frise-FR.png` et `apercus/Frise-EN.png`, avec leurs versions téléphone 324 et 360 px. Ils montrent l’état final complet, avec un axe strictement proportionnel de 1445 à 1495. Noms 43 px, dates 31 px, commentaires 36 px ; tous les rectangles sont mesurés dans `controles/frise-rectangles-*.json`, marge minimale 8 px.

**Les deux MP4 de frise ne sont pas rendus.** Le brief exige leur validation explicite par Jérôme avant le rendu définitif. Animation prévue : durée 10 secondes, apparitions à 0 / 1,3 / 2,6 / 3,9 secondes, maintien de l’état final pendant 6,1 secondes. Aucune approbation n’est déduite de celle du sujet artistique. Les deux provenances de frise indiquées comme incomplètes dans CREDITS.md sont à compléter avant livraison finale.

**Exception de cadrage à présenter à Jérôme** : de 53 à 57 secondes, dézoom continu vers l’œuvre entière ; de 57 à 65 secondes, œuvre entière sur fond neutre discret. Aucun étirement ni remplissage généré. Les détails occupent le plein écran auparavant. Le cadrage des arcades a été élargi et abaissé par rapport aux coordonnées indicatives afin que les mains restent au-dessus des légendes fixes.

## Sources et contrôles

- `sources/render.py` : montage autonome à partir des actifs conservés dans le même dossier ; Pillow et FFmpeg requis. `python sources/render.py --previews` crée les contrôles ; `--render` crée uniquement les deux capsules artistiques.
- `sources/montage.json`, `Plan chronometre FR.csv`, `Plan chronometre EN.csv`, `Textes FR.srt`, `Textes EN.srt` : texte, temps et cadrages.
- `controles/planche-FR.jpg`, `controles/planche-EN.jpg` : chaque unité de texte affichée. Les phrases longues sont scindées en unités successives de deux lignes au maximum, sans réduire la police, avec au moins 2,5 s par unité.
- `controles/FR/` et `controles/EN/` : toutes les unités à pleine résolution, 324 × 576 et 360 × 640. Ancre fixe (475,1210), décalage multiligne de 12 px identique à la Calomnie ; boîte complète, ombre comprise, dans (100,1190)–(850,1430). Aucun guide incrusté dans les MP4.
- `CREDITS.md`, `LEGENDES.md`, sources des licences et empreintes des fichiers : crédits et droits documentés.

Les capsules créées sont des fichiers préparés pour import Movavi. La compatibilité du conteneur et des codecs est contrôlée par FFprobe ; aucun test dans l’application propriétaire Movavi n’est revendiqué.

Sur demande explicite de Jérôme, ce dossier est déposé dès maintenant sur `main` avec les deux capsules artistiques, leurs sources, les crédits et les aperçus. Ce dépôt intermédiaire ne vaut pas validation des frises : leurs deux MP4 restent à rendre après accord explicite et contrôle de l’ensemble. Aucun compte social n’a été utilisé et aucune publication n’a été programmée.

# Giotto — Le baiser qui change tout / The kiss that changes everything

Production de Regarder l’Art, limitée à ce dossier. Récits français et anglais conservés mot pour mot (seuls les retours à la ligne changent).

## Capsules

- `Capsule artistique FR.mp4` et `Capsule artistique EN.mp4` : 90 secondes, 1080 × 1920, 30 i/s, H.264, YUV420p, MP4 avec faststart, sans audio. Importables dans Movavi.
- `Vignette-FR.jpg`, `Vignette-EN.jpg` : 1080 × 1920.
- Aucun œil d’introduction ni écran de fin personnel. Aucune voix off, image IA, animation de personnage, reconstitution, saturation ajoutée ou étirement.
- Photographie intérieure, puis un fondu croisé de 5 à 7 s. À la demande de Jérôme, ajout de *Joachim chez les bergers* entre 20 et 30 s, puis du *Songe de Joachim* entre 33 et 39,3 s. Entrées et sorties en fondus croisés de 2 s ; retour à la Rencontre avant la promesse de la fille. Les trajectoires de caméra et les changements de texte sont indépendants. Interpolation quintique C2, coordonnées à précision flottante.
- Révision de caméra selon les annotations : rapprochement sur les femmes vers 31 s ; zoom sur les visages de 44 à 66 s ; dézoom continu de 66 à 85 s. Les vitesses et accélérations se raccordent sans rupture. Les textes, fondus et vignettes ne changent pas.
- Respirations principales : 4,4–6,5 s ; 46–50 s ; 86–90 s. Image parfaitement immobile de 85 à 90 s.
- Dans le format vertical, la composition est découverte par parcours successifs. Le plan le plus large reste un cadrage partiel : afficher simultanément toute cette fresque presque carrée exigerait des marges ou un autre format.

## Frises : aperçus en attente de validation

La dernière consigne remplace les trois œuvres publiées et Giotto par **quatre fresques de Giotto sur Joachim et Anne**, avec **une seule remontée continue vers le passé**. À la demande de Jérôme, les images ont été recherchées sur Wikimedia Commons : Joachim chassé du Temple, Joachim chez les bergers, l’Annonce à Anne et la Rencontre à la Porte dorée. Les quatre fresques appartiennent au même cycle vers 1303–1305 : ne pas leur attribuer quatre dates de création fictives.

Modèle demandé : **Arcimboldo V2, axe vertical à gauche**, d’après `videos/reg-art-explorateurs/01-arcimboldo/V2/Frise-V2-FR.mp4`. Reprise du cadrage plein écran, de la grande date en bas à gauche, de la hiérarchie artiste/titre et de la typographie à empattements. L’habillage vert est remplacé par le bleu nuit #132E44 ; doré #FFD183, bleu clair #C2D8ED et blanc chaud. Les couleurs des reproductions ne sont pas corrigées ; des voiles diffus assurent la lecture des informations.

Structure de 20 secondes : 0–2,5 s « Nous sommes ici » / « You are here », sans année actuelle ; 2,5–4,5 s remontée unique vers 1305 avec curseur doré fixe et axe gradué mobile ; quatre reproductions successives en plein écran à partir de 3,5 s, fondus de 1,5 s à 7 / 9,5 / 12 s ; 15–17 s crédits photographiques ; 17–20 s regarder-art.fr et signature. Le repère 1305 reste commun aux quatre scènes. Sans musique.
Les aperçus FR et EN avec les quatre images devront être présentés pour validation explicite avant les exports définitifs. Aucun fichier de frise provisoire ne porte un nom d’export définitif.

## Reproduction

Depuis la racine du dépôt :

```sh
python videos/giotto-porte-doree/sources/render.py --render
python videos/giotto-porte-doree/sources/verify.py
```

Dépendances : Python, Pillow et FFmpeg/libx264. Sans `--render`, le script régénère les vignettes, les planches de sécurité, le découpage CSV et les preuves de position des textes. Les sources iconographiques et la police du dépôt sont archivées ici.

Consulter `CREDITS.md`, `MUSIQUE.md`, `PUBLICATIONS.md`, `DECOUPAGE.csv` et `CONTROLE-QUALITE.md`. Les aperçus sont disponibles dans `apercus/Frise-apercu-FR.mp4` et `apercus/Frise-apercu-EN.mp4`. Les exports définitifs attendent la validation explicite des deux aperçus. Aucune publication sociale effectuée.

## Reproduire les aperçus de frise

Les quatre images et leurs crédits sont renseignés dans `sources/frise.json`. Pour régénérer les aperçus :

```sh
python videos/giotto-porte-doree/sources/frise.py --preview
```

Le script produit deux aperçus de 20 secondes en 540 × 960 dans `apercus/`. Après validation explicite de ces deux aperçus par Jérôme, utiliser `--final` pour exporter les deux MP4 1080 × 1920. Ne pas traiter la présente proposition de structure comme une validation des aperçus. Les quatre images apparaissent successivement au même repère 1305, sans quatre remontées historiques distinctes. Les titres changent au milieu des fondus photographiques.

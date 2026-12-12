# Contrôle des zones de sécurité — FR / EN

Correction des deux capsules de 100 secondes à partir du commit `afcafae7b438276bce7f03a4a6254470b9106182`.

## Textes sur l’œuvre

La zone précédente Y=1020–1280 était trop haute sur la capture TikTok fournie. Le bloc a été descendu de 170 pixels pour se placer au-dessus du nom du compte, sans rejoindre la légende de l’application.

Les douze phrases de chaque langue utilisent la même position fixe : ancre **X=475, Y=1210**. Chaque bloc, y compris les pixels de son ombre diffuse, reste entièrement dans **X=100–850, Y=1190–1430**. La police reste **Caveat Bold**. Les mots et les minutages restent identiques ; seuls les retours à la ligne et la taille sont adaptés à la largeur disponible.

Le voile sombre accompagne les textes : plateau Y=1190–1430, transitions diffuses de Y=1070 à 1550. La mesure de luminosité est effectuée dans la nouvelle zone des mots. Les apparitions et disparitions gardent leur durée de 0,35 seconde.

- [Mesures des douze phrases françaises](mesures-fr.json).
- [Mesures des douze phrases anglaises](mesures-en.json).
- [Contrôle visuel des phrases françaises, décodées du MP4](phrases-fr.jpg).
- [Contrôle visuel des phrases anglaises, décodées du MP4](phrases-en.jpg).

Les rectangles verts sont des repères de contrôle ajoutés aux planches uniquement. Ils ne figurent pas dans les vidéos livrées.

## Aperçus à taille téléphone

- [Français, panneaux de 324 × 576 pixels](telephone-fr.jpg).
- [English, panels of 324 × 576 pixels](telephone-en.jpg).

Ces aperçus proviennent des MP4 finaux et servent à vérifier la lisibilité à petite taille, en plus des mesures numériques.

## Frise et crédits

Avec l’autorisation de l’auteur, les éléments exposés aux interfaces ont été remontés et recentrés. Les textes tiennent dans **X=100–850, Y=280–1370**, zone de prudence commune aux écrans finaux. Les œuvres, artistes, dates, commentaires, crédits, couleurs et durées sont conservés. Les noms passent à 43 px, les commentaires à 38 px et les dates à 31 px. Les quatre blocs sont espacés indépendamment des dates, avec des traits de rappel. L’espacement des repères chronologiques reste proportionnel à 13 pixels par année. Tous les rectangles de texte sont contrôlés deux à deux, avec une marge de 8 px, afin de rejeter toute superposition.

- [Frise française décodée du MP4](frise-fr.jpg).
- [Frise anglaise décodée du MP4](frise-en.jpg).
- [Crédits français décodés du MP4](credits-fr.jpg).
- [Crédits anglais décodés du MP4](credits-en.jpg).

Les mesures des écrans finaux figurent également dans les deux fichiers JSON.

## Éléments préservés et vérifications

Les coordonnées de caméra et leur interpolation sont identiques aux sources d’origine. Les textes, leurs horaires, la durée de 100 secondes, l’entrée de frise à 87 secondes et l’entrée des crédits à 94 secondes sont conservés. Le rendu bilingue utilise les mêmes images de caméra pour les deux langues. Les pistes audio existantes sont copiées directement, sans réencodage.

Le [bilan technique](verification.json) contient les durées, le nombre d’images, les empreintes des flux audio et les résultats des contrôles de limites. Les deux fichiers sont décodés intégralement pour détecter les erreurs de lecture.

La vérification porte sur les zones demandées et ces gabarits de prudence. Les interfaces réelles peuvent varier selon l’application, l’appareil, la légende et les options d’affichage ; aucune publication de test n’a été effectuée dans les comptes sociaux.

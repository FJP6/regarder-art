# Contrôle des zones de sécurité — FR / EN

Contrôle des deux capsules de 100 secondes après abaissement complémentaire des blocs de deux lignes à partir du commit `72c97fb7f218de40114b171cb45d896171be0f64`. Le cadrage élargi du roi et la frise précédente sont conservés.

## Textes sur l’œuvre

Les blocs utilisent deux positions fixes : **X=475, Y=1210 pour une ligne**, et **X=475, Y=1222 pour deux lignes**. Les blocs de deux lignes et leur voile sont descendus de 12 pixels ; les blocs d’une ligne, la police, les tailles et les retours à la ligne restent identiques. Chaque bloc, y compris les pixels de son ombre diffuse, reste entièrement dans **X=100–850, Y=1190–1430**. La police reste **Caveat Bold**. Les mots et les minutages restent identiques ; seuls les retours à la ligne et la taille sont adaptés à la largeur disponible.

Le voile sombre accompagne les textes : plateau Y=1190–1430, transitions diffuses de Y=1070 à 1550 pour une ligne ; l’ensemble du voile est décalé de 12 pixels vers le bas pour deux lignes. La mesure de luminosité est effectuée dans la nouvelle zone des mots. Les apparitions et disparitions gardent leur durée de 0,35 seconde.

- [Mesures des douze phrases françaises](mesures-fr.json).
- [Mesures des douze phrases anglaises](mesures-en.json).
- [Contrôle visuel des phrases françaises, décodées du MP4](phrases-fr.jpg).
- [Contrôle visuel des phrases anglaises, décodées du MP4](phrases-en.jpg).

Les rectangles verts sont des repères de contrôle ajoutés aux planches uniquement. Ils ne figurent pas dans les vidéos livrées.

## Ouverture élargie

Les vues à 0, 3, 7 et 13 secondes permettent de vérifier le visage du roi, ses oreilles et la continuité du recul : [FR](ouverture-fr.jpg), [EN](ouverture-en.jpg). Ces images sont décodées des nouveaux MP4.

<<<<<<< Updated upstream
## Gabarit TikTok de la capture fournie

Les aperçus verticaux [FR](position-tiktok-fr.jpg) et [EN](position-tiktok-en.jpg) montrent la phrase de la capture. Les planches [FR](telephone-fr.jpg) et [EN](telephone-en.jpg) montrent les douze phrases dans un gabarit d’interface approximatif fondé sur la capture fournie. Le nom du compte commence vers Y=1445 ; le bloc de texte reste au-dessus. La colonne de boutons à droite est également matérialisée. Ces vues ne sont pas des publications de test dans TikTok.
=======
>>>>>>> Stashed changes
## Frise et crédits

Avec l’autorisation de l’auteur, les éléments exposés aux interfaces ont été remontés et recentrés. Les textes tiennent dans **X=100–850, Y=280–1470**, zone de prudence commune aux écrans finaux. Les œuvres, artistes, dates, commentaires, crédits, couleurs et durées sont conservés. Les noms, dates et commentaires de la frise conservent leurs tailles d’origine ; l’espacement chronologique reste proportionnel à 16 pixels par année.

- [Frise française décodée du MP4](frise-fr.jpg).
- [Frise anglaise décodée du MP4](frise-en.jpg).
- [Crédits français décodés du MP4](credits-fr.jpg).
- [Crédits anglais décodés du MP4](credits-en.jpg).

Les mesures des écrans finaux figurent également dans les deux fichiers JSON.

## Éléments préservés et vérifications

Le plan initial sur le roi est élargi à la demande de l’auteur : hauteur de champ de 720 puis 780 pixels source, au lieu de 300 puis 330. Les centres, les horaires et l’interpolation sont conservés. Dès 14 secondes, toutes les coordonnées de caméra sont identiques à la version précédente. Les textes, leurs horaires, la durée de 100 secondes, l’entrée de frise à 87 secondes et l’entrée des crédits à 94 secondes sont conservés. Le rendu bilingue utilise les mêmes images de caméra pour les deux langues. Les pistes audio existantes sont copiées directement, sans réencodage.

Le [bilan technique](verification.json) contient les durées, le nombre d’images, les empreintes des flux audio et les résultats des contrôles de limites. Les deux fichiers sont décodés intégralement pour détecter les erreurs de lecture.

La vérification porte sur les zones demandées et ces gabarits de prudence. Les interfaces réelles peuvent varier selon l’application, l’appareil, la légende et les options d’affichage ; aucune publication de test n’a été effectuée dans les comptes sociaux.

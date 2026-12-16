# Contrôle qualité — 16 décembre 2026

- Deux capsules de **90,000 secondes**, deux frises de **20,000 secondes**, 1080 × 1920, 30 fps, H.264 / yuv420p. Aucun flux audio. Décodage intégral des quatre MP4 et des deux aperçus sans erreur. JPEG 1080 × 1920.
- Aperçus FR/EN validés explicitement par Jérôme dans la conversation ; preuve dans VALIDATION-FRISE.txt. Exports définitifs réalisés ensuite.
- Révision 2 : lectures Chrome simultanées, à vitesse 1 de 0 à 90 secondes, au format 324 × 576, sans saut temporel. Départ 17:55:50.804 UTC ; fins FR 17:57:20.823 et EN 17:57:20.824 UTC. Observations visuelles ponctuelles complétées par les images extraites du MP4 ; aucune prétention à une perception continue des 2700 images.
- Inspections des compositions, textes et détails à pleine résolution et sur échantillons 360 × 640 / 324 × 576. Les douze motifs figurent dans l’atlas ; tiare, tour et visages des nuées contrôlés. Textes volontairement répartis en blocs successifs pour conserver la lisibilité.
- Source Raphaël identique au JPEG Google Arts & Culture / Wikimedia Commons (SHA-1 vérifié). Aucun contenu généré, aucune déformation ni transformation chromatique. Caméra indépendante des changements de texte ; parcours PCHIP : échelle constante jusqu’à 65 s, unique élargissement final, composition fixe à partir de 78 s ; aucun retour en gros plan sur les putti.
- Caveat Bold de 60 à 76 pixels. Zone fixe X=100–850, Y=1190–1430 ; ancre de référence (475,1210), décalage multiligne 12 px. Deux lignes au maximum, boîtes incluant l’ombre dans la zone, écart d’au moins 8 px entre boîtes de lignes.
- Frise : bornes X=100–850, Y=280–1370. Contrôle des intersections de textes sur les **600 images de chaque langue**, aucune collision à moins de 8 px. Curseur à (237,754), vérifié sur les 600 images décodées par langue : fluctuation du centroïde inférieure à 1 px, due à la compression ; géométrie source strictement fixe. Échelle 12 px/an, avec repères indicatifs 1445, 1470, 1495, 1512,5.
- Quatre œuvres en ordre historique, trois publications sociales antérieures confirmées via Metricool. Crédits sous les reproductions, écran final court et crédits complets séparés. regarder-art.fr visible en fin de frise.
- Musique non fournie : exports silencieux, intentions conservées ; contrôle avec musique non applicable. Aucune licence musicale revendiquée.
- Aucun guide ni interface simulée dans les MP4. Simulations uniquement dans controle/Marges-FR.jpg et EN.jpg. Les aperçus 540 × 960 sont dans apercus/ ; seuls quatre MP4 définitifs sont à la racine.
- Aucune publication ou programmation sociale. Seul videos/raphael-madone-sixtine/ ajouté au dépôt.

Preuves automatiques : controle/verification-technique.json, texte-rectangles.json, intersections-frise.json, curseur-fixe.json, lecture-normale.json.

Révision : contrôles de trajectoire dans controle/revision/parcours-verifie.json ; plans actuels dans controle/revision/. Aucun nom de ville dans les textes de la capsule. Frises et vignettes identiques aux fichiers validés (comparaison binaire avec le commit précédent).

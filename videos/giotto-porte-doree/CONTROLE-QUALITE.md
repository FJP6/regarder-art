# Contrôle qualité — état de livraison

## Contrôles effectués

- Deux langues : textes validés repris sans réécriture, deux lignes au maximum, Caveat Bold du dépôt.
- Rectangles calculés de chaque texte, ombre comprise, dans X 100–850 / Y 1190–1430. Ancrage X 475 / Y 1210. Voir `controle/texte-rectangles.json` et les deux planches `apercus/Zones-securite-*.jpg`. Les rectangles dorés ne sont présents que sur ces planches de contrôle.
- Inspection visuelle des planches FR et EN : les textes restent sous les visages et la main d’Anne. Ces planches couvrent le parcours, la séparation, le baiser et la conclusion.
- Recadrages sans étirement, sans correction de saturation, sans ajout de bordure. Le décor peint de la fresque n’est pas reconstitué.
- Trajectoires calculées à 30 i/s : interpolation quintique C2, accélération et vitesse nulles aux raccords des longues trajectoires ; positions non arrondies. Aucun changement de trajectoire déclenché par un texte.
- Fondu intérieur/fresque entre 5 et 7 s, sans passage au noir. La première phrase introduisant Joachim et Anne apparaît après la disparition complète de la vue intérieure à 7 s, à l’exception de son fondu d’apparition débutant à 6,5 s lorsque la fresque est déjà prépondérante.
- Pause sans texte après l’annonce, à 46–50 s ; texte final effacé à 86 s ; plan parfaitement immobile à 85–90 s.
- Licences vérifiées : EXIF du fichier du dépôt, métadonnées Commons de la prise de vue exacte et de l’intérieur ; sources et divergences consignées dans `CREDITS.md`.
- Aucun audio : la continuité musicale ne s’applique pas à ces fichiers silencieux. Prompt fourni séparément.
- `sources/verify.py` vérifie les paramètres MP4 et décode intégralement chaque capsule ; résultat machine dans `controle/verification-technique.json` après le rendu.

- Première version, avant ajout des fresques : inspection vidéo sans texte puis FR et EN : images à 0, 10, 20, 30, 40, 50, 60, 70 et 80 s ; contrôles complémentaires à 82, 84, 86 et 88 s dans les deux langues, et à 4,5 / 5,5 / 6,5 s sur le fondu FR. Les paramètres rapportés par l’outil concordent avec FFprobe. Voir `controle/inspection-video.json`.

## Limites à garder explicites

Le visionnage intégral des deux capsules et du contrôle sans texte, à vitesse normale sur un lecteur, **n’a pas été effectué**. L’inspection visuelle par images échantillonnées et la vérification des courbes ne remplacent pas ce visionnage. La fluidité perçue et le rythme émotionnel restent à confirmer en lecture continue avant publication.

La lisibilité a été contrôlée sur des vues réduites de type téléphone et par mesures de texte ; aucun essai sur un téléphone physique ni sur les interfaces actives d’Instagram, Facebook, TikTok, Pinterest ou YouTube Shorts n’a été réalisé. Les interfaces peuvent varier. Les zones de référence demandées sont respectées, sans garantie universelle sur chaque interface.

L’importation dans Movavi n’a pas été testée directement ; le format H.264/YUV420p en MP4 est choisi pour sa compatibilité.

Les quatre images de frise ont été trouvées sur Commons et les aperçus FR/EN sont produits. Une remontée unique, curseur fixe de la V2 (144,892,5 dans les coordonnées 1080 × 1920), graduations historiques proportionnelles, repère 1305 commun aux quatre scènes. Les deux aperçus complets doivent être validés explicitement avant tout rendu définitif. Les deux MP4 définitifs de frise ne sont pas encore exportés.


## Aperçus de frise — ajout Wikimedia Commons

- Sélection visuelle des quatre reproductions authentiques et vérification des mentions de licence par API Commons ; détail dans CREDITS.md.
- Première version des deux MP4 inspectée par images à 0 / 2,5 / 5 / 7,5 / 10 / 12,5 / 15 / 17,5 s. Une correction retire les étiquettes des siècles après l’arrivée et ajoute « Giotto · un même cycle » pour ne pas associer les quatre scènes à des siècles différents. Après l’arrivée, seul le repère 1305 est nommé.
- Les planches FR et EN réunissent l’ouverture, les quatre fresques, les crédits et la promotion du site. Ni musique ni voix off.
- Ces fichiers sont des aperçus 540 × 960 à 30 i/s. Les exports définitifs 1080 × 1920 attendent la validation explicite demandée dans le brief de Jérôme (§9).
- Pas de visionnage intégral à vitesse normale sur lecteur : inspection échantillonnée et décodage intégral, avec cette limite maintenue.


## Révision — exil et Songe de Joachim dans les capsules

Les passages 20–30 s (exil) et 33–39,3 s (songe) ont été ajoutés dans les deux langues. Le contrôle sans texte encodé a été inspecté à 18, 22, 26, 30, 34, 38, 42 et 46 s, puis les capsules FR/EN à 20, 24, 28, 32, 36, 40 et 44 s. Ces vues confirment les scènes distinctes, les fondus, le retour au couple et l’annonce de la fille.

Le contrôle des mains a conduit à découper « Joachim se retire / auprès des bergers » et « Joachim withdraws / to live among shepherds » en deux unités courtes successives sur une ligne, sans changer les mots. La seconde unité anglaise utilise Caveat Bold 66 px pour dégager aussi la main de Joachim à gauche. Les planches de sécurité et le découpage CSV ont été actualisés. La caméra ne change pas avec ce nouveau découpage.

Le film garde 90 secondes ; pause après la promesse de 46 à 50 s. Les mots des deux récits sont comparés à leurs fichiers validés après normalisation des seuls espaces et retours à la ligne. Les mouvements des inserts utilisent des boîtes de recadrage proportionnelles à coordonnées flottantes et une interpolation quintique ; leurs entrées et sorties sont des fondus croisés de deux secondes. Aucun mouvement de personnage.

Le visionnage intégral à vitesse normale sur lecteur reste non effectué. Les inspections par images, même réparties dans le passage révisé, ne le remplacent pas. Les essais sur téléphone physique et dans Movavi restent également non effectués.

Après le dernier encodage, contrôle complémentaire à 26 et 28 s dans les deux langues : les unités sur une ligne dégagent les mains. Les métadonnées des deux fichiers définitifs concordent : 90 s, 1080 × 1920, 30 i/s, sans audio.


## Révision 3 — annotations de caméra

- Rapprochement vers les femmes autour de 31 s ; zoom vers les deux visages de 44 à 66 s ; dézoom continu de 66 à 85 s ; plan fixe de 85 à 90 s.
- Raccords de position, vitesse et accélération par interpolation quintique Hermite. Les fenêtres des inserts, les textes et leurs horaires sont comparés à la version précédente : aucune modification. Les vignettes sont identiques.
- Contrôle sans texte des nouveaux cadrages à 31, 66, 84 et 88 s. Contrôle avec textes FR/EN à 60, 65, 84 et 88 s. L’extraction distante FR à 31–32 s a échoué ; l’image a été extraite et inspectée localement avec FFmpeg. Après recalage vertical du zoom sur les femmes pour dégager leurs mains, les images finales FR et EN à 31 s ont été à nouveau extraites et inspectées localement.
- Le préfixe de 25 secondes est conservé par copie du flux ; comparaison des empreintes des 750 images décodées avec la version précédente, dans les deux langues. Voir `controle/preservation-camera.json`.
- Les deux fichiers finaux se décodent intégralement : 90 secondes, 2700 images, 1080 × 1920, H.264, YUV420p, 30 i/s, sans audio. Les séquences du baiser et du final sont conservées à l’identique lors du dernier recalage du plan des femmes.
- Les limites déjà indiquées restent valables : aucun visionnage intégral à vitesse normale sur lecteur, aucun essai sur téléphone physique ni dans Movavi.


## Révision 4 — aperçus Arcimboldo V2 bleu nuit

- Modèle vérifié sur les images de la frise Arcimboldo V2 : axe à gauche, fresques plein écran, date en grand en bas à gauche, artiste et titre au-dessous. Palette de l’habillage remplacée par le bleu nuit demandé.
- Planches FR/EN inspectées à 1 / 5,7 / 8,8 / 11,3 / 14 / 18,5 s. Les visages et les mains restent au-dessus de la grande date. Les reproductions conservent leurs proportions et leurs couleurs sources.
- Une seule remontée de 2,5 à 4,5 s ; curseur fixe pendant ce déplacement ; repère commun 1305, sans inventer quatre dates. Fondus photographiques de 1,5 s, sans passage au noir.
- Aperçus techniques : 540 × 960, 30 i/s, 20 s, 600 images, H.264/YUV420p, sans audio. Résultats du décodage complet : `controle/verification-frises-apercus.json`.
- Les planches et les images extraites des vidéos ont été inspectées ; pas de visionnage intégral à vitesse normale sur lecteur. Aucun essai physique sur téléphone ou dans Movavi.
- Validation explicite des deux nouveaux aperçus encore nécessaire avant les exports définitifs 1080 × 1920, conformément au brief §9.

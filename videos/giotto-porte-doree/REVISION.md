# Révision — deux fresques dans le récit principal

Jérôme a demandé davantage de présence narrative : Joachim auprès des bergers pendant l’exil, puis l’ange du Songe de Joachim pendant la nouvelle de la naissance de Marie.

La capsule conserve ses 90 secondes, ses récits FR/EN mot pour mot, sa typographie et ses respirations. Elle intègre désormais deux passages authentiques :

- 20–30 s : *Joachim chez les bergers* ; déplacement latéral modéré et rapprochement de 1,5 % sur un seul trajet. Fondus d’entrée 20–22 s et de sortie 28–30 s.
- 30–33 s : retour à la Rencontre, du côté d’Anne et des femmes qui l’accompagnent. Aucune assimilation à une Annonciation.
- 33–39,3 s : *Le Songe de Joachim* ; ange et Joachim dans un même cadrage, mouvement limité à 1 % de la largeur source et 1,5 % de la hauteur. Fondus d’entrée 33–35 s et de sortie 37,3–39,3 s.
- À partir de 39,3 s : retour au couple à la Porte dorée ; « Ils auront une fille » / « They will have a daughter » de 43,2 à 46 s, puis quatre secondes sans texte.
- Le baiser reste dans une longue séquence continue. Fin immobile de 85 à 90 s, sans texte de 86 à 90 s.

Les inserts ne déclenchent pas de zoom à chaque phrase. Aucun personnage n’est animé. Les mouvements et les fondus utilisent la même interpolation quintique douce. Les sources et licences figurent dans CREDITS.md et les réponses Commons archivées.

Pour reproduire la version révisée complète : `python videos/giotto-porte-doree/sources/render.py --render`. Le montage livré a été recalculé entre 18 et 49 s puis assemblé avec les portions précédentes en H.264, sans audio. Les limites du contrôle visuel restent consignées dans CONTROLE-QUALITE.md.

Les aperçus des frises ne changent pas avec cette révision et attendent toujours leur validation explicite avant les exports définitifs.


# Révision 3 — annotations de caméra

Seules les trajectoires demandées sur la planche de contrôle changent : rapprochement vers les femmes autour de la cinquième image (31 s), début du zoom vers le baiser à la neuvième image (44 s), puis dézoom pour le final signalé vers 84 s. Le zoom atteint les visages à 66 s, puis le dézoom se poursuit jusqu’à 85 s. Le plan reste parfaitement fixe jusqu’à 90 s.

Les raccords à 28 et 44 s conservent aussi la vitesse et l’accélération de la trajectoire précédente, grâce à une interpolation quintique Hermite. Aucun saut d’échelle ni changement de texte n’amorce un mouvement supplémentaire. Les visages et la main d’Anne restent au-dessus de la zone de texte.

Les légendes, leurs horaires, les photographies, les couleurs, les quatre fondus des inserts, les vignettes et la durée sont conservés. Les caméras des bergers et du songe ne changent pas. Les annotations sont archivées dans `sources/camera-annotations.json`.


# Révision 4 — frise Arcimboldo V2 en bleu nuit

Jérôme a explicitement choisi la V2 avec l’axe vertical à gauche. Les aperçus FR et EN remplacent la grille de quatre reproductions par quatre vues plein écran successives ; la grande date 1305, l’artiste, le titre en italique et l’apport reprennent la hiérarchie du modèle Arcimboldo V2. Le fond et les voiles d’habillage deviennent bleu nuit #132E44.

La frise garde une seule remontée vers le passé, quatre fresques authentiques du même cycle et vingt secondes, crédits et promotion compris. Les images se relaient en fondus de 1,5 seconde. Aucune année actuelle n’est imprimée. Aucun son. Les capsules et leurs sources ne changent pas. Les exports définitifs de frise restent bloqués tant que Jérôme n’a pas explicitement validé les nouveaux aperçus FR/EN.

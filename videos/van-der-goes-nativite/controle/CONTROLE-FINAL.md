# Contrôle final — Hugo van der Goes

## Exports

Quatre MP4 uniquement, à la racine du dossier. Les deux capsules comportent chacune 3 750 images (125 s), les frises 600 images (20 s). Contrôle de décodage et comptage exhaustif par ffprobe : H.264, yuv420p, 1080 × 1920, 30 i/s, une piste vidéo et aucune piste audio. Empreintes et tailles dans `exports-verifies.json`. Les fichiers sont préparés pour Movavi ; aucun essai d’import dans Movavi n’est déclaré.

## Lecture et image

Les 28 écrans de chacune des deux langues ont été inspectés sur les planches `Lecture-FR-*` et `Lecture-EN-*`, chaque vue étant réduite à 360 × 640. Les captures des neuf motifs et de la conclusion sont aussi fournies en 1080 × 1920. Deux lignes maximum, Caveat Bold blanc, ombre diffuse et voile local. Toutes les phrases gardent leurs mots ; les retours à la ligne sont adaptés. Ancre fixe (475,1210), boîtes complètes avec ombre dans X100–850 et Y1190–1430.

Relecture des fichiers encodés par l’outil d’analyse vidéo sur la fenêtre complète 0–125 s : échantillonnage FR toutes les 5 s, EN et contrôle sans textes toutes les 10 s, complété par les planches de chaque écran et les captures pleine résolution. Cette méthode est une inspection visuelle par échantillonnage temporel, distincte du décodage exhaustif de toutes les images. Les deux langues partagent exactement le même trajet sans textes ; un seul fichier de contrôle muet sans textes suffit donc à vérifier ce trajet commun.

La chaussure de Joseph, le lys rouge, l’iris blanc, le récipient transparent et le blé sont effectivement visibles avant ou pendant leurs commentaires. À leurs points de contrôle, les motifs se situent au-dessus du bloc de sous-titres. Le retour final montre l’enfant puis le panneau central entier. Aucune exploration des volets, aucun personnage déformé ou animé, aucun changement de reproduction dans le film. Aucun écran personnel ni œil d’introduction.

## Mouvement et frise

Une seule caméra parcourt la reproduction ; aucune transition de diaporama. Les positions et vitesses de la trajectoire sont continues, vérifiées sur 3 751 instants et de part et d’autre de chaque clé. Rapport d’échelle identique sur les deux axes. Voir `camera.json` et `continuite-camera.json`.

Frise identique au modèle soumis et validé, en pleine résolution : fond #132E44, doré #FFD183, bleu clair #C2D8ED, Caveat Bold. Centre du curseur constant (235,755). Projection historique affine, quatre pixels par année ; arrêts et intervalles correctement étiquetés. Aucune année actuelle. Mention explicite de Regards croisés / Art in Dialogue et URL du dossier Nativité de 14 à 17 s ; crédits de 17 à 20 s. Les boîtes de dates 1612–1614 et 1645–1648 ne chevauchent pas les dates voisines de la règle.

## Sources et limites

Les quatre reproductions sont identiques aux sources du dépôt (SHA-256 vérifiés), sans génération d’image ni retouche des personnages. Les couleurs proviennent des images du dossier ; le fichier vidéo déclare BT.709. La reproduction de Van der Goes est native 1800 × 1507 : l’annonce dans le paysage reste moins fine que les grands personnages. Le recul final et certains déplacements laissent voir un fond neutre sans cadre pour préserver le panneau et dégager les textes.

Nuances documentaires des Offices signalées avant rendu et conservées dans `documents/VALIDATION.md`. Le scénario validé est inchangé. Liens FR et EN du dossier recontrôlés, réponse HTTP 200. Masques sociaux gris neutre ; interfaces indicatives, pouvant varier selon l’application.

Vignettes : deux JPEG 1080 × 1920. Aucune publication ou programmation sur les réseaux sociaux. Seul `videos/van-der-goes-nativite/` est modifié.

# Audit et historique — 13 décembre 2026

Référence de départ : FJP6/regarder-art, main, `e9c0a379d39c2119a39167bdf9aaf9f621733686`. Aucun dossier Donatello vidéo antérieur trouvé dans l’arbre. Aucune instruction AGENTS.md présente dans cet arbre.

## Identification

La fiche `Donatello.html`, `recit-festin-herode.html` et l’image `assets/images/donatello-festin-herode.jpg` concernent le **marbre de Lille**, photographie Velvet, CC BY-SA 4.0. Ce n’est pas le bronze commandé ici. Les copies `Lille_PdBA_donatello_festin_herode.jpg` n’ont pas été utilisées. Aucune de ces pages n’a été modifiée. La présente fiche documente donc une autre œuvre, conservée à Sienne.

Donatello, *Le Festin d’Hérode*, vers 1423–1427, bronze doré, environ 60 × 60 cm, panneau des fonts baptismaux du baptistère San Giovanni de Sienne. La photographie de MatthiasKabel, prise en 2011, représente le bronze original, non le moulage du V&A. Source et licence récupérées via l’API officielle Wikimedia (`sources/imageinfo.json`).

Le V&A, notice O127973 du moulage des fonts, confirme que l’original est en marbre et bronze doré, à Sienne, et attribue le *Feast of Herod* à Donatello : https://collections.vam.ac.uk/item/O127973/font-jacopo-della-quercia/ (HTTP 200). Notice intégrale : `sources/vam-object.json`. Attention : sa datation 1416–1434 concerne l’ensemble des fonts ; elle ne permet pas à elle seule de dater le panneau 1423–1427. Cette fourchette, donnée par la commande, est recoupée par la notice encyclopédique conservée dans `sources/wiki.html`, sans prétendre qu’elle provient de la notice V&A.

Les routes actuelles du site de l’Opera del Duomo renvoient HTTP 200 mais ne fournissent pas, dans le texte récupéré, de notice exploitable du relief. Elles ne sont pas utilisées comme preuve des dates. Le lien d’article V&A essayé a renvoyé 404 ; remplacé dans la livraison par la notice de collection vérifiée. Smarthistory et la page HTML Commons ont renvoyé 403 ; l’API Commons et le téléchargement direct de l’image ont fonctionné. Ces restrictions ne bloquent pas le rendu.

## Vérification iconographique et formulation

À gauche au premier plan, le serviteur agenouillé porte le plat contenant la tête ; Hérode est derrière lui, à gauche, avec les paumes levées et le buste en retrait. À droite, les convives se regroupent, se détournent ou portent les mains au visage. Les figures du fond apparaissent dans les ouvertures ; les lignes architecturales et le sol construit en perspective créent la profondeur.

« Le relief y est presque imperceptible » s’applique aux plans lointains : les volumes du premier plan sont nettement plus saillants. Le texte fourni est conservé ; le plan montre les arcades et les figures éloignées, puis compare les épaisseurs. Aucun chiffre d’épaisseur non mesuré, aucune identification incertaine d’un convive, aucune ligne de perspective inventée.

## Historique des capsules et choix de frise

- Frise provisoire expressément donnée dans la commande : Lippi 1465, Antonello 1475, Michel-Ange 1511 ; ajout de Donatello 1427 en doré.
- `videos/calomnie-botticelli/README.md` affirme « capsule publiée — confirmation de l’auteur le 12 décembre 2026 ». La commande actuelle dit explicitement « publication non confirmée ». Cette instruction actuelle prévaut : Botticelli exclu de la frise. Aucun statut existant n’a été modifié.
- Uccello, README : réalisé le 10 décembre 2026 ; publication sociale explicitement non confirmée. Exclu.
- Printemps de Botticelli : MP4 présent ; sa présence ne confirme aucune publication. Exclu.
- Chapelle Sixtine / origine du monde : deux exports de 80 s et README présents, pas de confirmation de publication dans ce document. Aucun ajout à la frise sur cette seule base.
- Les dates de publication de Lippi, Antonello et Michel-Ange ne sont pas attestées par les fichiers vidéo retrouvés. Ils restent la sélection provisoire autorisée par la commande, sans invention de dates de publication.
- Aucun réseau social n’a été interrogé ni publié. Historique fondé sur l’arbre Git et les README consultés.

## Images de la frise et droits

Crédits exacts dans PUBLICATION-FR-EN.md. Les trois reproductions sont reprises du dépôt : `assets/images/lippi/madonna.jpg`, `images/antonello-de-messine/antonello-annonciation.jpg`, `images/chapelle-sixtine/creation-adam.jpg`. Vérification visuelle et métadonnées des fichiers Commons associés dans `sources/frise-imageinfo.json`. Commonists est crédité pour Lippi sous CC BY-SA 4.0 ; les deux peintures restantes sont des reproductions du domaine public. La licence du bronze est CC BY-SA 3.0. Les adaptations capsule sont proposées sous CC BY-SA 3.0, les frises combinées sous CC BY-SA 4.0. Attribution complète à conserver avec toute diffusion.

La notice des Offices est accessible (HTTP 200) : https://www.uffizi.it/en/artworks/lippi-madonna-and-child-with-two-angels . Les trois notices Commons sont vérifiées par leur API (métadonnées et licences), sans prétendre avoir chargé leur page HTML lorsqu’elle est bloquée.

## Technique

Police Caveat copiée depuis la source imposée ; SHA-256 `0bdb6b660482d31531b3945849fba5916b3ef8695da7024a9e6b9ee3c4157988`. Instance Bold activée explicitement. Référence de mise en page consultée : `videos/calomnie-botticelli/sources/fr/render.py`. Une ombre dépassait initialement de 3 px à droite : largeur de texte resserrée avant le rendu final. Captions et ombres entièrement dans X100–850 Y1190–1430. Ancre fixe X475 Y1210. Espacement minimum 8 px contrôlé entre les textes des blocs de frise. Aucun élément de marque en forme d’œil, aucun écran final.

Musique : aucune, car aucune piste avec droits de synchronisation multiplateformes vérifiés n’a été sélectionnée. Signature dans les publications : « Apprendre à voir, oser regarder. » / “Learn to see, dare to look.”

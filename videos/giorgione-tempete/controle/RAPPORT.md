# Contrôle qualité — phase 2, aperçus

**Statut : prêt pour revue des maquettes, validation humaine et arbitrages éditoriaux en attente.** Aucun des quatre MP4 finaux n’a été exporté. Ce rapport ne vaut pas contrôle technique final.

## Réussites vérifiées

- Deux JPEG 1080 × 1920, véritable Bebas Neue, ivoire #FFF8EA. Licence officielle conservée. Lecture examinée à 324 × 576.
- Sept écrans de frise par langue, PNG 1080 × 1920 ; planches réduites à 360 × 640 par écran. Caveat réellement réglé sur Bold.
- Ligne temporelle continue de Y = 0 à 1919, soit 1920 pixels. Continuité contrôlée sur 200 états, transitions et promotion comprises. Repère fixe Y = 330.
- Échelle constante 8 px/an : Giotto–Piero = 1348 px, Léonard–Giorgione = 32 px. Aucun espacement égal artificiel.
- Quatre œuvres authentiques, une à la fois, dimensions préservées. Diptyque présenté entier. Images sources, empreintes SHA-256, statut PD-Art affiché sur Commons et licences des polices documentés.
- Promotion explicite de la nouvelle fiche en FR et EN. Deux pages publiques HTTP 200 vérifiées et liens directs intégrés aux brouillons de publication.
- Textes FR et EN inchangés, deux lignes maximum par écran. Ancrage X = 475, Y = 1210, largeur 750 px. Le découpage JSON fournit cadrages et paramètres sur la reproduction réellement téléchargée.
- Durées estimées après affinage des coupures : FR **99,20 s**, EN **93,00 s**, avec 2,5 s de respiration après la question centrale et 2,5 s finales sans texte. Débit de lecture maximal retenu : 17 caractères/s et 2,7 mots/s, hors 0,6 s de fondus. Validation du rythme réel à refaire au montage final.
- Marges et quatre simulations d’interfaces distinctes conservées. Les rectangles de textes essentiels ont un écart minimal de 8 px. Les masques sont indicatifs : les interfaces des plateformes varient.
- GIF de démonstration vérifié avec ffprobe : 360 × 640, durée **20,000 s**, un seul flux GIF, aucun flux audio.
- Aucun contenu extérieur à `videos/giorgione-tempete/` modifié.

Le détail des assertions et leurs résultats se trouve dans `qa-previews.json`.

## Anomalies détectées et corrections

1. Les chemins Calomnie et Genèse donnés en référence n’existent pas dans le checkout 2518415013284a32c642a2203ae290926a4d9fa0. Référence Arcimboldo V2 examinée ; polices du dépôt contrôlées. Les consignes de cette mission priment sur l’ancien modèle.
2. La première couverture répétait une partie du ciel dans son fond. Fond remplacé par un flou très diffus de la reproduction et raccords adoucis ; aucun détail ajouté ni généré.
3. La dernière ligne pédagogique EN descendait dans la zone indicative TikTok. Bloc remonté à Y = 1370 et taille 48 px, contrôle des marges relancé avec seuil inférieur Y = 1500.
4. Le premier calcul de lecture FR donnait 103,97 s. Fondus ramenés de 0,4 à 0,3 s et coupures sémantiques améliorées, sans augmenter le débit de lecture ni supprimer de texte. Cible obtenue : 99,20 s.
5. Première recherche Commons de Giotto en échec. Fichier correct retrouvé et récupéré : scène no 20, avec notice PD-Art. La reproduction WGA d’essai n’est pas utilisée.

## Questions ouvertes avant production définitive

- Validation explicite par Jérôme des vignettes, frises, marges et démonstration animée : **non reçue**.
- Dates de Piero et Giorgione : divergences entre le brief et les notices, détaillées dans `credits/VERIFICATION-HISTORIQUE.md`. Aucune date modifiée dans les maquettes.
- Wind : correction du prénom et surtout vérification primaire de la formulation sur les colonnes encore à établir. La source pédagogique consultée rattache la Force à l’homme. Ne pas modifier le scénario sans Jérôme.
- Les crédits complets sont conservés dans le dossier et les publications ; les crédits condensés de la frise doivent aussi être approuvés à vitesse réelle. Chaque œuvre dispose de trois secondes dans le brief, dont une partie de fondu : la lecture reste une décision humaine à confirmer.

## Contrôles finaux à effectuer après accord

Encodage H.264, yuv420p, 1080 × 1920, 30 fps ; durées des quatre MP4 ; silence total des frises ; absence de bandes noires, de déformation et de texte coupé sur tous les plans ; observation intégrale des mouvements et des fondus ; ffprobe de chaque fichier final. Ces vérifications restent **non exécutées** faute d’exports finaux, conformément à la phase de validation obligatoire.

Le prompt Suno est livré comme texte. Aucun morceau n’est intégré et aucune publication sociale n’est programmée. La livraison GitHub finale et son hash attendent la phase 4.

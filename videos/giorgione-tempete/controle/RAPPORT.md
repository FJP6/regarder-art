# Rapport final — Giorgione, La Tempête

Les quatre MP4 et les deux JPEG sont produits. Validation explicite des aperçus : réponse « oui » de Jérôme dans cette conversation, enregistrée dans `validation.json` avec référence au commit de préparation.

## Contrôles techniques sur les fichiers réellement encodés

**35 assertions réussies, aucune assertion en échec.** Résultats détaillés dans `qa-final.json` ; métadonnées ffprobe intégrales dans `ffprobe-final.json`. Tous les fichiers sont décodés entièrement pendant le contrôle.

- 1080 × 1920, 30 fps, H.264, yuv420p, MP4 avec faststart.
- Capsules : FR 99,20 s ; EN 93,00 s. Texte intégral, deux lignes au maximum, Caveat Bold, fondus de 0,3 s, centre X = 475 et haut Y = 1210.
- Frises : FR et EN 20,00 s, aucun flux audio. Le trait de l’axe est vérifié sur les 1920 pixels et sur chacune des 600 images décodées par langue, y compris les transitions et la promotion.
- Le repère reste fixe, les graduations se déplacent proportionnellement à 8 px/an. Les dates ne sont pas espacées également. Les images et leur aspect sont préservés.
- Les rectangles des textes narratifs sont vérifiés dans la zone X = 100–850, Y = 1190–1430. Les contrôles de marges, chevauchements et intervalle de 8 px des frises ont été exécutés à la préparation.
- Contrôle de décodage de toutes les images et détection de bandes noires. Planches extraites des MP4 dans `controle/Encode-*.jpg`, examinées en complément des vues pleine résolution et des simulations distinctes des quatre interfaces.
- Tous les fichiers restent sous la limite GitHub de 100 Mio. Tailles et empreintes exactes dans `livraison.json`.

## Contrôle artistique et corrections

Les quatre images sources sont des reproductions authentiques documentées, sans génération ni déformation. Le diptyque de Piero reste entier. Les couvertures validées sont conservées et utilisent la véritable Bebas Neue ; Caveat est réglée explicitement sur Bold pour les autres textes. Les licences OFL et les crédits PD-Art sont conservés.

Le montage utilise une trajectoire de caméra continue, des courbes quintiques et des passages immobiles. Les personnages restent immobiles ; aucun effet de météo, de parallaxe ou d’éclair n’est ajouté. Le paysage est révélé après les interrogations et les deux hypothèses iconographiques. Une pause sans texte de 2,5 s suit « Et au centre ? » ; les 2,5 dernières secondes sont également sans texte.

Une bordure noire ponctuelle a été repérée pendant le contrôle d’un premier rendu de travail, à une position intermédiaire de caméra. Le cadrage est désormais contraint à l’intérieur de l’image à chaque image interpolée, puis les exports ont été refaits. Les contrôles portent sur ces exports corrigés. Les dépassements de quelques pixels dus aux débords des glyphes de Caveat ont aussi été corrigés : la taille est ajustée de 1 à 3 pixels sur les seuls écrans concernés, après mesure des rectangles réels ; les textes restent inchangés. Les raccords des couvertures et la marge TikTok EN avaient déjà été corrigés à la préparation.

## Audio et limites explicites

Les capsules sont des vidéos textuelles sans voix off et sans musique intégrée. Aucun morceau aux droits non vérifiés n’est inclus. Le prompt Suno est livré comme texte et Jérôme peut ajouter sa propre musique. Les frises restent entièrement silencieuses.

Les datations retenues dans les aperçus approuvés restent celles du brief. Les variantes institutionnelles et la réserve sur les colonnes chez Wind restent exposées dans `credits/VERIFICATION-HISTORIQUE.md`. Le prénom Edgar et la référence bibliographique de 1969 sont confirmés ; l’ouvrage original n’a pas été consulté. Cette limite n’est pas présentée comme une vérification scientifique complète.

Les liens directs FR et EN de la fiche Giorgione ont été vérifiés (HTTP 200 et contenu d’artiste), puis intégrés aux textes de publication. Les interfaces sociales sont simulées avec des masques indicatifs ; leur affichage peut varier selon appareil et version.

Aucune publication sociale. Aucune modification hors `videos/giorgione-tempete/`. Sources, polices, licences, scénarios, paramètres de caméra, scripts de rendu et de contrôle sont conservés pour la reproduction.

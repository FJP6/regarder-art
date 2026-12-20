# Archive — contrôle initial des aperçus FR et EN

Ce contrôle précède la validation de Jérôme et le rendu définitif. Voir CONTROLE-FINAL.md et exports-verifies.json pour la livraison.

- Deux WebM VP9 : 540 × 960, 30 i/s, 20,000 s, une seule piste vidéo, aucun son (ffprobe).
- Décodage intégral des deux fichiers par ffmpeg sans erreur.
- Captures pleine résolution 1080 × 1920 et planches à 360 × 640 inspectées dans les deux langues.
- Toutes les images du rendu passent les assertions de marges typographiques ; mesures jointes dans typographie-frise.json.
- Curseur centré en (235,755), indépendant du temps. Même centre pendant l’ouverture.
- Distances : 4 pixels par année ; arrêts 1478, 1530 et milieux des intervalles 1612–1614 et 1645–1648. Les étiquettes montrent les intervalles réels, sans présenter les milieux comme dates exactes.
- Les quatre fichiers de reproduction sont identiques aux originaux (SHA-256 joint).
- Aucun MP4 définitif créé. Git status : seul le nouveau dossier est ajouté, aucun fichier existant modifié.

Ce contrôle concerne les aperçus de frise. Aucun visionnage de capsule artistique n’est déclaré : les films restent à produire. La validation de Jérôme et les arbitrages documentaires sont encore requis.

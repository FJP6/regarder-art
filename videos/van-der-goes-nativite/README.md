# Hugo van der Goes — La Nativité

**Frise corrigée selon le modèle Arcimboldo V2 à la demande de Jérôme.** Capsule artistique : 125 s par langue. Frise chronologique : 20 s par langue. Quatre MP4 verticaux H.264, 1080 × 1920, 30 i/s, yuv420p, sans piste audio.

Les aperçus et leurs sources sont déposés sur GitHub avec l’autorisation de Jérôme. La séquence 14–17 s renvoie à « Regards croisés — La Nativité » / « Art in Dialogue — The Nativity » avec l’URL directe du dossier dans chaque langue.

* `apercus/` : animations WebM muettes de travail FR/EN et planches JPEG.
* `controle/` : images de référence pleine résolution, simulation d’interfaces et mesures typographiques.
* `reproductions/` : les quatre reproductions du dossier Nativité, inchangées.
* `sources/frise.py` : moteur des frises MP4 FR/EN, plein écran et axe vertical intégral.
* `documents/` : vérification iconographique, provenance, textes de publication et point de validation.

Exécution : `python sources/frise.py` (Pillow, NumPy et ffmpeg/libx264). La version corrigée de 20 s reprend les quatre œuvres et les écrans de dossier/crédits d’origine, avec reproductions authentiques recadrées sans déformation en plein écran, grandes dates à empattements, échelle proportionnelle continue du haut au bas et fond bleu d'origine. Les planches et aperçus JPEG/WebM sont actualisés ; les captures PNG et simulations de la première version dans `controle/` restent des archives de validation.

Les consignes spécifiques de Noël pour la capsule (Caveat) et pour la frise (bleu, ouverture de 2 s, quatre œuvres et 20 s maximum) prévalent ici sur la demande type générale de vidéos/AGENTS.md. Aucun générique avec l’œil ni écran personnel de fin.


## Livrables définitifs

- Capsule artistique FR.mp4 et Capsule artistique EN.mp4
- Frise chronologique FR.mp4 et Frise chronologique EN.mp4
- Vignette-FR.jpg et Vignette-EN.jpg : JPEG 1080 × 1920
- Documents bilingues, plans chronométrés et crédits dans `documents/`
- Planches avec et sans textes et simulations sociales dans `controle/`

Rendu : `python -B sources/film.py` ; contrôle technique : `python -B sources/verifier.py`. Dépendances : Pillow et ffmpeg/libx264. Les exports sont sans musique pour l’ajout de la composition de Jérôme dans Movavi. Intention : mystère, émerveillement, révélation lumineuse. Le fichier de contrôle sans textes est écrit hors du dépôt, sous `/workspace/van-der-goes-sans-textes.mov`, afin de conserver exactement quatre MP4 de livraison.

La caméra suit une unique trajectoire Hermite, indépendante des changements de texte. Seule la reproduction du panneau central est utilisée, sans altération des personnages. À la fin, le recul laisse apparaître l’ensemble du panneau sur fond neutre sans cadre. La définition native de la reproduction du dépôt (1800 × 1507) limite la finesse de l’annonce aux bergers dans le lointain ; aucune précision artificielle n’a été inventée.

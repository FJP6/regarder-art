# Le Festin d’Hérode — Donatello

Livraison FR/EN : deux capsules de 65 secondes et deux frises autonomes de 7 secondes. 1080 × 1920, 30 fps constants, H.264 High niveau 4.1, yuv420p, MP4 faststart. Sans piste sonore, sans œil, sans écran final. Aucun envoi sur les réseaux sociaux.

- `festin-herode-donatello-fr-65s.mp4` / `festin-herode-donatello-en-65s.mp4`
- `frise-fr-7s.mp4` / `frise-en-7s.mp4`
- Textes et crédits : [PUBLICATION-FR-EN.md](PUBLICATION-FR-EN.md)
- Audit, sources et historique : [AUDIT.md](AUDIT.md)
- Plans exacts : [PLANS.md](PLANS.md), [plans-textes.json](plans-textes.json)
- Contrôles : `controle/`, dont les captures pleine résolution et mobiles ; `controle/ffprobe.json`.

Rendu reproductible : Python 3, Pillow (polices variables), FFmpeg avec libx264. Depuis ce dossier : `python3 sources/render.py` ; contrôle seul : `python3 sources/render.py --proofs` ; validation des exports : `python3 sources/verify.py`. Les commandes FFmpeg exactes sont dans les deux scripts. Aucun téléchargement au rendu. La police est une copie octet pour octet de `assets/fonts/caveat.ttf`, instance Bold, comme dans `videos/calomnie-botticelli/sources/fr/render.py` consulté. Cette version conserve l’ancre demandée à Y1210 pour toutes les phrases, sans l’ancien décalage multiligne de 12 px.

Caméra affine à échelle uniforme, interpolation quintique (vitesse et accélération nulles aux repères), aucune modification des couleurs ou des figures. Les marges unies des vues larges permettent de conserver l’œuvre entière. Voile diffus local adapté à la luminance, texte blanc. Les phrases longues de 14–22 et 58–65 s sont scindées en affichages successifs ; deux lignes maximum.

Les quatre livraisons sont des fichiers séparés : les frises ne prolongent pas les capsules de 65 s. La signature demandée figure dans les textes de publication, sans ajout d’écran final.

Compatibilité Movavi fondée sur le format H.264/MP4 standard ; l’import dans une installation Movavi n’est pas testable dans cet environnement.

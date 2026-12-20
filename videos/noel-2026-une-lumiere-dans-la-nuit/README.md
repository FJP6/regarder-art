# Une lumière dans la nuit · A Light in the Night

Pour Movavi, choisir la frise de 15 secondes et la capsule de deux minutes dans la même langue. Les quatre fichiers sont muets. L’œil et la musique restent à ajouter au montage.

| Temps | Regard |
|---|---|
| 0–29 s | Le Corrège. De la vue d’ensemble à la main levée devant les yeux, puis retour à Marie et à l’enfant. |
| 29–63 s | Le Greco. Fondu entre les nouveau-nés, ascension des mains vers les anges, retour au tableau entier. |
| 63–99 s | La Tour. De la bougie cachée aux visages, puis au nouveau-né. |
| 99–120 s | Trois enfants en fondu, retour au silence et vœux de Noël. |

Les 21 intervalles du [plan bilingue](plan.tsv) comprennent les fondus de texte. Les plages sombres autour des vues générales préservent les proportions. La frise condense le modèle Explorateurs V2 en trois secondes d’ouverture et quatre secondes par œuvre. Les points des intervalles sont positionnés autour de leur milieu.

## Légendes proposées

**FR** — Une lumière dans la nuit. D’où vient la lumière qui éclaire ces visages ? Du Corrège à Georges de La Tour, en passant par Le Greco, suivons-la du regard. Regarder l’Art vous souhaite un merveilleux Noël.

**EN** — A Light in the Night. Where does the light on these faces come from? Follow its path through paintings by Correggio, El Greco and Georges de La Tour. Regarder l’Art wishes you a wonderful Christmas.

## Reproduction du montage

Depuis ce dossier dans le dépôt complet, utiliser Python 3 avec Pillow, NumPy et opencv-python-headless, FFmpeg avec libx264, ffprobe et les polices Debian fonts-urw-base35. Exécuter `bash export.sh` pour reconstruire les planches et les films, adapter si nécessaire le débit à la limite GitHub et contrôler les fichiers. Pour vérifier seuls les MP4, lancer `python verifier.py`. Le contrôle décode chaque flux et enregistre son empreinte dans verification.json.

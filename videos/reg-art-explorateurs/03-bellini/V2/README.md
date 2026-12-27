# Reg’Art Explorateurs · Mais où est donc le lapin ?

**Mercredi 30 décembre 2026 · Giovanni Bellini · Saint François dans le désert**

La vignette ouvre le jeu. François semble seul sur son rocher. Deux oreilles dans le pré nous mettent sur la piste de l’âne. Derrière lui, un berger accompagne un troupeau. Du bec du héron, le regard descend jusqu’au filet d’eau où se tient un oiseau à la gorge rousse. On revient au tableau entier pour inventer une cachette en famille.

| Langue | Film de 75 s | Frise de 46 s | Vignette | Récit | Planches de contrôle |
|---|---|---|---|---|---|
| Français | [MP4](Bellini-FR.mp4) | [MP4](Frise-FR.mp4) | [JPEG](Vignette-FR.jpg) | [Texte](Recit-FR.txt) | [Film](controle/Film-FR-324.jpg) · [Marges](controle/Marges-FR.jpg) |
| English | [MP4](Bellini-EN.mp4) | [MP4](Frise-EN.mp4) | [JPEG](Vignette-EN.jpg) | [Text](Recit-EN.txt) | [Film](controle/Film-EN-324.jpg) · [Margins](controle/Marges-EN.jpg) |

[Découpage chronométré](Decoupage.csv) · [Légendes et conseils](Publication.md) · [Crédits et reproductions](Credits.md)

## Le jeu

- Le tableau entier apparaît sans recadrage de 5,7 à 10,6 s et de 52,5 à 56,8 s. L’artiste et les questions sont inscrits en dehors de la peinture.
- Le texte laisse entre trois et quatre secondes pour observer l’âne, le troupeau et les oiseaux avant de les nommer.
- À 61,15 s seulement, la question « Alors, tu as trouvé le lapin ? » apparaît à l’écran. Dès 64,5 s, le regard peut suivre la main sans texte superposé. L’approche se termine sur le lapin, puis les deux angelots de Raphaël signent l’épisode.

## Montage

Les deux films sont silencieux, en 1080 × 1920, H.264, 30 images/s. Le récit est écrit en Caveat Bold. Les zones grisées de la simulation mobile représentent les commandes et les légendes repliées. Leur emplacement varie selon les applications.

Les fichiers se lancent depuis ce dossier avec Python 3, Pillow, FFmpeg et ffprobe. Les fichiers sources se trouvent dans [le dossier commun](../sources) et dans eau.jpg. Pour reproduire le détail de la source, placer la reproduction Google Art Project de 30 000 pixels indiquée dans les crédits sous le nom ../full.jpg, puis exécuter `python eau.py`. Cette étape est facultative.

1. Lancer `python film.py` pour les vignettes et les contrôles de cadrage.
2. Lancer `python film.py export` pour créer les deux MP4, puis `python controle.py` pour vérifier les fichiers encodés.
3. Lancer `python textes.py` pour les récits et le découpage. Les coordonnées se rapportent à la vue de 3 000 × 2 632 pixels.

## Frises validées

Les deux frises sont des vidéos indépendantes et silencieuses de 46 s chacune, en 1080 × 1920, H.264, 30 images/s. Le tableau est visible pendant huit secondes par étape, fondus inclus. Les deux cartons de crédits durent cinq secondes chacun.

[Découpage de la frise](Decoupage-Frise.csv) · [Plans FR](controle/Frise-FR-plans.jpg) · [Plans EN](controle/Frise-EN-plans.jpg) · [Marges FR](controle/Frise-FR-marges.jpg) · [Marges EN](controle/Frise-EN-marges.jpg)

Le repère initial ne porte aucune année. Les graduations défilent à gauche derrière un point doré fixe. Pour les fourchettes de dates, le point de passage est le milieu de l’intervalle. Entre Raphaël et Bening, le zoom de l’échelle augmente pour que les deux repères proches restent distincts. La dernière case des planches de contrôle rappelle la vignette du jeu et ne fait pas partie de la frise.

Pour refaire les rendus depuis V2, lancer `python animer_frise.py`, puis `python verifier_frise.py`. Le script utilise [les cartons validés](../frise.py), les reproductions du dossier commun et les polices Caveat Bold et Liberation Serif. La source indiquée au générique de la frise pour Bellini correspond à la reproduction du site. Le film utilise la reproduction Google Art Project.

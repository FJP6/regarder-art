# Reg’Art Explorateurs · Le lapin caché de Bellini

Épisode du mercredi 30 décembre 2026. De l’âne au héron, puis du geste de François jusqu’à l’œil d’un lapin, le film propose trois temps de recherche. Le dernier défi invite à dessiner une patte qui dépasse et à faire deviner son propriétaire.

## Diffusion

- [Film français](Bellini-FR.mp4) et [film anglais](Bellini-EN.mp4) · 75 s chacun, 1080 × 1920, H.264, 30 images/s. Versions silencieuses à lire à l’écran.
- [Vignette française](Vignette-FR.jpg) et [vignette anglaise](Vignette-EN.jpg), sans révéler le lapin.
- [Texte FR](Recit-FR.txt), [texte EN](Recit-EN.txt), [découpage](Decoupage.csv), [légendes et conseils](Publication.md), [crédits et sources](Credits.md).
- Frise indépendante en attente de validation de Jérôme. [Planche française](controle/Apercu-Frise-FR.jpg) et [planche anglaise](controle/Apercu-Frise-EN.jpg). Les vues sont des étapes fixes du défilement prévu. Bellini, Raphaël, Bening et Arcimboldo sont classés selon la création des œuvres. Les deux anges sont les guides de la série. Ces repères ne constituent pas une liste de publications.
- Le dossier de contrôle contient les relevés des textes, les planches des rendus et une simulation des marges. Les repères ne sont pas intégrés aux films.

## Montage

Les fichiers Python s’exécutent depuis ce dossier sous Python 3 avec Pillow, FFmpeg et ffprobe. Les graphismes emploient Caveat Bold fourni dans sources et Liberation Serif pour les dates des aperçus.

1. Les reproductions nécessaires sont déjà dans sources. Pour les reconstituer à partir de la grande reproduction Google Art Project de 30 000 pixels indiquée dans Credits.md, enregistrer cette dernière comme full.jpg puis exécuter `python details.py`. Cette opération facultative nécessite plusieurs Go de mémoire.
2. Exécuter `python film.py` pour contrôler les cadres, préparer les vignettes et les planches. Utiliser `python film.py export` pour les deux films, puis `python controle.py` pour contrôler les fichiers exportés.
3. Exécuter `python frise.py` pour recréer les planches de la frise. Aucun rendu définitif de la frise avant validation.
4. Le fichier recit.txt contient le minutage et les deux langues. Les barres obliques indiquent les retours à la ligne. `python textes.py` recrée les récits et le découpage.

Le tableau chronométré utilise les coordonnées de la vue générale de 3000 × 2632 px. Les fondus raccordent les recadrages plus détaillés de prairie.jpg et rochers.jpg. Les périodes sans texte permettent de chercher les animaux. Points de pause possibles à 18, 29 et 43 s. Révélation du lapin entre 46 et 53 s. Le générique des angelots apparaît à 69,6 s.

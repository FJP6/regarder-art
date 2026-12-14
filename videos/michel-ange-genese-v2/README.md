# Michel-Ange • La Genèse, du chaos à la vie

**Films avec frise intégrée • 2 min 20** — [Français](Capsule-complete-FR.mp4) · [English](Capsule-complete-EN.mp4)

Deux capsules de 100 s à 30 i/s, en français et anglais. Musique intégrée, sans générique personnel. Pour conserver le crédit obligatoire de Scott Buckley, reprendre les descriptions de [PUBLICATION.md](PUBLICATION.md). Consulter les [droits des images](credits.md) et le [montage sonore](MUSIQUE.md).

## Choix de réalisation

La première version du dépôt, `videos/chapelle-sixtine/origine-du-monde/`, dure 80 s. Elle passe du détail au compartiment entier, revient sur certaines figures et finit par un récapitulatif. Ici, chaque fresque suit une seule trajectoire. Les quatre fresques occupent la même fenêtre de 1080 × 1358 pixels, avec un fondu sous le texte. Le regard passe du Créateur au disque solaire puis à la figure de dos. Après les bras ouverts au centre de la troisième fresque, le mouvement repart du visage d’Adam pour suivre son bras. [Comparaison des cadrages](controle/Comparaison.jpg) à 43, 51, 60, 68, 74, 81 et 94 secondes, ancienne version en haut et nouvelle en bas. Les textes Caveat Bold suivent le modèle de la Calomnie, ancre 475 × 1210, décalage de 12 px sur deux lignes et ombre diffuse. Les changements de texte sont indépendants du déplacement.

Le [tableau de montage](montage.csv) donne les rectangles source en pixels avant arrondi. [plan.txt](plan.txt) détaille les sous-blocs en secondes, dans l’ordre début, fin, français, anglais. Une barre oblique indique un changement de ligne. Trois fondus de 2,4 s, interpolation cubique à vitesse nulle aux extrémités, calcul en coordonnées flottantes. Les deux bras restent fixes dès 89 s. Seuls changent les mots et le fondu vers le noir.

## Frise

Modèle fourni par l’auteur, Frise-FR.mp4 de Reg’Art Explorateurs, 18 secondes pour trois œuvres. La date active passe en doré, la barre avance en continu et le cadre se rapproche très légèrement de chaque œuvre. Le bleu #142f43 vient des sections home-dialogue et home-looking de index.html. Les positions horizontales utilisent les repères indicatifs 1425, 1445, 1495 et 1511. Les intervalles historiques sont précisés sous les titres. Quatre œuvres de 6 s chacune, 7 s pour le site puis 9 s de crédits. Les deux planches Apercu et les films de contrôle dans controle/ permettent de vérifier les langues et le rythme avant l’export.

## Reproduction locale

Depuis ce dossier, Python 3 avec Pillow 13, NumPy et FFmpeg incluant libx264, AAC et ffprobe. Les ressources sont locales. Les commandes remplacent les exports du même nom.

```sh
python3 -B film.py
bash mix.sh
python3 -B montage.py
python3 -B frise.py
python3 -B apercu.py
```

film.py produit les deux images animées sans son. mix.sh ajoute le même mix sans réencoder la vidéo. frise.py sans argument produit uniquement les planches. Pour générer les frises après validation et contrôler les films présents, exécuter ensuite ces commandes.

```sh
python3 -B frise.py --final
bash integrer.sh
python3 -B verifier.py
python3 -B controle.py
```

## Contrôles

Le répertoire controle/ contient les relevés ffprobe, les positions des textes avec ombre, les planches bilingues, les vues à 1080 × 1920 et les différences moyennes de luminance entre images consécutives dans la partie centrale des films réduits à 360 × 640. Les CSV des vidéos commencent à la différence entre les images 0 et 1. Les planches de contrôle des films sont extraites après encodage, avec des vignettes de 324 × 576. Les scripts vérifient les rectangles des textes et une séparation de 8 px. Les cartes changent toutes les six secondes. H.264 yuv420p et MP4 faststart sont prévus pour Movavi. Import dans Movavi et rendu sur les interfaces sociales réelles non testés.

## Livraison

Après validation des aperçus FR et EN avec Donatello et écran de crédits séparé, les deux frises ont été exportées à 30 i/s. Les liens suivants sont relatifs au dossier du dépôt.

| Langue | Film avec musique • 100 s | Frise muette • 40 s | Aperçu |
|---|---|---|---|
| Français | [Capsule](Capsule-artistique-FR.mp4) | [Frise](Frise-FR.mp4) | [Planche](Apercu-FR.jpg) |
| English | [Film](Capsule-artistique-EN.mp4) | [Timeline](Frise-EN.mp4) | [Contact sheet](Apercu-EN.jpg) |

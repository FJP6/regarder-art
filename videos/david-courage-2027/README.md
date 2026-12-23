# David — Le courage face au géant / Courage in the Face of a Giant

Production verticale 1080 × 1920, 30 images/s, H.264, yuv420p. Récit intégral FR et EN à l’écran, sans voix, sans musique. Le dernier choix de l’utilisateur remplace l’attente d’enregistrements. Les deux capsules durent 120 secondes, dont 1,5 seconde de respiration après les derniers mots. Aucun fichier du site en dehors de ce dossier n’est modifié.

## Cadrages — version immersion

Les vues de sculpture occupent tout le cadre : moins de socles et de salle, davantage de présence des figures. Le détail de la main du David de marbre est plus proche. La légende sur la tête de Goliath chez Donatello passe en haut pour dégager ce détail. La fresque conserve une brève vue d’ensemble, puis le rapprochement remplit progressivement le cadre autour de David et Goliath. Les rappels de la conclusion sont reliés par des fondus. Dans la frise, les photographies remplissent la hauteur et le déplacement vertical se fait dans leur cadrage, sans bande ajoutée en bas. Les figures, les têtes de Goliath et les attributs utiles au récit restent observables. Les scripts, les durées, les licences et la datation « vers 1470 » de Verrocchio sont conservés.

## Lecture et validation

- `david-capsule-fr.mp4` et `david-capsule-en.mp4` : montages du récit, avec textes intégraux.
- `apercus/david-frise-voeux-fr-apercu.mp4` et `apercus/david-frise-voeux-en-apercu.mp4` : aperçus soumis à validation explicite, **aucun export définitif de frise produit**. Chaque aperçu dure 25 s : chronologie de 0 à 16 s, lien et crédits de 16 à 20 s, vœux de 20 à 25 s.
- `vignette-fr.jpg` et `vignette-en.jpg` : vignettes verticales sur le regard de David.
- `controle/` : planches, captures des MP4 et mesures techniques.
- `scenario-fr.txt` et `scenario-en.txt` : scripts fournis, inchangés.
- `CREDITS.md` : photographes, licences et vérification des dates, avec les incertitudes signalées.

Les frises finales seront nommées `david-frise-voeux-fr.mp4` et `david-frise-voeux-en.mp4` uniquement après validation explicite des aperçus. Verrocchio est affiché « vers 1470 » / « c. 1470 », conformément à la correction demandée par l’utilisateur. Les sources et l’approximation vers 1440 pour Donatello sont documentées dans CREDITS.md.

## Minutage des deux langues

| Séquence | Début | Fin |
|---|---|---|
| 1 — Regard et récit biblique | 00:00,0 | 00:48,2 |
| 2 — Corps prêt à agir | 00:48,2 | 00:57,3 |
| 3 — Fresque : combat | 00:57,3 | 01:13,2 |
| 4 — Donatello : victoire | 01:13,2 | 01:32,7 |
| 5 — Verrocchio : assurance | 01:32,7 | 01:45,1 |
| 6 — Conclusion et respiration | 01:45,1 | 02:00,0 |

Les repères sont arrondis au dixième de seconde. Le découpage indicatif a été ajusté à la longueur des textes. Les deux versions partagent les mêmes changements d’œuvre. La répartition est proportionnelle au passage le plus long des deux langues, avec un temps minimal d’affichage, et conserve le récit entier. Les minutages ci-dessus sont ceux du montage, pas ceux d’une narration audio.

Zone des légendes : x ≈ 110–850, base y 1440 ; référence biblique y 220. Les marges évitent le bas et la colonne de boutons des interfaces sociales usuelles ; leurs variations par appareil justifient aussi un contrôle sur les comptes de diffusion. Les planches servent à vérifier le cadrage et la lisibilité avant publication. Aucun réseau social n’est programmé ni publié.

## Modifier / reproduire

Dépendances : Python 3, Pillow, numpy, ffmpeg avec libx264 et libass. Le moteur optimise les capsules dépassant 75 Mio par un encodage de diffusion plafonné à 5 Mbit/s, en conservant 1080 × 1920 et 30 images/s.

Depuis ce dossier :

```
python3 sources/render.py --proofs
python3 sources/render.py --capsules
python3 sources/render.py --frises-apercus
python3 sources/verify.py
```

Les originaux et leurs noms Commons sont dans `sources/download-manifest.json`. `sources/fetch_assets.py` permet de retélécharger les originaux manquants. Les mouvements, les durées, les légendes ASS et les données de frise sont conservés dans `sources/render.py`, `sources/plans.json`, `sources/fr.ass`, `sources/en.ass`. Le moteur ne comporte pas de commande d’export définitif de frise afin de préserver l’étape de validation. Les fichiers MP4 des capsules servent aussi d’aperçus de leur montage.

Référence de dépôt inspectée : `c472dfa0a7a7a10556d7f7d6fc8193cadb151d57`. Branche de production et aperçu personnel ; aucun déploiement du site, aucune publication sociale.

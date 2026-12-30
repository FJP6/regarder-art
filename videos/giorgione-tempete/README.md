# Giorgione — L’Énigme / The Enigma

Collection : Un tableau, plusieurs regards. **Phase 2 : aperçus soumis, pas de validation enregistrée.** Les quatre MP4 finaux ne sont pas encore rendus. La mission complète reste ouverte.

## Éléments à examiner

- [Vignette FR](vignettes/Giorgione-Vignette-FR.jpg) · [EN](vignettes/Giorgione-Vignette-EN.jpg), JPEG 1080 × 1920, véritable Bebas Neue.
- [Frise FR](apercus/Apercu-Frise-FR.jpg) · [EN](apercus/Apercu-Frise-EN.jpg). Les sept écrans sont aussi disponibles séparément en PNG 1080 × 1920.
- [Démonstration animée](apercus/Demonstration-echelle.gif), 20 secondes, GIF 360 × 640, sans audio. Ce n’est pas un export vidéo supplémentaire.
- Marges : `apercus/Marges-*.jpg`. Simulations distinctes Instagram, Facebook, TikTok, YouTube : `apercus/UI-*.jpg`. Masques indicatifs et prudents, pas une certification de toutes les interfaces futures.
- [Découpage FR](sources/fr/decoupage.json) · [EN](sources/en/decoupage.json), également en CSV. Timecodes à 30 fps, textes exacts, cadrages XYXY sur la source 3241 × 3624, mouvements, fondus et indications musicales.
- [Sources et licences](credits/SOURCES.md) · [Vérification historique et divergences](credits/VERIFICATION-HISTORIQUE.md).
- [Rapport de contrôle](controle/RAPPORT.md) · [Résultats automatiques](controle/qa-previews.json).
- Descriptions bilingues et prompt musical dans `publications/`.

## Validation requise par le brief

Jérôme doit valider explicitement les vignettes, les aperçus de frises, leurs marges et le fonctionnement de l’échelle avant le rendu définitif. `controle/validation.json` reste à `approved: false` ; le silence ne vaut jamais accord.

Deux dates sont à arbitrer : Piero (brief 1472–1475 / Offices 1473–1475) et Giorgione (brief 1506–1508 / proposition institutionnelle vers 1504). La formulation attribuée à Wind attend une vérification scientifique primaire, notamment le rôle des colonnes. Aucun changement de scénario n’a été effectué.

Les liens publics des fiches FR et EN sont vérifiés et insérés dans les brouillons de publication. Aucune page publique ni fiche artiste n’a été modifiée. Aucune publication sociale.

## Reproduction des aperçus

Python 3, Pillow 13.0.0, ffmpeg et ffprobe. Les polices et quatre reproductions se trouvent dans `sources/assets/`, avec les deux licences OFL. Aucun service génératif n’est utilisé. La police Caveat variable est explicitement réglée sur Bold.

```sh
python sources/document.py
python sources/render.py
python sources/check.py
```

Exécuter depuis ce dossier. Le rendu peut aussi être lancé depuis la racine du dépôt en préfixant les chemins. `document.py` conserve une validation déjà enregistrée. Tout accord doit mentionner la version précise des aperçus ; une modification ultérieure impose une nouvelle revue.

`acquire.py` et les scripts de recherche documentent les accès effectués. Certains essais ont échoué (404, recherche Commons occupée, texte scientifique non accessible). Les fichiers finaux utilisés et leurs empreintes sont énumérés dans `credits/inventaire.json`. Les réponses HTML/PDF de recherche restent locales et ignorées par Git ; aucune republication intégrale de textes tiers. Le montage des aperçus n’a besoin d’aucun accès réseau.

## Géométrie

Échelle X = 62 ; ligne Y = 0 à 1919 inclus, donc 1920 pixels. Repère doré fixe Y = 330. Rapport 8 pixels/an, graduations secondaires tous les 5 ans et principales tous les 25 ans. L’intervalle entre les dates médianes de Giotto et Piero mesure 1348 pixels ; celui entre Léonard et Giorgione, 32 pixels. Défilement à courbe douce ; axe ajouté après chaque fondu afin de rester ininterrompu. Les dates de comparaison sont des approximations, pas des années exactes démontrées.

Narration : blanc, Caveat Bold 64–70 px, deux lignes au maximum, centre X = 475, haut Y = 1210, largeur 750 px. Le découpage conserve la respiration centrale et un plan final sans texte. L’estimation de lecture inclut les fondus et doit être confirmée sur le montage final. Aucune voix ni musique n’est intégrée aux aperçus.

Les images de frise sont contenues sans recadrage dans leur zone et sans déformation ; le diptyque reste entier. Les couvertures préservent la composition principale, sur un fond flouté issu de la même reproduction authentique ; aucun élément pictural n’est inventé.

## Phase suivante, après validation

Produire uniquement `capsules/Giorgione-Tempete-FR.mp4`, `capsules/Giorgione-Tempete-EN.mp4`, `frises/Giorgione-Frise-FR.mp4` et `frises/Giorgione-Frise-EN.mp4`. Cible H.264, yuv420p, 1080 × 1920, 30 fps. Les frises restent entièrement silencieuses. Exécuter alors ffprobe, contrôler chaque image de transition et le rythme réel, mettre à jour le rapport puis effectuer la livraison finale GitHub avec son hash.

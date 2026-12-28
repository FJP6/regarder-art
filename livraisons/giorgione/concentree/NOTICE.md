# Disposition concentrée — option facultative de l’atelier artistes

Dans **Construire le parcours → Présentation d’œuvre → Disposition de cette œuvre**, choisir **Disposition concentrée · rubriques à déplier**.

- Les intertitres de **À regarder**, créés avec l’outil « Intertitre » ou avec `###`, deviennent automatiquement les titres de rubriques à ouvrir avec **+** et à refermer avec **−**.
- L’introduction précédant le premier intertitre reste visible.
- Une seule rubrique d’observation est ouverte à la fois, par œuvre.
- **À comprendre reste intégralement visible**, avec ses propres intertitres éventuels.
- Un texte court sans intertitre reste intégralement visible.
- Sur ordinateur, le tableau est aligné en haut et accompagne le défilement. Sur téléphone, le tableau précède les textes et les rubriques utilisent toute la largeur disponible.
- Les autres dispositions restent disponibles : les sélectionner réaffiche tous les textes normalement. Les autres œuvres conservent leur propre choix.

Le choix est enregistré dans le JSON, dans `sections[n].layout: "concentrated"`. Les œuvres restent de type `oeuvre`, avec les champs habituels. **Les textes sources FR/EN, la bibliothèque et les annotations ne sont pas réécrits**. Aucun bloc libre ne remplace une présentation d’œuvre.

La génération de l’aperçu et les exports HTML FR/EN partagent le même rendu. Les rubriques utilisent des éléments HTML `details`/`summary`, actionnables au clavier. Le signe +/− est visuel ; le titre nomme le contrôle. Le petit script exporté referme les autres rubriques de la même œuvre. Il n’introduit aucun appel réseau.

Le réglage est facultatif. Le JSON corrigé de Giorgione reste livré avec ses dispositions habituelles ; un exemple distinct active la disposition concentrée uniquement pour le Retable de Castelfranco et La Tempête. Il est donc possible de l’essayer, puis de choisir œuvre par œuvre. L’ancien atelier ne connaît pas cette option : utiliser le fichier HTML de l’atelier livré avec cette notice.

## Vérification

`tests/disposition-concentree.cjs` importe le JSON dans l’atelier, sélectionne l’option dans son interface et vérifie : six présentations natives, absence de modification des textes et repères, option limitée à l’œuvre choisie, ouverture au clavier, une seule rubrique ouverte, introduction et compréhension visibles, texte court sans intertitre, sauvegarde/rechargement, retour au rendu habituel, export FR/EN à 1440 et 390 px, zoom/cadrage en disposition concentrée, absence d’image manquante, de débordement horizontal et d’exception JavaScript.

Les résultats sont dans `verification.json` et les captures dans ce dossier. Le correctif de largeur nécessaire aux cadrages est limité à la nouvelle disposition : le comportement des anciennes dispositions n’est pas modifié.

Le format du JSON reste compatible avec 20.9.12 ; cette option ajoute une valeur de disposition sans supprimer les valeurs existantes. Elle ne s’active pas automatiquement à l’import d’une ancienne fiche.

L’archive téléchargeable contient l’atelier modifié, le JSON corrigé de Giorgione, un exemple et cette notice. **Les images sont à reprendre dans le dossier déjà téléchargé** : conserver `images/giorgione/`, ou les associer dans l’atelier par son sélecteur d’images. La branche de travail n’est pas fusionnée dans `main` et le site public n’est pas mis à jour.

# Compatibilité technique — fiche Giorgione

> **Correction de structure après relecture :** les six œuvres principales sont désormais des sections natives `oeuvre` (« Présentation d’œuvre »), avec les champs FR/EN et les annotations directement sur chaque section. Les textes et les images sont inchangés. Sur demande explicite, aucun correctif de l’atelier partagé n’est appliqué ; le défaut d’affichage des cadrages à l’export reste connu. Les mentions de blocs libres et de cadrages fonctionnels décrivent la première livraison et sont remplacées par cette note.
>
> **Téléchargement :** récupérer le fichier `artiste-giorgione-FR-EN.json` à la racine de ce dossier GitHub. Le ZIP et les exports HTML du premier envoi restent des archives de la version précédente ; remplacer le JSON du dossier extrait par le fichier corrigé. Les mêmes images peuvent être réutilisées.

## Référence et périmètre

Dépôt `FJP6/regarder-art`, branche `main`, commit de travail `eb7f2c90c77fb6791ea625ac98c8d5b5eb2a8c5a`. L’index `atelier/index.html` pointe vers `atelier/atelier-artistes-charte-2027.html`, dont la chaîne de migration aboutit à **20.9.12**. Le nom 2027 ne doit pas être confondu avec la version interne du JSON.

Références étudiées : `bramante.html`, `michel-ange.html`, `raphael.html`, leurs structures de rubriques et leurs usages des composants `site-art`, `rich209-*`, médaillons et zoom. Les fichiers JSON historiques de `_atelier` ont également servi à vérifier les conventions. Aucun de ces fichiers ni aucun composant partagé n’a été modifié.

Le JSON utilise les champs natifs `artist`, `library`, `sections`, `medallions`, `recognize`, `quiz`, `artistLinks`, `resources`, `appearance`, `publication`. Il contient 13 reproductions documentaires, 17 rubriques éditoriales et 3 médaillons. Les six œuvres principales sont six sections natives `libre` à blocs ; les quatre comparaisons sont `comparaison-detaillee`. Les trois compléments sont repliables.

## Choix de composant après contrôle d’export

Un essai avec le type `oeuvre` a reproduit une anomalie : le conteneur `.artwork-image`, en `inline-block`, se retrouve sans largeur intrinsèque lorsque le cadrage d’étape positionne l’image en absolu. Le cadre devient 0 × 0 px. Un simple contrôle de chargement des images n’aurait pas détecté ce défaut.

La livraison utilise donc le composant natif **bloc libre avec photographie liée**. Il prend déjà en charge `guidedSteps`, `traceImagePath` et `stepCrop`, et conserve une largeur de figure définie. Cela résout le problème par la structure de contenu autorisée, sans correctif du composant partagé. Les introductions sont placées après la reproduction complète et avant les blocs « À regarder » et « À comprendre ».

Les cadrages sont normalisés (`x`, `y`, `w`, `h` entre 0 et 1), avec le rapport réel du fichier optimisé et le chemin exact de l’image source. Les repères sont en pourcentage de la photographie complète. Aucun détail ne provient d’une reproduction différente. La Tempête commence entière ; aucun `initiallyVisible` n’est imposé. « Image seule » restaure l’œuvre complète. La Vénus n’utilise aucun tracé de correspondance géométrique inventée.

## Vérification exécutée

Le script `verifier-atelier.cjs` importe réellement le JSON par le champ de fichier de l’atelier, puis utilise ses fonctions natives de génération (`exportedPage`, `storyPage`). Les URLs de prévisualisation sont associées aux fichiers locaux pour simuler le dossier d’images fourni. Les pages HTML produites sont ensuite relues par Chromium via un serveur HTTP local temporaire.

`verification-technique.json` conserve le résultat détaillé. Les contrôles portent sur FR/EN et deux largeurs : 1440 et 390 px.

- Migration à 20.9.12 et ouverture du JSON : réussies.
- Traductions manquantes selon le compteur natif : 0.
- Validation native des blocs riches et repères : aucune erreur.
- Chargement des images après déclenchement du chargement différé : aucune image cassée.
- Débordement horizontal : aucun aux deux largeurs.
- Six cadrages de La Tempête : cadres de dimensions positives ; ratio et chemin enregistrés.
- Zoom avec repères : dialogue ouvert ; fermeture au clavier ; retour à l’image complète.
- Trois médaillons : pages générées FR/EN, réponses HTTP 200.
- Aucune exception JavaScript observée pendant ce parcours.

Des captures de contrôle sont disponibles dans `sources/`. Les vérifications n’équivalent pas à un audit complet d’accessibilité : focus, lecteur d’écran, contrastes de tous les contrôles hérités et tous les appareils restent à examiner. La traduction des dates et du vocabulaire technique dans les crédits nécessite une relecture humaine ; le compteur de l’atelier vérifie surtout la présence des champs.

L’export HTML natif est exercé et relu. Le flux complet de publication de l’atelier, sa connexion GitHub et le bouton ZIP de publication n’ont pas été lancés. L’archive de relecture est assemblée localement à partir des mêmes sorties HTML, du JSON et des images.

## Images et portrait

Reproductions JPEG optimisées, taille maximale 3000 px, sans modifier la colorimétrie intentionnellement. Sources originales et métadonnées conservées dans le workspace. Le PNG transparent du portrait provient d’un masque manuel sur l’image réelle, sans génération ni reconstitution. L’original rectangulaire est livré avec lui. Les droits de la photographie de Sailko restent CC BY-SA 3.0 ; les autres statuts sont consignés individuellement.

Les textes alternatifs des œuvres sont fournis FR/EN. Le composant du bandeau utilise le nom de l’artiste comme alternative du portrait ; sa légende traditionnelle est dans le bref repère visible. Les trois icônes de médaillon sont décoratives (`alt` vide), avec titres de liens explicites. Leurs fichiers réutilisent l’icône existante du dépôt.

## Écarts et validation future

Les limitations d’architecture et de direction artistique sont listées dans `INCERTITUDES-ET-INTEGRATION.md` : « En quelques mots » automatique, « À retenir » vide, fond vert par œuvre indisponible, comparaison à deux images dans un médaillon non prise en charge. Ces points empêchent d’annoncer une conformité intégrale au cahier des charges.

Les catalogues publics n’ont pas été modifiés. Le fichier d’associations proposé préserve les deux identifiants existants, distingue Giorgione et Titien et signale les nouvelles entrées. Le résultat de ces changements dans l’interface publique n’est pas encore vérifié.

La fiche est prête pour une **relecture modifiable dans l’atelier**, pas pour une publication automatique. Aucun push, aucune fusion, aucune publication et aucune modification de composant partagé.

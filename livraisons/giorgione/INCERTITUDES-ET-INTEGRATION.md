# Points à relire et intégration future

> **Correction de structure après relecture :** les six œuvres principales sont désormais des sections natives `oeuvre` (« Présentation d’œuvre »), avec les champs FR/EN et les annotations directement sur chaque section. Les textes et les images sont inchangés. Sur demande explicite, aucun correctif de l’atelier partagé n’est appliqué ; le défaut d’affichage des cadrages à l’export reste connu. Les mentions de blocs libres et de cadrages fonctionnels décrivent la première livraison et sont remplacées par cette note.
>
> **Téléchargement :** récupérer le fichier `artiste-giorgione-FR-EN.json` à la racine de ce dossier GitHub. Le ZIP et les exports HTML du premier envoi restent des archives de la version précédente ; remplacer le JSON du dossier extrait par le fichier corrigé. Les mêmes images peuvent être réutilisées.

Cette livraison est importable et modifiable ; elle ne vaut pas bon à publier.

1. Confirmer le dossier scientifique du Cupidon auprès des SKD (états, dates des interventions, provenance des examens). La date de 1843 reste expressément non validée.
2. Joindre l’édition et le passage exacts de Michiel sur l’achèvement des Trois Philosophes par Sebastiano et celui de la Vénus par Titien. Les formulations prudentes du cahier des charges sont conservées.
3. Vérifier les dimensions manquantes des trois illustrations complémentaires et les mesures des œuvres de comparaison sur leurs notices institutionnelles.
4. Consulter personnellement le dal Pozzolo, puis ajouter pages et édition. Aucun accès à l’ouvrage n’a été prétendu.
5. Si une radiographie doit être intégrée : obtenir son fichier et ses droits auprès de l’institution ; le lien documentaire fourni ne vaut pas autorisation de reproduction.
6. Faire relire le détourage manuel du portrait (PNG alpha) et les cadres des annotations. Aucune partie manquante de l’image n’a été reconstruite. Les rectangles sont des repères d’observation, pas des preuves géométriques. La composition triangulaire est expliquée par le texte ; aucun triangle arbitraire n’a été superposé à la Vénus.
7. Prévoir une comparaison Botticelli / Laura plus confortable dans le médaillon : le portrait de Botticelli et un lien de retour à Laura sont fournis, mais l’atelier n’exporte qu’une photographie principale par médaillon.
8. L’atelier ajoute « En quelques mots » avant les médaillons et « À retenir » après les crédits. Le premier ne contient qu’une identification brève et la légende du portrait ; aucun développement biographique n’y est placé. La seconde rubrique est vide. Leur suppression propre demande une évolution validée du composant partagé.
9. Le vert profond est enregistré comme couleur secondaire, l’ivoire comme fond, l’or et la terre cuite comme accents. Le fond vert limité à La Tempête et des transitions spécifiques ne sont pas pris en charge par le JSON actuel. Ne pas annoncer cette direction comme réalisée. Valider un réglage de fond par rubrique ou une feuille de style propre à Giorgione avant intégration.
10. Les catalogues publics ne sont pas modifiés. `integration-catalogues-proposee.json` contient les associations à intégrer après validation : préserver `work-160` (Laura) et `work-169` (Vénus), créer les autres entrées sans doublons. Le Concert a `artistIds: ["titien"]`. La cathédrale de Castelfranco n’existe pas comme entrée repérée dans le catalogue étudié : elle doit être ajoutée, pas remplacée par une église d’une autre ville.

Avant mise en ligne, faire l’intégration des catalogues FR/EN ensemble et exécuter les contrôles de filtres du dépôt, enrichis avec ces sept associations. Les sept relations proposées sont contrôlées dans le JSON d’intégration ; leur affichage réel dans les filtres publics n’est pas testé puisqu’elles n’y sont pas encore appliquées.

Ne pousser, publier ou fusionner qu’après validation explicite du responsable éditorial. Aucun composant partagé n’a été changé.

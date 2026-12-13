# Chambres de Raphaël · Rapport de validation V2

**Résultat du 13 décembre 2026 — import réussi en local.** Les contrôles portent sur le JSON et les ressources du dossier. Les réserves documentaires figurent dans anomalies.md. Aucun fichier du dépôt modifié, aucun commit, aucun déploiement.

## Reprendre le dossier

1. Sauvegarder la fiche en cours dans l’atelier. L’import remplace sa copie de travail locale.
2. Extraire photographies.zip dans un répertoire de travail. Conserver le chemin images/chambres-raphael/ et les noms des 25 fichiers. Le ZIP contient 23 JPEG et deux PNG, dont le plan original.
3. Dans Accueil, utiliser « Importer une fiche existante » et choisir chambres-raphael-V2.json. Le JSON ne contient aucun binaire.
4. Si les images ne sont pas trouvées automatiquement, sélectionner ensemble les 25 fichiers décompressés dans le champ Photographies de l’onglet « Publier sur GitHub ». Ce sélecteur local suffit. Aucune opération GitHub n’est nécessaire. Charger les images après le JSON car l’import réinitialise leur sélection.
5. Ouvrir l’aperçu en français et en anglais, activer les repères puis revenir à l’image entière. Les détails sont modifiables dans les blocs « Pour aller plus loin ». Enregistrer ensuite un nouvel export JSON pour conserver les retouches.

## Référence et méthode

[Atelier V6-2 dans le dossier atelier](https://github.com/FJP6/regarder-art/blob/c8394775e7f172f513ccb628e73059aa00d6414f/atelier/atelier-dossiers-chapelle-sixtine-reperes-V6-2.html). L’arbre main consulté ne contient qu’une version Sixtine dans ce dossier. Le contenu téléchargé correspond au blob Git 7d9500f64cefb0d937a9a4e82dc177af99033f1d. La référence du schéma est la fiche Sixtine intégrée, complétée par les fonctions d’import, de cadrage et de tracé. « V2 » désigne la révision éditoriale. La version interne reste 20.9.12.

| Contrôle | Constat |
|---|---|
| Comparaison structurelle | Mêmes clés racines et mêmes clés Œuvre et crédit que le modèle Sixtine. 24 identifiants distincts. Toutes les références résolues. |
| Lecture de la V1 | 39 sections conservées dans l’ordre. Identité, titres, textes, consignes, analyses et traductions d’origine comparés à la V1, sans réécriture. |
| Import Chromium | Copie locale inchangée de l’atelier, profil isolé. Confirmation « Fiche importée et sauvegardée ». 24 œuvres et 25 fichiers reconnus. |
| Langues | Relecture des textes et vérification des paires renseignées, y compris les légendes et les étapes. Compteur de traductions manquantes à zéro. Aucune erreur de validateRich209. |
| Export français | 41 occurrences, 25 fichiers distincts, 0 échec de décodage, 16 cadres de détail, 20 étapes activées sur 20, 40 formes. |
| Export anglais | Mêmes résultats. Chemins relatifs avec préfixe ../ pour les images. |
| ZIP | Test CRC réussi. Égalité entre références JSON et entrées du ZIP. Comparaison octet par octet après lecture de l’archive. |
| Iconographie | Contrôle visuel sur planches des reproductions et des 16 recadrages. Aucun filigrane apparent à cette échelle. Les 20 originaux des murs et voûtes mesurent de 3 820 à 4 001 px de large. |
| Sources | 24 fiches Commons, 24 originaux et 24 notices des Musées du Vatican consultés. Liens individuels et empreintes ci-dessous. |

Les essais ont utilisé les pages produites par exportedPage et les ressources communes du site copiées pour le test. Aucune procédure de publication lancée. Les réglages de publication de la V1 sont conservés. Les crédits sont activés sur les fiches. La création de lieux reste désactivée.

## Choix pédagogiques

Chaque entrée de salle présente une vue générale et un bloc de voûte. Chaque mur est suivi d’un détail calculé sur son fichier intégral. Les 16 cadres utilisent detailCrop avec le chemin source, le rapport largeur/hauteur et les coordonnées normalisées. Les 20 étapes guidedSteps sont modifiables. Les lignes et les flèches orangées indiquent une direction de lecture, les ellipses bleues isolent une zone. Les scènes de Constantin incluent leurs encadrements.

Le plan est une création schématique bilingue. D’ouest en est se succèdent le Borgo, la Signature, Héliodore et Constantin. La numérotation reprend le parcours de la V1. Sources de situation — [Raphael Rooms](https://en.wikipedia.org/wiki/Raphael_Rooms) et [plan officiel des musées, repère 10](https://www.museivaticani.va/content/dam/museivaticani/pdf/visita_musei/servizi_visitatori/mappa_musei_vaticani.pdf). Le PDF officiel n’est pas redistribué.

## Arbitrages documentaires

Les notices du Vatican documentent le programme, les campagnes et la participation de l’atelier. Les dates ont été rapprochées des fiches Commons et des synthèses [française](https://fr.wikipedia.org/wiki/Chambres_de_Rapha%C3%ABl) et [italienne](https://it.wikipedia.org/wiki/Stanze_di_Raffaello). Les fourchettes expriment un intervalle de réalisation plausible, sans précision au mois. Les dates de la V1 portaient souvent sur la salle entière.

- Signature — L’École et Le Parnasse sont datés sur la durée du chantier plutôt que par leur seule année finale. Pour la voûte, 1508–1511 désigne la campagne de la salle. Les cadres et les ornements peuvent associer plusieurs mains.
- Héliodore — La Messe est située entre la date Commons de décembre 1511 et 1512 dans les synthèses. La voûte conserve des interventions antérieures à Raphaël.
- Borgo — La commande de la voûte au Pérugin remonte à 1508. La participation de l’atelier aux murs est explicite dans la notice de salle. Pour le Couronnement, 1516–1517 a été retenu malgré l’écart avec Commons. Pour le Serment, 1516–1517 englobe 1517.
- Constantin — Les quatre scènes relèvent de l’atelier après 1520. Les attributions à Giulio Romano et à Penni suivent les notices Commons. La datation resserrée 1523–1524 pour le Baptême et la Donation tient compte des traits de Clément VII et de la reprise du chantier. Le Vatican attribue les figures annexes de Comitas et Iustitia à Raphaël, à l’huile. La voûte de Laureti est datée séparément.
- Les mentions de domaine public reprennent le statut affiché par Commons pour les reproductions fidèles. [Public Domain Mark 1.0](https://creativecommons.org/publicdomain/mark/1.0/) est un marquage. Pour les vues de 0ro1, l’option [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) est retenue. Les fichiers sont fournis sans modification. Les cadrages et annotations sont des paramètres séparés.

## Inventaire vérifiable

### 1. L’École d’Athènes / The School of Athens

Raphaël / Raphael · 1509–1511 · Stanza della Segnatura · Musei Vaticani  
`images/chambres-raphael/ecole-athenes.jpg` · 3820 × 2964 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-della-segnatura/scuola-di-atene.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:%22The_School_of_Athens%22_by_Raffaello_Sanzio_da_Urbino.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/4/49/%22The_School_of_Athens%22_by_Raffaello_Sanzio_da_Urbino.jpg)  
SHA-256 `a351b0b9c429d83e71e992df7d3a433775c37e18ac46ef6f663520b075b17ef4`

### 2. La Dispute du Saint-Sacrement / The Disputation of the Holy Sacrament

Raphaël / Raphael · 1509 · Stanza della Segnatura · Musei Vaticani  
`images/chambres-raphael/dispute.jpg` · 3999 × 3001 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-della-segnatura/disputa-del-ss--sacramento.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Raphael1a.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/4/4f/Raphael1a.jpg)  
SHA-256 `8fe042b464438ca3c6fe329165e69cc325289cc274b842f55d296d5a21917c52`

### 3. Le Parnasse / Parnassus

Raphaël / Raphael · 1510–1511 · Stanza della Segnatura · Musei Vaticani  
`images/chambres-raphael/parnasse.jpg` · 3988 × 3003 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-della-segnatura/parnaso.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Raphael_-_The_Parnassus.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/d/dc/Raphael_-_The_Parnassus.jpg)  
SHA-256 `e821bdd35f61df4964e3e4bbf797bc10297f20e087915851c7de68859cc4a369`

### 4. Les Vertus et la Loi / The Virtues and the Law

Raphaël et atelier / Raphael and workshop · 1511 · Stanza della Segnatura · Musei Vaticani  
`images/chambres-raphael/vertus.jpg` · 3982 × 2984 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-della-segnatura/virtu-cardinali-e-teologali-e-la-legge.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Raphael_-_Cardinal_and_Theological_Virtues.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/1/18/Raphael_-_Cardinal_and_Theological_Virtues.jpg)  
SHA-256 `f04cf3bd3bb05e1a188609ff5c8217d9ddfc13f205c19225801cb7fc22de1c21`

### 5. Héliodore chassé du Temple / The Expulsion of Heliodorus

Raphaël / Raphael · 1511–1512 · Stanza di Eliodoro · Musei Vaticani  
`images/chambres-raphael/expulsion.jpg` · 3995 × 3004 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-di-eliodoro/cacciata-di-eliodoro-dal-tempio.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Raphael_-_The_Expulsion_of_Heliodorus_from_the_Temple.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/f/f2/Raphael_-_The_Expulsion_of_Heliodorus_from_the_Temple.jpg)  
SHA-256 `f76ba5c8c79f3c17a0bc79da029e3b0aa717fd3737b503ffb44235de401a81f9`

### 6. La Messe de Bolsena / The Mass at Bolsena

Raphaël / Raphael · 1511–1512 · Stanza di Eliodoro · Musei Vaticani  
`images/chambres-raphael/bolsena.jpg` · 3996 × 3000 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-di-eliodoro/messa-di-bolsena.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Raphael_-_The_Mass_at_Bolsena.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/f/fe/Raphael_-_The_Mass_at_Bolsena.jpg)  
SHA-256 `5d2462c8e42088863c5410f9a2878480a5b0d00aedeb9051d1a2cf529ce2f10a`

### 7. La Délivrance de saint Pierre / The Liberation of Saint Peter

Raphaël / Raphael · 1513–1514 · Stanza di Eliodoro · Musei Vaticani  
`images/chambres-raphael/pierre.jpg` · 3998 × 2997 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-di-eliodoro/liberazione-di-san-pietro.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Raphael_-_Deliverance_of_Saint_Peter.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/9/9c/Raphael_-_Deliverance_of_Saint_Peter.jpg)  
SHA-256 `9dfe1242da50dcfd7e812a65a6f2ba09dc323deba76911361f23a690ba310eac`

### 8. La Rencontre de Léon le Grand et d’Attila / The Meeting of Leo the Great and Attila

Raphaël et atelier / Raphael and workshop · 1514 · Stanza di Eliodoro · Musei Vaticani  
`images/chambres-raphael/attila.jpg` · 4001 × 3003 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-di-eliodoro/incontro-di-leone-magno-con-attila.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Raphael_-_The_Meeting_of_Leo_the_Great_and_Attila.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/8/82/Raphael_-_The_Meeting_of_Leo_the_Great_and_Attila.jpg)  
SHA-256 `cb0ab06bbce4dbc1ee7c131dfd47f3c4426bc70fd5eac44945c74e07148b21ad`

### 9. L’Incendie du Borgo / The Fire in the Borgo

Raphaël et atelier / Raphael and workshop · 1514 · Stanza dell’Incendio di Borgo · Musei Vaticani  
`images/chambres-raphael/incendie.jpg` · 3995 × 3002 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-dell-incendio-di-borgo/incendio-di-borgo.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Raphael_-_Fire_in_the_Borgo.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/a/ac/Raphael_-_Fire_in_the_Borgo.jpg)  
SHA-256 `38cff45c6b8132c407985cb25cb2fe1598639502d6f48453f60cd63b707ea40b`

### 10. La Bataille d’Ostie / The Battle of Ostia

Raphaël et atelier / Raphael and workshop · 1514–1515 · Stanza dell’Incendio di Borgo · Musei Vaticani  
`images/chambres-raphael/ostie.jpg` · 4001 × 3001 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-dell-incendio-di-borgo/battaglia-di-ostia.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Raphael_-_Battle_of_Ostia.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/1/14/Raphael_-_Battle_of_Ostia.jpg)  
SHA-256 `f77f51859687e4a19804fab6441d002f9bb390f7d6cd9e9032e2bdffab7b812b`

### 11. Le Couronnement de Charlemagne / The Coronation of Charlemagne

Raphaël et atelier / Raphael and workshop · 1516–1517 · Stanza dell’Incendio di Borgo · Musei Vaticani  
`images/chambres-raphael/charlemagne.jpg` · 3998 × 2996 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-dell-incendio-di-borgo/incoronazione-di-carlo-magno.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Raphael_-_Coronation_of_Charlemagne.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/0/01/Raphael_-_Coronation_of_Charlemagne.jpg)  
SHA-256 `7c111433f93c6c445c44859c7b4379395ce93439e406bb75f185f5020dc4cd82`

### 12. Le Serment de Léon III / The Oath of Leo III

Raphaël et atelier / Raphael and workshop · 1516–1517 · Stanza dell’Incendio di Borgo · Musei Vaticani  
`images/chambres-raphael/serment.jpg` · 4001 × 3001 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-dell-incendio-di-borgo/giustificazione-di-leone-iii.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Raphael_-_Oath_of_Leo_III.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/e/ec/Raphael_-_Oath_of_Leo_III.jpg)  
SHA-256 `7d867ba263fbff73dc170dc6792b8e1b40cbc6378663d09b99280fb248516f5d`

### 13. La Vision de la Croix / The Vision of the Cross

Atelier de Raphaël / Workshop of Raphael · 1520–1524 · Sala di Costantino · Musei Vaticani  
`images/chambres-raphael/vision.jpg` · 4000 × 2589 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/sala-di-costantino/visione-della-croce.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:School_of_Raphael_-_Vision_of_the_Cross.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/6/67/School_of_Raphael_-_Vision_of_the_Cross.jpg)  
SHA-256 `6593e7f269c380d88f1f834c8a7039741cd52d84c8a77129ee05d7ffe2b50251`

### 14. La Bataille du pont Milvius / The Battle of the Milvian Bridge

Giulio Romano · Atelier de Raphaël / Workshop of Raphael · 1520–1524 · Sala di Costantino · Musei Vaticani  
`images/chambres-raphael/milvius.jpg` · 3999 × 2603 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/sala-di-costantino/battaglia-di-costantino-contro-massenzio.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Giulio_Romano_-_The_Battle_of_the_Milvian_Bridge.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/4/42/Giulio_Romano_-_The_Battle_of_the_Milvian_Bridge.jpg)  
SHA-256 `3545ba68ae652218c1d44c057652337244869da9afb1add48b4312fd207d3dbe`

### 15. Le Baptême de Constantin / The Baptism of Constantine

Gianfrancesco Penni · Atelier de Raphaël / Workshop of Raphael · 1523–1524 · Sala di Costantino · Musei Vaticani  
`images/chambres-raphael/bapteme.jpg` · 3995 × 2593 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/sala-di-costantino/battesimo-di-costantino.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Giannfrancesco_Penni_-_Baptism_of_Constantine.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/2/2c/Giannfrancesco_Penni_-_Baptism_of_Constantine.jpg)  
SHA-256 `9623e321d743d1ab8ea79fda8202272fd3eae6bbf1ee2cfd6c78f2c89f8b57b4`

### 16. La Donation de Constantin / The Donation of Constantine

Atelier de Raphaël / Workshop of Raphael · 1523–1524 · Sala di Costantino · Musei Vaticani  
`images/chambres-raphael/donation.jpg` · 3997 × 2601 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/sala-di-costantino/donazione-di-roma.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:School_of_Raphael_-_Donation_of_Rome.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/c/c6/School_of_Raphael_-_Donation_of_Rome.jpg)  
SHA-256 `c95bf9a8a45ab641dd86da29a5d6c277c72c585cab98fdb3c256d1f941cb18f5`

### 17. Voûte — Signature / Ceiling — Segnatura

Raphaël et atelier / Raphael and workshop · 1508–1511 · Stanza della Segnatura · Musei Vaticani  
`images/chambres-raphael/voute-signature.jpg` · 3992 × 3493 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-della-segnatura/volta.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Raphael_-_Ceiling_of_the_Selling_Room.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/9/90/Raphael_-_Ceiling_of_the_Selling_Room.jpg)  
SHA-256 `a48efcc701178554912e97228aad8afb0b6eb87b85d50685d4acbf60648fd6a1`

### 18. Voûte — Héliodore / Ceiling — Heliodorus

Raphaël et atelier / Raphael and workshop · 1513–1514 · Stanza di Eliodoro · Musei Vaticani  
`images/chambres-raphael/voute-heliodore.jpg` · 3997 × 3093 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-di-eliodoro/volta.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Raphael_-_Ceiling_of_the_Room_of_Eliodorus.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/b/b1/Raphael_-_Ceiling_of_the_Room_of_Eliodorus.jpg)  
SHA-256 `f91f8a8859aa72ba07f004f27adb10a18cca891997a9259b7d18145cc682c593`

### 19. Voûte — Incendie du Borgo / Ceiling — Fire in the Borgo

Pietro Vannucci (Le Pérugin / Perugino) · 1508 · Stanza dell’Incendio di Borgo · Musei Vaticani  
`images/chambres-raphael/voute-borgo.jpg` · 3997 × 3098 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-dell-incendio-di-borgo/volta.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Perugino_-_Ceiling_of_the_Room_of_Fire_in_the_Borgo.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/3/32/Perugino_-_Ceiling_of_the_Room_of_Fire_in_the_Borgo.jpg)  
SHA-256 `fb08e9e043b08c6e4be39528274975cedb62283feb9752f1830dae113694a1d7`

### 20. Voûte — Constantin / Ceiling — Constantine

Tommaso Laureti · 1582–1585 · Sala di Costantino · Musei Vaticani  
`images/chambres-raphael/voute-constantin.jpg` · 3996 × 2889 px · Photographe non identifié / Photographer unidentified · Domaine public / Public domain · PDM 1.0  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/sala-di-costantino/trionfo-cristianesimo-sul-paganesimo.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:Tommaso_Laureti_-_Ceiling_of_Room_of_Constantine.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/d/d8/Tommaso_Laureti_-_Ceiling_of_Room_of_Constantine.jpg)  
SHA-256 `8a95d5cebca897ffa06dc574d854a2e4a797f47318033fb8a65e1a4c6e974cb2`

### 21. Vue générale — Signature / General view — Segnatura

0ro1 · s. d. / n.d. · Stanza della Segnatura · Musei Vaticani  
`images/chambres-raphael/vue-signature.jpg` · 1800 × 1439 px · 0ro1 · CC BY-SA 3.0 · https://creativecommons.org/licenses/by-sa/3.0/  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-della-segnatura/stanza-della-segnatura.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:1_Estancia_del_Sello_%28Vista_general_I%29.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/b/bb/1_Estancia_del_Sello_%28Vista_general_I%29.jpg)  
SHA-256 `a1bed5e0cec3b43f90360103dec5b08261f8b99bd962753a4c058f88ccc6d74c`

### 22. Vue générale — Héliodore / General view — Heliodorus

0ro1 · s. d. / n.d. · Stanza di Eliodoro · Musei Vaticani  
`images/chambres-raphael/vue-heliodore.jpg` · 1251 × 900 px · 0ro1 · CC BY-SA 3.0 · https://creativecommons.org/licenses/by-sa/3.0/  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-di-eliodoro/stanza-di-eliodoro.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:8_Estancia_de_Heliodoro_%28Vista_general_I%29.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/2/21/8_Estancia_de_Heliodoro_%28Vista_general_I%29.jpg)  
SHA-256 `ccd5abedef72b3102b10210d194bc7980f2cb8d2b54f1719e64ab9d9a4820369`

### 23. Vue générale — Incendie du Borgo / General view — Fire in the Borgo

0ro1 · s. d. / n.d. · Stanza dell’Incendio di Borgo · Musei Vaticani  
`images/chambres-raphael/vue-borgo.png` · 1100 × 766 px · 0ro1 · CC BY-SA 3.0 · https://creativecommons.org/licenses/by-sa/3.0/  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/stanza-dell-incendio-di-borgo/stanza-dell-incendio-di-borgo.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:15_Estancia_del_Incendio_del_Borgo_%28Vista_general_I%29.png) · [Original](https://upload.wikimedia.org/wikipedia/commons/3/39/15_Estancia_del_Incendio_del_Borgo_%28Vista_general_I%29.png)  
SHA-256 `ec433b70cd8567e25bddf9b196afec38c8de8ee1b04978c00c9fe7861dc1a273`

### 24. Vue générale — Constantin / General view — Constantine

0ro1 · s. d. / n.d. · Sala di Costantino · Musei Vaticani  
`images/chambres-raphael/vue-constantin.jpg` · 1000 × 666 px · 0ro1 · CC BY-SA 3.0 · https://creativecommons.org/licenses/by-sa/3.0/  
[Notice du Vatican](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/stanze-di-raffaello/sala-di-costantino/stanza-di-costantino.html) · [Fiche Commons](https://commons.wikimedia.org/wiki/File:113d_Sala_de_Constantino_%28Vista%2C_d%29.jpg) · [Original](https://upload.wikimedia.org/wikipedia/commons/5/5b/113d_Sala_de_Constantino_%28Vista%2C_d%29.jpg)  
SHA-256 `9cb5f20a8e4aee59b1b64b5a9e35b9149e21f59d5dc39a469ee5d754501e1db6`

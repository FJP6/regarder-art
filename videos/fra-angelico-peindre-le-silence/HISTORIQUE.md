# Historique de cette capsule uniquement

## 2026-12-14 — préparation

- Dépôt récupéré sur main ; état initial propre ; aucun AGENTS.md trouvé dans l’arborescence de travail.
- Script de la Calomnie lu, police Caveat identique et licence conservée.
- Reproduction authentique vérifiée contre Wikimedia, identité binaire confirmée et preuve de domaine public enregistrée.
- Musique Reverie de Scott Buckley : source et licence CC BY 4.0 enregistrées, crédit ajouté aux légendes et métadonnées ; aucune publication.
- Capsules artistiques FR et EN préparées ; plans, sous-titres, contrôles et sources conservés ici.
- Aperçus de frise FR/EN préparés ; **validation explicite encore attendue**, aucun MP4 de frise créé.
- Aucun commit ni push à cette étape. Livraison Git finale après validation et contrôle complet conformément au brief.

Contrôle final des capsules artistiques : FR 24 824 750 octets ; EN 24 829 992 octets. Chacune : 65 s, 1950 images, H.264 yuv420p 1080 × 1920 à 30 fps, audio AAC 48 kHz, atome moov avant mdat. Décodage complet sans erreur des deux fichiers. Capture extraite du MP4 contrôlée visuellement ; rapport dans controles/verification-mp4.json.

## 2026-12-14 — dépôt intermédiaire demandé

Jérôme demande explicitement de déposer le travail dans le dossier vidéo Git. Préparation d’un commit sur `main`, limité à `videos/fra-angelico-peindre-le-silence/`, avec les deux MP4 artistiques, les sources et les aperçus de frise. Aucun MP4 de frise n’est ajouté ; leur validation reste attendue.

## 2026-12-14 — correction et fins séparées

À la demande de Jérôme : dézoom achevé à 30 s pour montrer Gabriel et Marie entiers ; maintien du plan large jusqu’à 49 s. Validation explicite de la frise et demande de vidéos séparées avec valorisation du site puis crédits. Durée des fins : 26 s (10 + 6 + 10). Fichier « Dust on the Score » fourni par Jérôme et intégré à la place de Reverie ; crédit cedex33 / Suno. Intro et capsule artistique restent distinctes de la fin ; aucune publication sociale.

Contrôle des quatre nouveaux MP4 : décodage intégral sans erreur, codecs et faststart conformes. Capsules 65 s / 1950 images ; fins 26 s / 780 images. Musique Suno identifiée dans les métadonnées des quatre fichiers ; aucun crédit Scott Buckley dans ces MP4. Tailles : Capsule artistique FR = 21270759 octets, Capsule artistique EN = 21331356 octets, Frise chronologique FR = 1383955 octets, Frise chronologique EN = 1385323 octets.

## 2026-12-14 — retour immersif, frise agrandie et exports muets

Jérôme préfère le cadrage immersif initial et demande un déplacement/zoom très lent entre Gabriel et Marie. Le plan de 27 à 49 s utilise désormais une seule interpolation continue, plein écran, avec un zoom d’environ 6 %. La frise occupe toute la colonne vidéo : reproductions 240 px, noms 54 px, dates 41 px, commentaires 46 px ; marges TikTok volontairement relâchées à la demande de l’auteur. Les quatre MP4 sont rendus sans aucune piste audio ; le crédit musical est retiré des écrans et légendes. Les anciennes pistes restent archivées parmi les sources.

Contrôle des exports muets : décodage complet réussi, 1950 images par capsule de 65 s et 780 images par fin de 26 s. Aucune piste audio dans les quatre conteneurs. Capsule artistique FR : 23573689 octets, Capsule artistique EN : 23528423 octets, Frise chronologique FR : 856166 octets, Frise chronologique EN : 856770 octets.

Dépôt distant en attente : Git refuse l’identification (« Invalid username or token »). La connexion GitHub de l’application reste lisible et permet de créer de petits objets, mais son transport limite les requêtes à 16 Mio et ne permet pas l’envoi de ces MP4 en base64. Aucun déplacement de la branche distante effectué ; les quatre fichiers vérifiés et les sources sont conservés localement.

## 2026-12-14 — modèle Lippi V4 et dézoom méditatif

Jérôme demande le modèle de frise joint, avec les tableaux en miniature et sans traits décalés. Nouveau module de mise en page : colonne pleine claire, dates intégrées, noms en face, miniatures entre la date et l’artiste, style bleu nuit du modèle. La capsule Fra Angelico conserve ses quatre œuvres. Dézoom final de 22 secondes (39–61 s), centré progressivement sans saut de cadrage ; maintien immobile de la fresque entière sur 61–65 s. Quatre MP4 muets.

Contrôle final : quatre MP4 décodés intégralement, sans erreur ni piste audio ; capsules 65 s / 1950 images, fins 26 s / 780 images, H.264 yuv420p et faststart. Dézoom de 39 à 61 s et maintien fixe sur 61–65 s ; déplacement maximal projeté d’un bord de fresque inférieur à 4 px par image, contrôle dans controles/camera-calm.json. Capsule artistique FR = 24053290 octets, Capsule artistique EN = 24101047 octets, Frise chronologique FR = 794549 octets, Frise chronologique EN = 794069 octets.

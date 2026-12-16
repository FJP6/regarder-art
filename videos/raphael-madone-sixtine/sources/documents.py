from pathlib import Path
import json,sys,hashlib,shutil,csv
sys.path.insert(0,str(Path(__file__).parent));import render as r
R=r.ROOT
if (R/'VALIDATION-FRISE.txt').exists():raise SystemExit('Documents initiaux déjà validés : préserver les textes de livraison.')
(R/'SCENARIO-FR-EN.md').write_text('# Raphaël — Au-delà des deux angelots\n\nSérie adulte. Vouvoiement. Sans voix off ni musique fournie. Même montage et même durée dans les deux langues.\n\nUne idée : transformer un tableau d’autel en apparition à laquelle le spectateur assiste.\n\n| Secondes | Français | English |\n|---|---|---|\n'+'\n'.join(f'|{a:g}–{b:g}|{fr.replace(chr(10)," ")}|{en.replace(chr(10)," ") }|' for a,b,fr,en in r.rows)+'\n\nAdaptations : les phrases longues sont réparties en blocs communs aux deux langues. San Sisto est nommé pour situer les saints. Le récit de Barbe distingue l’enfermement traditionnel du refus ultérieur de renoncer à sa foi : Britannica présente la tour comme une protection imposée par son père, avant sa conversion. Aucun zoom n’est lié aux changements de texte. Observation au début de chaque bloc, prolongée devant les nuages.\n')
with (R/'MOUVEMENTS.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['secondes','centre_x_fraction','centre_y_fraction','hauteur_fraction','interpolation']);w.writerows([list(k)+['quintique C2'] for k in r.keys])
(R/'MUSIQUE.md').write_text('''# Intention musicale — aucune musique intégrée

Aucun fichier Suno propre à Raphaël fourni. Aucun emprunt à une autre capsule. Exports sans piste audio. Pas de crédit musical revendiqué.

| Temps | Intention |
|---|---|
|0–15|Clochettes accordées, célesta, pizzicati : curiosité malicieuse et délicate.|
|15–33|Piano, accordéon discret et cordes : révélation progressive.|
|33–64|Narration plus profonde, cordes retenues, textures électroniques légères.|
|64–80|Émerveillement et montée émotionnelle.|
|80–90|Retour des clochettes, conclusion intime, fondu.|

Original instrumental, univers poétique et théâtral de chanson française. Ni comptine, ni Noël, ni imitation de chanson. Avant tout mix futur : obtenir le fichier, l’identité du titulaire et les droits de synchronisation et de diffusion sur les cinq réseaux. Frises toujours silencieuses.
''')
(R/'CREDITS.md').write_text('''# Sources et crédits complets

Vérifiés le 16 décembre 2026.

## Raphaël
Raphaël (Raffaello Sanzio), La Madone Sixtine / The Sistine Madonna, 1512–1513, huile sur toile, 269,5 × 201 cm. Gemäldegalerie Alte Meister, Staatliche Kunstsammlungen Dresden, Gal.-Nr. 93.

Reproduction : Google Arts & Culture, photographe non indiqué, via Wikimedia Commons. **Domaine public**, reproduction fidèle PD-Art. Ce n’est pas une licence CC BY. API sauvegardée : sources/commons-raphael.json. Fichier : https://commons.wikimedia.org/wiki/File:Raphael_-_The_Sistine_Madonna_-_Google_Arts_%26_Culture.jpg

Le JPEG original du dépôt (7029 × 9546) et le fichier Commons ont le même SHA-1 : 60bc383990bb27c4f52392d5af84c5a06b35ed67. Pas d’image générée ni d’extension, pas de déformation ou de correction chromatique. Recadrages, redimensionnements et voile local sous le texte seulement.

Notice scientifique : https://skd-online-collection.skd.museum/Details/Index/372144 ; Andreas Henning, texte conservé dans sources/dresde-notice.html. Elle confirme l’huile sur toile, la date, la commande de Jules II pour le maître-autel de San Sisto, la vénération des deux saints à cet autel et l’ajout final des putti : « Ganz am Ende des Malprozesses fügte Raffael die beiden Engelchen ein ». Elle décrit leur fonction de reconduire le regard vers le haut du tableau. Leur regard n’est pas présenté comme dirigé vers un objet précis démontré.

Historique de la fortune des putti : https://gemaeldegalerie.skd.museum/en/exhibitions/sistine-madonna/ (motif isolé à partir de 1803). Le cliché Estel/Klut de cette page n’est pas utilisé.

Sixte II : pape martyr mort en 258, distinct de Sixte IV. Barbe : tradition légendaire, non une biographie historiquement établie. https://www.britannica.com/biography/Saint-Barbara ; source sauvegardée. La tour précède sa profession de foi dans ce récit : la causalité du brief a donc été rectifiée.

Consultés dans le dépôt : raphael.html#section-3 ; recit-raphael-med-sixtine-4.html ; credits.html. Fiche anglaise : https://regarder-art.fr/en/raphael.html#section-3.

## Frise
- Fra Angelico, L’Annonciation du corridor nord, vers 1440–1450 ; repère de défilement 1445. Museo di San Marco, Florence. Gleb Simonov / Wikimedia Commons, domaine public, PD-Art / PD-old-100-expired. https://commons.wikimedia.org/wiki/File:Fra_Angelico_-_Annunciation.jpg
- Paolo Uccello, Saint Georges et le dragon, vers 1470. National Gallery, Londres, NG6294. Web Gallery of Art / Wikimedia Commons, domaine public, PD-Art. https://commons.wikimedia.org/wiki/File:Saint_George_and_the_Dragon_by_Paolo_Uccello_(London)_01.jpg ; notice https://www.nationalgallery.org.uk/paintings/paolo-uccello-saint-george-and-the-dragon
- Sandro Botticelli, La Calomnie d’Apelle, vers 1495. Galerie des Offices, Florence. Wikimedia Commons, domaine public, PD-Art. https://commons.wikimedia.org/wiki/File:Sandro_Botticelli_La_calumnia_de_Apeles.jpg ; https://www.uffizi.it/en/artworks/calumny-botticelli
- Raphaël : voir ci-dessus.

Les trois images antérieures sont celles du dépôt et leurs preuves de licence préexistantes sont recopiées dans sources. L’historique de téléchargement de Botticelli et Uccello n’est pas reconstitué ; aucune identité binaire supplémentaire n’est revendiquée.

## Police et musique
Caveat Bold, SIL Open Font License 1.1 ; fichier et licence dans sources/assets. Sans musique ; aucun crédit musical à ajouter.
''')
repo=R.parents[1]
for src,name in [('videos/fra-angelico-peindre-le-silence/sources/commons-licence.json','commons-angelico.json'),('videos/fra-angelico-peindre-le-silence/sources/uccello-licence-v2.json','commons-uccello.json'),('videos/fra-angelico-peindre-le-silence/sources/botticelli-provenances-v2.json','commons-botticelli.json')]:shutil.copyfile(repo/src,R/'sources'/name)
(R/'PUBLICATIONS-CONFIRMEES.md').write_text('''# Sélection de la frise — preuve de publication sociale

Metricool, marque regarderarts 8692635, fuseau Europe/Paris ; consultation des **Reels Instagram publiés** le 16 décembre 2026. Aucune livraison GitHub utilisée comme preuve de publication.

|Publication Metricool|Capsule|Lien|
|---|---|---|
|14 décembre 2026, 16:07:45|Fra Angelico, Peindre le silence|https://www.instagram.com/reel/Dg711LbzNik/|
|13 décembre 2026, 08:05:24 FR ; 18:06:43 EN|Botticelli, La Calomnie|https://www.instagram.com/reel/Dg4Z46kIfIM/ ; https://www.instagram.com/reel/Dg5eolporn3/|
|12 décembre 2026, 07:01:06|Uccello, Saint Georges|https://www.instagram.com/reel/Dg1t9YgDC2Y/|

Ordre historique retenu : Fra Angelico (repère 1445), Uccello (vers 1470), Botticelli (vers 1495), Raphaël (vers 1512–1513). Raphaël en doré. Échelle constante de 12 pixels par an, repères approximatifs annoncés. Curseur fixe (237,754), seul l’axe défile. Les versions linguistiques d’une même capsule comptent pour une seule œuvre.
''')
fr='''Vous connaissez certainement ces deux petits anges. Mais avez-vous déjà regardé le tableau auquel ils appartiennent ?

Avec La Madone Sixtine, Raphaël transforme une peinture d’autel en une apparition à laquelle le spectateur semble assister.

Des regards, des gestes et des détails presque invisibles nous invitent à redécouvrir cette œuvre majeure de la Renaissance.

https://regarder-art.fr/raphael.html#section-3

Apprendre à voir, oser regarder.

#Raphaël #Renaissance #MadoneSixtine #HistoireDeLArt #RegarderLArt'''
en='''You probably recognise these two little angels. But have you ever looked at the painting they belong to?

In the Sistine Madonna, Raphael transforms an altarpiece into a heavenly vision that seems to unfold before our eyes.

Discover the gestures, expressions and almost hidden details that make this Renaissance masterpiece so remarkable.

https://regarder-art.fr/en/raphael.html#section-3

Learn to see, dare to look.

#Raphael #Renaissance #SistineMadonna #ArtHistory #RegarderLArt'''
credit='Raphaël / Raphael, La Madone Sixtine / The Sistine Madonna, 1512–1513. Gemäldegalerie Alte Meister, Staatliche Kunstsammlungen Dresden, Gal.-Nr. 93. Google Arts & Culture / Wikimedia Commons — domaine public / public domain (PD-Art). Sans musique / no music.'
for lang,body,title in [('FR',fr,'Raphaël — Au-delà des deux angelots'),('EN',en,'Raphael — Beyond the Two Little Angels')]:
 out=f'# Publications {lang} — textes prêts à copier\n\nAucune publication ni programmation effectuée.\n'
 for net in ['Facebook Reel','Instagram Reel','TikTok','YouTube Shorts','Pinterest']:
  text=body
  if net=='TikTok':text=body.split('\n\n')[0]+'\n\n'+('Du rebord aux nuages, regardez le tableau autrement. Fiche sur regarder-art.fr.' if lang=='FR' else 'From the ledge to the clouds, look again. Full artwork at regarder-art.fr.')+'\n\n'+body.split('\n\n')[-1]
  if net=='Pinterest':text=body.split('\n\n')[0]+' '+('Découvrez les gestes et les regards de La Madone Sixtine.' if lang=='FR' else 'Discover the gestures and glances of the Sistine Madonna.')
  out+=f'\n## {net}\n\nTitre : {title}\n\n{text}\n\n{credit}\n'
  if net=='Pinterest':out+='\nLien de destination : '+('https://regarder-art.fr/raphael.html#section-3' if lang=='FR' else 'https://regarder-art.fr/en/raphael.html#section-3')+'\n'
  if net=='YouTube Shorts':out+='\nAudience : adulte, non destiné aux enfants. Ajouter le lien dans la description ; les liens des Shorts peuvent ne pas être cliquables.\n'
 (R/f'TEXTES-SOCIAUX-{lang}.md').write_text(out)
(R/'CONSEILS-PUBLICATION.md').write_text('''# Conseils de publication — heure de France, Europe/Paris

Consultation Metricool le 16 décembre 2026, fenêtre du 17 au 23 décembre. Suggestions conditionnées à la validation et à la fin des contrôles ; aucun rendez-vous créé. Les scores ne prédisent pas la performance de cette capsule et ne distinguent pas les audiences FR/EN.

|Réseau|FR proposé|EN proposé|Repli|Base|
|---|---|---|---|---|
|Instagram|vendredi 18 décembre, 10 h|mercredi 23 décembre, 10 h|jeudi 17, 10 h|Metricool : 6734 vendredi, 6506 mercredi, 6275 jeudi|
|Facebook|lundi 21 décembre, 10 h|mercredi 23 décembre, 12 h|mardi 22, 10 h|Metricool : 15247 lundi, 15834 mercredi midi, 14999 mardi|
|TikTok|jeudi 17 décembre, 10 h|mercredi 23 décembre, 18 h|vendredi 18, 10 h|Metricool : 1471 jeudi matin, 1386 mercredi soir, 1379 vendredi|
|YouTube Shorts|jeudi 17 décembre, 16 h|mercredi 23 décembre, 16 h|mardi 22, 16 h|Metricool : 11979 jeudi, 12033 mercredi, 10353 mardi|
|Pinterest|vendredi 18 décembre, 10 h|lundi 21 décembre, 18 h|mercredi 23, 10 h|Proposition éditoriale ; outil de meilleurs horaires indisponible pour Pinterest|

Décaler au prochain créneau pertinent si les fichiers ne sont pas validés. Éviter de rapprocher les langues de quelques minutes sur un même compte. À proximité de Noël, garder l’accroche universelle des angelots et la lecture artistique ; aucun hashtag Noël ni promesse dévotionnelle. Préférer un test FR/EN espacé et observer la rétention, sans inférer une préférence linguistique des seuls horaires.

Metricool : employer les JPEG comme couvertures, vérifier le recadrage propre à chaque réseau. URL directes à établir après push et à tester en téléchargement anonyme ; aucune URL distante n’est encore présentée comme accessible.
''')
(R/'README.md').write_text('''# Raphaël — La Madone Sixtine

État : préparation et aperçus soumis à validation. Aucun commit/push et aucune publication sociale à ce stade. Seul ce dossier est ajouté au dépôt. Aucune musique fournie pour cet épisode.

## Reproduction
Python 3 + Pillow ; ffmpeg/ffprobe avec libx264. Depuis ce dossier :

```sh
python3 sources/render.py --frise-preview
python3 sources/render.py --film
```

Les films artistiques sont rendus en 1080 × 1920, 30 fps, H.264 yuv420p, sans audio. Les deux aperçus animés de frise sont en 540 × 960 à 30 fps, 20 secondes, sans audio. Ils ne constituent pas les deux livrables définitifs.

Après validation explicite de Jérôme, conserver son texte dans VALIDATION-FRISE.txt puis exécuter :

```sh
python3 sources/render.py --frise-final
```

La livraison définitive comportera exactement quatre MP4 à la racine : Capsule-artistique-FR.mp4, Capsule-artistique-EN.mp4, Frise-chronologique-FR.mp4, Frise-chronologique-EN.mp4. Aperçus dans apercus/, contrôles dans controle/. Pas de musique, pas d’introduction avec l’œil, pas d’écran personnel final.

## Documents
SCENARIO-FR-EN.md : texte et découpes. MOUVEMENTS.csv et sources/montage.json : caméra indépendante. MUSIQUE.md : intentions. CREDITS.md et preuves dans sources/ : licences et histoire. TEXTES-SOCIAUX-FR.md et EN : cinq réseaux. CONSEILS-PUBLICATION.md et PUBLICATIONS-CONFIRMEES.md : recommandations et sélection vérifiée. Les guides sont uniquement dans les planches de contrôle.

Le dépôt doit attendre la validation des aperçus. Les liens GitHub des MP4 et JPEG ne seront annoncés qu’après push et vérification distante. Le contrôle qualité final doit préciser ce qui a réellement été visionné, les détails visibles, les tailles téléphone et les limites éventuelles.
''')
print('Documents créés',len(r.rows),'blocs')

"""Generate provenance manifest and publication drafts from verified sources."""
from pathlib import Path
import hashlib,json
from PIL import Image,ImageFont
R=Path(__file__).resolve().parents[1];A=R/'sources/assets';C=R/'credits'
data=[
('giotto','Giotto','La Fuite en Égypte / The Flight into Egypt','Vers 1305','Cappella degli Scrovegni, Padoue','https://commons.wikimedia.org/wiki/File:Giotto_-_Scrovegni_-_-20-_-_Flight_into_Egypt.jpg','https://www.cappelladegliscrovegni.it/index.php/it/la-cappella-di-giotto','Photographe non identifié sur Commons ; reproduction fidèle PD-Art','Cycle 1303–1305 selon l’institution ; WGA 1304–1306'),
('piero','Piero della Francesca','Les ducs d’Urbino / The Duke and Duchess of Urbino','Vers 1472–1475 (brief)','Gallerie degli Uffizi, Florence','https://commons.wikimedia.org/wiki/File:Piero,_Double_portrait_of_the_Dukes_of_Urbino_03.jpg','https://www.uffizi.it/en/artworks/the-duke-and-duchess-of-urbino-federico-da-montefeltro-and-battista-sforza','Web Gallery of Art via Wikimedia Commons','Institution : vers 1473–1475. Décision Jérôme requise avant changement.'),
('leonardo','Léonard de Vinci / Leonardo da Vinci','La Joconde / Mona Lisa','À partir de 1503 / From 1503','Musée du Louvre, Paris','https://commons.wikimedia.org/wiki/File:Mona_Lisa,_by_Leonardo_da_Vinci,_from_C2RMF_retouched.jpg','https://collections.louvre.fr/ark:/53355/cl010062370','C2RMF via Wikimedia Commons ; copie réduite déjà présente dans le dépôt','Institution : 1503–1519 ; début 1503 compatible'),
('tempete','Giorgione','La Tempête / The Tempest','Vers 1506–1508 (brief)','Gallerie dell’Accademia, Venise','https://commons.wikimedia.org/wiki/File:Giorgione,_The_tempest.jpg','https://www.gallerieaccademia.it/opera/la-tempesta/','Gallerie dell’Accademia via Wikimedia Commons','Datation discutée : notice du ministère italien propose vers 1504. Décision Jérôme requise.')]
manifest=[]
for slug,artist,title,date,institution,url,official,credit,note in data:
 p=A/(slug+'.jpg');im=Image.open(p)
 manifest.append(dict(file=str(p.relative_to(R)),artist=artist,title=title,date=date,institution=institution,source_page=url,institution_page=official,credit=credit,licence='Public domain / PD-Art, statut affiché par Commons',licence_url='https://creativecommons.org/publicdomain/mark/1.0/',resolution=list(im.size),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),notes=note,usage='capsule and thumbnail and timeline' if slug=='tempete' else 'timeline only'))
(C/'inventaire.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
md='# Sources iconographiques\n\nReproductions authentiques uniquement. Statuts PD-Art vérifiés sur les notices Commons. Les crédits distinguent institution de conservation et source de la reproduction. Aucun nom de photographe inventé.\n\n'
for d in manifest:
 md+=f"## {d['artist']} — {d['title']}\n\n- Fichier : `{d['file']}` ; {d['resolution'][0]} × {d['resolution'][1]} px.\n- Conservation : {d['institution']}.\n- [Notice et licence Commons]({d['source_page']}) ; [institution]({d['institution_page']}).\n- Crédit : {d['credit']}.\n- Licence : {d['licence']} ; [PDM]({d['licence_url']}).\n- Datation : {d['date']}. {d['notes']}\n- SHA-256 : `{d['sha256']}`.\n\n"
md+='## Polices\n\nBebas Neue Regular est le véritable dessin Bebas Neue distribué par Google Fonts, sans gras synthétique. Source : https://github.com/google/fonts/tree/main/ofl/bebasneue. Licence SIL OFL conservée dans sources/assets/OFL-BebasNeue.txt.\n\nCaveat est la police variable du dépôt (Regular/Bold). Tous les textes hors vignettes sélectionnent explicitement la variation Bold. Licence SIL OFL conservée dans sources/assets/OFL-Caveat.txt.\n\n## Musique\n\nAucun son intégré aux aperçus. Prompt Suno fourni comme texte uniquement. Aucun morceau téléchargé ou généré. Toute future intégration attend un fichier autorisé et des droits vérifiés.\n'
(C/'SOURCES.md').write_text(md)
fr='''# Giorgione — L’Énigme : qui est le véritable héros ?

Un éclair. Une femme. Un homme.

Depuis cinq siècles, La Tempête de Giorgione intrigue les historiens de l’art.

Mais si le véritable sujet du tableau se trouvait ailleurs ?

Découvrez comment Giorgione donne au paysage une importance nouvelle dans la peinture de la Renaissance.

Venez découvrir notre nouvelle fiche artiste consacrée à Giorgione sur Regarder l’Art.

https://regarder-art.fr/giorgione.html

Apprendre à voir, oser regarder.

Crédit capsule : Giorgione, La Tempête, Gallerie dell’Accademia, Venise. Reproduction : Gallerie dell’Accademia via Wikimedia Commons, domaine public (PD-Art).

#Giorgione #RenaissanceItalienne #HistoireDeLArt #Peinture #RegarderLArt
'''
en='''# Giorgione — The Enigma: Who Is the Real Hero?

A flash of lightning. A woman. A man.

For five centuries, Giorgione’s The Tempest has puzzled art historians.

But what if the true subject of the painting lies elsewhere?

Discover how Giorgione gives landscape a new importance in Renaissance painting.

Explore our new artist profile dedicated to Giorgione on Regarder l’Art.

https://regarder-art.fr/en/giorgione.html

Learn to see, dare to look.

Capsule image credit: Giorgione, The Tempest, Gallerie dell’Accademia, Venice. Reproduction: Gallerie dell’Accademia via Wikimedia Commons, public domain (PD-Art).

#Giorgione #ItalianRenaissance #ArtHistory #Painting #RegarderLArt
'''
for lang,s in [('FR',fr),('EN',en)]:
 (R/f'publications/Publication-{lang}.md').write_text(s)
 extra='\n\n'+('Crédits de la frise' if lang=='FR' else 'Timeline image credits')+': Giotto · Cappella Scrovegni (photographer unidentified); Piero della Francesca · Uffizi / Web Gallery of Art; Leonardo da Vinci · Louvre / C2RMF; Giorgione · Gallerie dell’Accademia. Wikimedia Commons · PD-Art.\n\n'+'\n'.join(d['source_page'] for d in manifest)
 (R/f'publications/Frise-{lang}.md').write_text(s+extra)
(R/'publications/Prompt-Suno.txt').write_text('Atmospheric cinematic instrumental, mysterious and contemplative, soft piano, deep cello, delicate strings and subtle electronic textures. Slow tempo, gradually increasing tension, expansive luminous revelation, quiet unresolved ending. No vocals.\n')
if not (R/'controle/validation.json').exists(): (R/'controle/validation.json').write_text(json.dumps({'phase':2,'approved':False,'approved_by':None,'approved_at':None,'scope':'Thumbnails FR/EN, timeline FR/EN, margins, continuous timeline demonstration','editorial_issues':['Piero: institution dates c.1473–1475 vs brief c.1472–1475','Giorgione: dates disputed; Ministry suggests c.1504','Wind: Edgar, not Edward; primary scholarly verification of columns/Fortitude remains incomplete'],'final_exports_authorized':False},indent=2))

import json,pathlib,re,html
ROOT=pathlib.Path(__file__).parent
def pair(fr,en):return {'fr':fr.strip(),'en':en.strip()}
def fields(key,p):return {key:p['fr'],key+'EN':p['en']}
def libre(id,title,titleEN,text='',textEN='',**kw):
 return dict(id=id,type='libre',title=title,titleEN=titleEN,blocks=[dict(text=text,textEN=textEN)],**kw)
d={'version':'20.9.12','artist':{'name':'Giorgione','slug':'giorgione','dates':'Vers 1477–1478 – 1510','thesis':'Quand la peinture devient poésie','thesisEN':'When Painting Becomes Poetry','bio':'Giorgio da Castelfranco, dit Giorgione. Renaissance vénitienne.','bioEN':'Giorgio da Castelfranco, known as Giorgione. Venetian Renaissance.','portrait':'','takeaway':'','takeawayEN':''},'library':[],'sections':[],'medallions':[],'recognize':[],'quiz':{'enabled':False},'artistLinks':[],'resources':[],'appearance':{'mainColor':'#B3A07B','secondaryColor':'#26382E','pageBackground':'#F3EEE3','understandBackground':'#ece9dd','understandAccent':'#754B38','headingColor':'#26382E','workLayout':'masaccio-two-columns','font':'Tahoma','titleFont':'Georgia','bannerStyle':'dark','showPortrait':False,'wallpaper':'none','sectionNavigation':'no'},'publication':{}}
d['artist'].update(fields('intro',pair('''La lumière enveloppe les figures, le paysage accompagne les émotions, les couleurs se répondent.

Au début du XVIe siècle, à Venise, Giorgione explore une peinture qui ne cherche plus seulement à raconter, mais aussi à suggérer.

Sa carrière est courte, mais son influence transforme durablement la peinture vénitienne.

Avec lui, la peinture devient poésie.''','''Light envelops the figures, the landscape accompanies emotions, and colours echo one another.

In early sixteenth-century Venice, Giorgione explores a painting that seeks not only to tell stories, but also to suggest.

His career is short, but his influence transforms Venetian painting for generations.

With him, painting becomes poetry.''')))
d['sections'].append(libre('medaillons','Trois chemins pour approfondir','Three paths to explore further'))
works=[]
def work(id,title,en,subtitle,subEN,date,place,medium,dimensions,intro,introEN,look,lookEN,understand,understandEN,notice):
 w=dict(id=id,artist='Giorgione',title=title,titleEN=en,image='images/giorgione/'+id+'.jpg',date=date,location=place,technique=medium,dimensions=dimensions,noticeUrl=notice,credit={})
 d['library'].append(w)
 s=dict(id='oeuvre-'+id,type='oeuvre',workId=id,title=title+' — '+subtitle,titleEN=en+' — '+subEN,look=intro.strip()+'\n\n'+look.strip(),lookEN=introEN.strip()+'\n\n'+lookEN.strip(),understand=understand.strip(),understandEN=understandEN.strip(),layout='masaccio-two-columns')
 d['sections'].append(s);works.append(s);return s
s=work('castelfranco','Le Retable de Castelfranco','The Castelfranco Altarpiece','La nature entre dans le tableau','Nature enters the painting','Début du XVIe siècle','Cathédrale de Castelfranco Veneto','Huile sur panneau','200,5 × 144,5 cm',
'''Une Vierge à l’Enfant domine deux saints placés de part et d’autre d’un imposant piédestal.

La composition paraît traditionnelle. Pourtant, quelque chose surprend : le trône s’élève très haut et, derrière les figures sacrées, un paysage s’étend jusqu’à l’horizon.''',
'''A Virgin and Child towers above two saints standing on either side of an imposing pedestal.

The composition seems traditional. Yet something is surprising: the throne rises very high, and behind the sacred figures a landscape extends to the horizon.''',
'''### Un trône inhabituel
Suivez l’axe vertical qui relie le piédestal, la Vierge et l’Enfant.

La hauteur du trône éloigne Marie des deux saints. Elle semble appartenir à un espace différent, entre la terre et le ciel.

### Les deux saints
À gauche, un saint en armure. À droite, saint François.

Leurs regards et leurs gestes établissent un lien avec le spectateur. Ils nous invitent à entrer dans cette composition silencieuse.

L’identité précise du saint guerrier reste discutée.

### Le blason
Observez les armoiries placées sur le piédestal.

Elles appartiennent à la famille Costanzo et rappellent que cette peinture religieuse possède également une dimension personnelle et familiale.

### Le paysage
Laissez votre regard dépasser les figures.

Les collines, les arbres et les constructions deviennent progressivement moins contrastés à mesure qu’ils s’éloignent.

La profondeur ne repose pas seulement sur la perspective géométrique : elle naît aussi des variations de couleur et de lumière.''',
'''### An unusual throne
Follow the vertical axis linking the pedestal, the Virgin and the Child.

The height of the throne distances Mary from the two saints. She seems to inhabit a different space, between earth and heaven.

### The two saints
On the left, a saint in armour. On the right, Saint Francis.

Their gazes and gestures create a link with the viewer. They invite us into this silent composition.

The precise identity of the warrior saint remains debated.

### The coat of arms
Observe the coat of arms on the pedestal.

It belongs to the Costanzo family and reminds us that this religious painting also has a personal, family dimension.

### The landscape
Let your gaze move beyond the figures.

The hills, trees and buildings gradually lose contrast as they recede.

Depth depends not only on geometrical perspective: it also emerges from variations in colour and light.''',
'''Le retable est associé à la chapelle funéraire de la famille Costanzo. Sa commande est traditionnellement rapprochée de la mémoire de Matteo, fils de Tuzio Costanzo.

Le regard abaissé de Marie et le sommeil de l’Enfant peuvent être rapprochés de cette dimension funéraire et de l’annonce de la Passion.

Giorgione renouvelle ici la tradition de la Sainte Conversation. Au lieu d’enfermer les personnages dans un espace architectural monumental, il les ouvre sur la nature.

Le paysage participe ainsi au recueillement de la scène.''',
'''The altarpiece is associated with the Costanzo family’s funerary chapel. Its commission is traditionally linked to the memory of Matteo, son of Tuzio Costanzo.

Mary’s lowered gaze and the sleeping Child may relate to this funerary dimension and to the foreshadowing of the Passion.

Here Giorgione renews the tradition of the Sacred Conversation. Instead of enclosing the figures within a monumental architectural space, he opens them onto nature.

The landscape thus contributes to the scene’s quiet contemplation.''','https://www.museocasagiorgione.it/index.php?area=61&lingua=4&menu=49')
s=work('laura','Laura','Laura','La beauté du non-dit','The beauty of the unspoken','1506','Kunsthistorisches Museum, Vienne','Huile sur toile marouflée sur bois','41 × 33,5 cm',
'''Une jeune femme apparaît devant un fond sombre.

Son visage, son manteau bordé de fourrure, sa peau et les feuilles de laurier composent une image à la fois intime et énigmatique.

Giorgione nous rapproche du modèle sans nous livrer son identité.''',
'''A young woman appears against a dark background.

Her face, her fur-trimmed cloak, her skin and the laurel leaves form an image that is both intimate and enigmatic.

Giorgione brings us close to the sitter without revealing her identity.''',
'''### Le visage
Observez les transitions entre la joue éclairée, le menton et les ombres.

Le volume apparaît progressivement. Les contours ne sont pas partout délimités par une ligne nette.

### Les matières
Comparez la douceur de la peau, l’épaisseur de la fourrure et la surface des feuilles.

La peinture distingue ces matières par les variations de couleur, de lumière et de texture.

### Le geste
La jeune femme tient son vêtement entrouvert. Ce geste attire le regard tout en laissant sa signification incertaine.

### Le laurier
Les feuilles qui entourent le visage expliquent notamment le titre traditionnel de Laura.

Elles peuvent évoquer la poésie, l’amour ou la vertu, mais leur présence ne suffit pas à identifier le modèle.''',
'''### The face
Observe the transitions between the illuminated cheek, the chin and the shadows.

Volume emerges gradually. Not every contour is defined by a sharp line.

### Materials
Compare the softness of the skin, the thickness of the fur and the surface of the leaves.

The painting distinguishes these materials through variations in colour, light and texture.

### The gesture
The young woman holds her garment partly open. This gesture draws our gaze while leaving its meaning uncertain.

### The laurel
The leaves surrounding her face help explain the traditional title Laura.

They may evoke poetry, love or virtue, but their presence is not enough to identify the sitter.''',
'''Giorgione ne construit pas seulement une ressemblance physique. Il crée une présence.

Les transitions lumineuses, le fond sombre et l’attitude de la jeune femme donnent au portrait une dimension intime.

Plusieurs interprétations ont été proposées, notamment autour de l’amour, du mariage et de la poésie.

Aucune ne doit être présentée comme définitive.

Une inscription au revers mentionne Giorgione et l’année 1506. Cette œuvre constitue donc un repère précieux pour comprendre sa carrière.''',
'''Giorgione does more than construct a physical likeness. He creates a presence.

The transitions of light, the dark background and the young woman’s attitude give the portrait an intimate dimension.

Several interpretations have been proposed, particularly concerning love, marriage and poetry.

None should be presented as definitive.

An inscription on the reverse mentions Giorgione and the year 1506. This work therefore provides a valuable reference point for understanding his career.''','https://artsandculture.google.com/asset/young-woman-%E2%80%9Claura%E2%80%9D-giorgione/2AHcYc7WLAap-g?hl=en')
tempest_steps=[
('Le ciel','The sky','''Un éclair traverse les nuages.

Cette lumière soudaine donne à la scène une tension qui contraste avec l’immobilité des personnages.

L’orage n’est pas seulement représenté : il transforme l’atmosphère du tableau.''','''Lightning cuts through the clouds.

This sudden light gives the scene a tension that contrasts with the stillness of the figures.

The storm is not simply depicted: it transforms the painting’s atmosphere.'''),
('L’homme','The man','''À gauche, un homme se tient debout, appuyé sur un bâton.

Son attitude paraît calme. Il ne semble pas engagé dans une action précise.

Son identité demeure incertaine.''','''On the left, a man stands leaning on a staff.

His attitude seems calm. He does not appear to be engaged in any specific action.

His identity remains uncertain.'''),
('Les colonnes brisées','The broken columns','''Derrière lui apparaissent des fragments de colonnes.

Ces éléments introduisent la présence de ruines dans un paysage vivant.

Ils ont suscité plusieurs interprétations symboliques. Il convient de les observer avant de leur attribuer une signification.''','''Fragments of columns appear behind him.

These elements introduce ruins into a living landscape.

They have prompted several symbolic interpretations. We should observe them before assigning them a meaning.'''),
('La femme et l’enfant','The woman and child','''À droite, une femme allaite son enfant.

Son regard se tourne vers nous.

Ce geste intime contraste avec la menace du ciel. La femme semble établir avec le spectateur une relation que l’homme ne partage pas.''','''On the right, a woman nurses her child.

She turns her gaze towards us.

This intimate gesture contrasts with the threatening sky. The woman seems to establish a relationship with the viewer that the man does not share.'''),
('La rivière et le pont','The river and bridge','''Le cours d’eau organise l’espace entre les deux figures.

Le pont conduit ensuite notre regard vers la ville.

Giorgione construit une continuité entre les premiers plans et l’horizon sans placer une action humaine au centre de la composition.''','''The watercourse organises the space between the two figures.

The bridge then leads our gaze towards the town.

Giorgione creates continuity between the foreground and the horizon without placing a human action at the centre of the composition.'''),
('La ville et la lumière','The town and the light','''Les bâtiments lointains se détachent sous le ciel d’orage.

Les verts, les bruns et les nuances lumineuses relient la végétation, l’eau, les constructions et les personnages.

Le paysage devient une présence qui donne son unité au tableau.''','''The distant buildings stand out beneath the stormy sky.

Greens, browns and luminous nuances link the vegetation, water, buildings and figures.

The landscape becomes a presence that gives the painting its unity.''')]
s=work('tempete','La Tempête','The Tempest','Quand le paysage prend la parole','When the landscape speaks','Vers 1506–1508','Gallerie dell’Accademia, Venise','Huile sur toile','82 × 73 cm',
'''Un éclair traverse le ciel.

Une femme allaite son enfant. Un homme se tient à quelques pas d’elle.

Entre eux, une rivière, des arbres, des ruines et une ville.

Que se passe-t-il exactement ?

Depuis des siècles, plusieurs interprétations sont proposées, sans qu’aucune ne fasse l’unanimité.

Pourtant, le tableau nous touche avant même que nous ayons compris son histoire.''',
'''Lightning cuts across the sky.

A woman nurses her child. A man stands a few steps away from her.

Between them are a river, trees, ruins and a town.

What exactly is happening?

For centuries, different interpretations have been proposed, with none commanding universal agreement.

Yet the painting moves us even before we have understood its story.''',
'\n\n'.join('### '+a+'\n'+c for a,b,c,e in tempest_steps),
'\n\n'.join('### '+b+'\n'+e for a,b,c,e in tempest_steps),
'''En 1530, Marcantonio Michiel décrit cette peinture dans la collection de Gabriele Vendramin.

Son témoignage identifie les principaux éléments visibles, mais ne fournit pas de récit permettant d’expliquer définitivement la scène.

Les historiens ont proposé des lectures bibliques, mythologiques, allégoriques et historiques.

L’incertitude ne doit pas empêcher l’observation.

L’une des grandes originalités de Giorgione réside dans sa capacité à donner une cohérence à l’image par les relations entre les couleurs, la lumière et la nature.

Le paysage n’est plus seulement le lieu dans lequel se déroule une histoire. Il devient l’un des sujets de la peinture.

Une histoire dont le sens nous échappe en partie, mais une atmosphère que nous pouvons immédiatement éprouver.

Avec La Tempête, Giorgione nous invite à regarder autrement.''',
'''In 1530, Marcantonio Michiel describes this painting in Gabriele Vendramin’s collection.

His account identifies the principal visible elements, but does not supply a narrative that definitively explains the scene.

Historians have proposed biblical, mythological, allegorical and historical readings.

Uncertainty should not prevent observation.

One of Giorgione’s great innovations lies in his ability to give the image coherence through the relationships between colours, light and nature.

The landscape is no longer simply the place where a story unfolds. It becomes one of painting’s subjects.

A story whose meaning partly eludes us, but an atmosphere we can immediately experience.

With The Tempest, Giorgione invites us to look differently.''','https://www.gallerieaccademia.it/opera/la-tempesta/')
s=work('philosophes','Les Trois Philosophes','The Three Philosophers','Regarder, observer, méditer','Look, observe, meditate','Vers 1504–1509','Kunsthistorisches Museum, Vienne','Huile sur toile','125,5 × 146,2 cm',
'''Trois hommes se tiennent devant une paroi rocheuse.

Le plus jeune est assis. Les deux autres sont debout.

Leurs attitudes et leurs instruments évoquent différentes manières d’interroger le monde.''',
'''Three men are gathered before a rock face.

The youngest is seated. The other two stand.

Their attitudes and instruments evoke different ways of questioning the world.''',
'''### Le jeune homme
Il tient des instruments de mesure et regarde vers la paroi rocheuse.

Son attitude suggère une observation attentive de la nature.

### L’homme au turban
Il se tient entre les deux autres personnages.

Sa position intermédiaire contribue à relier les figures, sans permettre de déterminer avec certitude son identité.

### Le personnage âgé
Il tient un document couvert de signes et un instrument.

Ces éléments évoquent les savoirs mathématiques et astronomiques.

### La roche et l’horizon
À gauche, la roche forme une masse sombre.

Plus loin, la lumière ouvre le paysage.

Ce contraste conduit notre regard de l’espace proche vers le monde extérieur.''',
'''### The young man
He holds measuring instruments and looks towards the rock face.

His attitude suggests close observation of nature.

### The man in a turban
He stands between the other two figures.

His intermediate position helps connect the figures, without allowing us to establish his identity with certainty.

### The older figure
He holds a document covered in signs and an instrument.

These elements evoke mathematical and astronomical knowledge.

### The rock and the horizon
On the left, the rock forms a dark mass.

Further away, light opens up the landscape.

This contrast leads our gaze from the immediate foreground towards the outside world.''',
'''Qui sont ces trois hommes ?

Des philosophes antiques, des astronomes, les représentants de différentes traditions intellectuelles ou les trois Mages ?

Les interprétations restent multiples.

Au-delà de leur identification, Giorgione représente des figures engagées dans une relation intellectuelle avec la nature.

Observer, mesurer, réfléchir : autant de gestes qui témoignent de la curiosité de la Renaissance pour le monde.

La peinture devient elle-même une invitation à penser.

Selon le témoignage de Marcantonio Michiel, Sebastiano del Piombo aurait participé à l’achèvement de l’œuvre.''',
'''Who are these three men?

Ancient philosophers, astronomers, representatives of different intellectual traditions, or the Three Magi?

Interpretations remain numerous.

Beyond their identification, Giorgione depicts figures engaged in an intellectual relationship with nature.

Observing, measuring, reflecting: these gestures testify to the Renaissance’s curiosity about the world.

Painting itself becomes an invitation to think.

According to Marcantonio Michiel’s account, Sebastiano del Piombo may have helped complete the work.''','https://zeitendernatur.khm.at/en/chapter-i-a-new-way-of-looking-at-the-world/')
s=work('vieille','La Vieille Femme','The Old Woman','Ce que le temps fait à la beauté','What time does to beauty','Vers 1506–1510','Gallerie dell’Accademia, Venise','Huile sur toile','68 × 59 cm',
'''Une femme âgée apparaît devant un fond sombre.

Son visage porte les marques du temps. Sa bouche est entrouverte.

Elle nous regarde et semble sur le point de nous parler.''',
'''An elderly woman appears against a dark background.

Her face bears the marks of time. Her mouth is slightly open.

She looks at us and seems about to speak.''',
'''### Le visage
Les rides, les cheveux clairsemés et les irrégularités de la peau ne sont pas dissimulés.

Giorgione représente le vieillissement sans chercher à idéaliser son modèle.

### Le regard
La femme ne détourne pas les yeux.

Elle établit une relation directe avec nous.

### La main
Son geste ramène notre attention vers sa poitrine et vers le petit papier qu’elle tient.

### Le message
Deux mots apparaissent : « Col tempo ».

Avec le temps.''',
'''### The face
Wrinkles, thinning hair and irregularities in the skin are not concealed.

Giorgione represents ageing without seeking to idealise his sitter.

### The gaze
The woman does not avert her eyes.

She establishes a direct relationship with us.

### The hand
Her gesture draws our attention back to her chest and the small piece of paper she holds.

### The message
Two words appear: “Col tempo”.

With time.''',
'''La Renaissance est souvent associée à la recherche de la beauté idéale.

Giorgione nous confronte ici à une autre réalité : celle d’un corps transformé par les années.

L’inscription donne à cette représentation une dimension universelle.

Le tableau peut être lu comme une méditation sur le vieillissement et la fragilité de la beauté physique.

La force de cette peinture tient également à la présence humaine du modèle.

Cette femme n’est pas seulement une image du temps qui passe. Elle nous regarde et nous invite à reconnaître notre propre condition.''',
'''The Renaissance is often associated with the pursuit of ideal beauty.

Here Giorgione confronts us with another reality: a body transformed by the years.

The inscription gives this representation a universal dimension.

The painting can be read as a meditation on ageing and the fragility of physical beauty.

Its power also lies in the sitter’s human presence.

This woman is more than an image of passing time. She looks at us and invites us to recognise our own condition.''','https://www.gallerieaccademia.it/opera/la-vecchia/')
s=work('venus','La Vénus endormie','Sleeping Venus','Le corps devient paysage','The body becomes landscape','Vers 1508–1510','Gemäldegalerie Alte Meister, Dresde','Huile sur toile','108,5 × 175 cm',
'''Une femme nue repose au milieu de la nature.

Ses yeux sont fermés. Son corps s’étend horizontalement devant un paysage de collines.

Rien ne semble troubler son sommeil.''',
'''A nude woman rests in nature.

Her eyes are closed. Her body stretches horizontally before a landscape of hills.

Nothing seems to disturb her sleep.''',
'''### La posture
Suivez les lignes du corps, depuis la tête jusqu’aux jambes.

La figure occupe presque toute la largeur du premier plan.

### Les collines
Observez maintenant les ondulations du paysage.

Certaines courbes semblent répondre à celles du corps féminin.

### Les matières
Les étoffes, la peau, la végétation et la terre se distinguent par leurs couleurs et leurs textures.

Ces différences participent à l’harmonie de l’ensemble.

### Les yeux fermés
Vénus ne nous regarde pas.

Elle semble étrangère à notre présence.''',
'''### The pose
Follow the lines of the body, from the head to the legs.

The figure occupies almost the entire width of the foreground.

### The hills
Now observe the undulations of the landscape.

Some curves seem to echo those of the female body.

### Materials
Fabrics, skin, vegetation and earth are distinguished by their colours and textures.

These differences contribute to the harmony of the whole.

### Closed eyes
Venus does not look at us.

She seems unaware of our presence.''',
'''Giorgione associe le nu féminin à un paysage dans lequel les formes humaines et naturelles se répondent.

La figure ne paraît pas simplement placée devant la nature. Elle participe à son rythme.

Cette composition constitue un jalon majeur de l’histoire du nu vénitien.

Elle ouvre notamment la voie à des représentations que Titien développera par la suite.

Selon un témoignage ancien, Titien est intervenu dans l’achèvement de l’œuvre.''',
'''Giorgione brings the female nude together with a landscape in which human and natural forms echo one another.

The figure does not seem merely placed before nature. She shares its rhythm.

This composition marks a major milestone in the history of the Venetian nude.

It notably paves the way for representations that Titian will later develop.

According to an early account, Titian helped complete the work.''','https://artsandculture.google.com/asset/sleeping-venus/xgFm1GCECrnfQA?hl=en')

# Comparaisons : les œuvres de référence conservent leur propre attribution.
for id,artist,title,en,date,place,medium,dim,url in [
 ('bellini','Giovanni Bellini','Saint François au désert','Saint Francis in the Desert','Vers 1475–1480','The Frick Collection, New York','Huile sur panneau','124,4 × 141,9 cm','https://www.frick.org/exhibitions/bellini'),
 ('joconde','Léonard de Vinci','La Joconde','Mona Lisa','Vers 1503–1519','Musée du Louvre, Paris','Huile sur panneau de peuplier','79,4 × 53,4 cm','https://collections.louvre.fr/ark:/53355/cl010062370'),
 ('urbino','Titien','La Vénus d’Urbin','Venus of Urbino','1538','Galeries des Offices, Florence','Huile sur toile','119 × 165 cm','https://www.uffizi.it/en/artworks/venus-urbino-titian'),
 ('concert','Titien','Le Concert champêtre','The Pastoral Concert','Vers 1509','Musée du Louvre, Paris','Huile sur toile','105 × 137 cm','https://collections.louvre.fr/ark:/53355/cl010062281')]:
 d['library'].append(dict(id=id,artist=artist,title=title,titleEN=en,date=date,location=place,technique=medium,dimensions=dim,image='images/giorgione/'+id+'.jpg',noticeUrl=url,credit={}))
def compare(id,title,en,a,b,fr,eng):
 s={'id':id,'type':'comparaison-detaillee','title':title,'titleEN':en,'intro':fr,'introEN':eng,'columns':[]}
 for wid in [a,b]:
  w=next(w for w in d['library'] if w['id']==wid)
  s['columns'].append(dict(workId=wid,title=w['title'],titleEN=w['titleEN'],details=[]))
 d['sections'].append(s)
compare('regards-bellini','Regards croisés — Bellini et Giorgione : la nature comme présence','Comparing views — Bellini and Giorgione: nature as a presence','bellini','tempete',
'''Chez Giovanni Bellini, la nature participe déjà à l’expérience spirituelle de saint François.

Giorgione prolonge cette relation entre l’être humain et son environnement, dans une composition dont le récit est moins explicite.

Comparer la place des figures, l’étendue du paysage et la circulation de la lumière.''',
'''In Giovanni Bellini’s painting, nature already participates in Saint Francis’s spiritual experience.

Giorgione extends this relationship between human beings and their environment in a composition whose narrative is less explicit.

Compare the placement of the figures, the extent of the landscape and the movement of light.''')
compare('regards-leonard','Regards croisés — Léonard et Giorgione : la disparition des contours','Comparing views — Leonardo and Giorgione: dissolving contours','joconde','laura',
'''Observez les transitions entre les parties éclairées et les ombres des visages.

Les formes apparaissent progressivement, sans séparation brutale.

Ce rapprochement permet d’aborder le sfumato de Léonard et les recherches tonales de Giorgione.

Ce rapprochement visuel ne permet pas d’affirmer une rencontre ou une transmission directe entre les deux peintres.''',
'''Observe the transitions between the illuminated parts and the shadows of the faces.

Forms emerge gradually, without abrupt separation.

This comparison introduces Leonardo’s sfumato and Giorgione’s tonal explorations.

This visual comparison does not establish a meeting or direct transmission between the two painters.''')
compare('regards-temps','Regards croisés — Giorgione face à Giorgione : la jeunesse et le temps','Comparing views — Giorgione and Giorgione: youth and time','laura','vieille',
'''Deux femmes, deux âges de la vie, deux présences.

Dans Laura, la douceur du modelé et les matières accompagnent la représentation de la jeunesse.

Dans La Vieille Femme, la peinture révèle les transformations du visage et du corps.

L’une entretient une distance avec le spectateur. L’autre nous interpelle directement.

Cette comparaison montre que Giorgione ne cherche pas uniquement à représenter la beauté idéale. Il s’intéresse aussi à la présence humaine.

Ce rapprochement est pédagogique : rien ne permet d’affirmer que les deux tableaux ont été conçus comme des pendants.''',
'''Two women, two ages of life, two presences.

In Laura, soft modelling and materials accompany the depiction of youth.

In The Old Woman, painting reveals the transformations of face and body.

One maintains a distance from the viewer. The other addresses us directly.

This comparison shows that Giorgione does not seek only to represent ideal beauty. He is also interested in human presence.

This is a teaching comparison: there is no evidence that the two paintings were conceived as pendants.''')
compare('regards-titien','Regards croisés — Giorgione et Titien : du sommeil au regard','Comparing views — Giorgione and Titian: from sleep to the gaze','venus','urbino',
'''Une posture proche, mais deux relations différentes avec le spectateur.

Chez Giorgione, Vénus dort dans la nature.

Chez Titien, elle repose dans un intérieur et nous regarde.

Le spectateur, simple témoin chez Giorgione, devient un interlocuteur chez Titien.

Cette comparaison montre comment une invention picturale peut être reprise et transformée.''',
'''A similar pose, but two different relationships with the viewer.

In Giorgione, Venus sleeps in nature.

In Titian, she reclines in an interior and looks at us.

The viewer, a mere witness in Giorgione, becomes an interlocutor in Titian.

This comparison shows how a pictorial invention can be taken up and transformed.''')
d['sections'].append(libre('heritage','Héritage de Giorgione','Giorgione’s legacy',
'''Giorgione n’a inventé ni le paysage, ni le portrait, ni la peinture à l’huile.

Son originalité réside dans la manière dont il réunit ces possibilités pour construire un langage pictural singulier.

Il donne une importance nouvelle aux relations entre les figures et la nature, à l’atmosphère et à la suggestion.

Ses recherches trouvent un prolongement chez Titien et Sebastiano del Piombo, puis plus largement dans la tradition picturale vénitienne.

Malgré la brièveté de sa carrière, il participe à une transformation durable de la peinture.

Devant une peinture de Giorgione, prenons le temps d’observer les couleurs, la lumière, les silences et les relations entre les formes.

Tout comprendre n’est pas toujours nécessaire pour commencer à voir.''',
'''Giorgione invented neither landscape, nor portraiture, nor oil painting.

His originality lies in the way he brings these possibilities together to construct a distinctive pictorial language.

He gives new importance to the relationships between figures and nature, to atmosphere and suggestion.

His explorations are continued by Titian and Sebastiano del Piombo, and more widely within the Venetian painting tradition.

Despite the brevity of his career, he contributes to a lasting transformation of painting.

Before a painting by Giorgione, let us take time to observe the colours, the light, the silences and the relationships between forms.

Understanding everything is not always necessary to begin to see.'''))
def optional(id,title,en,fr,eng,workid=None):
 s=libre(id,title,en,fr,eng,collapsible=True)
 if workid:s['blocks'][0]['workId']=workid
 d['sections'].append(s);return s
optional('sous-la-peinture','Pour aller plus loin — Sous la peinture : comment étudier un tableau ?','Further exploration — Beneath the paint: how do we study a painting?',
'''### La radiographie
Les rayons X traversent les matériaux de façon différente. L’image obtenue peut révéler des changements de composition sous la surface visible.

### La réflectographie infrarouge
Elle peut rendre perceptibles certains dessins préparatoires sous les couches de peinture. Tous les pigments et tous les dessins ne réagissent pas de la même façon.

### Les repentirs
Ce sont des changements apportés par le peintre au cours du travail. Ils renseignent sur la création, sans livrer à eux seuls le sens de l’œuvre.

### L’étude des couches picturales
L’observation et, lorsque cela se justifie, de minuscules prélèvements permettent d’étudier la succession des couches et certains matériaux.

### Les restaurations
Elles étudient et traitent l’état matériel du tableau. Les interventions anciennes font elles-mêmes partie de son histoire.

Ces techniques apportent des informations sur la création et l’histoire matérielle d’une œuvre. Elles ne permettent pas toujours de résoudre son attribution ou sa signification.

### La Tempête — Sous la surface du tableau
Les examens radiographiques ont révélé une modification importante de la composition : une figure féminine occupait initialement la zone où apparaît aujourd’hui l’homme.

Cette découverte permet de comprendre que le peintre a fait évoluer son projet au cours de son travail.

Elle ne permet cependant pas d’affirmer que le tableau était dépourvu de sujet précis.

Il s’agit d’un repentir pictural. Une publication du Bollettino d’Arte mentionne cette figure sous-jacente ; le Technical Bulletin de la National Gallery documente la radiographie de 1939.

### La Vénus endormie — Le Cupidon disparu
Les témoignages anciens mentionnent la présence d’un Cupidon, aujourd’hui invisible. Web Gallery of Art indique qu’il a été recouvert en 1843. La chronologie précise de cette intervention doit encore être confirmée par une documentation scientifique ou muséale avant intégration définitive.

Ce détail permet d’aborder l’évolution matérielle des tableaux au fil des siècles.''',
'''### X-radiography
X-rays pass differently through different materials. The resulting image can reveal changes in composition beneath the visible surface.

### Infrared reflectography
It can reveal certain preparatory drawings beneath paint layers. Not all pigments and drawings respond in the same way.

### Pentimenti
These are changes made by the painter during work. They shed light on creation without revealing the work’s meaning by themselves.

### Studying paint layers
Observation and, when justified, tiny samples allow the sequence of layers and certain materials to be studied.

### Restoration
Restoration studies and treats the painting’s material condition. Earlier interventions themselves form part of its history.

These techniques provide information about a work’s creation and material history. They cannot always settle its attribution or meaning.

### The Tempest — Beneath the surface
X-ray examinations have revealed an important change to the composition: a female figure originally occupied the area where the man now appears.

This discovery helps us understand that the painter developed his project as he worked.

It does not, however, establish that the painting had no specific subject.

This is a pentimento. A publication in the Bollettino d’Arte mentions this underlying figure; the National Gallery Technical Bulletin documents the 1939 X-radiograph.

### Sleeping Venus — The vanished Cupid
Early accounts mention a Cupid that is no longer visible. Web Gallery of Art states that it was painted over in 1843. The precise chronology of this intervention still requires confirmation in scientific or museum documentation before final integration.

This detail introduces the changes paintings undergo over the centuries.''')
optional('attribution','Pour aller plus loin — À qui appartient le tableau ?','Further exploration — Whose painting is it?',
'''Le Concert champêtre, vers 1509, musée du Louvre.

Deux hommes vêtus et deux femmes nues partagent un paysage.

La musique, la nature et les figures composent une scène dont le sens demeure ouvert.

Longtemps associé à Giorgione, le tableau est aujourd’hui attribué à Titien par le Louvre.

Cette proximité témoigne des recherches communes menées par les peintres vénitiens au début du XVIe siècle.

L’attribution d’une œuvre repose sur un ensemble d’indices : documents, style, technique, provenance et examens scientifiques.''',
'''The Pastoral Concert, around 1509, Musée du Louvre.

Two clothed men and two nude women share a landscape.

Music, nature and figures form a scene whose meaning remains open.

Long associated with Giorgione, the painting is now attributed to Titian by the Louvre.

This closeness reflects shared explorations by Venetian painters in the early sixteenth century.

A work’s attribution rests on a body of evidence: documents, style, technique, provenance and scientific examinations.''','concert')
optional('fondaco','Pour aller plus loin — Le Fondaco dei Tedeschi','Further exploration — The Fondaco dei Tedeschi',
'''En 1508, Giorgione participe au décor extérieur du Fondaco dei Tedeschi, près du Rialto. Cet édifice appartenant à l’État vénitien accueillait les marchands allemands. Il est reconstruit après l’incendie de 1505.

Giorgione travaille sur la façade du Grand Canal ; Titien décore le côté des Mercerie. Cette proximité de chantier permet d’évoquer leurs recherches dans le cadre d’une commande publique, sans supposer que toutes leurs interventions sont réalisées ensemble.

La Nuda, fragment de fresque conservé aux Gallerie dell’Accademia, provient de la façade du Grand Canal. La notice du musée indique son détachement en 1937.

Les fragments conservés et les gravures anciennes témoignent d’un décor très dégradé. Ils ne permettent pas une restitution visuelle certaine de l’ensemble.

Giorgione ne se consacrait donc pas uniquement aux petits tableaux destinés aux collectionneurs.''',
'''In 1508, Giorgione contributes to the exterior decoration of the Fondaco dei Tedeschi near the Rialto. Owned by the Venetian state, the building accommodated German merchants. It was rebuilt after the fire of 1505.

Giorgione works on the Grand Canal façade; Titian decorates the Mercerie side. Their work on the same building allows us to consider their explorations in a public commission, without assuming that all their interventions were collaborative.

La Nuda, a fresco fragment preserved at the Gallerie dell’Accademia, comes from the Grand Canal façade. The museum’s entry dates its removal to 1937.

Surviving fragments and old engravings record a severely deteriorated decoration. They do not allow a certain visual reconstruction of the whole.

Giorgione therefore did not devote himself only to small paintings for collectors.''')

# Les trois médaillons sont rattachés à la première rubrique, avant les œuvres.
def medal(id,title,en,fr,eng):
 d['medallions'].append(dict(id=id,kind='recit',target='medaillons',title=title,titleEN=en,text=fr,textEN=eng))
medal('vie','Sa vie','His life',
'''### Une vie courte, une révolution durable
Né à Castelfranco Veneto vers 1477-1478, Giorgione appartient à une génération qui renouvelle profondément la peinture vénitienne.

Sa formation est traditionnellement rapprochée de Giovanni Bellini.

Les documents relatifs à sa carrière sont rares. Ils témoignent néanmoins de commandes publiques importantes, notamment pour le palais des Doges et le Fondaco dei Tedeschi.

Il meurt de la peste en 1510.

Après sa mort, Isabelle d’Este cherche à acquérir l’une de ses peintures, signe de l’intérêt que son œuvre suscite déjà auprès des collectionneurs.

### Courte chronologie
- Vers 1477–1478 : naissance à Castelfranco Veneto ; date incertaine.
- 1506 : inscription au revers de Laura.
- 1507–1508 : commande pour le palais des Doges.
- 1508 : fresques du Fondaco dei Tedeschi.
- 1510 : mort à Venise.''',
'''### A short life, a lasting revolution
Born in Castelfranco Veneto around 1477–1478, Giorgione belongs to a generation that profoundly renews Venetian painting.

His training is traditionally associated with Giovanni Bellini.

Documents concerning his career are rare. Nevertheless, they record important public commissions, notably for the Doge’s Palace and the Fondaco dei Tedeschi.

He dies of plague in 1510.

After his death, Isabella d’Este seeks to acquire one of his paintings, a sign of collectors’ early interest in his work.

### A short chronology
- Around 1477–1478: born in Castelfranco Veneto; date uncertain.
- 1506: inscription on the reverse of Laura.
- 1507–1508: commission for the Doge’s Palace.
- 1508: frescoes at the Fondaco dei Tedeschi.
- 1510: dies in Venice.''')
medal('venise','Venise autour de 1500','Venice around 1500',
'''### Une ville ouverte sur le monde
Venise est un carrefour commercial, culturel et intellectuel.

Les livres, les objets précieux et les idées circulent dans la ville.

À côté des commandes religieuses et publiques se développe une clientèle privée qui rassemble des tableaux dans ses demeures.

Ces œuvres peuvent être contemplées, commentées et discutées.

La peinture dialogue avec la poésie, la musique, la philosophie et les textes antiques.

Ce contexte favorise l’émergence de compositions plus intimes et parfois ouvertes à plusieurs interprétations.''',
'''### A city open to the world
Venice is a commercial, cultural and intellectual crossroads.

Books, precious objects and ideas circulate through the city.

Alongside religious and public commissions, a private clientele develops, collecting paintings in their homes.

These works can be contemplated, commented on and discussed.

Painting engages with poetry, music, philosophy and ancient texts.

This context encourages more intimate compositions, sometimes open to several interpretations.''')
medal('maniere','Sa manière de peindre','His way of painting',
'''### Construire par la couleur
Chez Giorgione, les couleurs ne servent pas uniquement à remplir des formes préalablement définies.

Leurs rapports contribuent à construire les volumes, la profondeur et l’atmosphère.

Une forme claire se détache d’une zone sombre. Une nuance devient progressivement plus froide ou moins contrastée. Un contour s’adoucit.

Ces transitions relient les différents éléments du tableau.

C’est l’un des principes de la peinture tonale vénitienne.

### Comparer avec Botticelli
Regardez le contour du visage dans un portrait de Botticelli, puis les passages entre la joue et l’ombre dans Laura. Le dessin peut rendre le bord d’une forme très lisible ; les rapports de tons peuvent faire émerger son volume. Les deux moyens se combinent chez les peintres de Florence comme chez ceux de Venise : il ne s’agit pas d’opposer deux écoles de façon absolue.''',
'''### Building through colour
In Giorgione’s painting, colours do more than fill previously defined forms.

Their relationships help construct volume, depth and atmosphere.

A light form stands out against a dark area. A hue gradually becomes cooler or less contrasted. A contour softens.

These transitions connect the different elements of the painting.

This is one of the principles of Venetian tonal painting.

### Comparing with Botticelli
Look at the outline of the face in a portrait by Botticelli, then the passages between cheek and shadow in Laura. Drawing can make the edge of a form very clear; relationships of tone can bring out its volume. Both approaches combine in Florentine as well as Venetian painting: the two schools should not be treated as absolute opposites.''')

d['sections'].append(libre('lieux','Lieux et musées','Places and museums',
'''Castelfranco Veneto — Cathédrale : Le Retable de Castelfranco.

Venise — Gallerie dell’Accademia : La Tempête, La Vieille Femme et le fragment La Nuda.

Vienne — Kunsthistorisches Museum : Laura et Les Trois Philosophes.

Dresde — Gemäldegalerie Alte Meister : La Vénus endormie.

Paris — Musée du Louvre : Le Concert champêtre, attribué à Titien.

Les salles et les conditions de présentation peuvent changer : consulter les musées avant une visite.''',
'''Castelfranco Veneto — Cathedral: The Castelfranco Altarpiece.

Venice — Gallerie dell’Accademia: The Tempest, The Old Woman and the La Nuda fragment.

Vienna — Kunsthistorisches Museum: Laura and The Three Philosophers.

Dresden — Gemäldegalerie Alte Meister: Sleeping Venus.

Paris — Musée du Louvre: The Pastoral Concert, attributed to Titian.

Gallery locations and display conditions may change: consult the museums before visiting.'''))
sources=[
 ('Gallerie dell’Accademia — La Tempête','https://www.gallerieaccademia.it/opera/la-tempesta/'),
 ('Kunsthistorisches Museum — Laura (notice publiée par le musée sur Google Arts & Culture)','https://artsandculture.google.com/asset/young-woman-%E2%80%9Claura%E2%80%9D-giorgione/2AHcYc7WLAap-g?hl=en'),
 ('Kunsthistorisches Museum — Les Trois Philosophes','https://zeitendernatur.khm.at/en/chapter-i-a-new-way-of-looking-at-the-world/'),
 ('Staatliche Kunstsammlungen Dresden — Sleeping Venus (notice du musée)','https://artsandculture.google.com/asset/sleeping-venus/xgFm1GCECrnfQA?hl=en'),
 ('Musée Casa Giorgione — La Pala','https://www.museocasagiorgione.it/index.php?area=61&lingua=4&menu=49'),
 ('Musée du Louvre — Le Concert champêtre','https://collections.louvre.fr/ark:/53355/cl010062281'),
 ('Gallerie dell’Accademia — La Nuda','https://www.gallerieaccademia.it/opera/la-nuda/'),
 ('Catalogue du ministère italien de la Culture — La Nuda','https://catalogo.beniculturali.it/detail/HistoricOrArtisticProperty/0500401953'),
 ('Treccani — Giorgione','https://www.treccani.it/enciclopedia/giorgione/'),
 ('Jill Dunkerton — National Gallery Technical Bulletin, 2010','https://www.nationalgallery.org.uk/media/15400/dunkerton_2010.pdf'),
 ('Giorgio Castelfranco, « Note su Giorgione », Bollettino d’Arte, 1955, IV, p. 298–310, notamment p. 303','https://bollettinodarte.cultura.gov.it/wp-content/uploads/Importer/1481044910161_05_-_Castelfranco_298.pdf'),
 ('Web Gallery of Art — Sleeping Venus (source secondaire, repeint du Cupidon à confirmer)','https://www.wga.hu/html/g/giorgion/various/venus.html'),
 ('Catalogue photographique — radiographie de La Tempête, fonds Morassi','https://catalogo.cultura.gov.it/detail/Veneto/PhotographicHeritage/CRV-F_0031668'),
 ('National Gallery — Giorgione : carrière, peste et lettres d’Isabelle d’Este','https://www.nationalgallery.org.uk/artists/giorgione')]
biblioFR='''Enrico Maria dal Pozzolo, Giorgione, Actes Sud.

Ouvrage présent dans la bibliothèque personnelle du responsable éditorial. Non consulté pour cette livraison ; pages et interprétations précises à ajouter après consultation.

### Sources documentaires
'''+ '\n\n'.join('['+t+']('+u+')' for t,u in sources)
biblioEN='''Enrico Maria dal Pozzolo, Giorgione, Actes Sud.

Held in the editorial director’s personal library. Not consulted for this delivery; precise page references and interpretations will be added after consultation.

### Documentary sources
'''+ '\n\n'.join('['+t+']('+u+')' for t,u in sources)

manifest=json.loads((ROOT/'images-manifest.json').read_text())
for id,artist,title,en,date,place,medium,dim,url in [
 ('venise',"Jacopo de’ Barbari",'Vue de Venise','View of Venice','1500','Museo Correr, Venise','Xylographie en six feuilles',None,'https://correr.visitmuve.it/'),
 ('portrait','Giorgione','Autoportrait en David, identification traditionnelle','Self-Portrait as David, traditional identification','Vers 1508–1510','Herzog Anton Ulrich-Museum, Brunswick','Huile sur toile',None,'https://3landesmuseen-braunschweig.de/herzog-anton-ulrich-museum/veranstaltung/giorgione'),
 ('botticelli','Sandro Botticelli','Portrait idéal d’une jeune femme','Idealised Portrait of a Lady','Vers 1480–1485','Städel Museum, Francfort','Tempera sur bois',None,'https://sammlung.staedelmuseum.de/en/work/idealised-portrait-of-a-lady')]:
 if id in manifest:d['library'].append(dict(id=id,artist=artist,title=title,titleEN=en,date=date,location=place,technique=medium,dimensions=dim,image='images/giorgione/'+id+'.jpg',noticeUrl=url,credit={}))
d['artist']['portrait']='images/giorgione/portrait-detoure.png'
d['artist']['bio']+=' Portrait : Autoportrait en David, identification traditionnelle (Brunswick), détouré à partir de la reproduction.'
d['artist']['bioEN']+=' Portrait: Self-Portrait as David, traditional identification (Braunschweig), cut out from the reproduction.'
d['appearance'].update(showPortrait=True,portraitStyle='fade')
d['medallions'][1].update(photo='images/giorgione/venise.jpg',photoWorkId='venise',photoCaption='Jacopo de’ Barbari — Vue de Venise, 1500.',photoCaptionEN='Jacopo de’ Barbari — View of Venice, 1500.')
d['medallions'][2].update(photo='images/giorgione/botticelli.jpg',photoWorkId='botticelli')
d['medallions'][2]['text']+='\n\n[Revoir Laura](giorgione.html#section-2).'
d['medallions'][2]['textEN']+='\n\n[Return to Laura](giorgione.html#section-2).'
plain=lambda s:html.unescape(re.sub('<[^>]+>','',s)).strip()
credits=[]
for w in d['library']:
 a=manifest[w['id']];m=a['extmetadata'];lic=m.get('LicenseShortName',{}).get('value','');url=a['descriptionurl'].split('?')[0]
 source=plain(m.get('Credit',{}).get('value',''))
 photographer='Sailko' if w['id']=='vieille' else ''
 w['credit']={'artist':w['artist'],'source':w['location'],'sourceUrl':url,'license':lic,'photographer':photographer,'originalReference':source}
 from PIL import Image
 iw,ih=Image.open(ROOT.parents[1]/w['image']).size
 w.update({'imageWidth':iw,'imageHeight':ih,'sourceWidth':a['width'],'sourceHeight':a['height'],'reproductionUrl':a['url'],'reproductionSourceUrl':url,'workStatus':'Domaine public / Public domain','reproductionStatus':lic,'licenseUrl':m.get('LicenseUrl',{}).get('value',''),'alt':w['title'],'altEN':w['titleEN']})
 if w['id']=='venus':w['attribution']='Giorgione ; participation de Titien à l’achèvement selon un témoignage ancien'
 if w['id']=='concert':w['artistIds']=['titien']
 elif w['artist']=='Giorgione':w['artistIds']=['giorgione']
 credits.append(f"{w['artist']} — {w['title']} / {w['titleEN']} · {w['date']} · {w['technique']} · {w['dimensions'] or 'Dimensions à confirmer / dimensions to confirm'} · {w['location']}\nNotice / Collection entry : {w['noticeUrl']}\nReproduction : [{w['title']}]({url})\nŒuvre / Artwork : domaine public / public domain. Reproduction : {lic}. "+('Photo: Sailko. Redimensionnement uniquement / resized only.' if photographer else 'Photographe individuel non identifié / individual photographer not identified in the retrieved metadata.')+'\nSource: '+source)

# Coordonnées en pourcentage de la photographie complète ; les cadrages référencent le même fichier.
def rect(x1,y1,x2,y2):return {'type':'rect','x1':x1,'y1':y1,'x2':x2,'y2':y2,'color':'#B3A07B','width':1,'opacity':1}
temp=next(s for s in works if s['workId']=='tempete');temp['layout']='stacked'
crops=[(.18,0,.68,.40),(.0,.48,.28,.52),(.18,.37,.28,.26),(.58,.50,.40,.34),(.28,.39,.45,.43),(.23,.18,.60,.40)]
boxes=[(38,10,73,30),(1,55,22,97),(22,41,38,61),(59,52,96,81),(31,42,70,78),(30,24,80,48)]
temp['guidedSteps']=[]
for (title,en,text,eng),crop,box in zip(tempest_steps,crops,boxes):
 a=next(w for w in d['library'] if w['id']=='tempete');x,y,w,h=crop
 temp['guidedSteps'].append(dict(title=title,titleEN=en,text=text,textEN=eng,shapes=[rect(*box)],stepCrop=dict(x=x,y=y,w=w,h=h,ratio=a['imageWidth']/a['imageHeight'],image='images/giorgione/tempete.jpg')))
annotations={
 'castelfranco':[('Axe vertical','Vertical axis',(48,4,52,84)),('Organisation des figures','Arrangement of the figures',(8,4,93,91)),('Blason Costanzo','Costanzo coat of arms',(39,64,61,79)),('Plans du paysage','Layers of landscape',(62,22,99,42))],
 'laura':[('Modelé du visage','Modelling of the face',(27,28,58,56)),('Lumière et ombre','Light and shadow',(28,32,49,49)),('Fourrure et carnation','Fur and flesh',(39,54,78,92)),('Laurier','Laurel',(53,5,96,41))],
 'philosophes':[('Instruments du jeune homme','The young man’s instruments',(45,60,58,73)),('Document du personnage âgé','The older man’s document',(83,39,99,60)),('Trois figures','Three figures',(42,22,99,96)),('Roche et horizon','Rock and horizon',(2,1,65,58))],
 'vieille':[('Regard','Gaze',(43,39,52,44)),('Marques du vieillissement','Signs of ageing',(41,35,57,51)),('Geste de la main','Hand gesture',(39,59,61,75)),('Col tempo','Col tempo',(31,62,43,69))],
 'venus':[('Horizontalité du corps','The body’s horizontal axis',(7,32,99,89)),('Collines','Hills',(25,3,95,36)),('Figure et paysage','Figure and landscape',(4,17,99,91))]}
for s in works:
 if s['workId']=='tempete':continue
 s['guidedSteps']=[dict(title=t,titleEN=e,text='Observez ce repère dans la reproduction complète.',textEN='Observe this feature in the complete reproduction.',shapes=[rect(*b)]) for t,e,b in annotations[s['workId']]]
 if s['workId']=='castelfranco':
  s['guidedSteps'][0]['shapes'][0].update(type='line',x1=50,y1=5,x2=50,y2=82)
  s['guidedSteps'][1].update(title='Organisation triangulaire',titleEN='Triangular arrangement')
  s['guidedSteps'][1]['shapes'][0].update(type='triangle',x1=12,y1=5,x2=91,y2=91)

# Les blocs libres natifs évitent le conteneur inline-block du composant œuvre,
# dont la largeur s'annule à l'export lors d'un cadrage par étape (test reproduit).
# Ils distinguent aussi l'introduction de « À regarder » sans changer les textes.
for s in works:
 frintro,frlook=s['look'].split('### ',1)
 enintro,enlook=s['lookEN'].split('### ',1)
 # La Tempête utilise les mêmes intertitres que les autres œuvres.
 s['type']='libre';s['layout']='stacked'
 s['blocks']=[dict(workId=s['workId'],text=frintro.strip(),textEN=enintro.strip(),guidedSteps=s.pop('guidedSteps'),traceImagePath='images/giorgione/'+s['workId']+'.jpg'),
  dict(title='À regarder',titleEN='Look closely',text='### '+frlook,textEN='### '+enlook),
  dict(title='À comprendre',titleEN='Understanding',text=s['understand'],textEN=s['understandEN'])]
 for key in ['look','lookEN','understand','understandEN']:s.pop(key,None)

d['sections'].append(libre('sources','Bibliographie, sources et crédits','Bibliography, sources and credits',biblioFR+'\n\n### Images et crédits\n\n'+'\n\n'.join(credits),biblioEN+'\n\n### Images and credits\n\n'+'\n\n'.join(credits)))
next(w for w in d['library'] if w['id']=='vieille')['noticeUrl']='https://www.gallerieaccademia.it/opera/la-vecchia/'
for m in d['medallions']:
 m['icon']='images/giorgione/icone-livre.png'
 wid=m.get('photoWorkId')
 if wid:
  w=next(w for w in d['library'] if w['id']==wid)
  m.update(photoCredit=w['credit']['originalReference'],photoLicense=w['credit']['license'],photoSource=w['reproductionSourceUrl'])
(ROOT/'artiste-giorgione-FR-EN.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
(ROOT/'credits-images.json').write_text(json.dumps([w for w in d['library']],ensure_ascii=False,indent=2)+'\n')
for lang in ['fr','en']:
 texts=[]
 def walk(o):
  if isinstance(o,dict):
   for k,v in o.items():
    if isinstance(v,str) and k in (['intro','bio','look','understand','text','title','thesis'] if lang=='fr' else ['introEN','bioEN','lookEN','understandEN','textEN','titleEN','thesisEN']):texts.append(v)
    elif isinstance(v,(dict,list)):walk(v)
  elif isinstance(o,list):
   for v in o:walk(v)
 walk(d);(ROOT/('textes-'+lang.upper()+'.md')).write_text('\n\n'.join(texts)+'\n')
print('JSON construit :',len(works),'œuvres,',len(d['sections']),'rubriques,',len(d['library']),'reproductions')

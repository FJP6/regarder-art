# Contrôles de livraison

Les répertoires `1080x1920`, `324x576` et `360x640` contiennent les 22 affichages de texte et les deux frises, calculés par le moteur de rendu. `mp4-*` contient les captures extraites des quatre fichiers encodés par FFmpeg, une par affichage distinct, aux mêmes trois résolutions.

Les planches `planche-fr.jpg`, `planche-en.jpg` et `tous-ecrans-*.jpg` donnent l’ensemble des écrans. `textes-natifs-*.jpg` rassemble les zones de texte à leur résolution de production, sans réduction. Les images du bronze et l’identité des détails ont été examinées avant le rendu ; les compositions des deux langues et les deux tailles mobiles ont été examinées sur ces planches. La frise complète a aussi été examinée en pleine résolution.

`verification.json` consigne les contrôles géométriques. Les glyphes avec leur ombre restent dans X100–850 / Y1190–1430, avec ancre X475/Y1210 et deux lignes maximum. Les textes et les reproductions des frises sont dans X100–850 / Y280–1370. Chaque paire de rectangles de contenu est séparée d’au moins 8 px ; les traits de raccord à l’axe ne sont pas traités comme des collisions de contenu. Noms 48 px, commentaires 38 px, dates 32 px ; tous présents pendant les sept secondes.

`ffprobe.json` conserve les résultats complets des quatre fichiers. `verify.py` compte réellement les images et décode chaque flux avec FFmpeg `-xerror` : 1950 images par capsule, 210 par frise. Aucun flux audio. Le test d’import Movavi n’a pas été effectué ; le format livré est le format standard H.264 High/yuv420p/MP4 demandé.

Correction avant export : resserrement de la largeur maximale des mots pour absorber complètement l’ombre de « Les gestes propagent l’effroi ». Aucun autre écran du site ou d’une capsule existante n’a été retouché.

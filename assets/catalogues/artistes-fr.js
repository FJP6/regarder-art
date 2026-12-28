const artists=[
  {
    "name": "Cimabue",
    "discipline": "peinture",
    "image": "assets/images/portraits/cimabue.webp",
    "alt": "Portrait de Cimabue en sépia",
    "dates": "Vers 1240 – vers 1302",
    "description": "Les figures gagnent une présence nouvelle.",
    "link": "cimabue.html",
    "order": 0,
    "sortName": "Cimabue",
    "addedAt": "2026-10-10T18:12:58+02:00",
    "recent": false,
    "chronologyOrder": 0
  },
  {
    "name": "Giotto",
    "discipline": "peinture",
    "image": "assets/images/portraits/giotto.webp",
    "alt": "Portrait gravé de Giotto",
    "dates": "Vers 1267 – 1337",
    "description": "Les récits prennent corps, les gestes deviennent des émotions.",
    "link": "giotto.html",
    "order": 1,
    "sortName": "Giotto",
    "addedAt": "2026-10-10T18:12:58+02:00",
    "recent": false,
    "chronologyOrder": 1
  },
  {
    "name": "Brunelleschi",
    "discipline": "architecture",
    "image": "assets/images/portraits/brunelleschi.png",
    "alt": "Monument à Filippo Brunelleschi, sculpture de Luigi Pampaloni (1830), photographie Francesco Bini",
    "dates": "1377 – 1446",
    "description": "Des proportions qui donnent à l’espace son rythme.",
    "link": "brunelleschi.html",
    "order": 2,
    "sortName": "Brunelleschi",
    "addedAt": "2026-10-10T18:12:58+02:00",
    "recent": false,
    "chronologyOrder": 2
  },
  {
    "name": "Donatello",
    "discipline": "sculpture",
    "image": "assets/images/portraits/donatello.png",
    "alt": "Portrait en relief de Donatello",
    "dates": "Vers 1386 – 1466",
    "description": "La sculpture explore les corps, le relief et l’expression.",
    "link": "donatello.html",
    "order": 6,
    "sortName": "Donatello",
    "addedAt": "2026-10-10T18:12:58+02:00",
    "recent": false,
    "chronologyOrder": 3
  },
  {
    "name": "Fra Angelico",
    "discipline": "peinture",
    "image": "assets/images/portraits/fra-angelico.png",
    "alt": "Portrait gravé de Fra Angelico",
    "dates": "Vers 1395 – 1455",
    "description": "La lumière donne au sacré une présence sensible.",
    "link": "fra-angelico.html",
    "order": 5,
    "sortName": "Fra Angelico",
    "addedAt": "2026-10-10T18:12:58+02:00",
    "recent": false,
    "chronologyOrder": 4
  },
  {
    "name": "Masaccio",
    "discipline": "peinture",
    "image": "assets/images/portraits/masaccio.png",
    "alt": "Autoportrait présumé de Masaccio",
    "dates": "1401 – 1428",
    "description": "Des corps qui ont du poids dans un espace crédible.",
    "link": "masaccio.html",
    "order": 4,
    "sortName": "Masaccio",
    "addedAt": "2026-11-15T12:00:00+02:00",
    "recent": true,
    "chronologyOrder": 5
  },
  {
    "name": "Paolo Uccello",
    "discipline": "peinture",
    "image": "assets/images/portraits/uccello.webp",
    "alt": "Portrait peint de Paolo Uccello",
    "dates": "Vers 1397 – 1475",
    "description": "La géométrie rencontre l’imaginaire.",
    "link": "uccello.html",
    "order": 7,
    "sortName": "Uccello",
    "addedAt": "2026-10-11T22:07:03+02:00",
    "recent": true,
    "chronologyOrder": 6
  },
  {
    "name": "Fra Filippo Lippi",
    "discipline": "peinture",
    "image": "assets/images/lippi/lippi-portrait.png",
    "alt": "Autoportrait présumé de Fra Filippo Lippi, détail détouré",
    "dates": "Vers 1406 – 1469",
    "description": "Un moine peintre qui donnait aux figures du paradis les visages de la vie.",
    "link": "fra-filippo-lippi.html",
    "order": 11,
    "sortName": "Lippi",
    "addedAt": "2026-11-27T12:00:00+02:00",
    "recent": true,
    "chronologyOrder": 7
  },
  {
    "name": "Leon Battista Alberti",
    "discipline": "architecture",
    "image": "assets/images/portraits/alberti.png",
    "alt": "Portrait gravé de Leon Battista Alberti, G. Benaglia",
    "dates": "1404 – 1472",
    "description": "L’Antiquité devient un langage pour inventer.",
    "link": "alberti.html",
    "order": 3,
    "sortName": "Alberti",
    "addedAt": "2026-10-10T18:12:58+02:00",
    "recent": false,
    "chronologyOrder": 8
  },
  {
    "name": "Piero della Francesca",
    "discipline": "peinture",
    "image": "assets/images/portraits/piero.png",
    "alt": "Autoportrait présumé de Piero della Francesca, détail de la Vierge de miséricorde",
    "dates": "Vers 1415–1420 – 1492",
    "description": "Un monde mesuré, des récits mystérieux.",
    "link": "piero-della-francesca.html",
    "order": 8,
    "sortName": "Piero della Francesca",
    "addedAt": "2026-10-12T10:21:54+02:00",
    "recent": true,
    "chronologyOrder": 9
  },
  {
    "name": "Andrea Mantegna",
    "discipline": "peinture",
    "image": "assets/images/portraits/mantegna.png",
    "alt": "Autoportrait présumé d’Andrea Mantegna, détail",
    "dates": "Vers 1431 – 1506",
    "description": "Des perspectives audacieuses, des corps sculpturaux et une Antiquité pleine de surprises.",
    "link": "mantegna.html",
    "order": 9,
    "sortName": "Mantegna",
    "addedAt": "2026-10-15T19:00:00+02:00",
    "recent": true,
    "chronologyOrder": 10
  },
  {
    "artistKey": "antonello-de-messine",
    "name": "Antonello de Messine",
    "dates": "vers 1430–1479",
    "discipline": "peinture",
    "image": "images/antonello-de-messine/Portrait-Messina.png",
    "alt": "Antonello de Messine",
    "description": "Un visage, une lumière, une présence.",
    "link": "antonello-de-messine.html",
    "sortName": "Antonello de Messine",
    "order": 17,
    "chronologyOrder": 11,
    "addedAt": "2026-11-16T12:00:00+02:00",
    "recent": true,
    "links": [
      {
        "title": "Antonello de Messine",
        "url": "antonello-de-messine.html"
      }
    ]
  },
  {
    "name": "Sandro Botticelli",
    "discipline": "peinture",
    "image": "assets/images/portraits/botticelli.png",
    "alt": "Autoportrait présumé de Sandro Botticelli",
    "dates": "1445 – 1510",
    "description": "Des lignes qui font danser les corps, entre mythologie, désir et pouvoir.",
    "link": "botticelli.html",
    "order": 10,
    "sortName": "Botticelli",
    "addedAt": "2026-10-17T08:00:00+02:00",
    "recent": true,
    "chronologyOrder": 12
  },
  {
    "name": "Filippino Lippi",
    "discipline": "peinture",
    "image": "assets/images/portraits/filippino-lippi.png",
    "alt": "Filippino Lippi — portrait",
    "dates": "vers 1457–1504",
    "description": "Élève de Botticelli, Filippino Lippi fait entrer le trouble et la fantaisie dans la Renaissance florentine.",
    "link": "filippino-lippi.html",
    "order": 13,
    "sortName": "Lippi Filippino",
    "addedAt": "2026-10-18T18:00:00+02:00",
    "recent": true,
    "chronologyOrder": 13
  },
  {
    "artistKey": "verrocchio",
    "name": "Andrea del Verrocchio",
    "dates": "Vers 1435, Florence – 1488, Venise",
    "discipline": "peinture",
    "image": "assets/images/portraits/verrocchio.png",
    "alt": "Andrea del Verrocchio",
    "description": "« Il donne vie au bronze, fait parler les gestes et forme l'un des plus grands génies de la Renaissance. »",
    "link": "verrocchio.html",
    "sortName": "Andrea del Verrocchio",
    "order": 13,
    "chronologyOrder": 14,
    "addedAt": "2026-11-21T12:00:00+02:00",
    "recent": true,
    "links": [
      {
        "title": "Verrocchio — L’audace du sculpteur",
        "url": "verrocchio.html"
      }
    ]
  },
  {
    "artistKey": "perugin",
    "name": "Pietro Vannucci, dit Le Pérugin",
    "dates": "Vers 1450–1523",
    "discipline": "peinture",
    "image": "assets/images/portraits/perugin.png",
    "alt": "Pietro Vannucci, dit Le Pérugin",
    "description": "Des gestes mesurés, des visages paisibles, des paysages qui respirent : chez Le Pérugin, tout semble trouver sa juste place.",
    "link": "perugin.html",
    "sortName": "Pietro Vannucci, dit Le Pérugin",
    "order": 14,
    "chronologyOrder": 15,
    "addedAt": "2026-11-24T12:00:00+02:00",
    "recent": true,
    "links": [
      {
        "title": "Le Pérugin : l’art de l’harmonie",
        "url": "perugin.html"
      }
    ]
  },
  {
    "artistKey": "ghirlandaio",
    "name": "Domenico Ghirlandaio",
    "dates": "1449–1494",
    "discipline": "peinture",
    "image": "images/ghirlandaio/ghirlandaio.png",
    "alt": "Domenico Ghirlandaio",
    "description": "Une naissance, un drame, un miracle, un regard : Ghirlandaio transforme la peinture en récit et donne aux histoires sacrées les visages de son temps.",
    "link": "ghirlandaio.html",
    "sortName": "Domenico Ghirlandaio",
    "order": 15,
    "chronologyOrder": 16,
    "addedAt": "2026-11-12T12:00:00+02:00",
    "recent": true,
    "links": [
      {
        "title": "Ghirlandaio — Le goût de la narration",
        "url": "ghirlandaio.html"
      }
    ]
  },
  {
    "artistKey": "leonard-de-vinci",
    "name": "Léonard de Vinci",
    "dates": "1452–1519",
    "discipline": "peinture",
    "image": "images/leonard-de-vinci/leonard.png",
    "alt": "Léonard de Vinci",
    "description": "Un visage qui se tourne, une main qui hésite, une émotion qui se propage : Léonard observe le visible pour suggérer la vie intérieure.",
    "link": "leonard-de-vinci.html",
    "sortName": "Léonard de Vinci",
    "order": 16,
    "chronologyOrder": 17,
    "addedAt": "2026-11-28T12:00:00+02:00",
    "recent": true,
    "links": [
      {
        "title": "Léonard de Vinci — Peindre ce qui ne se voit pas",
        "url": "leonard-de-vinci.html"
      }
    ]
  },
  {
    "artistKey": "bellini",
    "name": "Giovanni Bellini",
    "dates": "vers 1430–1516",
    "discipline": "peinture",
    "image": "images/giovanni-bellini/bellini.png",
    "alt": "Giovanni Bellini",
    "description": "À Venise, Giovanni Bellini fait de la lumière et de la couleur un langage de l’émotion.",
    "link": "bellini.html",
    "sortName": "Giovanni Bellini",
    "order": 18,
    "chronologyOrder": 12,
    "addedAt": "2026-11-19T12:00:00+02:00",
    "recent": true,
    "links": [
      {
        "title": "Giovanni Bellini",
        "url": "bellini.html"
      }
    ]
  },
  {
    "artistKey": "michel-ange",
    "name": "Michel-Ange",
    "dates": "1475–1564",
    "discipline": "sculpture",
    "image": "images/michel-ange/Michel_Ange.png",
    "alt": "Michel-Ange",
    "description": "Un corps surgit du marbre, une main suspend son geste, deux figures se fondent dans la pierre. Chez Michel-Ange, la beauté du corps devient un moyen d’exprimer les tensions de l’existence humaine.",
    "link": "michel-ange.html",
    "sortName": "Michel-Ange",
    "order": 19,
    "chronologyOrder": 18,
    "addedAt": "2026-12-03T12:00:00+02:00",
    "recent": true,
    "links": [
      {
        "title": "Michel-Ange — Faire parler les corps",
        "url": "michel-ange.html"
      }
    ]
  },
  {
    "artistKey": "raphael",
    "name": "Raphaël",
    "dates": "1483–1520",
    "discipline": "peinture",
    "image": "images/raphael/Raphael.png",
    "alt": "Raphaël",
    "description": "Chez Raphaël, tout semble naturel. Les gestes se répondent, les regards se croisent, les corps trouvent leur place. Pourtant, derrière cette apparente simplicité se cache une construction savante. Comment rendre invisible la complexité de la peinture ?",
    "link": "raphael.html",
    "sortName": "Raphaël",
    "order": 20,
    "chronologyOrder": 19,
    "addedAt": "2026-12-13T12:00:00+02:00",
    "recent": true,
    "links": [
      {
        "title": "Raphaël — L’harmonie comme langage",
        "url": "raphael.html"
      }
    ]
  },
  {
    "name": "Donato Bramante",
    "discipline": "architecture",
    "image": "images/bramante/portrait/portrait.png",
    "alt": "Donato Bramante",
    "dates": "1444 – 1514",
    "description": "La perspective donne de la profondeur à un mur presque plat.",
    "link": "bramante.html",
    "order": 11.5,
    "sortName": "Bramante",
    "addedAt": "2026-12-23T17:01:41+01:00",
    "recent": true,
    "chronologyOrder": 11.5
  },
  {
    "artistKey": "giorgione",
    "link": "giorgione.html",
    "order": 22,
    "sortName": "Giorgione",
    "addedAt": "2026-12-28T12:00:00Z",
    "recent": true,
    "chronologyOrder": 18.5,
    "image": "images/giorgione/portrait-detoure.png",
    "name": "Giorgione",
    "alt": "Giorgione",
    "dates": "Vers 1477–1478 – 1510",
    "discipline": "peinture",
    "description": "Et si la couleur pouvait, à elle seule, faire naître les formes ?",
    "pageTitle": "Giorgione — La révolution de la peinture tonale"
  }
];

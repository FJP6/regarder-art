/* Artist identities are independent of attribution text and artwork titles. */
(() => {
  const artists = {
    "bramante": "Donato Bramante",
    "donatello": "Donatello",
    "giotto": "Giotto",
    "paolo-uccello": "Paolo Uccello",
    "fra-angelico": "Fra Angelico",
    "piero-della-francesca": "Piero della Francesca",
    "cimabue": "Cimabue",
    "benozzo-gozzoli": "Benozzo Gozzoli",
    "masaccio": "Masaccio",
    "filippo-brunelleschi": "Filippo Brunelleschi",
    "leon-battista-alberti": "Leon Battista Alberti",
    "giambologna": "Giambologna",
    "sandro-botticelli": "Sandro Botticelli",
    "raphael": "Raphaël",
    "giulio-romano": "Giulio Romano",
    "titien": "Titien",
    "correge": "Corrège",
    "tintoret": "Tintoret",
    "leonard-de-vinci": "Léonard de Vinci",
    "veronese": "Véronèse",
    "antonello-de-messine": "Antonello de Messine",
    "giorgione": "Giorgione",
    "michel-ange": "Michel-Ange",
    "luca-signorelli": "Luca Signorelli",
    "bronzino": "Bronzino",
    "melozzo-da-forli": "Melozzo da Forlì",
    "carlo-crivelli": "Carlo Crivelli",
    "francesco-di-giorgio-martini": "Francesco di Giorgio Martini",
    "antonio-del-pollaiuolo": "Antonio del Pollaiuolo",
    "pisanello": "Pisanello",
    "jacopo-de-barbari": "Jacopo de’ Barbari",
    "giovanni-bellini": "Giovanni Bellini",
    "domenico-ghirlandaio": "Domenico Ghirlandaio",
    "desiderio-da-settignano": "Desiderio da Settignano",
    "andrea-del-verrocchio": "Andrea del Verrocchio",
    "andrea-del-castagno": "Andrea del Castagno",
    "bernardo-rossellino": "Bernardo Rossellino",
    "filippino-lippi": "Filippino Lippi",
    "pietro-vannucci-dit-le-perugin": "Pietro Vannucci, dit Le Pérugin",
    "andrea-mantegna": "Andrea Mantegna",
    "berlinghiero": "Berlinghiero",
    "auguste-rodin": "Auguste Rodin",
    "hugo-van-der-goes": "Hugo van der Goes",
    "le-greco": "Le Greco",
    "francisco-de-zurbaran": "Francisco de Zurbarán",
    "georges-de-la-tour": "Georges de La Tour",
    "paul-gauguin": "Paul Gauguin",
    "fra-filippo-lippi": "Fra Filippo Lippi",
    "bramantino": "Bramantino"
  };
  const labels = { en: { "le-greco": "El Greco", "pietro-vannucci-dit-le-perugin": "Pietro Vannucci (Perugino)" } };
  window.RAArtistFilters = {
    options(works, locale) {
      const ids = [...new Set(works.flatMap(work => work.artistIds))];
      return ids.map(id => ({ id, label: labels[locale]?.[id] || artists[id] }))
        .sort((a, b) => a.label.localeCompare(b.label, locale));
    },
    matches(work, artistId) {
      return !artistId || work.artistIds.includes(artistId);
    }
  };
})();

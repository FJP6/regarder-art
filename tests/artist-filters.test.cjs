const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '..');
function catalogue(lang) {
  const context = { window: {} };
  vm.createContext(context);
  for (const file of ['artist-filters.js', `lieux-${lang}.js`]) {
    vm.runInContext(fs.readFileSync(path.join(root, 'assets/catalogues', file), 'utf8'), context);
  }
  vm.runInContext('window.works = works', context);
  return { works: context.window.works, filters: context.window.RAArtistFilters };
}
for (const lang of ['fr', 'en']) {
  test(`${lang}: every catalogue artist has a unique, labelled filter`, () => {
    const { works, filters } = catalogue(lang);
    const options = filters.options(works, lang);
    assert.equal(new Set(options.map(option => option.id)).size, options.length);
    assert(options.every(option => typeof option.label === 'string' && option.label.length));
    assert(works.every(work => work.artistIds.length && work.artistIds.every(id => options.some(option => option.id === id))));
    assert.equal(works.filter(work => filters.matches(work, '')).length, works.length);
    assert.equal(works.filter(work => filters.matches(work, 'unknown-artist')).length, 0);
  });
  test(`${lang}: Perugino includes the self-portrait and the four other works`, () => {
    const { works, filters } = catalogue(lang);
    const perugino = works.filter(work => filters.matches(work, 'pietro-vannucci-dit-le-perugin'));
    assert.equal(perugino.length, 5);
    assert(perugino.some(work => work.image.endsWith('Pietro_Perugino_031.jpg')));
    assert(!filters.options(works, lang).some(option => /autoportrait|self-portrait/i.test(option.label)));
  });
  test(`${lang}: The Baptism of Christ appears under both authors`, () => {
    const { works, filters } = catalogue(lang);
    const baptism = works.find(work => work.image.includes('The_Baptism_of_Christ_'));
    assert(baptism);
    assert(filters.matches(baptism, 'andrea-del-verrocchio'));
    assert(filters.matches(baptism, 'leonard-de-vinci'));
    assert.equal(works.filter(work => filters.matches(work, 'andrea-del-verrocchio')).length, 8);
    assert.equal(works.filter(work => filters.matches(work, 'leonard-de-vinci')).length, 8);
  });
}
test('El Greco keeps the same identity in both languages', () => {
  for (const lang of ['fr', 'en']) {
    const { works, filters } = catalogue(lang);
    assert.equal(works.filter(work => filters.matches(work, 'le-greco')).length, 1);
    assert.equal(filters.options(works, lang).find(option => option.id === 'le-greco').label, lang === 'fr' ? 'Le Greco' : 'El Greco');
  }
});

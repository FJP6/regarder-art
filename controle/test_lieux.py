"""Depuis la racine du dépôt, exécuter python controle/test_lieux.py."""
import json
import re
import subprocess
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

from export_lieux import card, counter


class Destination(HTMLParser):
    """Lire les véritables attributs HTML, hors commentaires et scripts."""

    def __init__(self):
        super().__init__()
        self.lang = ''
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == 'html':
            self.lang = (attributes.get('lang') or '').lower().split('-')[0]
        if attributes.get('id'):
            self.ids.add(attributes['id'])


def check_link(root, lang, href, pages):
    url = urlsplit(href)
    path = unquote(url.path)
    if url.scheme or url.netloc or not path or '\\' in path:
        raise ValueError('Lien interne attendu')
    base = root / 'en' if lang == 'en' else root
    page = ((root if path.startswith('/') else base) / path.lstrip('/')).resolve()
    if not page.is_relative_to(root) or not page.is_file():
        raise ValueError('Page absente ou hors du site')
    if page not in pages:
        doc = Destination()
        doc.feed(page.read_text(encoding='utf-8'))
        doc.close()
        pages[page] = doc
    doc = pages[page]
    if doc.lang != lang:
        raise ValueError(f'Langue attendue {lang}, obtenue {doc.lang or "indéfinie"}')
    if url.fragment and unquote(url.fragment) not in doc.ids:
        raise ValueError('Ancre absente')


def check_rooms(rows, lang):
    fragment = json.loads(Path('_atelier/lieux-chambres-raphael.json').read_text())
    sections = {2, 4, 6, 8, 11, 13, 15, 17, 20, 22, 24, 26, 29, 31, 33, 35}
    expected = {f'chambres-raphael.html#section-{n}' for n in sections}
    by_id = {w['id']: w for w in rows}
    rooms = {}
    links = []
    for row in rows:
        hrefs = [row['link']] + [x['href'] for x in row['moreLinks']]
        links.extend(h for h in hrefs if h.startswith('chambres-raphael.html#'))
    assert len(links) == 16 and set(links) == expected
    assert len(fragment['library']) == 16
    for item in fragment['library']:
        row = by_id[item['placeId']]
        assert 'raphael' in row['artistIds']
        rooms.setdefault(row['museum'], set()).add(row['id'])
        href = 'chambres-raphael.html#' + item['placeSection']
        if item.get('additionalLink'):
            assert row['id'] in {'work-146', 'work-155'}
            assert row['link'].startswith('parcours-')
            assert href in [link['href'] for link in row['moreLinks']]
        else:
            assert row['link'] == href
            assert row['image'] == ('../' if lang == 'en' else '') + item['image']
            assert row['displayTitle'] == item['titleEN' if lang == 'en' else 'title']
            assert row['artist'] == item['attributionEN' if lang == 'en' else 'attribution']
            assert row['official'].startswith('https://www.museivaticani.va/')
            assert row['date'] and row['credit'] and row['license']
    assert sorted(map(len, rooms.values())) == [4, 4, 4, 4]


def check_sistine_chapel(rows, lang):
    venue = 'Chapelle Sixtine' if lang == 'fr' else 'Sistine Chapel'
    chapel = [w for w in rows if w['museum'] == venue]
    assert len(chapel) == 17
    assert {w['city'] for w in chapel} == {'Vatican' if lang == 'fr' else 'Vatican City'}
    assert len({w['image'] for w in chapel}) == 17
    base = 'chapelle-sixtine.html#'
    expected = {'section-' + s for s in '4 6 11 12 13 16 18 20 21 22 25 27'.split()}
    expected.update(['voute', 'ignudi', 'jugement-dernier'])
    additions = [w for w in rows if w['link'].startswith(base)]
    assert len(additions) == 15 and all(w in chapel for w in additions)
    assert {w['link'] for w in additions} == {base + s for s in expected}
    by_id = {w['id']: w for w in rows}
    for key, anchor in [
        ('atelier-imagesleperuginentregadelasllavesasanpedroperuginojpg', 'section-2'),
        ('atelier-imagesmichelangecreationadamjpg', 'section-15'),
        ('work-17', 'comparaison-masaccio'),
        ('work-2', 'comparaison-jugements'),
        ('work-7', 'comparaison-jugements'),
    ]:
        row = by_id[key]
        assert (row in chapel) == anchor.startswith('section-')
        assert not row['link'].startswith(base)
        assert sum(x['href'] == base + anchor for x in row['moreLinks']) == 1
    assert by_id['work-78']['city'] == 'New York'
    assert by_id['sixtine-sibylle-libyque']['image'] != by_id['work-78']['image']
    for w in additions:
        assert w['credit'] and w['license'] and w['sourceUrl']
        assert w['image'].endswith('/david-goliath.png') == (w['link'] == base + 'ignudi')


def check_artist_additions(rows, lang):
    """Les onze repères de la phase 4.3.2 doivent rester liés à leur fiche."""
    by_id = {row['id']: row for row in rows}
    expected = set()
    for path in sorted(Path('_atelier').glob('lieux-fiches-*.json')):
        fragment = json.loads(path.read_text())
        slug = fragment['artist']['slug']
        for item in fragment['library']:
            key = item['placeId']
            assert item['publishPlace'] and key not in expected, key
            expected.add(key)
            row = by_id[key]
            image = ('../' if lang == 'en' else '') + item['image']
            assert row['image'] == image and row['link'] == slug + '.html#' + item['placeSection'], key
            assert row['displayTitle'] == item['titleEN' if lang == 'en' else 'title'], key
            assert row['credit'] and row['license'] and row['artistIds'], key
            assert sum(r['image'] == image for r in rows) == 1, key
    assert len(expected) == 11


def check_artist_returns(rows, prefix, tracked):
    banner = 'images/fra-angelico/Fra_Angelico_Visage.png'
    assert banner in tracked
    src = ('../' if prefix else '') + banner
    assert f'src="{src}"' in Path(prefix + 'fra-angelico.html').read_text()
    expected = {
        "work-152": "giotto.html#les-deux-baisers",
        "work-11": "giotto.html#pour-aller-plus-loin",
        "work-139": "brunelleschi.html#innocenti",
        "work-15": "donatello.html#section-5",
        "work-20": "verrocchio.html#section-2",
        "work-89": "verrocchio.html#section-5",
        "work-140": "verrocchio.html#section-5",
        "atelier-imagesverrocchiodavidandreadelverrocchioca146669bargelloflorenz01jpg": "michel-ange.html#comparaison-trois-david",
        "work-162": "raphael.html#section-6",
        "work-154": "bramante.html#section-4",
        "atelier-imagesleperuginraffaellospozaliziowebgalleryofartjpg": "bramante.html#section-6",
        "work-146": "bramante.html#section-7",
        "work-160": "giorgione.html#section-2",
        "work-169": "giorgione.html#section-6",
        "atelier-imagesgiovannibellinigiovannibellinistfrancisinecstasyjpg": "giorgione.html#section-7",
        "work-170": "giorgione.html#section-10",
        "atelier-imagesmantegnamantegnacameradeglisposijpg": "mantegna.html#section-0",
        "atelier-imagesmantegnaandreamantegnathelamentationoverthedeadchristwga13981jpg": "mantegna.html#section-1",
        "atelier-imagesmantegnamantegnatriomphevertusanscadrejpg": "mantegna.html#section-2"
    }
    by_id = {w['id']: w for w in rows}
    for key, target in expected.items():
        work = by_id[key]
        links = [work['link']] + [x['href'] for x in work['moreLinks']]
        assert links.count(target) == 1, (prefix, key, target)


def test_catalogues():
    pages = {}
    errors = []
    tracked = set(subprocess.check_output(
        ['git', '-c', 'core.quotePath=false', 'ls-tree', '-r', '--name-only', 'HEAD'],
        text=True).splitlines())
    reference = None
    groups = {}
    previews = {}
    for lang, prefix in [('fr', ''), ('en', 'en/')]:
        data = Path(f'assets/catalogues/lieux-{lang}.js').read_text()
        rows = json.loads(data.split('=', 1)[1].strip().rstrip(';'))
        check_artist_returns(rows, prefix, tracked)
        check_artist_additions(rows, lang)
        check_rooms(rows, lang)
        check_sistine_chapel(rows, lang)
        ids = {w['id'] for w in rows}
        assert len(rows) == len(ids) and ids
        assert reference is None or reference == ids
        reference = ids
        # Chaque groupe doit contenir les mêmes repères dans les deux langues.
        for fields in [('country',), ('city',), ('city', 'museum')]:
            buckets = {}
            for row in rows:
                assert row['country'].strip().casefold() not in ('', 'europe')
                key = tuple(row[field] for field in fields)
                buckets.setdefault(key, set()).add(row['id'])
            partition = {frozenset(group) for group in buckets.values()}
            assert groups.setdefault(fields, partition) == partition, fields
        assert len({(w['city'], w['country']) for w in rows}) == len({w['city'] for w in rows})
        html = Path(prefix + 'lieux.html').read_text()
        assert re.findall(r'id="count"[^>]*>([^<]*)</p>', html) == [counter(rows, lang)]
        results = html.split('<div id="results">')[1].split('</div><section class="no-results"')[0]
        assert results == ''.join(map(card, rows))
        secondary = 0
        for w in rows:
            image = (Path(prefix) / unquote(w['image'])).resolve().relative_to(Path.cwd())
            assert str(image) in tracked, image
            if w.get('thumbnail'):
                preview = (Path(prefix) / w['thumbnail']).resolve().relative_to(Path.cwd())
                assert preview != image and preview.suffix == '.webp', preview
                assert preview.is_file() or str(preview) in tracked, preview
                assert previews.setdefault(w['id'], preview) == preview, w['id']
            links = [w['link']] + [item['href'] for item in w['moreLinks']]
            secondary += len(links) - 1
            for index, href in enumerate(links):
                field = f'moreLinks[{index - 1}]' if index else 'link'
                try:
                    check_link(Path.cwd(), lang, href, pages)
                except ValueError as exc:
                    errors.append(f"{lang} {w['id']} {field} {href} — {exc}")
        print(f'{lang} : {len(ids)} liens principaux et {secondary} secondaires')
    assert not errors, '\n'.join(errors)
    print(f'{len(pages)} pages de destination vérifiées')


if __name__ == '__main__':
    test_catalogues()

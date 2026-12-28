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


def test_catalogues():
    pages = {}
    errors = []
    tracked = set(subprocess.check_output(
        ['git', '-c', 'core.quotePath=false', 'ls-tree', '-r', '--name-only', 'HEAD'],
        text=True).splitlines())
    reference = None
    groups = {}
    for lang, prefix in [('fr', ''), ('en', 'en/')]:
        data = Path(f'assets/catalogues/lieux-{lang}.js').read_text()
        rows = json.loads(data.split('=', 1)[1].strip().rstrip(';'))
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

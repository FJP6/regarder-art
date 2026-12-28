"""Depuis la racine du dépôt, exécuter python controle/test_lieux.py."""
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote

from export_lieux import card, counter


def test_catalogues():
    tracked = set(subprocess.check_output(
        ['git', '-c', 'core.quotePath=false', 'ls-tree', '-r', '--name-only', 'HEAD'],
        text=True).splitlines())
    reference = None
    for lang, prefix in [('fr', ''), ('en', 'en/')]:
        data = Path(f'assets/catalogues/lieux-{lang}.js').read_text()
        rows = json.loads(data.split('=', 1)[1].strip().rstrip(';'))
        ids = {w['id'] for w in rows}
        assert len(rows) == len(ids) and ids
        assert reference is None or reference == ids
        reference = ids
        html = Path(prefix + 'lieux.html').read_text()
        assert re.findall(r'id="count"[^>]*>([^<]*)</p>', html) == [counter(rows, lang)]
        results = html.split('<div id="results">')[1].split('</div><section class="no-results"')[0]
        assert results == ''.join(map(card, rows))
        for w in rows:
            image = (Path(prefix) / unquote(w['image'])).resolve().relative_to(Path.cwd())
            assert str(image) in tracked, image
            path, _, anchor = w['link'].partition('#')
            page = Path(prefix) / unquote(path)
            assert page.is_file(), page
            if anchor:
                assert re.search(r"""\bid=["']""" + re.escape(anchor) + """["']""", page.read_text()), w['link']
        print(lang, len(ids))


if __name__ == '__main__':
    test_catalogues()

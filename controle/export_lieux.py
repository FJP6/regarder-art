"""Depuis la racine : python controle/export_lieux.py _atelier/lieux-fra-filippo-lippi.json
Source unique du lot : fragment artist/library de l'Atelier 2027, avec
publishPlace et placeId (identifiant des crédits). Ne publie aucune fiche.
"""
import json
import re
import sys
from html import escape
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright


def card(w):
    a = {k: escape(str(v), quote=False).replace('"', '&quot;') for k, v in w.items()}
    return ('<article class="work"><img src="{image}" alt="{title}" '
            'style="max-width:160px;height:auto"><div><p>{city} · '
            '<a href="{official}">{museum}</a></p><h3>{displayTitle}</h3>'
            '<a href="{link}">{artist} →</a></div></article>').format(**a)


def export(project):
    slug = project['artist']['slug']
    ids = [w['placeId'] for w in project['library'] if w.get('publishPlace')]
    if not ids or len(ids) != len(set(ids)):
        raise ValueError('Identifiants absents ou dupliqués')
    base = 'assets/catalogues/'
    files = [base + 'artist-filters.js', base + 'lieux-fr.js', base + 'lieux-en.js']
    pages = [prefix + slug + '.html' for prefix in ('', 'en/')]
    src = {f: Path(f).read_text() for f in files + pages}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        page.route('https://**', lambda route: route.abort())
        page.route('http://localhost/', lambda route: route.fulfill(path='atelier/atelier-artistes-charte-2027.html'))
        page.goto('http://localhost/')
        out = page.evaluate("""async ([project,src,pages])=>{
          d=project;
          const entries=new Map(pages.map(p=>[p,new TextEncoder().encode(src[p])]));
          const out={};
          await index2027((path,edit)=>{
            if(path in src) out[path]=edit(src[path]);
          },entries,new Map(),msg=>{throw Error(msg)});
          return out;
        }""", [project, src, pages])
        browser.close()

    # Garder la mise en forme des données existantes lors d'un ajout.
    for f in files:
        if out[f] == src[f]:
            continue
        if f == files[0]:
            pattern = r'const artists\s*=\s*(\{.*?\});'
            before, after = [json.loads(re.search(pattern, s, re.S)[1]) for s in (src[f], out[f])]
            extra = {k: v for k, v in after.items() if k not in before}
            if after != before | extra:
                raise ValueError('Identité existante modifiée')
            pos = re.search(pattern, src[f], re.S).end(1) - 1
            added = json.dumps(extra, ensure_ascii=False, indent=2)[1:-1].rstrip().replace('\n','\n  ')
            out[f] = src[f][:pos].rstrip() + ',' + added + '\n  ' + src[f][pos:]
    for lang, prefix in [('fr',''), ('en','en/')]:
        f = base + 'lieux-' + lang + '.js'
        old, rows = [json.loads(s.split('=',1)[1].strip().rstrip(';')) for s in (src[f],out[f])]
        if [r for r in old if r['id'] not in ids] != [r for r in rows if r['id'] not in ids]:
            raise ValueError('Modification hors périmètre')
        if rows[:len(old)] == old and len(rows) > len(old):
            out[f] = src[f].rsplit(']',1)[0].rstrip() + ',' + json.dumps(
                rows[len(old):], ensure_ascii=False, indent=2)[1:] + src[f].rsplit(']',1)[1]
        path = prefix + 'lieux.html'
        html = Path(path).read_text()
        credits = Path(prefix + 'credits.html').read_text()
        for key in ids:
            w, = [r for r in rows if r['id'] == key]
            if credits.count(f'data-ra-work="{key}"') != 1 or '#' not in w['link']:
                raise ValueError(key)
            if not (Path(prefix) / w['image']).is_file():
                raise FileNotFoundError(w['image'])
            pattern = r'<article class="work"><img src="' + re.escape(w['image']) + r'".*?</article>'
            html, count = re.subn(pattern, lambda _: card(w), html)
            if not count:
                pos = html.index('</div><section class="no-results"')
                html = html[:pos] + card(w) + html[pos:]
        out[path] = html.replace('20261223-bramante','20261228-lippi')
    for f, data in out.items():
        Path(f).write_text(data)


if __name__ == '__main__':
    export(json.loads(Path(sys.argv[1]).read_text()))

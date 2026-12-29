"""Depuis la racine : python controle/export_lieux.py _atelier/lieux-fra-filippo-lippi.json
Source unique du lot : fragment artist/library de l'Atelier 2027, avec
publishPlace et placeId. Si le crédit a un autre ID, préciser creditId.
Sans argument, régénère uniquement les pages depuis les catalogues.
Plusieurs fragments peuvent être fournis, dans l’ordre souhaité.
"""
from hashlib import sha256
import json
import re
import sys
from html import escape
from pathlib import Path
from shutil import which




def card(w):
    a = {k: escape(str(v), quote=False).replace('"', '&quot;') for k, v in w.items()}
    museum = a['museum']
    if a['official']:
        museum = '<a href="{official}">{museum}</a>'.format(**a)
    a['venue'] = museum
    a['preview'] = a.get('thumbnail') or a['image']
    a['extra'] = ''.join(
        '<br><a href="{}">{}</a>'.format(escape(x['href'], quote=False).replace('"', '&quot;'),
                                        escape(x['label'], quote=False).replace('"', '&quot;'))
        for x in w.get('moreLinks', []))
    return ('<article class="work" data-place-id="{id}"><img loading="lazy" src="{preview}" alt="{title}" '
            'style="max-width:160px;height:auto"><div><p>{city} · '
            '{venue}</p><h3>{displayTitle}</h3>'
            '<a href="{link}">{artist} →</a>{extra}</div></article>').format(**a)


def counter(rows, lang):
    n = len(rows)
    m = len({(w['city'], w['museum']) for w in rows})
    c = len({w['city'] for w in rows})
    if lang == 'en':
        return f"{n} artwork{'s' if n > 1 else ''} · {m} place{'s' if m > 1 else ''} · {c} {'cities' if c != 1 else 'city'}"
    return f"{n} repère{'s' if n > 1 else ''} · {m} lieu{'x' if m > 1 else ''} · {c} ville{'s' if c > 1 else ''}"


def synchronize(out):
    reference = None
    for lang, prefix in [('fr', ''), ('en', 'en/')]:
        path = prefix + 'lieux.html'
        html = Path(path).read_text()
        for name in ('artist-filters', 'lieux-' + lang):
            script = 'assets/catalogues/' + name + '.js'
            data = out.get(script) or Path(script).read_text()
            version = sha256(data.encode()).hexdigest()[:12]
            html, count = re.subn(re.escape(script) + r'([?]v=[^"]*)?"',
                                  f'{script}?v={version}"', html)
            if count != 1:
                raise ValueError(script)
        rows = json.loads(data.split('=', 1)[1].strip().rstrip(';'))
        ids = {w['id'] for w in rows}
        if not ids or len(ids) != len(rows) or (reference is not None and ids != reference):
            raise ValueError('Identifiants absents, dupliqués ou différents en FR et EN')
        reference = ids
        countries = {}
        for w in rows:
            country = w['country'].strip()
            if (not country or country.casefold() == 'europe'
                    or countries.setdefault(w['city'], country) != country):
                raise ValueError(f"Pays manquant ou incohérent pour {w['city']} ({lang})")
        html, count = re.subn(r'(<p\b[^>]*\bid="count"[^>]*>)[^<]*(</p>)',
                              lambda m: m[1] + counter(rows, lang) + m[2], html)
        if count != 1:
            raise ValueError(f'Compteur absent ou ambigu dans {path}')
        start = '<div id="results">'
        end = '</div><section class="no-results"'
        left = html.index(start) + len(start)
        right = html.index(end, left)
        out[path] = html[:left] + ''.join(map(card, rows)) + html[right:]
    for f, data in out.items():
        Path(f).write_text(data)


def export(project):
    from playwright.sync_api import sync_playwright

    slug = project['artist']['slug']
    chosen = [w for w in project['library'] if w.get('publishPlace')]
    ids = [w['placeId'] for w in chosen]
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
        # Conserver les lignes inchangées du catalogue.
        data = src[f]
        for original, updated in zip(old, rows):
            if original == updated:
                continue
            index = data.index('"id": ' + json.dumps(original['id']))
            left = data.rindex('\n  {', 0, index) + 1
            right = data.index('\n  }', index) + 4
            if json.loads(data[left:right]) != original:
                raise ValueError(original['id'])
            data = data[:left] + json.dumps([updated], ensure_ascii=False, indent=2)[2:-2] + data[right:]
        if len(rows) > len(old):
            data = data.rsplit(']', 1)[0].rstrip() + ',' + json.dumps(
                rows[len(old):], ensure_ascii=False, indent=2)[1:] + data.rsplit(']', 1)[1]
        if json.loads(data.split('=', 1)[1].strip().rstrip(';')) != rows:
            raise ValueError(f)
        out[f] = data
        credits = Path(prefix + 'credits.html').read_text()
        for item in chosen:
            key = item['placeId']
            credit = item.get('creditId', key)
            w, = [r for r in rows if r['id'] == key]
            if item.get('placeSection'):
                href = slug + '.html#' + item['placeSection']
                if item.get('additionalLink'):
                    if sum(x['href'] == href for x in w['moreLinks']) != 1:
                        raise ValueError(key)
                elif w['link'] != href or not w['credit'] or not w['license']:
                    raise ValueError(key)
                if not Path(item['image']).is_file():
                    raise FileNotFoundError(item['image'])
            elif credits.count(f'data-ra-work="{credit}"') != 1 or '#' not in w['link']:
                raise ValueError(key)
            if not (Path(prefix) / w['image']).is_file():
                raise FileNotFoundError(w['image'])
    synchronize(out)


if __name__ == '__main__':
    if len(sys.argv) == 1:
        synchronize({})
    for filename in sys.argv[1:]:
        export(json.loads(Path(filename).read_text()))

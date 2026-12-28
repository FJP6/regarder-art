"""Tester l’export normal dans Chromium sans écrire dans le site."""
from pathlib import Path
import json
import subprocess
from export_lieux import counter
from shutil import which
from playwright.sync_api import sync_playwright


def test_export():
    paths = ['lieux.html', 'en/lieux.html', 'sitemap.xml', 'assets/nouveautes.json']
    paths.extend(str(p) for p in Path('assets/catalogues').glob('*.js'))
    files = {path: Path(path).read_text() for path in paths}
    expected = {}
    for lang, path in [('fr', 'lieux.html'), ('en', 'en/lieux.html')]:
        source = files[f'assets/catalogues/lieux-{lang}.js']
        rows = json.loads(source.split('=', 1)[1].strip().rstrip(';'))
        rows.append({'city': 'Ville test', 'museum': 'Musée test'})
        expected[path] = [len(rows), counter(rows, lang)]
    tracked = subprocess.check_output(['git', 'ls-files'], text=True).splitlines()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('chromium'))
        page = browser.new_page()
        page.route('https://**', lambda r: r.abort())
        page.route('http://localhost/', lambda r: r.fulfill(
            path='atelier/atelier-artistes-charte-2027.html'))
        page.goto('http://localhost/')
        page.evaluate("""async ([files,tracked,expected])=>{
          const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
          const pages=['lieux.html','en/lieux.html'];
          const image='images/test-lieux/test.jpg';
          const available=new Map();
          function put(path,data){
            const f=new File([data],path.split('/').pop());
            Object.defineProperty(f,'webkitRelativePath',{value:'site/'+path});
            available.set(path,f);
          }
          // Les ressources hors catalogue ne servent qu'au contrôle des chemins.
          for(const p of tracked)if(!p.startsWith('videos/'))put(p,'');
          put(image,'test');
          for(const [path,data] of Object.entries(files))put(path,data);
          d=upgrade(structuredClone(BLANK));
          Object.assign(d.artist,{name:'Test Lieux',slug:'test-lieux',portrait:image});
          d.publication={ficheSeule:false,date:'2026-12-28'};
          d.library=[{id:'essai',placeId:'test-essai',publishPlace:true,publishCredit:false,
            title:'Test & détail',titleEN:'Test & detail',image,createMuseum:true,
            museum:'Musée test',museumEN:'Test Museum',city:'Ville test',country:'Italie',countryEN:'Italy',
            credit:{source:'Test',photographer:'Test',license:'Test'}}];
          d.sections=[];d.medallions=[];d.recognize=[];d.resources=[];
          async function run(){
            siteFiles=[...available.values()];
            const result=await run206(false);
            const errors=result.alerts.filter(a=>a.level==='error');
            assert(!errors.length,JSON.stringify(errors.slice(0,8)));
            if(result.entries.size){
              const archive=await zip(result.entries);
              const failures=await validateExportZip(archive,result.entries);
              assert(!failures.length,failures.join(','));
            }
            for(const [p,data] of result.entries)put(p,data);
            return [...result.entries.keys()];
          }
          // Réparer aussi un HTML périmé sans ajout de repère.
          d.library[0].publishPlace=false;
          for(const p of pages)put(p,files[p].replace(/(id="count"[^>]*>)[0-9]+/, (_,prefix)=>prefix+'126').replace('data-place-id="work-0"', 'data-place-id="obsolete"'));
          await run();
          for(const p of pages)assert(await available.get(p).text()===files[p],'Réparation : '+p);
          d.library[0].publishPlace=true;
          const first=await run();
          for(const p of pages){
            assert(first.includes(p),p);
            const html=await available.get(p).text();
            const doc=parse206(html);
            assert(doc.querySelectorAll('#results article').length===expected[p][0],p);
            assert(doc.querySelector('#count').textContent===expected[p][1],p);
            assert(doc.querySelectorAll('[data-place-id="test-essai"]').length===1,p);
          }
          const before=new Map(available);
          const second=await run();
          // L’Atelier réinclut les photos de la fiche dans chaque ZIP.
          for(const p of second){
            assert(p===image,'Divergence : '+p);
            const bytes=async file=>new Uint8Array(await file.arrayBuffer());
            const a=await bytes(before.get(p)), b=await bytes(available.get(p));
            assert(a.length===b.length&&a.every((v,i)=>v===b[i]),p);
          }
          assert(before.size===available.size,'Fichiers supplémentaires');
        }""", [files, tracked, expected])
        browser.close()


if __name__ == '__main__':
    test_export()

"""Depuis la racine du dépôt, avec Playwright et Chromium installés."""
import hashlib
import shutil
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from zipfile import ZipFile

from playwright.sync_api import sync_playwright
from verifier import verifier


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def captures(page, url):
    result = {}
    for width in (390, 768, 1440):
        page.set_viewport_size(dict(width=width, height=880))
        for lang in ("", "en/"):
            for name in ("artistes", "parcours", "lieux"):
                path = lang + name + ".html"
                page.goto(url + path)
                page.evaluate("""async()=>{
                    await document.fonts.ready
                    await Promise.all([...document.images].filter(i=>i.src &&
                        i.getBoundingClientRect().top<900).map(i=>i.decode()))
                }""")
                page.wait_for_timeout(300)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), path
                if name == "artistes":
                    assert page.locator(".period-heading").count() == 4
                    assert page.locator('#artists a[href="raphael.html"]').count() == 1
                layout = page.evaluate("""()=>[...document.querySelectorAll('body *')]
                    .map(e=>e.getBoundingClientRect().toJSON())""")
                result[width, path] = (layout, hashlib.sha256(page.screenshot(animations="disabled")).digest())
                other = "fr" if lang else "en"
                page.locator(f'a[lang="{other}"]').first.evaluate("a=>a.click()")
                page.wait_for_url(url + ("" if lang else "en/") + name + ".html", timeout=4000)
    return result


def replay(page, url, target):
    paths = sorted(str(f) for mask in ("raphael.html", "en/raphael.html",
                   "recit-raphael-*.html", "en/recit-raphael-*.html", "images/raphael/*")
                   for f in Path(".").glob(mask) if f.is_file())
    assert len(paths) == 27
    for mask, slug in (("atelier-art*html", "raphael"), ("atelier-doss*html", "chapelle-sixtine"),
                       ("atelier-carn*html", "albi"), ("atelier-*/*html", "la-joconde")):
        page.goto(url + str(next(Path(".").glob(mask))))
        page.evaluate("""async slug=>{
            if(typeof BLANK!=='undefined'){
                d=upgrade(structuredClone(BLANK))
                d.artist.slug=slug
                d.artist.name='Raphaël'
                const r=await build206()
                const blob=await zip(r.entries)
                if((await validateExportZip(blob,r.entries)).length)throw Error('zip')
            }else data.slug=slug
            const check=async path=>{
                const a=[[path,new Uint8Array([1])]]
                if(typeof binaryZip==='function')return binaryZip(a)
                if(typeof packZIP==='function')return packZIP(a)
                return zip(new Map(a))
            }
            await check(slug+'.html')
            for(const path of ['artistes.html','en/parcours.html','lieux.html','images/icone-livre.png',
                    'style.css','sitemap.xml','assets/nouveautes.json','credits.html','../index.html','en/index.html']){
                try{await check(path)}catch(e){if(e.message.includes('hors périmètre'))continue;throw e}
                throw Error(path)
            }
        }""", slug)
        if slug != "raphael":
            continue
        with page.expect_download() as download:
            page.evaluate("""async paths=>{
                const entries=new Map()
                for(const path of paths){
                    const r=await fetch(path)
                    if(!r.ok)throw Error(path)
                    entries.set(path,new Uint8Array(await r.arrayBuffer()))
                }
                const blob=await zip(entries)
                const errors=await validateExportZip(blob,entries)
                if(errors.length)throw Error(errors)
                const a=document.createElement('a')
                a.href=URL.createObjectURL(blob)
                a.download='raphael.zip'
                a.click()
            }""", paths)
        with ZipFile(download.value.path()) as archive:
            assert archive.namelist() == paths
            verifier("artistes", "raphael", paths)
            for name in paths:
                assert archive.read(name) == Path(name).read_bytes()
            archive.extractall(target)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        site = Path(tmp) / "site"
        shutil.copytree(".", site, ignore=shutil.ignore_patterns(".git", "*.mp4", "*.mov", "node_modules"))
        server = ThreadingHTTPServer(("127.0.0.1", 0), lambda *args: Handler(*args, directory=site))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}/"
        browser = pw.chromium.launch(executable_path=shutil.which("chromium"), args=[
            "--disable-gpu", "--disable-threaded-scrolling", "--disable-partial-raster",
            "--num-raster-threads=1", "--disable-lcd-text"])
        page = browser.new_page()
        page.route("https://**", lambda route: route.abort())
        before = captures(page, url)
        replay(page, url, site)
        after = captures(page, url)
        server.shutdown()
        browser.close()
        assert before == after, [k for k in before if before[k] != after[k]]
        print("18 rendus identiques, 27 fichiers vérifiés, 40 refus vérifiés")

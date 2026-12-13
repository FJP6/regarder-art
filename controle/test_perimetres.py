import unittest
from verifier import verifier, POLICY


class Perimetres(unittest.TestCase):
    def test_isolation(self):
        for atelier, projets in POLICY["projets"].items():
            for slug in projets:
                page = slug + ".html"
                with self.subTest(atelier=atelier, slug=slug):
                    self.assertEqual(verifier(atelier, slug, [page, "en/" + page]), 2)
                    for interdit in ("style.css", "images/icone-livre.png", "sitemap.xml",
                                     "assets/nouveautes.json", "assets/catalogues/artistes-fr.js",
                                     "../" + page, page, "controle/perimetres.json",
                                     "en/credits.html", "artistes.html", "lieux.html",
                                     "parcours.html", "en/lieux.html", "en/artistes.html",
                                     "en/parcours.html", "hors-parcours.html", "regards-croises.html"):
                        with self.assertRaises(ValueError):
                            verifier(atelier, slug, [page, interdit])

    def test_fiche(self):
        verifier("artistes", "raphael", ["images/raphael/Galatee.jpg",
                 "recit-raphael-med-prairie-0.html", "en/raphael.html"])
        for fichier in ("images/raphael/../icone-livre.png", "images/michel-ange/a.jpg",
                        "giotto.html", "en/recit-giotto-med-1.html"):
            with self.assertRaises(ValueError):
                verifier("artistes", "raphael", [fichier])
        with self.assertRaises(ValueError):
            verifier("dossiers", "raphael", ["raphael.html"])


if __name__ == "__main__":
    unittest.main()

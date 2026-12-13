"""Contrôle d'un export avant toute copie. Python 3.10+, sans dépendances."""
import argparse
import json
import re
import subprocess
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
POLICY = json.loads((ROOT / "perimetres.json").read_text())
IMAGES = {"artistes": "images", "dossiers": "images",
          "regards": "assets/images/regards-croises", "carnets": "assets/carnets",
          "parcours": "assets/images/parcours"}


def verifier(atelier, projet, chemins):
    if projet not in POLICY["projets"][atelier]:
        raise ValueError("Projet non déclaré pour cet atelier")
    pages = {projet}
    for section in POLICY["sections"].get(projet, []):
        pages.update([section, section + "-complement"])
    noms = {prefix + page + ".html" for prefix in ("", "en/") for page in pages}
    if projet in ("parcours-sciences", "parcours-homme"):
        noms.add(projet + "-en.html")
    images = re.escape(IMAGES[atelier] + "/" + projet + "/")
    medias = images + r"(?:[\w -]+/)*[\w -][\w .()-]*\.(?i:png|jpe?g|webp|gif|avif)"
    recits = r"(?:en/)?(?:recit|decouverte)-" + re.escape(projet) + r"-[a-z0-9-]+\.html"
    vus = set()
    for nom in chemins:
        ok = nom in noms or re.fullmatch(medias, nom) or (
            atelier in ("artistes", "dossiers", "regards") and re.fullmatch(recits, nom))
        if not ok or nom.casefold() in vus:
            raise ValueError("Interdit ou doublon : " + nom)
        vus.add(nom.casefold())
    if not vus:
        raise ValueError("Export vide")
    return len(vus)


def git(*args):
    return subprocess.check_output(["git", *args]).decode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("atelier", choices=IMAGES)
    parser.add_argument("projet")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--zip")
    source.add_argument("--base")
    args = parser.parse_args()
    if args.zip:
        with ZipFile(args.zip) as archive:
            noms = archive.namelist()
            count = verifier(args.atelier, args.projet, noms)
            if archive.testzip() is not None:
                raise ValueError("Archive corrompue")
    else:
        diff = git("diff", "--no-renames", "--raw", "-z", args.base, "HEAD").split("\0")[:-1]
        for meta in diff[::2]:
            if meta.split()[1] != "100644" or meta.split()[-1] not in ("A", "M"):
                raise ValueError("Suppression ou changement de type interdit")
        count = verifier(args.atelier, args.projet, diff[1::2])
    print(f"Contrôle réussi pour {count} fichier(s)")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        raise SystemExit(f"Intégration bloquée. {exc}")

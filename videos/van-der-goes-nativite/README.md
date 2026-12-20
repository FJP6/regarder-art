# Hugo van der Goes — La Nativité

**État : aperçus de frise à soumettre à Jérôme.** Lire documents/VALIDATION.md avant toute production définitive. Les MP4 de livraison ne sont pas encore rendus.

Les aperçus et leurs sources sont déposés sur GitHub avec l’autorisation de Jérôme. La séquence 14–17 s renvoie à « Regards croisés — La Nativité » / « Art in Dialogue — The Nativity » avec l’URL directe du dossier dans chaque langue.

* `apercus/` : animations WebM muettes de travail FR/EN et planches JPEG.
* `controle/` : images de référence pleine résolution, simulation d’interfaces et mesures typographiques.
* `reproductions/` : les quatre reproductions du dossier Nativité, inchangées.
* `sources/frise.py` : moteur reproductible, sorties d’aperçu uniquement.
* `documents/` : vérification iconographique, provenance, textes de publication et point de validation.

Exécution depuis n’importe quel répertoire : `python /chemin/vers/sources/frise.py`. Dépendances : Pillow avec support FreeType des fontes variables, ffmpeg avec libvpx-vp9. Canevas 1080 × 1920 ; aperçus animés 540 × 960, 30 i/s, 20 s ; aucun son. La caméra temporelle projette les années à quatre pixels par année. Le curseur reste en (235,755). Les intervalles sont positionnés à leur milieu sans présenter ce milieu comme une date de création précise.

Les consignes spécifiques de Noël (Caveat, bleu, ouverture de 2 s, quatre œuvres et 20 s maximum) prévalent ici sur la demande type générale de vidéos/AGENTS.md. Aucun générique avec l’œil ni écran personnel de fin.

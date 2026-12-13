# Raphaël — bilan avant mise en production

## Incident du 13 décembre 2026

Le commit `8c0699c` succède à `9126add`. Les 27 ajouts sont conservés sans modification (deux fiches, seize récits et neuf images). Les onze fichiers existants remplacés sont les suivants.

| Fichiers | Effet observé | Intervention |
|---|---|---|
| `artistes.html`, `en/artistes.html` | 16 artistes au lieu des 20 précédents plus Raphaël, perte des périodes et signatures | Rendu de `934ac6c`, 21 artistes, signature de Raphaël adaptée du titre de sa fiche |
| `parcours.html`, `en/parcours.html` | Retour à une ancienne grille | Versions de `1675c87` et `18cc51e`, deux vignettes locales et lien anglais Sciences corrigé |
| `lieux.html`, `en/lieux.html` | Perte de notices et de la présentation | Gabarits de `f103a81`, trois ajouts et mise à jour de Galatée (work-144) avec les deux liens |
| `credits.html`, `en/credits.html` | Crédits antérieurs perdus | Crédits antérieurs et sept crédits Raphaël dans chaque langue. Retrait du lien FR vers la fiche inexistante de Benozzo Gozzoli |
| `assets/nouveautes.json` | 9 annonces au lieu de 21 | 20 antérieures et celle de Raphaël |
| `sitemap.xml` | 82 URL au lieu de 204 | 186 antérieures et 18 nouvelles, sans doublons |
| `images/icone-livre.png` | 600 × 600 remplacé par 320 × 320 | Icône commune de 600 × 600 restaurée |

Le correctif `988258e` concernait atelier-artistes-refonte.html, retiré en `0214cb9`. L’atelier livré par `667ff56` a son propre code. Dans la version fautive, sources206 lit les fichiers locaux sans vérifier leur révision. build206 réécrit des pages entières à partir de ces sources, artists206 remplace render et paths206 attend l’ancienne grille. Le ZIP contrôle l’intégrité des octets, sans valider la propriété des chemins. Le contenu perdu correspond à une base ancienne. Git ne permet pas d’identifier la copie locale exacte choisie par l’auteur.

## Utilisation des ateliers corrigés

Télécharger les HTML Artistes, Dossiers et Carnets à la racine. Conserver le dossier atelier-regards-croises-v3-2 entier pour Regards croisés. Remplacer les copies locales précédentes. Enregistrer séparément les JSON de travail.

Les ateliers ne publient plus les index, crédits, nouveautés, polices, icônes ou sitemap. Ces mises à jour éditoriales demandent une intervention séparée sur la version courante. Les quatre fichiers de données dans assets/catalogues alimentent les gabarits Artistes et Lieux. Les fiches individuelles restent des pages HTML. Les ateliers continuent de générer leur propre présentation.

| Atelier | Pages FR et EN | Médias du projet |
|---|---|---|
| artistes | fiche, recit et decouverte du projet | images/identifiant/ |
| dossiers | dossier, recit et decouverte du projet | images/identifiant/ |
| regards | fiche, recit et decouverte du projet | assets/images/regards-croises/identifiant/ |
| carnets | carnet, sections déclarées et compléments | assets/carnets/identifiant/ |
| parcours | parcours thématique déclaré, variantes anglaises prévues | assets/images/parcours/identifiant/ |

La liste des projets autorisés figure dans perimetres.json. Pour une nouvelle fiche, enregistrer son identifiant dans une modification de maintenance distincte avant intégration. Pour Parcours, seul le contrôle d’intégration est fourni. L’éditeur autonome n’a pas été retrouvé.

1. Avant décompression, lancer par exemple `python3 controle/verifier.py artistes raphael --zip chemin/raphael.zip`. En cas de refus, ne rien copier.
2. Intégrer dans une branche dédiée, par exemple `atelier/artistes/raphael`, puis contrôler les commits avec `python3 controle/verifier.py artistes raphael --base origin/main`.
3. Ouvrir une demande de fusion. Le workflow lit les règles de la branche cible. Une branche hors atelier requiert le libellé de maintenance `maintenance-site` pour passer ce contrôle. Réserver ce libellé aux mainteneurs après examen du diff.
4. Après validation de cette livraison, configurer la protection de main avec demande de fusion obligatoire, contrôle verifier obligatoire et aucun push direct. Le workflow seul ne verrouille pas le dépôt. Ces réglages et la production sont inchangés.

## Vérifications locales

- `python3 controle/test_perimetres.py` teste les cinq périmètres. Le diff du commit fautif a échoué dès artistes.html.
- `python3 controle/test_export.py` nécessite Python 3.10+, Playwright, Chromium et une copie du site avec médias. Le test utilise un répertoire temporaire et un serveur local. Il contrôle 40 refus dans les quatre générateurs de ZIP et rejoue les 27 fichiers de Raphaël. Le JSON de travail original manque. Le test de génération de fiche sur données minimales est donc distinct du réemballage des fichiers publiés.
- 18 comparaisons sous Chromium à 390, 768 et 1440 px, avec les polices locales et un rendu logiciel stabilisé. Captures du premier écran identiques, géométrie des éléments identique sur toute la page. Contrôle séparé des images et chemins internes des six pages, des deux fiches et des deux pages de crédits, sans débordement horizontal constaté. Navigation FR/EN des six rubriques testée. Les sites externes et les autres navigateurs ne sont pas couverts.
- L’écart antérieur de Lieux (146 entrées FR et 145 EN après restauration) est conservé. La version française comporte une référence supplémentaire au David dans le parcours Corps.

Aucune fusion ni mise en production.

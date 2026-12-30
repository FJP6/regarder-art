# Giorgione — L’Énigme / The Enigma

Collection : Un tableau, plusieurs regards. **Production finale après validation explicite des aperçus par Jérôme.**

## Vidéos et couvertures

- [Capsule FR](capsules/Giorgione-Tempete-FR.mp4), 99,20 s.
- [Capsule EN](capsules/Giorgione-Tempete-EN.mp4), 93,00 s.
- [Frise FR](frises/Giorgione-Frise-FR.mp4), 20,00 s, silencieuse.
- [Frise EN](frises/Giorgione-Frise-EN.mp4), 20,00 s, silencieuse.
- [Vignette FR](vignettes/Giorgione-Vignette-FR.jpg) · [EN](vignettes/Giorgione-Vignette-EN.jpg).

MP4 H.264, 1080 × 1920, 30 fps, yuv420p. Les capsules sont textuelles, sans voix off ni musique intégrée ; le prompt Suno est dans `publications/Prompt-Suno.txt`. Aucun morceau non autorisé n’est inclus.

## Dossier de livraison

- [Rapport final](controle/RAPPORT.md), [ffprobe](controle/ffprobe-final.json), [contrôles automatiques](controle/qa-final.json), [empreintes et tailles](controle/livraison.json).
- [Validation](controle/validation.json), aperçus FR/EN et démonstration de l’échelle dans `apercus/`.
- [Sources et licences](credits/SOURCES.md), [réserves historiques](credits/VERIFICATION-HISTORIQUE.md), [inventaire](credits/inventaire.json).
- [Publication FR](publications/Publication-FR.md) · [EN](publications/Publication-EN.md), textes de frises et liens directs vérifiés.
- Découpages exacts en JSON et CSV dans `sources/fr/` et `sources/en/`, avec timecodes, texte, chemin source, cadrages, trajectoires, fondus, durées et indications musicales.
- Planches extraites des fichiers encodés : `controle/Encode-*.jpg`. Contrôles pleine résolution et simulations séparées des quatre plateformes dans `apercus/`.

## Reproduction

Python 3, Pillow 13.0.0, numpy ; ffmpeg/ffprobe avec libx264. Les quatre sources authentiques et les véritables polices Caveat et Bebas Neue se trouvent dans `sources/assets/`, licences OFL incluses. Aucun service génératif n’est utilisé.

Depuis ce dossier :

```sh
python sources/produce.py all
python sources/check_final.py
python sources/delivery.py
```

Le rendu est autorisé seulement si `controle/validation.json` enregistre l’accord explicite. `produce.py` permet aussi de rendre séparément `capsule-fr`, `capsule-en`, `frise-fr` ou `frise-en`, en remplaçant le fichier final correspondant, sans créer de variante supplémentaire. Il reprend les découpages et ne réinitialise pas le texte ni les durées. Ne pas relancer l’ancien générateur d’aperçus `render.py` après le rendu sans réappliquer `produce.py` : ses plans de préparation seraient régénérés.

Échelle X = 62, Y = 0 à 1919 inclus, repère fixe Y = 330, 8 px/an. Intervalle Giotto–Piero : 1348 px ; Léonard–Giorgione : 32 px. L’axe est peint après chaque fondu pour rester visible. Les œuvres sont contenues sans déformation ; les mouvements de capsule utilisent une échelle uniforme et un fond flouté de la reproduction authentique quand le tableau entier ne remplit pas le format vertical.

Les dates et le texte du brief approuvé sont conservés. Les réserves sur les datations institutionnelles et la vérification primaire de Wind sont documentées, sans affirmation de certitude nouvelle. Aucune page publique ni fiche artiste n’a été modifiée. Aucune publication ou programmation sur les réseaux sociaux.

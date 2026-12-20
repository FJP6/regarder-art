# Une lumière dans la nuit — Noël 2026
Capsule adulte FR/EN, durée 120 s, sans musique ni introduction. Frise Noël FR/EN de 15 s, modèle vertical doré adapté du modèle Giotto/Arcimboldo V2.
Montage : 3 reproductions fournies par Jérôme. Cadrages continus calculés à 30 i/s. Les rares fonds noirs en vue d’ensemble préservent les proportions des tableaux. Les retours à la ligne et la traduction anglaise ont été choisis pour l'écran vertical.
## Reproduction du rendu
Python 3, Pillow, NumPy, FFmpeg compilé avec libass/libx264, police Liberation Serif.
```sh
python sources/render.py
python sources/frise.py
```
Le plan des cadrages et les textes sont enregistrés dans sources/plans.json et les légendes ASS.
Voir CREDITS.md et controle/ pour les vérifications.

## Versions GitHub
Les capsules publiées dans cette branche sont les copies 1080 × 1920 compressées pour respecter la taille maximale du transfert. Les originaux CRF 21 de meilleure qualité ont été remis séparément à Jérôme. Pour reproduire les versions compactes à partir du rendu original : `sh sources/compact.sh`. Les planches de contrôle des capsules ont été extraites des rendus originaux. Les frises restent dans leur encodage initial.

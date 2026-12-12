# Regarder l’Art — La Calomnie d’Apelle

**Sandro Botticelli, vers 1495 — versions française et anglaise de 100 secondes.**

## Télécharger les vidéos

- [Français — MP4, 1 min 40](calomnie-botticelli-fr-100s.mp4?raw=true)
- [English — MP4, 1 min 40](calomnie-botticelli-en-100s.mp4?raw=true)

1080 × 1920, vertical 9:16, 30 images/seconde, H.264 / AAC. Musique intégrée, sans voix off ni bruitage. Les versions FR et EN partagent les mêmes cadrages et minutages.

![Aperçu français](apercu-fr.jpg)

## Montage validé

La peinture authentique est parcourue de droite à gauche. Aucun personnage n’est animé, aucun élément n’est généré ni déformé. Le premier plan est resserré sur la tête du roi. Les textes sur l’œuvre apparaissent toujours en bas, à la même hauteur ; un voile sombre local et diffus s’adapte à la luminosité sous les phrases.

Le montage initial de 80 secondes a été allongé de 20 secondes : 14 secondes supplémentaires sur l’œuvre et 6 secondes de crédits. La frise conserve ses 7 secondes et respecte les écarts entre 1460, 1465, 1495 et 1511. Botticelli apparaît en doré.

| Temps | Séquence |
| --- | --- |
| 00–14 s | Le juge aux oreilles d’âne |
| 14–27 s | L’Ignorance et le Soupçon |
| 27–41 s | La Calomnie, la Fraude et la Tromperie |
| 41–54 s | L’innocent |
| 54–70 s | Le Repentir et la Vérité |
| 70–87 s | Dézoom ; tableau entier de 83,6 à 87 s |
| 87–94 s | Frise Renaissance |
| 94–100 s | Crédits de l’œuvre et de la musique |

## Documents et sources

- [Descriptions de publication FR / EN](PUBLICATION-FR-EN.md) : conserver le crédit musical lors de toute publication.
- [Crédits et licences](CREDITS.txt).
- Sous-titres : [FR](sous-titres-fr.srt), [EN](sous-titres-en.srt).
- Cadrages et textes éditables : [FR](plans-textes-fr.json), [EN](plans-textes-en.json).
- Frises finales : [FR](frise-finale-fr.png), [EN](frise-finale-en.png).
- Écrans de crédits : [FR](credits-fr.png), [EN](credits-en.png).
- Sources de rendu : [FR](sources/fr/render.py), [EN](sources/en/render.py).
- [Empreintes SHA-256](SHA256SUMS.txt).

Pour refaire un export avec Python, Pillow et FFmpeg installés : `python sources/fr/render.py` ou `python sources/en/render.py`. Les résultats sont écrits dans le dossier de langue correspondant. Les ressources communes se trouvent dans `sources/assets/`.

Les textes anglais, la frise et les crédits sont traduits ; la marque **REGARDER L’ART** est conservée.

Ce dossier constitue une livraison dans le dépôt. La publication sur les réseaux sociaux n’est pas effectuée.

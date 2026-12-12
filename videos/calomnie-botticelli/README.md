# Regarder l’Art — La Calomnie d’Apelle

**Sandro Botticelli, vers 1495 — versions française et anglaise de 100 secondes.**

**Statut : capsule publiée — confirmation de l’auteur le 12 décembre 2026.** Les réglages ci-dessous sont conservés comme référence pour les prochains montages. Cette mise à jour concerne uniquement la fiche de la capsule : aucun nouvel export ni aucune republication ne sont demandés.

## Télécharger les vidéos

- [Français — MP4, 1 min 40](calomnie-botticelli-fr-100s.mp4?raw=true)
- [English — MP4, 1 min 40](calomnie-botticelli-en-100s.mp4?raw=true)

1080 × 1920, vertical 9:16, 30 images/seconde, H.264 / AAC. Musique intégrée, sans voix off ni bruitage. Les versions FR et EN partagent les mêmes cadrages et minutages.

![Aperçu français](apercu-fr.jpg)

## Montage et réglages de référence

La peinture authentique est parcourue de droite à gauche. Aucun personnage n’est animé, aucun élément n’est généré ni déformé. Le premier plan est élargi sur le roi et ses conseillères pour limiter le grossissement de la reproduction : hauteur de champ de 720 pixels source au départ, puis 780 pixels à 5,09 secondes, au lieu de 300 et 330. Le mouvement rejoint le cadrage existant à 14 secondes. Après examen de la capture TikTok fournie par l’auteur, les textes et leur voile ont été abaissés de 170 pixels. Les textes sur l’œuvre utilisent Caveat Bold et deux positions fixes communes aux deux langues : ancre X=475, Y=1210 pour une ligne et Y=1222 pour deux lignes, dans la zone X=100–850, Y=1190–1430. Les blocs de deux lignes et leur voile sont abaissés de 12 pixels supplémentaires, sans changement de taille ni de retour à la ligne. Les retours à la ligne et la taille s’adaptent à chaque phrase pour que les lettres et leur ombre restent entièrement dans cette zone. Le voile sombre local et diffus accompagne ce déplacement et s’adapte à la luminosité sous les mots.

La frise et les crédits ont également été repositionnés, avec l’accord de l’auteur, pour conserver leurs textes dans X=100–850, Y=280–1470. Le contenu, les couleurs, la mise en évidence de Botticelli et les durées sont conservés ; les informations principales de la frise gardent leurs tailles d’origine. À partir de 14 secondes, les cadrages et mouvements sont inchangés. Les fondus des textes, la durée de 100 secondes et les pistes audio sont préservés.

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
- [Contrôle des zones de sécurité FR / EN](controle-securite/README.md), avec mesures de chaque phrase et planches visuelles issues des MP4.

Pour refaire les deux exports avec Python, Pillow et FFmpeg installés : `python sources/render-bilingual.py`. Ce rendu réutilise les mêmes images de caméra pour les deux langues et copie directement les pistes audio des MP4 existants, sans les réencoder. Les résultats sont écrits dans `sources/fr/` et `sources/en/` pour vérification avant remplacement des fichiers de livraison. Les rendus autonomes `python sources/fr/render.py` et `python sources/en/render.py` restent disponibles ; ils reconstruisent la musique depuis sa source. Les ressources communes se trouvent dans `sources/assets/`.

Les textes anglais, la frise et les crédits sont traduits ; la marque **REGARDER L’ART** est conservée.

Ce dossier conserve les fichiers de livraison et les réglages de référence de la capsule, publiée sur les réseaux sociaux par l’auteur.

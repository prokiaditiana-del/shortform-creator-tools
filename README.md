# ShortForm Creator Tools

**Annuaire open source d'outils gratuits pour créateurs de contenu** — 554 outils répertoriés, vérifiés et mis à jour régulièrement, avec pour chacun : le lien officiel, la catégorie, une description en français, les limites de l'offre gratuite et le prix minimum de l'abonnement quand il existe.

🌐 Site public : https://shortform-creator-tools-free.surge.sh

Maintenu par **Kiaditiana RAJAONAH (Kiadi)**, monteur vidéo freelance et formateur à Antananarivo, Madagascar — Page Facebook [ShortForm Creator](https://www.facebook.com/Kiaditiana).

## Pourquoi ce projet

Les créateurs de contenu, surtout dans les pays où les abonnements en dollars sont difficiles à payer, perdent un temps fou à chercher des outils gratuits qui fonctionnent vraiment. Cet annuaire rassemble en un seul endroit les outils testés et vérifiés : génération d'images et de vidéos IA, voix, musique, lipsync, e-mails et numéros temporaires, VPN gratuits, et outils open source pour agents IA (yt-dlp, FFmpeg, Auto-Editor, rembg, Blender, Free-LLM, skill-distill, Cinetic…).

Chaque entrée indique honnêtement ce qui est gratuit, quelles sont les limites, et combien coûte l'abonnement le moins cher — pas de « gratuit » trompeur.

## Catégories

| Catégorie | Outils |
|---|---|
| 🎬 Vidéos IA | 91 |
| 🖼️ Images IA | 86 |
| 📧 E-mails temporaires | 77 |
| 🎵 Musique IA | 62 |
| 🎙️ Voix IA | 53 |
| 🆕 Nouveauté | 36 |
| 📱 Numéros temporaires | 33 |
| 🔒 VPN gratuits | 23 |
| 🎥 Seedance 2.5 | 20 |
| 👄 Lipsync | 20 |
| 🤖 Claude gratuit | 16 |
| ✨ Magi 2 | 13 |
| 🌊 MiniMax H3 | 12 |
| 🎞️ Happy Wan | 12 |
| **Total** | **554** |

## Utilisation

### Chercher un outil en ligne de commande

```bash
python3 scripts/search.py voix          # recherche par mot-clé
python3 scripts/search.py --category "Vidéos IA"
python3 scripts/search.py --free        # uniquement 100 % gratuits
python3 scripts/search.py --list-categories
```

### Utiliser les données

Toutes les données sont dans [`data/tools.json`](data/tools.json) :

```json
{
  "name": "yt-dlp",
  "url": "https://github.com/yt-dlp/yt-dlp",
  "category": "🆕 Nouveauté",
  "category_key": "nouveaute",
  "description": "Télécharge des vidéos et audios depuis YouTube…",
  "free_limits": "100 % gratuit et open source, sans compte ni limite",
  "price": "100 % gratuit"
}
```

Vous pouvez réutiliser ce jeu de données dans vos propres projets, sites ou agents IA, sous licence MIT (voir ci-dessous).

## Contribuer

Les contributions sont bienvenues, surtout :

- **Ajouter un outil gratuit** pas encore répertorié (lien officiel uniquement, pas de lien d'affiliation déguisé) ;
- **Corriger** une limite gratuite ou un prix qui a changé ;
- **Signaler** un outil mort, devenu payant ou dangereux.

Pour proposer un outil, ouvrez une issue ou une pull request en ajoutant une entrée dans `data/tools.json` avec : `name`, `url` (officiel), `category`, `description` (français, 1–2 phrases), `free_limits` (ce qui est vraiment gratuit) et `price` (prix minimum ou « 100 % gratuit »).

Règles simples : pas de faux « gratuit », pas de lien raccourci, pas de spam. Chaque outil ajouté est vérifié avant fusion.

## Licence

[MIT](LICENSE) © 2026 Kiaditiana RAJAONAH.

Les outils répertoriés appartiennent à leurs auteurs respectifs ; cet annuaire ne fait que les référencer avec un lien vers leur site officiel.

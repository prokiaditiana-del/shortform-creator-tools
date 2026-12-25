#!/usr/bin/env python3
"""Recherche et filtrage dans l'annuaire ShortForm Creator Tools.

Usage :
    python3 scripts/search.py voix
    python3 scripts/search.py --category "Vidéos IA"
    python3 scripts/search.py --free
    python3 scripts/search.py --list-categories
"""
import argparse
import json
import pathlib
import sys
import unicodedata

DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "tools.json"


def norm(text: str) -> str:
    """Minuscules sans accents, pour une recherche tolérante."""
    return "".join(
        c for c in unicodedata.normalize("NFKD", text.lower())
        if not unicodedata.combining(c)
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Chercher un outil gratuit")
    parser.add_argument("query", nargs="*", help="mot(s)-clé(s)")
    parser.add_argument("--category", help="filtrer par catégorie")
    parser.add_argument("--free", action="store_true",
                        help="uniquement les outils 100 % gratuits")
    parser.add_argument("--list-categories", action="store_true",
                        help="lister les catégories et leur nombre d'outils")
    args = parser.parse_args()

    data = json.loads(DATA.read_text(encoding="utf-8"))
    tools = data["tools"]

    if args.list_categories:
        counts = {}
        for tool in tools:
            counts[tool["category"]] = counts.get(tool["category"], 0) + 1
        for category, count in sorted(counts.items(), key=lambda kv: -kv[1]):
            print(f"{count:>4}  {category}")
        print(f"{len(tools):>4}  TOTAL")
        return 0

    query = norm(" ".join(args.query))
    results = []
    for tool in tools:
        haystack = norm(" ".join([
            tool["name"], tool["category"], tool["description"],
            tool["free_limits"], tool["price"],
        ]))
        if query and query not in haystack:
            continue
        if args.category and norm(args.category) not in norm(tool["category"]):
            continue
        if args.free and "100 %" not in tool["price"]:
            continue
        results.append(tool)

    for tool in results:
        print(f"{tool['name']}  [{tool['category']}]")
        print(f"  {tool['url']}")
        print(f"  {tool['description']}")
        print(f"  Gratuit : {tool['free_limits']}  |  Prix : {tool['price']}")
        print()
    print(f"{len(results)} outil(s) trouvé(s) sur {len(tools)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

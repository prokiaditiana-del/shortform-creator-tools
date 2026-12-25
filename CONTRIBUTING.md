# Contribuer

Merci de vouloir améliorer l'annuaire ShortForm Creator Tools !

## Ajouter ou corriger un outil

1. Vérifiez que l'outil n'est pas déjà dans `data/tools.json`
   (`python3 scripts/search.py nom-de-l-outil`).
2. Ajoutez une entrée avec les champs : `name`, `url` (site officiel
   uniquement), `category`, `description` (français, 1–2 phrases),
   `free_limits` (ce qui est vraiment gratuit, avec les limites) et
   `price` (prix minimum de l'abonnement, ou « 100 % gratuit »).
3. Ouvrez une pull request en expliquant ce que vous avez vérifié
   (date de vérification, offre gratuite testée ou lue sur le site officiel).

## Règles

- Pas de faux « gratuit » : si l'offre gratuite a des limites, écrivez-les.
- Pas de lien raccourci ni de lien d'affiliation déguisé.
- Pas d'outil dangereux, illégal ou qui vole les données des utilisateurs.
- Un outil mort ou devenu payant ? Ouvrez une issue, on le retire ou on
  corrige sa fiche.

Chaque proposition est vérifiée avant fusion. Merci !

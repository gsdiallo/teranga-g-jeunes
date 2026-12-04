# Téranga-G Jeunes Sénégal — site et contenu

Ce dépôt contient le site de l'association, le texte de chaque page, et le
programme qui assemble le tout.

## Comment ça marche

```
contenu/          ← ce que vous modifiez : le texte
  pages/          ← un fichier par page (titre, chapô, image, texte libre)
  journal/        ← un fichier par actualité
generateur/       ← le programme qui assemble le site (ne pas modifier)
site/             ← le site terminé : c'est ce qui est publié
```

Vous modifiez un fichier dans `contenu/`. À chaque enregistrement sur la
branche `main`, GitHub reconstruit le site et le publie automatiquement
(GitHub Pages). Comptez une minute.

## Écrire une actualité

1. Dans `contenu/journal/`, créez un fichier, par exemple
   `2026-12-15-nouvelle-rentree.md`.
2. Commencez par l'en-tête, puis écrivez le texte :

```
---
titre: "Une nouvelle rentrée à l'académie"
date: "15 décembre 2026"
rubrique: "Terrain"
chapeau: "Deux phrases qui résument l'article."
image: "classe.webp"
slug: "journal-nouvelle-rentree.html"
ordre: "2026-12-15"
---

Le premier paragraphe.

Le deuxième paragraphe. On peut mettre du **gras** avec deux astérisques.
```

3. Enregistrez. L'article apparaît sur la page Journal, et sa page est créée
   automatiquement.

## Modifier une page existante

Ouvrez un fichier dans `contenu/pages/`. Les champs de l'en-tête remplacent les
textes de tête de la page :

| Champ | Ce qu'il remplace |
|---|---|
| `titre` | le grand titre de la page |
| `surtitre` | le petit mot au-dessus du titre |
| `chapeau` | le paragraphe d'introduction |
| `image` | la photo de tête |
| `description` | le texte affiché par Google |

Le texte placé **après** l'en-tête s'ajoute en bas de la page, sous forme de
section supplémentaire. Vous pouvez utiliser `## Un titre` pour un sous-titre
et `- ` pour une liste.

## Écrire en ligne, sans rien installer

Sur GitHub, cliquez sur un fichier, puis sur l'icône crayon. Écrivez, puis
« Commit changes ». C'est tout : la reconstruction démarre seule.

## Reconstruire sur votre ordinateur (facultatif)

```
python generateur/build.py
```

Le site est régénéré dans `site/`. Aucune dépendance à installer.

## Ce qui reste dans le programme

Les grilles de programmes, les chiffres, l'organigramme et la mise en page
vivent dans `generateur/build.py`. Pour les modifier, passez par le prestataire
ou par l'association : ce fichier n'est pas destiné à l'édition quotidienne.

## Publication

`.github/workflows/publier.yml` reconstruit et publie à chaque envoi sur
`main`. Le site de production reste chez OVH tant que la bascule n'est pas
faite ; cette version sert de site de travail et de secours.

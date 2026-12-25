# Système de design — Téranga-G Jeunes Sénégal

Document de référence pour le développeur : ce qui est défini, pourquoi, et comment l'étendre
sans casser la cohérence.

---

## 1. Intention

Le site reprend la grammaire éditoriale des grandes ONG internationales (grande photographie,
titres serif, blancs généreux, chiffres mis en scène) mais avec une palette et une typographie
qui évoquent la Téranga : vert profond, sable, terre cuite, or.

Trois principes :

1. **La preuve avant l'émotion** — un chiffre, une source, un document avant une image forte.
2. **Une seule action par écran** — « Faire un don » reste l'action principale, jamais concurrencée.
3. **La sobriété coûte peu** — pas d'animation décorative, pas de carrousel, pas de vidéo.

---

## 2. Couleurs

| Token | Hex | Usage |
|---|---|---|
| `--ink` | `#0E211C` | Texte principal, pied de page |
| `--forest` | `#12342C` | Sections sombres, boutons secondaires |
| `--forest-2` | `#1A4A3D` | Survol, aplats secondaires |
| `--forest-3` | `#2A5F50` | Accents sur fond sombre |
| `--terracotta` | `#C3562F` | Action principale, accents, liens |
| `--terracotta-d` | `#A5451F` | Survol du bouton principal |
| `--gold` | `#E0A44B` | Accents sur fond sombre, surtitres |
| `--sand` | `#F3ECDF` | Fonds alternés, texte sur sombre |
| `--sand-2` | `#EADFCC` | Fonds d'image en attente |
| `--paper` | `#FBF8F1` | Fond principal |
| `--stone` | `#5F7169` | Texte secondaire |
| `--stone-light` | `#8C9C94` | Métadonnées, légendes |
| `--line` | `rgba(14,33,28,.14)` | Filets sur fond clair |
| `--line-dark` | `rgba(243,236,223,.18)` | Filets sur fond sombre |

Règles :
- Un seul accent fort par écran (terracotta ou or, jamais les deux à égalité).
- Sur fond forêt, le terracotta n'est utilisé qu'en petit élément (puce, numéro) : préférer l'or.
- Ne pas introduire de couleur supplémentaire sans mettre à jour ce tableau.

---

## 3. Typographie

Deux familles, auto-hébergées, en variable (un fichier par famille) :

- **Sora** — titres, citations, chiffres clés, noms de lieux. Direction : Grand titre ExtraBold
  (800), titres de sections Semibold (600), chiffres clés Bold (700).
- **DM Sans** — textes, interface, surtitres. Direction : menu Medium (500), paragraphes Regular
  (400), boutons Semibold (600).

### Échelle

| Rôle | Taille | Détail |
|---|---|---|
| H1 héros | `clamp(2.6rem, 6.2vw, 5.4rem)` | Sora, interligne 1.02, `text-wrap: balance` |
| H1 page intérieure | idem | Largeur max 18–20 caractères |
| H2 section | `clamp(2rem, 4.4vw, 3.6rem)` | Sora |
| H3 carte | `clamp(1.45rem, 2.4vw, 2rem)` | Sora |
| Chapeau | `clamp(1.05rem, 1.55vw, 1.3rem)` | DM Sans, `--stone`, max 62 caractères |
| Corps | 17 px / 1.65 | DM Sans 400 |
| Surtitre | 11 px, `letter-spacing .2em`, majuscules | DM Sans 700, précédé d'un filet de 26 px |
| Métadonnées | 12–13 px | DM Sans 500, `--stone-light` |

Ne pas descendre le corps sous 16 px sur mobile. Ne pas utiliser Sora pour des paragraphes
longs : réserver aux titres (lisibilité à l'écran).

---

## 4. Grille et rythme

- Conteneur : `min(1360px, 100% - 2 × gutter)`, gouttière `clamp(20px, 4.2vw, 56px)`.
- Colonnes : grilles CSS 2/3/4 colonnes ; pas de framework.
- Rythme vertical : `clamp(72px, 9vw, 148px)` entre sections, `clamp(48px, 6vw, 90px)` en version
  resserrée.
- Filets de 1 px plutôt que des ombres : l'ombre n'est utilisée que sur le méga-menu.

---

## 5. Composants

| Composant | Classe | Notes |
|---|---|---|
| Bouton | `.btn`, `.btn--ghost`, `.btn--light`, `.btn--sm` | Pilule, 15×26 px, flèche animée |
| Lien fléché | `.link-arrow` | Soulignement bas, écart qui s'ouvre au survol |
| Carte programme | `.card` | Image 4:3, zoom 1.045 au survol, numéro en pastille |
| Bloc article | `.post` | Image 3:2, rubrique + date, titre Sora |
| Liste de sites | `.site-row` | Numéro, ville, description, étiquette |
| Liste de documents | `.doc` | Titre + métadonnée empilés, statut à droite |
| Grille d'organes | `.org` | Cellules séparées par des filets de 1 px |
| Étapes numérotées | `.step` | Numéro or, filet supérieur |
| Accordéon | `.accordion` (`<details>`) | Plus qui pivote en croix |
| Formulaire | `.field`, `.form-inline` | Labels en majuscules 11 px, bordure fine |
| Bandeau d'appel | `.cta-band` | Image de fond assombrie, boutons centrés |

Chaque composant est autonome : aucune classe utilitaire de type Tailwind n'est utilisée, pour
que le CSS reste lisible par une personne non développeuse.

---

## 6. Images

- Format **WebP**, qualité 74–80, largeur maximale 2200 px (héros) / 1200 px (contenu).
- Toujours renseigner `width` et `height` (ratio) pour éviter le décalage de mise en page.
- `loading="lazy"` partout sauf le héros (`fetchpriority="high"` + `preload`).
- Traitement appliqué : colorimétrie +4 %, contraste +3 %, recadrage centré.
- Un dégradé sombre (`hero__media::after`) garantit la lisibilité du texte : ne pas le retirer.

---

## 7. Mouvement

- Apparition au scroll : `translateY(22px)` → 0, 800 ms, décalage en cascade (`--d`).
- Survol : zoom d'image 1.045 sur 800 ms, flèches qui se déplacent de 4 px.
- Aucune animation en boucle, sauf le halo des points de la carte.
- `prefers-reduced-motion` désactive tout : à conserver impérativement.

---

## 8. Ce qu'il faut éviter

- Empiler plus de deux niveaux de gris différents dans une même section.
- Mettre du texte sur une photo sans dégradé ni voile.
- Utiliser le terracotta pour de grands aplats (il « crie » et perd sa fonction d'accent).
- Ajouter un carrousel : la maquette n'en contient pas, volontairement.
- Modifier les tailles de titre sans revoir les largeurs maximales (les lignes deviennent trop longues).

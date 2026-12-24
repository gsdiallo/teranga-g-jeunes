# Téranga-G Jeunes Sénégal — maquette du site public

Maquette statique, prête à ouvrir dans un navigateur, destinée à être remise à un développeur
comme référence de conception et de contenu. **Novembre 2026 — v1.0.**

---

## 1. Ce que contient cette livraison

Un site vitrine complet de **8 pages**, sans dépendance, sans build, qui s'ouvre par un simple
double-clic sur `index.html`.

| Page | Rôle |
|---|---|
| `index.html` | Accueil : héros, manifeste, repères chiffrés, 6 programmes, focus séjours de remobilisation, carte des sites, journal, agir, lettre d'information |
| `programmes.html` | Les 6 axes d'intervention, ancrés et détaillés |
| `sejours-de-remobilisation.html` | Page « cœur de métier » : dispositif, objectifs, déroulé, FAQ |
| `impact.html` | Cadre de suivi, indicateurs, documents publics, gouvernance |
| `agir.html` | Don (montants, affectation, moyens de paiement), bénévolat, partenariats, mécénat |
| `a-propos.html` | Histoire, vision/mission/but, valeurs, organes de gouvernance, France–Sénégal |
| `journal.html` | Actualités (exemples) et rendez-vous |
| `contact.html` | Coordonnées, formulaire, accès aux trois sites |

Le contenu éditorial est tiré des **statuts (V5, 12 juin 2025)** et de la **feuille de route
2026**. Voir `CONTENUS-A-VALIDER.md` pour la liste exacte de ce qui est réel, proposé ou fictif.

---

## 2. Comment la regarder

**Le plus simple** : double-cliquer sur `index.html`.

**Avec un serveur local** (recommandé pour tester les chemins et le cache) :

```bash
cd site-teranga-g
python -m http.server 8080
# puis http://localhost:8080
```

Aucune installation, aucun `npm install`, aucune compilation.

---

## 3. Arborescence

```
site-teranga-g/
├── index.html
├── programmes.html
├── sejours-de-remobilisation.html
├── impact.html
├── agir.html
├── a-propos.html
├── journal.html
├── contact.html
├── robots.txt
├── sitemap.xml
└── assets/
    ├── css/site.css          # feuille unique, ~37 Ko, commentée par sections
    ├── js/site.js            # ~7 Ko, vanilla, sans dépendance
    ├── fonts/                # Fraunces + Manrope (woff2 variables, auto-hébergées)
    ├── img/                  # 13 visuels WebP + logo (3 variantes) + favicon PNG
    └── docs/statuts-tgj-senegal.pdf
```

---

## 4. Choix techniques

| Sujet | Choix | Pourquoi |
|---|---|---|
| Stack | HTML/CSS/JS natifs, zéro dépendance | Aucune dette, aucune mise à jour de paquets, hébergement statique possible partout |
| Polices | Fraunces (titres) + Manrope (texte), **auto-hébergées** | Pas d'appel à Google Fonts : RGPD, latence, fonctionnement hors ligne |
| Images | WebP, dimensions explicites, `loading="lazy"` sauf le héros | Poids maîtrisé (héros ≈ 230 Ko), pas de CLS |
| Carte | SVG généré depuis Natural Earth (domaine public) | Pas de librairie carto, pas de clé API, poids ≈ 4 Ko |
| Icônes | SVG inline | Pas de police d'icônes, pas de requête supplémentaire |
| Accessibilité | Lien d'évitement, focus visibles, `aria-expanded`, contrastes AA, `prefers-reduced-motion` | Base saine à conserver |
| SEO | `<title>`, description, Open Graph, canonical, JSON-LD `NGO`, sitemap | Prêt pour la mise en ligne |

**Compatibilité** : navigateurs modernes (Chrome/Edge/Firefox/Safari 2023+). WebP est universel
depuis 2020. Aucun polyfill n'est nécessaire.

---

## 5. Structure des fichiers HTML

Chaque page est autonome. L'en-tête (menu méga) et le pied de page sont **dupliqués** dans les
8 fichiers : c'est volontaire pour une maquette (aucun outil à installer). En production, deux
options :

1. **Générateur statique** (recommandé) — Astro ou Eleventy : un `layout` unique, des collections
   pour le journal, un CMS Git (Decap, Keystatic) pour l'équipe communication.
2. **CMS** — WordPress ou Strapi si l'association veut publier sans développeur. Reprendre alors
   `site.css` tel quel et transformer les blocs en composants.

Ne pas maintenir la duplication à la main au-delà de la maquette : c'est le premier point de
dette.

---

## 6. Mise en production — ce qu'il reste à brancher

| Élément | État dans la maquette | À faire |
|---|---|---|
| **Formulaire de contact** | `data-demo`, affiche un message | Envoi serveur + anti-spam (Turnstile/hCaptcha) + accusé de réception |
| **Don en ligne** | Sélection de montant, bouton inactif | Intégration Wave / Orange Money / carte ; **le montant et la confirmation doivent être validés côté serveur** (webhook), jamais dans le navigateur |
| **Lettre d'information** | Champ + message | Brancher sur Brevo/Mailjet/Listmonk, double opt-in, désinscription en un clic |
| **Journal** | 3 articles d'exemple codés en dur | Collection CMS avec champs : titre, date, rubrique, image, chapô, corps |
| **Documents** | PDF des statuts fourni | Ajouter rapport d'activité, comptes, politiques (espace « Transparence ») |
| **Mentions légales / confidentialité** | Liens vides | Rédiger (obligation légale), héberger |
| **Analytics** | Aucun | Préférer une solution sans cookie (Matomo auto-hébergé, Plausible) |
| **Formulaire de don / contact** | — | Prévoir la conservation des données et l'information RGPD |

### Hébergement
N'importe quel hébergement statique convient (Netlify, Vercel, GitHub Pages, o2switch, VPS).
Pour un public majoritairement sénégalais, privilégier une origine proche (Europe de l'Ouest ou
CDN) et **activer la compression Brotli** : le CSS tombe alors sous 8 Ko.

---

## 7. Performance — budget à tenir

Cible mesurée sur la maquette : **< 600 Ko** pour la première visite de l'accueil.

| Poste | Poids |
|---|---|
| HTML | 15–37 Ko |
| CSS | 37 Ko (≈ 8 Ko compressé) |
| JS | 7 Ko |
| Polices | 105 Ko (2 fichiers variables) |
| Héros WebP | 230 Ko |
| Images sous la ligne de flottaison | chargées à la demande |

Règles à conserver : une seule police par graisse (variable), images en WebP ≤ 1600 px de large,
`width`/`height` sur chaque `<img>`, pas de vidéo en autoplay, pas de librairie JS ajoutée sans
justification.

---

## 8. Accessibilité — points déjà traités

- Lien « Aller au contenu », repères de navigation, `aria-expanded` sur le menu.
- Focus visible (contour terracotta), navigation clavier du méga-menu (Échap pour fermer).
- Contrastes texte/fond vérifiés sur les combinaisons principales (sable sur vert forêt).
- `prefers-reduced-motion` : animations désactivées.
- Textes alternatifs : décoratifs en `alt=""`, la carte a un `aria-label` explicite.

Reste à faire : test lecteur d'écran (NVDA/VoiceOver), vérification des formulaires (labels,
messages d'erreur), audit RGAA/WCAG 2.2 AA.

---

## 9. Ce qu'il ne faut pas faire

- **Ne pas publier les photographies en l'état.** Ce sont des images d'illustration libres de
  droits, pas des photos de l'association. Utiliser des photos réelles, avec autorisation écrite
  des personnes (et des responsables légaux pour les mineurs).
- **Ne pas inventer de chiffres d'impact.** La page Impact assume des indicateurs « à publier » :
  c'est volontaire et plus crédible qu'un chiffre non vérifiable.
- **Ne pas activer le don sans validation serveur** du montant et du statut du paiement.
- **Ne pas ajouter de bandeau cookies** si l'analytics retenu n'utilise pas de cookie.

---

## 10. Prochaines étapes suggérées

1. Valider les contenus listés dans `CONTENUS-A-VALIDER.md` avec la direction.
2. Remplacer les visuels par des photos de l'association (séances photo à Saly/Mbour).
3. Brancher le formulaire de contact (rapide) puis le don (plus long : conventions Wave/Orange Money).
4. Passer sur Astro + CMS Git pour le journal.
5. Auditer l'accessibilité et les performances sur un vrai téléphone en 3G.
6. Mettre en ligne sur `teranga-g.sn` avec redirection HTTPS et sauvegarde.

---

## 11. Crédits

Voir `CREDITS.md` (photographies, polices) et `DESIGN.md` (système de design, tokens, composants).

---

## 12. Mise en ligne

Le site est préparé pour **teranga-g-jeunes.org**. Le paquet de déploiement (dossier `public/`,
configuration serveur et archive ZIP) se trouve dans `_deploiement/`, avec la procédure complète :
`_deploiement/README-DEPLOIEMENT.md`.

Un seul fichier de configuration serveur doit être conservé selon l'hébergeur :

- `_headers` + `_redirects` pour Netlify / Cloudflare Pages ;
- `.htaccess` pour un hébergement mutualisé Apache.

Les formulaires n'ont pas de backend : ils ouvrent le logiciel de messagerie du visiteur avec le
message prérempli (repli `mailto`). Aucune donnée ne transite par un service tiers.

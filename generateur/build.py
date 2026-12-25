# -*- coding: utf-8 -*-
"""Génère les pages statiques de la maquette Téranga-G Jeunes Sénégal."""
import os, re, shutil, pathlib

import datetime

RACINE = pathlib.Path(__file__).resolve().parent.parent
SITE = RACINE / "site"
CONTENU = RACINE / "contenu"
VERSION_SITE = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
# À incrémenter dès qu'un portrait change : force le navigateur à recharger les photos.
PHOTOS_V = "20261208c"

SITE_URL = "https://teranga-g-jeunes.org"

BRAND = "Téranga-G"
SUB = "Jeunes Sénégal"

MARK = """<svg class="brand__mark" viewBox="0 0 48 48" fill="none" aria-hidden="true">
<circle cx="24" cy="24" r="22.6" stroke="currentColor" stroke-opacity=".32"/>
<path d="M11.5 35V23.2a12.5 12.5 0 0 1 25 0V35" stroke="currentColor" stroke-width="1.5"/>
<path d="M17.8 35V23.4a6.2 6.2 0 0 1 12.4 0V35" stroke="currentColor" stroke-width="1.5" stroke-opacity=".55"/>
<circle cx="24" cy="8.6" r="2.1" fill="currentColor"/>
</svg>"""

ARROW = """<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M4 12L12 4M12 4H5.5M12 4v6.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>"""

NAV = [
    ("association", "L'association", "a-propos.html", [
        ("L'association", [
            ("Qui sommes-nous", "a-propos.html",
             "Deux associations, un même projet, depuis juin 2025."),
            ("Vision, mission, valeurs", "a-propos.html#vision",
             "La jeunesse est la première force de transformation d'un pays."),
            ("Gouvernance", "a-propos.html#gouvernance",
             "Un conseil d'administration, des règles écrites, des mandats datés."),
            ("Le bureau exécutif", "a-propos.html#equipe",
             "Quatre fonctions, quatre responsabilités nommées."),
        ]),
        ("Équipe et protection", [
            ("Notre équipe", "equipe.html",
             "Vingt-huit professionnels, du veilleur de nuit à la coordinatrice."),
            ("Protection de l'enfance", "protection-enfance.html",
             "Une charte opposable, un point focal, un canal de signalement."),
        ]),
        ("S'informer", [
            ("France – Sénégal", "a-propos.html#deux-rives",
             "Lyon et Dakar, une seule chaîne de décision."),
            ("Département de la Savoie", "partenariat-savoie.html",
             "Le financier du projet Les Comètes de Sisyphe."),
            ("Questions fréquentes", "faq.html",
             "Dix questions, dix réponses courtes."),
            ("Accessibilité", "accessibilite.html",
             "Confort de lecture, contrastes, animations réduites."),
            ("Documents & transparence", "impact.html#documents",
             "Statuts, rapport d'activité, comptes : tout est en ligne."),
        ]),
    ], "Toute l'association"),
    ("programmes", "Programmes", "programmes.html", [
        ("Le dispositif", [
            ("Séjours de remobilisation", "sejours-de-remobilisation.html",
             "Deux lieux de vie, quatorze jeunes, six mois renouvelables."),
        ]),
        ("Les sept axes", [
            ("Séjours de remobilisation", "sejours-de-remobilisation.html",
             "Deux lieux de vie, quatorze jeunes, six mois renouvelables."),
            ("Éducation, formation & sport", "programmes.html#education",
             "Scolarité, orientation, académie Xamtu-Xamlé, Baby Basket."),
            ("Prévention & bienveillance", "programmes.html#prevention",
             "Repérer tôt, encadrer, proposer une autre trajectoire."),
            ("Santé communautaire", "programmes.html#sante",
             "Soins de proximité, prévention, accompagnement des familles."),
            ("Citoyenneté & engagement", "programmes.html#citoyennete",
             "Apprendre à prendre sa place dans la cité."),
            ("Altérité & interculturalité", "programmes.html#alterite",
             "Rencontrer l'autre, comprendre la différence."),
            ("Résilience économique des jeunes", "programmes.html#resilience",
             "Un métier, un revenu, une place dans la chaîne de production."),
        ]),
    ], "Tous les programmes"),
]


def head(title, desc, slug, og="hero-og.webp", preload_hero=False, noindex=False):
    marqueur = f"<!-- Téranga-G Jeunes Sénégal — version {VERSION_SITE} -->\n"
    # image de partage : version marquée si elle existe
    partage = og.replace(".webp", "-partage.webp")
    if (SITE / "assets" / "img" / partage).exists():
        og = partage
    preload = ('<link rel="preload" as="image" href="assets/img/hero-chantier.webp" fetchpriority="high">\n'
               if preload_hero else "")
    canonical = SITE_URL + "/" if slug == "index.html" else f"{SITE_URL}/{slug}"
    robots = '<meta name="robots" content="noindex, follow">\n' if noindex else ""
    jsonld = f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"NGO","name":"Association Téranga-G Jeunes Sénégal",
"alternateName":"Téranga-G Jeunes Sénégal","url":"{SITE_URL}/",
"logo":"{SITE_URL}/assets/img/favicon.png",
"foundingDate":"2025-06-12","description":"Association sénégalaise d'éducation, de santé, de protection et de citoyenneté pour les enfants et les jeunes.",
"address":{{"@type":"PostalAddress","streetAddress":"Résidence Amina, SIPRES II Prolongé, Sud Foire","addressLocality":"Dakar","addressCountry":"SN"}},
"areaServed":"SN","email":"gorgui.diallo@teranga-g-jeunes.org","parentOrganization":{{"@type":"NGO","name":"Téranga-G Jeunes","address":{{"@type":"PostalAddress","addressLocality":"Lyon","addressCountry":"FR"}}}}}}
</script>
"""
    return marqueur + f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Téranga-G Jeunes Sénégal</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#12342C">
{robots}<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Téranga-G Jeunes Sénégal">
<meta property="og:locale" content="fr_SN">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE_URL}/assets/img/{og}">
<meta property="og:image:alt" content="Téranga-G Jeunes Sénégal">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE_URL}/assets/img/{og}">
{preload}<link rel="preload" href="assets/fonts/sora-variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/dm-sans-variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css?v={CSS_V}">
<link rel="stylesheet" href="assets/css/navigation-rc.css?v={NAV_V}">
<link rel="icon" href="assets/img/favicon.png?v=20261226a" type="image/png" sizes="256x256">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png" sizes="180x180">
<script src="assets/js/site.js?v={CSS_V}" defer></script>
  <script src="assets/js/navigation-rc.js?v={NAV_V}" defer></script>
  <script src="assets/js/assistante.js?v=20261225a" defer></script>
  <script src="assets/js/accessibilite.js?v={A11Y_V}" defer></script>
{jsonld}</head>
<body>
<a class="skip-link" href="#contenu">Aller au contenu</a>"""


CSS_V = "20261225L"   # à incrémenter à chaque modification de site.css
NAV_V = "20261225j"
A11Y_V = "20261225a"   # accessibilite.js   # à incrémenter à chaque modification de navigation-rc.css / .js


EN_MAP = {"index.html": "en/index.html", "a-propos.html": "en/about.html",
          "programmes.html": "en/programmes.html", "impact.html": "en/impact.html",
          "agir.html": "en/get-involved.html", "contact.html": "en/contact.html",
          "accessibilite.html": "en/accessibility.html"}


NAV_COLS_DESC = {
    "L'association": "Deux associations, un même projet, depuis juin 2025.",
    "Équipe et protection": "Vingt-huit professionnels, du veilleur de nuit à la coordinatrice.",
    "S'informer": "France – Sénégal, le partenariat savoyard, la FAQ et les documents.",
    "Le dispositif": "Deux lieux de vie, quatorze jeunes, six mois renouvelables.",
    "Les sept axes": "De l'éducation à la résilience économique, nos sept programmes.",
}
NAV_COLS_HREF = {
    "L'association": "a-propos.html",
    "Équipe et protection": "equipe.html",
    "S'informer": "faq.html",
    "Le dispositif": "sejours-de-remobilisation.html",
    "Les sept axes": "programmes.html",
}
SOCIAL_ICONS_FR = (
    '<a href="#" aria-label="Facebook"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor"><path d="M13.5 22v-8h2.7l.4-3.1h-3.1V8.9c0-.9.25-1.5 1.55-1.5h1.65V4.6c-.29-.04-1.27-.12-2.41-.12-2.39 0-4.02 1.46-4.02 4.14v2.31H7.5V14h2.76v8h3.24z"/></svg></a>'
    '<a href="#" aria-label="Instagram"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></svg></a>'
    '<a href="#" aria-label="LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor"><path d="M4.5 8.8h3.2V20H4.5zM6.1 3.6a1.9 1.9 0 110 3.8 1.9 1.9 0 010-3.8zM10 8.8h3.1v1.5c.5-.9 1.6-1.8 3.3-1.8 2.6 0 3.6 1.6 3.6 4.3V20h-3.2v-6.2c0-1.5-.5-2.3-1.7-2.3-1.1 0-1.9.8-1.9 2.3V20H10z"/></svg></a>'
    '<a href="#" aria-label="YouTube"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor"><path d="M21.6 7.5a2.6 2.6 0 00-1.8-1.8C18.1 5.2 12 5.2 12 5.2s-6.1 0-7.8.5A2.6 2.6 0 002.4 7.5 27 27 0 002 12a27 27 0 00.4 4.5 2.6 2.6 0 001.8 1.8c1.7.5 7.8.5 7.8.5s6.1 0 7.8-.5a2.6 2.6 0 001.8-1.8A27 27 0 0022 12a27 27 0 00-.4-4.5zM10 15V9l5.2 3z"/></svg></a>'
)


COL_ICONS = {
    "L'association": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M3 21h18"/><path d="M5 21V9l7-5 7 5v12"/><path d="M9 21v-6h6v6"/></svg>',
    "Équipe et protection": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 3 5 6v6c0 4.4 3 7.6 7 9 4-1.4 7-4.6 7-9V6l-7-3z"/><path d="m9 12 2 2 4-4"/></svg>',
    "S'informer": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M7 9h6"/><path d="M7 13h10"/><path d="M7 17h4"/></svg>',
    "Le dispositif": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="5" cy="6" r="2"/><circle cx="19" cy="18" r="2"/><path d="M7 6h7a3 3 0 0 1 0 6h-4a3 3 0 0 0 0 6h7"/></svg>',
    "Les sept axes": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="4" y="4" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1"/></svg>',
}


def header(active="", slug="index.html"):
    if not active and slug == "contact.html":
        active = "contact"
    items = ""
    for key, label, href, groupes, pied in NAV:
        cur_li = " is-current" if active == key else ""
        cur = ' aria-current="page"' if active == key else ""
        colonnes = ""
        for titre, liens in groupes:
            liste = "".join(f'<li><a href="{u}">{tt}</a></li>' for tt, u, _d in liens)
            extra = " rcm-col--wide" if (key == "programmes" and titre == "Les sept axes") else ""
            colonnes += (
                f'<div class="rcm-col{extra}">'
                f'<a class="rcm-col__head" href="{NAV_COLS_HREF.get(titre, href)}"><span class="rcm-col__ico" aria-hidden="true">{COL_ICONS.get(titre, "")}</span>{titre}</a>'
                                f'<ul class="rcm-col__links">{liste}</ul>'
                '</div>'
            )
        items += f"""
        <li class="rcm-nav__item rcm-nav__item--has-panel{cur_li}" data-rcm-item>
          <a class="rcm-nav__link" href="{href}"{cur}>{label}</a>
          <button class="rcm-nav__expander" type="button" aria-expanded="false" aria-controls="rcm-panel-{key}" aria-label="Sous-menu : {label}"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg></button>
          <div class="rcm-panel" id="rcm-panel-{key}" aria-hidden="true" inert>
            <div class="rcm-panel__inner">
              <div class="rcm-cols">{colonnes}</div>
            </div>
          </div>
        </li>"""
    for key, label, href in [("impact", "Impact", "impact.html"),
                             ("journal", "Journal", "journal.html"),
                             ("agir", "Agir", "agir.html"),
                             ("contact", "Contact", "contact.html")]:
        cur_li = " is-current" if active == key else ""
        cur = ' aria-current="page"' if active == key else ""
        items += f'<li class="rcm-nav__item{cur_li}"><a class="rcm-nav__link" href="{href}"{cur}>{label}</a></li>'
    brandcur = ' aria-current="page"' if slug == "index.html" else ""
    en = EN_MAP.get(slug, "en/index.html")
    return f"""
<header class="rcm-head" data-header>
  <div class="rcm-util" aria-label="Coordonnées">
    <div class="rcm-util__inner">
      <ul class="rcm-util__contact" aria-label="Nous joindre">
        <li class="rcm-util__mail"><a href="mailto:o.ndiaye@teranga-g-jeunes.org"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m3.5 7 8.5 6 8.5-6"/></svg><span>o.ndiaye@teranga-g-jeunes.org</span></a></li>
        <li class="rcm-util__tel"><a href="tel:+221338017175"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6.2 3.5h3l1.5 4-2 1.5a12 12 0 0 0 6.3 6.3l1.5-2 4 1.5v3c0 1.1-.9 2-2 2A17 17 0 0 1 4.2 5.5c0-1.1.9-2 2-2z"/></svg><span>+221 33 801 7175</span></a></li>
      </ul>
      <div class="rcm-util__right">
        <div class="rcm-util__social">
          <span class="rcm-util__follow">Suivez-nous</span>
          {SOCIAL_ICONS_FR}
        </div>
        <div class="rcm-util__lang" role="group" aria-label="Langue du site"><a href="{slug}" aria-current="true">FR</a><a href="{en}">EN</a></div>
        <div class="rcm-util__a11y">
          <button class="rcm-util__btn" type="button" data-a11y-open><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M4 7h6M14 7h6M4 12h11M19 12h1M4 17h3M11 17h9"/><circle cx="12" cy="7" r="2"/><circle cx="17" cy="12" r="2"/><circle cx="9" cy="17" r="2"/></svg><span>Confort de lecture</span></button>
          <a class="rcm-util__link" href="accessibilite.html">Accessibilité</a>
        </div>
      </div>
    </div>
  </div>
  <div class="rcm-bar">
    <div class="rcm-bar__inner">
      <a class="rcm-brand" href="index.html" aria-label="Téranga-G Jeunes Sénégal, accueil"{brandcur}>
        <img src="assets/img/logo-3d.webp?v=20261221" alt="" aria-hidden="true" width="640" height="524" decoding="async" fetchpriority="high">
        <span class="rcm-brand__name">Téranga-G Jeunes<small>Dakar · Mbour · Saly</small></span>
      </a>
      <nav class="rcm-nav" id="rcm-nav" aria-label="Navigation principale">
        <div class="rcm-mtop">
          <a class="rcm-mtop__brand" href="index.html" aria-label="Téranga-G Jeunes Sénégal, accueil"><img src="assets/img/logo-3d.webp?v=20261221" alt="Téranga-G Jeunes Sénégal" width="640" height="524"><span class="rcm-mtop__name">Téranga-G Jeunes</span></a>
          <button class="rcm-close" type="button" data-rcm-close aria-label="Fermer le menu"><span class="rcm-close__text">Fermer</span><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="m6 6 12 12M18 6 6 18"/></svg></button>
        </div>
        <ul class="rcm-mutils" aria-label="Liens utiles">
          <li><a href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a></li>
          <li><a href="tel:+221338017175">+221 33 801 7175</a></li>
          <li><a href="contact.html">Nous contacter <span class="rcm-mutils__arrow" aria-hidden="true">→</span></a></li>
          <li><button class="rcm-mutils__btn" type="button" data-a11y-open><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M4 7h6M14 7h6M4 12h11M19 12h1M4 17h3M11 17h9"/><circle cx="12" cy="7" r="2"/><circle cx="17" cy="12" r="2"/><circle cx="9" cy="17" r="2"/></svg>Confort de lecture</button></li>
          <li><a href="accessibilite.html">Accessibilité</a></li>
        </ul>
        <ul class="rcm-nav__list">
          {items}
        </ul>
        <div class="rcm-mfoot">
          <a class="rcm-mcta" href="agir.html#donner">Faire un don <span class="rcm-mcta__arrow" aria-hidden="true">→</span></a>
        </div>
      </nav>
      <div class="rcm-actions">
        <a class="rcm-cta" href="agir.html#donner">Faire un don</a>
        <button class="rcm-burger" type="button" data-rcm-burger aria-controls="rcm-nav" aria-expanded="false" aria-label="Ouvrir le menu"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
      </div>
    </div>
  </div>
</header>"""


def footer():
    prog = ["Séjours de remobilisation", "Éducation, formation & sport", "Prévention & bienveillance",
            "Santé communautaire", "Citoyenneté & engagement", "Altérité & interculturalité"]
    prog_links = "".join(f'<li><a href="programmes.html">{p}</a></li>' for p in prog)
    return f"""
<footer class="footer">
  <div class="container">
    <div class="footer__wrap">
      <div class="footer__brand">
        <a class="footer__logo-link" href="index.html"><img class="footer__logo" src="assets/img/logo-3d.webp?v=20261221" alt="Téranga-G Jeunes Sénégal" width="640" height="524"></a>
        <p class="footer__tagline">Association sénégalaise d'éducation, de santé et de protection de l'enfance et de la jeunesse. Branche sénégalaise de Téranga-G Jeunes (Lyon, France).</p>
      </div>
      <div class="footer__bloc">
        <img class="footer__mark" src="assets/img/logo-sand.webp" alt="" aria-hidden="true" loading="lazy">
        <div class="footer__top">
      <div>
        <h3>L'association</h3>
        <ul>
          <li><a href="a-propos.html">Qui sommes-nous</a></li>
          <li><a href="a-propos.html#vision">Vision &amp; valeurs</a></li>
          <li><a href="a-propos.html#gouvernance">Gouvernance</a></li>
          <li><a href="a-propos.html#equipe">Le bureau exécutif</a></li>
          <li><a href="protection-enfance.html">Protection de l'enfance</a></li>
          <li><a href="equipe.html">Notre équipe</a></li>
          <li><a href="a-propos.html#deux-rives">France – Sénégal</a></li>
          <li><a href="partenariat-savoie.html">Département de la Savoie</a></li>
          <li><a href="impact.html#documents">Documents</a></li>
          <li><a href="presse.html">Kit média</a></li>
          <li><a href="transparence.html">Transparence</a></li>
          <li><a href="faq.html">Questions fréquentes</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h3>Programmes</h3>
        <ul>{prog_links}</ul>
      </div>
      <div>
        <h3>Agir</h3>
        <ul>
          <li><a href="agir.html#donner">Faire un don</a></li>
          <li><a href="agir.html#benevolat">Devenir bénévole</a></li>
          <li><a href="agir.html#partenaires">Devenir partenaire</a></li>
          <li><a href="agir.html#entreprises">Entreprises &amp; fondations</a></li>
          <li><a href="journal.html">Journal</a></li>
        </ul>
        <div class="footer__social" style="margin-top:18px">
          <a href="#" aria-label="Facebook"><svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 22v-8h2.7l.4-3.1h-3.1V8.9c0-.9.25-1.5 1.55-1.5h1.65V4.6c-.29-.04-1.27-.12-2.41-.12-2.39 0-4.02 1.46-4.02 4.14v2.31H7.5V14h2.76v8h3.24z"/></svg></a>
          <a href="#" aria-label="Instagram"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></svg></a>
          <a href="#" aria-label="LinkedIn"><svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.94 8.5H3.6V20h3.34V8.5zM5.27 3.5a1.94 1.94 0 100 3.88 1.94 1.94 0 000-3.88zM20.4 20h-3.33v-5.6c0-1.34-.48-2.25-1.68-2.25-.92 0-1.46.62-1.7 1.21-.09.21-.11.5-.11.8V20H10.2s.05-10.4 0-11.5h3.34v1.63c.44-.68 1.23-1.65 3-1.65 2.19 0 3.83 1.43 3.83 4.5V20z"/></svg></a>
          <a href="#" aria-label="YouTube" data-reseau="YouTube"><svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.6 7.2a2.5 2.5 0 0 0-1.76-1.77C18.25 5 12 5 12 5s-6.25 0-7.84.43A2.5 2.5 0 0 0 2.4 7.2 C2 8.8 2 12 2 12s0 3.2.4 4.8a2.5 2.5 0 0 0 1.76 1.77C5.75 19 12 19 12 19s6.25 0 7.84-.43a2.5 2.5 0 0 0 1.76-1.77C22 15.2 22 12 22 12s0-3.2-.4-4.8zM10 15.5v-7l6 3.5-6 3.5z"/></svg></a>
        </div>
        <h3 class="footer__h-contact">Contact</h3>
        <p class="footer__contact"><a href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a><br><a href="tel:+221338017175">+221 33 801 7175</a></p>
        <p class="footer__city">Dakar &amp; Mbour, Sénégal</p>
      </div>
      </div>
      </div>
    </div>
    <div class="footer__bottom">
      <p>© <span data-year>2026</span> Association Téranga-G Jeunes Sénégal — Dakar. Tous droits réservés.</p>
      <p><a href="mentions-legales.html">Mentions légales</a> · <a href="confidentialite.html">Politique de confidentialité</a> · <a href="mentions-legales.html#credits">Crédits</a> · <a href="impact.html#documents">Statuts</a> · <a href="accessibilite.html">Accessibilité</a></p>
    </div>
  </div>

<dialog class="fiche" id="fiche" aria-labelledby="fiche-nom" tabindex="-1">
  <button class="fiche__close" type="button" aria-label="Fermer la fiche">&times;</button>
  <div class="fiche__media"><div class="fiche__photo" id="fiche-photo"></div></div>
  <div class="fiche__body">
    <p class="eyebrow" id="fiche-pole"></p>
    <h2 id="fiche-nom">Fiche</h2>
    <p class="fiche__role" id="fiche-role"></p>
    <p class="fiche__bio" id="fiche-bio"></p>
    <p class="small muted" id="fiche-note"></p>
  </div>
</dialog>
</footer>
<dialog id="visionneuse" class="visionneuse" aria-label="Photo">
  <button type="button" class="visionneuse__fermer" aria-label="Fermer">&#10005;</button>
  <img alt="">
</dialog>
<a class="don-fixe" href="agir.html#donner">Faire un don</a>
</body>
</html>"""


# ==========================================================================
# CONTENU ÉDITABLE (dossier contenu/)
# ==========================================================================
def lire_frontmatter(chemin):
    """Lit un fichier Markdown avec un en-tête clé: valeur."""
    texte = chemin.read_text(encoding="utf-8-sig")
    meta, corps = {}, texte
    if texte.lstrip().startswith("---"):
        debut = texte.index("---") + 3
        fin = texte.find("\n---", debut)
        if fin != -1:
            for ligne in texte[debut:fin].splitlines():
                if ":" in ligne and not ligne.strip().startswith("#"):
                    cle, valeur = ligne.split(":", 1)
                    meta[cle.strip().lower()] = valeur.strip().strip('"').strip("'")
            corps = texte[fin + 4:].strip()
    return meta, corps


def markdown_simple(texte):
    """Paragraphes, titres ##, gras. Volontairement limité."""
    morceaux = []
    for bloc in re.split(r"\n\s*\n", texte.strip()):
        bloc = bloc.strip()
        if not bloc:
            continue
        if bloc.startswith("## "):
            morceaux.append(f"<h2>{bloc[3:].strip()}</h2>")
        elif bloc.startswith("### "):
            morceaux.append(f"<h3>{bloc[4:].strip()}</h3>")
        elif bloc.startswith("- "):
            items = "".join(f"<li>{ligne[2:].strip()}</li>" for ligne in bloc.splitlines() if ligne.startswith("- "))
            morceaux.append(f"<ul>{items}</ul>")
        else:
            morceaux.append(f"<p>{bloc}</p>")
    html = "\n".join(morceaux)
    html = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html)
    return html


def appliquer_contenu(slug, html):
    """Remplace les textes de tête d'une page par ceux du fichier de contenu."""
    fichier = CONTENU / "pages" / (slug.replace(".html", "") + ".md")
    if not fichier.exists():
        return html
    meta, corps = lire_frontmatter(fichier)

    if meta.get("description"):
        html = re.sub(r'(<meta name="description" content=")[^"]*(")',
                      lambda m: m.group(1) + meta["description"] + m.group(2), html, count=1)
    if meta.get("titre"):
        html = re.sub(r"(<h1>).*?(</h1>)", lambda m: m.group(1) + meta["titre"] + m.group(2),
                      html, count=1, flags=re.S)
    if meta.get("surtitre"):
        html = re.sub(r'(<p class="eyebrow eyebrow--light">)[^<]*(</p>)',
                      lambda m: m.group(1) + meta["surtitre"] + m.group(2), html, count=1)
    if meta.get("chapeau"):
        html = re.sub(r'(<p class="lede lede--light">)[^<]*(</p>)',
                      lambda m: m.group(1) + meta["chapeau"] + m.group(2), html, count=1)
    if meta.get("image"):
        html = re.sub(r'(<div class="page-hero__media"><img src="assets/img/)[^"]*(")',
                      lambda m: m.group(1) + meta["image"] + m.group(2), html, count=1)

    if corps:
        bloc = ('\n<section class="section"><div class="container container--narrow">'
                '<div class="contenu-libre">' + markdown_simple(corps) + "</div></div></section>\n")
        html = html.replace("</main>", bloc + "</main>", 1)
    return html


def _versionner_photos(html):
    """Ajoute ?v=... aux portraits pour contourner le cache du navigateur."""
    return re.sub(r'(assets/img/equipe/[A-Za-z0-9\-]+\.jpg)(?!\?)', r'\1?v=' + PHOTOS_V, html)


_DOSSIER_MINI = SITE / "assets" / "img" / "mini"


def _minis(html):
    """Servit une miniature 640 px pour toute image différée, si elle existe.
    La pleine taille reste dans data-plein pour la visionneuse."""
    def remplacer(m):
        balise = m.group(0)
        if 'loading="lazy"' not in balise:
            return balise
        mm = re.search(r'src="((?:\.\./)?assets/img/)([A-Za-z0-9_\-]+)\.webp"', balise)
        if not mm:
            return balise
        nom = mm.group(2)
        if not (_DOSSIER_MINI / (nom + ".webp")).exists():
            return balise
        return balise.replace(mm.group(0), 'src="%smini/%s.webp"' % (mm.group(1), nom))
    return re.sub(r"<img[^>]*>", remplacer, html)


def page(title, desc, slug, body, active="", og="hero-og.webp", preload_hero=False, noindex=False):
    html = head(title, desc, slug, og, preload_hero, noindex) + header(active, slug) + f'\n<main id="contenu">\n{body}\n</main>\n' + footer()
    html = _minis(_versionner_photos(appliquer_contenu(slug, html)))
    out = SITE / slug
    out.write_text(html, encoding="utf-8")
    return out


# --------------------------------------------------------------------------
# Blocs partagés
# --------------------------------------------------------------------------
def stats_band(dark=True):
    items = [
        ("2", "pays", "Le Sénégal et la France, réunis dans un même projet éducatif et thérapeutique."),
        ("7", "axes d'intervention", "De l'éducation à la santé, de la prévention à la citoyenneté."),
        ("3", "sites au Sénégal", "Dakar (siège), Mbour (antenne), Saly (maison de remobilisation)."),
        ("2026", "première année d'action", "Consolider les fondations, lancer les programmes, rendre compte."),
    ]
    def cellule(n, lab, txt):
        attr = ' data-count="%s"' % n if n.isdigit() and len(n) <= 2 else ""
        return f"""<div class="stat">
        <div class="stat__num"{attr}>{n}</div>
        <div class="stat__label"><strong style="color:var(--sand);display:block;margin-bottom:4px">{lab}</strong>{txt}</div>
      </div>"""
    cells = "".join(cellule(n, lab, txt) for n, lab, txt in items)
    return f"""<div class="stats">{cells}</div>"""


def program_cards():
    cards = [
        ("01", "Séjours de remobilisation", "Quitter son quotidien pour se reconstruire.", "chantier-equipe.webp", "Cœur de métier", "sejours-de-remobilisation.html"),
        ("02", "Éducation, formation & sport", "L'école, la formation et le sport comme voies d'autonomie.", "classe.webp", "Académie Xamtu-Xamlé", "programmes.html#education"),
        ("03", "Prévention & bienveillance", "Le sport, la musique et le théâtre comme éducation.", "groupe.webp", "Jeunes pour la Paix", "programmes.html#prevention"),
        ("04", "Santé communautaire", "Dépister tôt, accompagner mieux : santé mentale et neurodéveloppement.", "marche.webp", "Projet TÀMBALI", "programmes.html#sante"),
        ("05", "Citoyenneté & engagement", "Des clubs de jeunes qui prennent la parole.", "mains.webp", "Clubs Téranga", "programmes.html#citoyennete"),
        ("06", "Altérité & interculturalité", "La rencontre avec l'autre comme pédagogie.", "culture.webp", "France – Sénégal", "programmes.html#alterite"),
        ("07", "Résilience économique", "Former, financer, insérer : une économie locale qui retient ses jeunes.", "resilience-metiers.webp", "Sénégal 2050", "programmes.html#resilience"),
    ]
    out = ""
    for num, title, text, img, meta, href in cards:
        out += f"""
      <a class="card reveal" href="{href}" style="--d:{int(num)*70}ms">
        <figure class="card__figure">
          <span class="card__num">{num}</span>
          <img src="assets/img/{img}" alt="" width="800" height="600" loading="lazy" decoding="async">
        </figure>
        <div class="card__body">
          <h3 class="card__title">{title} {ARROW}</h3>
          <p class="card__text">{text}</p>
          <span class="card__meta">{meta}</span>
        </div>
      </a>"""
    return out


def sites_list(dark=False):
    rows = [
        ("Dakar", "Siège de l'association — Résidence Amina, SIPRES II Prolongé, Sud Foire.", "Siège"),
        ("Mbour", "Antenne opérationnelle — coordination des programmes et des équipes de terrain.", "Antenne"),
        ("Saly", "Maison de remobilisation — accueil des séjours et centre de ressources éducatives.", "Accueil"),
    ]
    return "".join(
        f'<div class="site-row"><span class="site-row__num">{i:02d}</span><span class="site-row__city">{c}</span><span class="site-row__desc">{d}</span><span class="site-row__tag">{t}</span></div>'
        for i, (c, d, t) in enumerate(rows, 1))


def map_svg():
    raw = (RACINE / "generateur" / "donnees" / "senegal-path.txt").read_text(encoding="utf-8").split("\n")
    sen, gmb = raw[1], raw[2]
    return f"""<svg viewBox="-28 -40 630 500" role="img" aria-label="Carte du Sénégal : trois sites — Dakar, Mbour, Saly">
      <g class="map-grid">
        <line x1="0" y1="0" x2="560" y2="0"/><line x1="0" y1="100" x2="560" y2="100"/>
        <line x1="0" y1="200" x2="560" y2="200"/><line x1="0" y1="300" x2="560" y2="300"/>
        <line x1="0" y1="409" x2="560" y2="409"/>
        <line x1="0" y1="0" x2="0" y2="409"/><line x1="140" y1="0" x2="140" y2="409"/>
        <line x1="280" y1="0" x2="280" y2="409"/><line x1="420" y1="0" x2="420" y2="409"/>
        <line x1="560" y1="0" x2="560" y2="409"/>
      </g>
      <path class="map-land" d="{sen.strip()}"/>
      <path class="map-hole" d="{gmb.strip()}"/>
      <g class="pin">
        <circle class="halo" cx="8" cy="187" r="11"><animate attributeName="r" values="7;18;7" dur="3.4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".85;0;.85" dur="3.4s" repeatCount="indefinite"/></circle>
        <circle class="dot" cx="8" cy="187" r="10"/>
        <text class="pin-num" x="8" y="190">1</text>
      </g>
      <g class="pin">
        <circle class="dot" cx="52" cy="212" r="10"/>
        <text class="pin-num" x="52" y="215">2</text>
      </g>
      <g class="pin">
        <circle class="dot small" cx="62" cy="226" r="7"/>
        <text class="pin-num small" x="62" y="229">3</text>
      </g>
      <g class="map-scale">
        <line x1="470" y1="392" x2="512" y2="392"/>
        <line x1="470" y1="388" x2="470" y2="396"/><line x1="512" y1="388" x2="512" y2="396"/>
        <text x="470" y="382">50 km</text>
      </g>
    </svg>"""


def journal_cards(n=3):
    out = ""
    for a in ARTICLES[:n]:
        out += f"""
      <a class="post reveal" href="{a['slug']}">
        <figure class="post__figure"><img src="assets/img/{a['image']}" alt="" width="900" height="600" loading="lazy" decoding="async"></figure>
        <div class="post__meta"><span class="tag">{a['tag']}</span><span>{a['date']}</span></div>
        <h3>{a['titre']}</h3>
        <p>{a['chapo']}</p>
      </a>"""
    return out


def sept_axes():
    """Les sept programmes, en cartes : même langage que le bloc Agir."""
    items = [
        ("L'école et la formation professionnelle",
         "Scolarité, remise à niveau, orientation, formation qualifiante : la voie la plus sûre vers l'autonomie.",
         "programmes.html#education",
         '<path d="M12 6.6C10 4.9 7.2 4.5 4 4.7v13.4c3.2-.2 6 .2 8 1.9 2-1.7 4.8-2.1 8-1.9V4.7c-3.2-.2-6 .2-8 1.9z" stroke="currentColor" stroke-width="1.4" fill="none"/><path d="M12 6.6v13.4" stroke="currentColor" stroke-width="1.4" fill="none"/>'),
        ("Le sport",
         "L'académie Xamtu-Xamlé, la section sport-études, le Baby Basket : discipline, appartenance, confiance en soi.",
         "programmes.html#sport-etudes",
         '<circle cx="12" cy="12" r="8" stroke="currentColor" stroke-width="1.4" fill="none"/><path d="M12 4c2.6 2.2 4 5 4 8s-1.4 5.8-4 8M12 4C9.4 6.2 8 9 8 12s1.4 5.8 4 8M4.6 9.4c2 .8 4.6 1.2 7.4 1.2s5.4-.4 7.4-1.2M4.6 14.6c2-.8 4.6-1.2 7.4-1.2s5.4.4 7.4 1.2" stroke="currentColor" stroke-width="1.1" fill="none"/>'),
        ("La résilience économique",
         "Un métier, un revenu, une place dans la chaîne de production : sortir de l'assistance et tenir debout.",
         "programmes.html#resilience",
         '<path d="M12 20v-7" stroke="currentColor" stroke-width="1.4" fill="none"/><path d="M12 13c0-4 2.6-6.4 6.4-6.4 0 4-2.4 6.4-6.4 6.4z" stroke="currentColor" stroke-width="1.4" fill="none"/><path d="M12 15.6c0-3-2-4.8-4.8-4.8 0 3 1.8 4.8 4.8 4.8z" stroke="currentColor" stroke-width="1.4" fill="none"/>'),
        ("La santé communautaire",
         "Soins de proximité, prévention, accompagnement des familles : la santé comme condition d'apprentissage.",
         "programmes.html#sante",
         '<path d="M12 5v14M5 12h14" stroke="currentColor" stroke-width="1.5" fill="none"/><rect x="3.2" y="3.2" width="17.6" height="17.6" rx="4" stroke="currentColor" stroke-width="1.2" fill="none"/>'),
        ("La prévention des déviances",
         "Repérer tôt, encadrer, proposer une autre trajectoire : la rue ne doit pas être la seule issue.",
         "programmes.html#prevention",
         '<path d="M12 3.6l7 2.8v5.2c0 4.2-2.9 7.4-7 8.8-4.1-1.4-7-4.6-7-8.8V6.4l7-2.8z" stroke="currentColor" stroke-width="1.4" fill="none"/><path d="M9 12l2.2 2.2L15.4 10" stroke="currentColor" stroke-width="1.4" fill="none"/>'),
        ("La citoyenneté",
         "Droits, devoirs, engagement : apprendre à prendre sa place dans la cité et à s'y faire entendre.",
         "programmes.html#citoyennete",
         '<path d="M4 20V10l8-5 8 5v10" stroke="currentColor" stroke-width="1.4" fill="none"/><path d="M9.6 20v-5.4h4.8V20" stroke="currentColor" stroke-width="1.4" fill="none"/><path d="M4 20h16" stroke="currentColor" stroke-width="1.4" fill="none"/>'),
        ("L'altérité",
         "Rencontrer l'autre, comprendre sa différence, vivre ensemble : le contraire exact de la relégation.",
         "programmes.html#alterite",
         '<circle cx="9" cy="12" r="5.2" stroke="currentColor" stroke-width="1.4" fill="none"/><circle cx="15" cy="12" r="5.2" stroke="currentColor" stroke-width="1.4" fill="none"/>'),
    ]
    return "".join(f"""
        <a class="axe" href="{href}">
          <span class="axe__num" aria-hidden="true">{i+1:02d}</span>
          <svg class="axe__icon" viewBox="0 0 24 24" aria-hidden="true">{icon}</svg>
          <h3>{t}</h3>
          <p>{d}</p>
          <span class="axe__link">Voir le programme {ARROW}</span>
        </a>""" for i, (t, d, href, icon) in enumerate(items))


def actions_grid():
    items = [
        ("Donner", "Un don ponctuel ou régulier, affecté aux programmes et validé par l'Assemblée générale.", "agir.html#donner",
         '<path d="M12 20s-7-4.4-7-9.2A4.2 4.2 0 0 1 12 8a4.2 4.2 0 0 1 7 2.8C19 15.6 12 20 12 20z" stroke="currentColor" stroke-width="1.4" fill="none"/>'),
        ("Devenir bénévole", "Du temps, une compétence : accompagnement scolaire, communication, comptabilité, terrain.", "agir.html#benevolat",
         '<circle cx="12" cy="8" r="3.4" stroke="currentColor" stroke-width="1.4" fill="none"/><path d="M5 20c0-3.6 3.1-6 7-6s7 2.4 7 6" stroke="currentColor" stroke-width="1.4" fill="none"/>'),
        ("Devenir partenaire", "Collectivités, écoles, centres de santé, associations : construire des réponses communes.", "agir.html#partenaires",
         '<circle cx="9" cy="9" r="3" stroke="currentColor" stroke-width="1.4" fill="none"/><circle cx="16" cy="10" r="2.4" stroke="currentColor" stroke-width="1.4" fill="none"/><path d="M4 19c0-2.8 2.2-5 5-5s5 2.2 5 5M14 19c0-2.2 1.6-4 3.8-4 1.4 0 2.6.7 3.2 1.8" stroke="currentColor" stroke-width="1.4" fill="none"/>'),
        ("Entreprises & fondations", "Mécénat financier, compétences, dons en nature : associer votre structure à un projet lisible.", "agir.html#entreprises",
         '<path d="M4 20V9l8-5 8 5v11" stroke="currentColor" stroke-width="1.4" fill="none"/><path d="M9 20v-6h6v6" stroke="currentColor" stroke-width="1.4" fill="none"/>'),
    ]
    return "".join(f"""
      <a class="action reveal" href="{href}" style="--d:{i*80}ms">
        <svg class="action__icon" viewBox="0 0 24 24" aria-hidden="true">{icon}</svg>
        <h3>{t}</h3>
        <p>{d}</p>
        <span class="action__link">En savoir plus {ARROW}</span>
      </a>""" for i, (t, d, href, icon) in enumerate(items))


def newsletter_block(dark=False):
    cls = "bg-forest" if dark else "bg-sand"
    return f"""
<section class="section section--tight {cls}">
  <div class="container newsletter">
    <div>
      <p class="eyebrow{' eyebrow--light' if dark else ''}">Lettre d'information</p>
      <h2 style="font-size:clamp(1.7rem,3vw,2.6rem)">Deux lettres par an, rien de plus.</h2>
      <p class="lede{' lede--light' if dark else ''}" style="margin-top:14px">Les avancées des programmes, les comptes rendus de terrain et les rendez-vous de l'association.</p>
    </div>
    <form data-mailto="gorgui.diallo@teranga-g-jeunes.org" data-brevo="https://02bf7cca.sibforms.com/serve/MUIFALAiyiIva_keuzvS3UCs_E8BNh8Gi1r6gCsI-kEZD4HBK46pXsGjXM2es_yGwrIZZFySk8oL6_GeCXBeeLQ62xyYTWf-0n42225ix8KJMXix1KcyA-UDeYXLz_fEXCUdxfC1zEqPvayOSWfaLNecqbiISp-ZUdNfYixfM0vOcxO9iveYBl6eP8kzdG-G80AAF-54sIldILxfSQ==" data-sujet="Inscription à la lettre d'information" data-email-only="1" novalidate>
      <div class="form-inline">
        <label class="sr-only" for="nl-email">Votre adresse e-mail</label>
        <input id="nl-email" type="email" name="email" placeholder="prenom.nom@exemple.sn" autocomplete="email" required>
        <button class="btn{' btn--light' if dark else ''}" type="submit">S'inscrire {ARROW}</button>
      </div>
      <p class="form-note">Inscription confirmée par e-mail, désinscription en un clic. Vos données restent chez nous et chez notre prestataire d'envoi, jamais revendues. <a class="link-quiet" href="confidentialite.html">Politique de confidentialité</a>.</p>
      <p class="form-status" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>"""


HOME_TEMPLATE = """
<section class="hero hero--plein">
  <div class="hero__scene">
    <div class="hero__photo">
      <img src="assets/img/hero-chantier.webp" alt="Trois jeunes du séjour de remobilisation préparent du mortier pour un chantier collectif à Mbour." width="1800" height="1223" fetchpriority="high" decoding="async">
    </div>
    <div class="hero__scrim" aria-hidden="true"></div>
    <div class="hero__contenu">
      <p class="hero__kicker">Téranga-G Jeunes<span>Dakar · Mbour · Saly</span></p>
      <h1>Grandir, apprendre, <em>repartir</em>.</h1>
      <p class="hero__lede">Éducation, santé, protection et citoyenneté : nous accompagnons les enfants et les adolescents que la vie a fragilisés, avec une conviction — la jeunesse est la première force de transformation d'un pays.</p>
      <div class="hero__actions">
        <a class="btn btn--light" href="programmes.html">Découvrir nos programmes ARROWICON</a>
        <a class="btn btn--ghost" href="contact.html">J'ai besoin d'aide</a>
      </div>
    </div>
  </div>
  <aside class="hero__strip">
    <picture>
      <source media="(max-width: 860px)" srcset="assets/img/hero-grille.webp">
      <img src="assets/img/hero-filmstrip.webp" alt="Quatre scènes du séjour de remobilisation : les drapeaux, la coupe de cheveux, le chantier et la danse." width="467" height="956" decoding="async">
    </picture>
  </aside>
</section>

PORTES

GUIDE

<section class="section manifesto">
  <div class="container">
    <div class="split split--wide-right">
      <div class="reveal">
        <p class="eyebrow">Qui nous sommes</p>
        <h2>La Téranga n'est pas un mot : c'est une manière d'accueillir.</h2>
      </div>
      <div class="reveal" style="--d:120ms">
        <p class="lede">Née le 12 juin 2025 à Dakar, l'association Téranga-G Jeunes Sénégal est la branche sénégalaise de Téranga-G Jeunes, installée à Lyon. Deux associations, un même projet éducatif et thérapeutique, mené simultanément dans les deux pays.</p>
        <blockquote class="pull">« Agir pour que chaque jeune, quel que soit son parcours ou sa condition, ait accès à l'éducation, à la santé, à la protection, à l'inclusion et à des avenirs. »</blockquote>
        <p class="small muted">— La mission de l'association, statuts, article 6.</p>
        <div class="manifesto__sign">
          <img src="assets/img/favicon.png" alt="" width="46" height="46" loading="lazy">
          <div><strong>Association Téranga-G Jeunes Sénégal</strong>Reconnue à Dakar — membre du réseau Téranga-G Jeunes</div>
        </div>
      </div>
    </div>

    <div class="axes-bloc reveal" style="--d:80ms">
      <span class="axes__rule" aria-hidden="true"></span>
      <p class="axes__lead">Nous agissons dans le cadre de la Convention internationale des droits de l'enfant, avec une attention particulière portée aux jeunes aux besoins complexes : ceux que la maladie, la rupture familiale ou la violence ont éloignés de l'école et des soins.</p>
      <p class="axes__intro">Nos sept programmes ne sont pas sept silos : ils forment un même parcours.</p>
      <div class="axes">AXES</div>
      <p class="axes__note">On ne se construit pas seul, ni sans soins, ni sans reconnaissance. <strong>Un même jeune est souvent accompagné sur plusieurs axes à la fois</strong> — c'est cette continuité, plus que chaque dispositif pris isolément, qui produit un changement durable.</p>
    </div>
  </div>
</section>

<section class="section section--tight bg-forest">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow eyebrow--light">Repères</p>
        <h2 style="max-width:16ch">Une structure jeune, un cadre déjà solide.</h2>
      </div>
      <a class="link-arrow" href="a-propos.html" style="color:var(--sand)">L'association ARROWICON</a>
    </div>
    STATS
  </div>
</section>

<section class="section section--tight bg-sand">
  <div class="container">TRANSPARENCE</div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Nos programmes</p>
        <h2>Sept manières d'accompagner un <em>jeune</em>.</h2>
        <p class="lede" style="margin-top:16px">Du séjour de remobilisation à la santé communautaire, chaque axe répond à un besoin identifié sur le terrain, à Mbour et à Saly.</p>
      </div>
      <a class="link-arrow" href="programmes.html">Tous les programmes ARROWICON</a>
    </div>
    <div class="cards">CARDS</div>
  </div>
</section>

<section class="pause">
  <img class="pause__bg" src="assets/img/plage.webp" alt="" width="2000" height="1150" loading="lazy" decoding="async">
  <div class="container pause__inner">
    <p class="eyebrow eyebrow--light">Séjours de remobilisation</p>
    <p class="pause__quote">Parfois, il suffit d'un horizon pour recommencer.</p>
    <a class="link-arrow" href="sejours-de-remobilisation.html" style="color:var(--sand)">Découvrir le dispositif ARROWICON</a>
  </div>
</section>

<section class="feature">
  <div class="feature__grid">
    <div class="feature__media">
      <img src="assets/img/horizon-hd.webp" alt="Un acacia au coucher du soleil, sur la savane sénégalaise" width="2000" height="1000" loading="lazy" decoding="async">
    </div>
    <div class="feature__body">
      <p class="eyebrow eyebrow--light">Cœur de métier</p>
      <h2 style="max-width:14ch">Sortir du cadre, pour <em>se reconstruire</em>.</h2>
      <p class="lede lede--light" style="margin-top:18px">Les séjours de remobilisation sont des mesures éducatives destinées à des jeunes en grande difficulté : violences, décrochage scolaire, comportements à risque. Loin de leur environnement, encadrés par des professionnels, ils retrouvent des repères et un projet.</p>
      <div class="steps">
        <div class="step"><span class="step__num">01</span><div><h3>Accueillir</h3><p>Un cadre sécurisé, des horaires, des tâches collectives, une équipe pluridisciplinaire.</p></div></div>
        <div class="step"><span class="step__num">02</span><div><h3>Éloigner</h3><p>Quitter son environnement, sans rompre les liens avec les familles et les services.</p></div></div>
        <div class="step"><span class="step__num">03</span><div><h3>Reconstruire</h3><p>Ateliers éducatifs, sport, culture, suivi psychologique individuel chaque semaine.</p></div></div>
        <div class="step"><span class="step__num">04</span><div><h3>Revenir</h3><p>Un bilan, un projet de vie, un plan de réinsertion scolaire ou professionnelle.</p></div></div>
      </div>
      <p style="margin-top:32px"><a class="btn btn--light" href="sejours-de-remobilisation.html">Comprendre les séjours ARROWICON</a></p>
    </div>
  </div>
</section>

<section class="film">FILM</section>

<section class="section bg-forest">
  <div class="container map-wrap">
    <div class="map-canvas reveal">MAPSVG</div>
    <div class="reveal" style="--d:120ms">
      <p class="eyebrow eyebrow--light">Où nous agissons</p>
      <h2 style="max-width:16ch">Trois sites, une même exigence de proximité.</h2>
      <p class="lede lede--light" style="margin-top:16px;margin-bottom:34px">Le siège décide et rend compte à Dakar ; l'antenne coordonne à Mbour ; la maison de remobilisation accueille à Saly.</p>
      <div class="sites">SITES</div>
      <p class="small" style="margin-top:22px;color:rgba(243,236,223,.55)">Prochains déploiements à l'étude : Thiès et Kaolack.</p>
    </div>
  </div>
</section>

<section class="section bg-sand paroles" id="paroles">PAROLES</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Journal</p>
        <h2>La vie de l'association.</h2>
        <p class="small muted" style="margin-top:12px">Les dernières nouvelles de l'association.</p>
      </div>
      <a class="link-arrow" href="journal.html">Tout le journal ARROWICON</a>
    </div>
    <div class="posts">POSTS</div>
  </div>
</section>

<section class="section section--tight bg-sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Agir</p>
        <h2>Quatre façons d'être utile.</h2>
      </div>
    </div>
    <div class="actions">ACTIONS</div>
  </div>
</section>

CTABAND
NEWSLETTER
"""

def portes_block():
    return f"""
<section class="section section--tight">
  <div class="container">
    <div class="portes">
      <a class="porte" href="agir.html">
        <span class="porte__tag">Je veux aider</span>
        <h3>Un don, du temps, une compétence.</h3>
        <p>Chaque appui est affecté à un programme, tracé et raconté. Vous choisissez librement : donner, servir, transmettre.</p>
        <span class="porte__go">Agir à nos côtés {ARROW}</span>
      </a>
      <a class="porte" href="contact.html">
        <span class="porte__tag">J'ai besoin d'aide</span>
        <h3>Confier un jeune, poser une question.</h3>
        <p>Une famille, un service, un établissement : écrivez-nous. Nous répondons sous 48 heures ouvrées et vous orientons.</p>
        <span class="porte__go">Nous écrire {ARROW}</span>
      </a>
    </div>
  </div>
</section>"""


def guide_block():
    return f"""
<section class="guide reveal" aria-labelledby="guide-titre">
  <div class="container guide__inner">
    <div class="guide__text">
      <p class="eyebrow">Aïda · Assistante virtuelle</p>
      <h2 id="guide-titre">Une question ? <em>Aïda vous répond.</em></h2>
      <p class="guide__lede">Du don au séjour de remobilisation, en passant par les programmes, l'équipe ou les documents : Aïda répond à partir des pages du site, à toute heure. Pour une question personnelle, elle vous oriente vers la bonne personne.</p>
      <div class="guide__actions">
        <a class="btn btn--gold" href="faq.html" data-ta-open>Poser une question {ARROW}</a>
        <span class="guide__trust"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 5 6v5.2c0 4.4 2.9 7.9 7 9.8 4.1-1.9 7-5.4 7-9.8V6l-7-3Z"/><path d="m9 11.6 2.2 2.2L15.4 9"/></svg>Réponses issues des pages du site, jamais inventées</span>
      </div>
      <div class="guide__chips">
        <a class="guide__chip" href="faq.html" data-ta-ask="Faire un don">Faire un don</a>
        <a class="guide__chip" href="faq.html" data-ta-ask="Les séjours de remobilisation">Les séjours de remobilisation</a>
        <a class="guide__chip" href="faq.html" data-ta-ask="Où êtes-vous ?">Où êtes-vous ?</a>
        <a class="guide__chip" href="faq.html" data-ta-ask="Devenir bénévole">Devenir bénévole</a>
      </div>
    </div>
    <div class="guide__scene">
      <span class="guide__cercle" aria-hidden="true"></span>
      <span class="guide__bulle guide__bulle--question">Comment aider ?</span>
      <span class="guide__bulle guide__bulle--reponse"><b>Aïda</b>Je consulte les pages du site pour vous répondre.</span>
      <img class="guide__figure" src="assets/img/assistante/debout.webp" alt="Aïda, l'assistante virtuelle de Téranga-G Jeunes Sénégal." width="207" height="460" loading="lazy" decoding="async">
    </div>
  </div>
</section>"""



def transparence_block():
    return f"""
<div class="transparence reveal">
  <div>
    <p class="eyebrow">Transparence</p>
    <div class="transparence__fig">78 %<span>vont directement aux programmes</span></div>
  </div>
  <div>
    <p class="lede">Sur 100 € donnés à Téranga-G Jeunes Sénégal, 78 € financent les programmes validés par l'Assemblée générale. Le reste paie la coordination et la structure — sans lesquelles rien ne tient.</p>
    <div class="transparence__bar" role="img" aria-label="Répartition des dépenses : 78 % programmes, 14 % coordination, 8 % structure">
      <div class="b1" style="flex:78">78 %</div>
      <div class="b2" style="flex:14">14 %</div>
      <div class="b3" style="flex:8"></div>
    </div>
    <div class="transparence__legend">
      <span><b>78 %</b> — programmes éducatifs, sportifs et de santé</span>
      <span><b>14 %</b> — coordination et suivi des jeunes</span>
      <span><b>8 %</b> — frais de structure : comptabilité, assurance, banque</span>
    </div>
    <p style="margin-top:22px"><a class="link-arrow" href="transparence.html">Voir les comptes et les documents {ARROW}</a></p>
  </div>
</div>"""


def home_body():
    return (HOME_TEMPLATE.replace("ARROWICON", ARROW)
            .replace("PORTES", portes_block())
            .replace("GUIDE", guide_block())
            .replace("TRANSPARENCE", transparence_block())
            .replace("STATS", stats_band())
            .replace("CARDS", program_cards())
            .replace("FILM", film_block())
            .replace("PAROLES", paroles_block())
            .replace("MAPSVG", map_svg())
            .replace("SITES", sites_list())
            .replace("POSTS", journal_cards(3))
            .replace("ACTIONS", actions_grid())
            .replace("AXES", sept_axes())
            .replace("CTABAND", cta_band())
            .replace("NEWSLETTER", newsletter_block(dark=True)))


PAROLES_PROVISOIRES = True   # passer à False quand les trois paroles auront été recueillies et autorisées

PAROLES = [
    ("Une éducatrice", "Mbour",
     "Ce qu'on leur rend d'abord, ce n'est pas le programme : c'est le droit de recommencer."),
    ("Un jeune de 16 ans", "Académie Xamtu-Xamlé",
     "Ici, on ne me demande pas ce que j'ai fait avant. On me demande ce que je veux faire après."),
    ("Une mère", "Saly",
     "On m'a dit : venez, on vous écoute. Et pour la première fois, quelqu'un a répondu."),
]


def paroles_block():
    cartes = "".join(
        f"""<figure class="parole reveal" style="--d:{i*90}ms">
        <blockquote><p>« {texte} »</p></blockquote>
        <figcaption><strong>{qui}</strong><span>{ou}</span></figcaption>
      </figure>""" for i, (qui, ou, texte) in enumerate(PAROLES))
    note = ""
    if PAROLES_PROVISOIRES:
        note = """
      <p class="small paroles__note" style="color:var(--stone)">Textes provisoires, en attente des paroles recueillies auprès de l'équipe, des jeunes et des familles.</p>"""
    return f"""<div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Paroles de terrain</p>
        <h2>Trois voix, un même <em>mouvement</em>.</h2>
      </div>
    </div>
    <div class="paroles__grid">{cartes}</div>{note}
  </div>"""


def film_block():
    return f"""<div class="container film__grid">
    <div class="film__text">
      <p class="eyebrow">Talibés · Académie Xamtu-Xamlé</p>
      <h2>Quarante secondes avec les <em>talibés</em>.</h2>
      <p class="lede" style="margin-top:16px">Une séance de basket avec des enfants talibés d'un daara de Mbour, filmée par l'encadrement. Pour eux, le parquet est d'abord un repas, un cadre et une heure où l'on ne demande rien. Sous-titres français sur la voix de l'encadrant.</p>
      <p style="margin-top:26px"><a class="link-arrow" href="programmes.html#education">Le sport comme éducation {ARROW}</a></p>
    </div>
    <figure class="film__video">
      <video controls preload="none" playsinline width="540" height="960"
        poster="assets/video/academie-poster.webp">
        <source src="assets/video/academie-xamtu-xamle.mp4" type="video/mp4">
        <track kind="subtitles" src="assets/video/academie-xamtu-xamle.fr.vtt" srclang="fr" label="Français" default>
        Votre navigateur ne prend pas en charge la lecture vidéo.
      </video>
    </figure>
  </div>"""


def cta_band(title="Votre soutien ouvre des portes.", text="Un don, une compétence, un partenariat : chaque appui se transforme en temps d'accueil, en heures de classe, en soins.",
             primary=("Faire un don", "agir.html#donner"), secondary=("Devenir partenaire", "agir.html#partenaires")):
    return f"""
<section class="cta-band">
  <div class="container">
    <p class="eyebrow eyebrow--light" style="justify-content:center">Passer à l'action</p>
    <h2>{title}</h2>
    <p class="lede lede--light">{text}</p>
    <a class="btn" href="{primary[1]}">{primary[0]} {ARROW}</a>
    <a class="btn btn--ghost" href="{secondary[1]}" style="color:var(--sand)">{secondary[0]}</a>
  </div>
</section>"""


def page_hero(kicker, title, lede, img="", crumbs=()):
    cr = ""
    if crumbs:
        parts = []
        for label, href in crumbs:
            if href:
                parts.append(f'<a href="{href}">{label}</a><span>/</span>')
            else:
                parts.append(f"<span style='opacity:1;color:rgba(243,236,223,.8)'>{label}</span>")
        cr = f'<nav class="breadcrumb" aria-label="Fil d\'Ariane">{"".join(parts)}</nav>'
    media = f'<div class="page-hero__media"><img src="assets/img/{img}" alt="" width="1600" height="900" loading="eager" decoding="async"></div>' if img else ""
    return f"""
<section class="page-hero">
  {media}
  <div class="container page-hero__inner">
    {cr}
    <p class="eyebrow eyebrow--light">{kicker}</p>
    <h1>{title}</h1>
    <p class="lede lede--light">{lede}</p>
  </div>
</section>"""


# --------------------------------------------------------------------------
# PROGRAMMES
# --------------------------------------------------------------------------
AXES = [
    ("sejours", "01", "Séjours de remobilisation", "horizon.webp",
     "Une mesure éducative pour des jeunes en grande difficulté : violences, décrochage scolaire, comportements à risque. L'objectif est de les éloigner de leur environnement habituel pour provoquer un déclic positif, restaurer la confiance et construire un projet de vie.",
     ["Immersion culturelle forte : changement radical de repères, découverte de la solidarité et du respect.",
      "Cadre éducatif structuré : activités pédagogiques, sportives et humanitaires.",
      "Encadrement professionnel : éducateurs spécialisés, suivi psychologique, coordination avec les autorités françaises — dans le cadre de la <a class=\"link-quiet\" href=\"protection-enfance.html\">charte de protection des jeunes</a>.",
      "Préparation du retour : bilan du séjour et plan d'action pour la réinsertion."],
     "sejours-de-remobilisation.html", "Voir le détail du dispositif", (), ""),
    ("education", "02", "Éducation, formation et sport", "",
     "L'école, la formation professionnelle et le sport comme chemins vers l'autonomie. Le programme phare est l'académie de basketball Xamtu-Xamlé, à Mbour : un parcours gratuit et sans internat qui associe pratique sportive encadrée, collation quotidienne, suivi de santé, soutien scolaire et protection.",
     ["Un parcours sportif continu, du Baby Basket (4-5 ans) aux Seniors, avec une pédagogie adaptée à chaque âge, ouvert aux talibés d'un daara (école coranique), en collaboration avec Téranga-G Jeunes Sénégal.",
      "Une collation équilibrée à chaque séance : au moins un repas par jour pour les enfants talibés.",
      "Un dispositif sport-études expérimenté dans six écoles, avec une exigence d'assiduité scolaire.",
      "Un centre de ressources éducatives à Saly et des formations courtes : agriculture, élevage, informatique.",
      "Un accompagnement vers l'école formelle et l'état civil, en dialogue avec les familles et les maîtres coraniques."],
     "", "", (("200", "talibés visés"), ("600", "élèves initiés"), ("80", "enfants en Baby Basket"), ("30", "encadrants formés")),
     "Académie Xamtu-Xamlé, en partenariat avec MALAWRISE — cibles à 36 mois."),
    ("prevention", "03", "Prévention des déviances sociales", "groupe.webp",
     "Réduire les comportements à risque chez les jeunes par l'éducation, l'écoute et des cadres de vie qui donnent des repères — aux jeunes comme aux professionnels qui les encadrent.",
     ["Des causeries éducatives sur la violence, la délinquance, la drogue et la migration irrégulière.",
      "Le programme « Jeunes pour la Paix et la Bienveillance », qui utilise le sport, la musique et le théâtre.",
      "Un dispositif d'écoute et d'accompagnement psychosocial pour les jeunes en difficulté.",
      "Un accompagnement éducatif, psychologique et social au vivre-ensemble."],
     "", "", (), ""),
    ("sante", "04", "Santé communautaire", "marche.webp",
     "Prendre soin du corps et de l'esprit, du repérage à l'accompagnement. Le projet pilote TÀMBALI teste un dispositif communautaire de dépistage précoce des troubles du neurodéveloppement et de la santé mentale chez l'enfant et l'adolescent.",
     ["Un dépistage précoce intégré aux canaux existants : suivi de croissance, malnutrition, vaccination, consultations.",
      "Une formation en cascade de 80 acteurs : agents communautaires, infirmiers, sages-femmes, médecins, enseignants.",
      "Un parcours d'orientation et de prise en charge de proximité, avec fonds social et consultations avancées.",
      "La réduction de la stigmatisation : groupes de parents, leaders religieux et coutumiers, radios communautaires.",
      "Des journées de santé communautaire et des ateliers d'estime de soi avec les postes de santé."],
     "", "", (("2 000", "enfants repérés"), ("12", "villages pilotes"), ("80", "professionnels formés"), ("15", "mois de pilote")),
     "Projet pilote TÀMBALI — Thiès et Ziguinchor, démarrage prévu en 2027."),
    ("citoyennete", "05", "Participation citoyenne et engagement", "mains.webp",
     "Les jeunes sont partie prenante de toutes les actions qui les concernent : leur point de vue fait partie de la décision comme du projet.",
     ["Des clubs de jeunes citoyens Téranga dans les écoles et les quartiers.",
      "Des chantiers de volontariat communautaire : reboisement, assainissement, solidarité.",
      "Des formations au leadership, au plaidoyer et à la gestion de projets sociaux.",
      "La valorisation des initiatives solidaires portées par les jeunes eux-mêmes."],
     "", "", (), ""),
    ("alterite", "06", "Altérité et interculturalité", "culture.webp",
     "La rencontre avec l'autre fait partie de la vie quotidienne : c'est une manière d'apprendre son identité avec les autres, entre le Sénégal et la France.",
     ["Des forums interculturels et une Semaine de la Téranga chaque année.",
      "Des partenariats avec des écoles et associations françaises, en présentiel et à distance.",
      "La valorisation artistique des jeunes : expositions, concours, festivals.",
      "Une pédagogie de la rencontre qui développe les compétences de chacun."],
     "", "", (), ""),
    ("resilience", "07", "Résilience économique des jeunes", "chantier.webp",
     "Renforcer la sécurité alimentaire, stimuler l'emploi et faire émerger une économie locale prospère. "
     "Téranga-G Jeunes Sénégal travaille à des initiatives inclusives, associant les jeunes, les femmes et les "
     "communautés, pour un impact durable.",
     ["Former les jeunes NEET — ni en emploi, ni en études, ni en formation — aux métiers des secteurs à forte "
      "capacité d'insertion, à commencer par l'agriculture : un secteur porteur, au cœur de la souveraineté "
      "économique voulue par les autorités et inscrit dans la Vision Sénégal 2050 et la Stratégie nationale de "
      "développement 2025-2029.",
      "Offrir un accompagnement technique et financier pour les intégrer dans des chaînes de production.",
      "Créer un environnement économique attrayant, capable d'inverser les dynamiques migratoires."],
     "agir.html#partenaires", "Soutenir ce programme", (), ""),
]


def build_programmes():
    sub = "".join(f'<a href="#{k}">{t}</a>' for k, _, t, *_ in AXES)
    blocks = ""
    for key, num, title, img, intro, bullets, link, link_label, facts, note in AXES:
        li = "".join(f"<li>{b}</li>" for b in bullets)
        cta = f'<p style="margin-top:28px"><a class="link-arrow" href="{link}">{link_label} {ARROW}</a></p>' if link else ""
        chiffres = ""
        if facts:
            cells = "".join(f'<div><strong>{v}</strong><span>{lab}</span></div>' for v, lab in facts)
            chiffres = f"""<div class="facts">{cells}</div>
        <p class="facts__note">{note}</p>"""
        mail = {"sejours": "sejours", "education": "education", "prevention": "prevention",
                "sante": "sante", "citoyennete": "citoyennete", "alterite": "alterite",
                "resilience": "resilience"}[key]
        contact = (f'<p class="axis__contact">Contact : '
                   f'<a href="mailto:{mail}@teranga-g-jeunes.org">{mail}@teranga-g-jeunes.org</a>'
                   f' · <a href="tel:+221338017175">+221 33 801 7175</a></p>')
        vtt_xamle = ""
        if key == "education":
            vtt_xamle = (SITE / "assets" / "video" / "academie-xamtu-xamle.fr.vtt").read_text(encoding="utf-8")
        aside = ""
        if key == "education":
            aside = f"""<figure class="video">
          <video controls preload="metadata" playsinline width="540" height="960"
            poster="assets/video/academie-poster.webp">
            <source src="assets/video/academie-xamtu-xamle.mp4" type="video/mp4">
            <track kind="subtitles" src="assets/video/academie-xamtu-xamle.fr.vtt" srclang="fr" label="Français" default>
            Votre navigateur ne prend pas en charge la lecture vidéo.
          </video>
          <script type="text/plain" id="vtt-xamle">{vtt_xamle}</script>
          <figcaption>L'académie en images — Mbour, 2026. <span>40 secondes · sous-titres français</span></figcaption>
</figure>"""
            contact += """
        <div class="coaches">
          <p class="coaches__title"><svg class="coaches__ball" viewBox="0 0 32 32" aria-hidden="true" focusable="false"><circle cx="16" cy="16" r="15" fill="#D2691E"/><circle cx="16" cy="16" r="15" fill="none" stroke="#8E3F12" stroke-width="1"/><g stroke="#2B1508" stroke-width="1.6" fill="none" stroke-linecap="round"><path d="M1 16h30"/><path d="M16 1v30"/><path d="M5.5 5.5c5 4.6 5 16.4 0 21"/><path d="M26.5 5.5c-5 4.6-5 16.4 0 21"/></g></svg><span>Nos coachs expérimentés</span></p>
          <div class="coaches__grid">
            <button type="button" class="coach" data-fiche-nom="Ismaël Ndiaye" data-fiche-role="Coach principal"
              data-fiche-pole="Encadrement sportif"
              data-fiche-bio="Entraîneur professionnel, passionné de basketball et d'humanitaire. Il encadre les séances de l'académie et accompagne les jeunes du Baby Basket aux Seniors."
              data-fiche-photos="assets/img/equipe/ismail-ndiaye.jpg">
              <span class="coach__photo"><img src="assets/img/equipe/ismail-ndiaye.jpg" alt="Ismaël Ndiaye" loading="lazy"></span>
              <strong>Ismaël Ndiaye</strong>
              <span>Coach</span>
            </button>
            <button type="button" class="coach" data-fiche-nom="Abdoul Aziz Dieng" data-fiche-role="Coach principal"
              data-fiche-pole="Encadrement sportif" data-fiche-bio="Jeune homme dynamique et travailleur acharné, il excelle dans l'art de créer des liens et tire fierté de son travail, avec des qualités relationnelles rares et un souci du détail. Excellent communicant, il garde son sang-froid et son bon caractère sous pression. Il croit profondément que les relations humaines et le travail mené avec cœur font des merveilles."
              data-fiche-photos="assets/img/equipe/abdoul-aziz-dieng.jpg">
              <span class="coach__photo"><img src="assets/img/equipe/abdoul-aziz-dieng.jpg" alt="Abdoul Aziz Dieng" loading="lazy"></span>
              <strong>Abdoul Aziz Dieng</strong>
              <span>Coach principal</span>
            </button>
          </div>
        </div>
"""
        blocks += f"""
    <section class="axis" id="{key}">
      <div class="axis__col{ " axis__col--video" if not img else ""}">
        {f'<div class="axis__media reveal"><img src="assets/img/{img}" alt="" width="1200" height="900" loading="lazy" decoding="async"></div>' if img else ""}
        {aside}
      </div>
      <div class="reveal" style="--d:100ms">
        <span class="axis__num">Axe {num}</span>
        <h2>{title}</h2>
        <p class="lede">{intro}</p>
        <ul class="checklist">{li}</ul>
        {chiffres}
        {contact}
        {cta}
      </div>
    </section>"""

        if key == "education":
            blocks += """
    <section class="section bg-sand" id="sport-etudes">
      <div class="container">
        <p class="eyebrow">Sport-études</p>
        <h2>Les prémices de l'académie.</h2>
        <p class="lede" style="max-width:64ch">Avant l'ouverture de l'académie Xamtu-Xamlé, la section
        sport-études a engagé son équipe sur les tournois de Mbour — Lans Elite, puis les Navétanes 2026.
        Huit images de ces premières compétitions.</p>
        <div class="press-gallery press-gallery--four">
          <a class="press-photo" href="assets/img/basket-equipe.webp" data-plein="assets/img/basket-equipe.webp">
            <img src="assets/img/basket-equipe.webp" alt="L'équipe Takander au tournoi Lans Elite" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>L'équipe Takander</strong><span>Tournoi Lans Elite, Mbour.</span></span>
          </a>
          <a class="press-photo" href="assets/img/basket-groupe.webp" data-plein="assets/img/basket-groupe.webp">
            <img src="assets/img/basket-groupe.webp" alt="Les joueurs de la section sport-études" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>La section sport-études</strong><span>Les joueurs engagés pour la saison.</span></span>
          </a>
          <a class="press-photo" href="assets/img/basket-joueur-1.webp" data-plein="assets/img/basket-joueur-1.webp">
            <img src="assets/img/basket-joueur-1.webp" alt="Un joueur de l'équipe sur le terrain" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>Sur le terrain</strong><span>Avant le match, sur le parquet extérieur.</span></span>
          </a>
          <a class="press-photo" href="assets/img/basket-joueur-2.webp" data-plein="assets/img/basket-joueur-2.webp">
            <img src="assets/img/basket-joueur-2.webp" alt="Un joueur de l'équipe, maillot numéro 25" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>Numéro 25</strong><span>Le maillot de la section sport-études.</span></span>
          </a>
          <a class="press-photo" href="assets/img/basket-navetanes-equipe.webp" data-plein="assets/img/basket-navetanes-equipe.webp">
            <img src="assets/img/basket-navetanes-equipe.webp" alt="L'équipe alignée avant un match des Navétanes" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>Navétanes 2026</strong><span>L'équipe alignée avant un match, à Mbour.</span></span>
          </a>
          <a class="press-photo" href="assets/img/basket-navetanes-action.webp" data-plein="assets/img/basket-navetanes-action.webp">
            <img src="assets/img/basket-navetanes-action.webp" alt="Action de jeu sous les projecteurs" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>Sous les projecteurs</strong><span>Un match de poule, en soirée.</span></span>
          </a>
          <a class="press-photo" href="assets/img/basket-navetanes-duel.webp" data-plein="assets/img/basket-navetanes-duel.webp">
            <img src="assets/img/basket-navetanes-duel.webp" alt="Deux joueurs se parlent sur le terrain" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>Le duel</strong><span>Deux joueurs, un même terrain.</span></span>
          </a>
          <a class="press-photo" href="assets/img/basket-navetanes-match.webp" data-plein="assets/img/basket-navetanes-match.webp">
            <img src="assets/img/basket-navetanes-match.webp" alt="Joueurs et arbitre avant la reprise du jeu" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>Avant la reprise</strong><span>Joueurs et arbitre, sous les projecteurs.</span></span>
          </a>
        </div>
      </div>
    </section>"""

        if key == "resilience":
            blocks += """
    <section class="section bg-sand" id="resilience-images">
      <div class="container">
        <p class="eyebrow">En images</p>
        <h2>Le terrain, les métiers, la formation.</h2>
        <div class="press-gallery press-gallery--strip">
          <a class="press-photo" href="resilience-numerique.html">
            <img src="assets/img/etude.webp" alt="Jeunes réunis autour d'une table de travail" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>Salle d'étude</strong><span>Le travail collectif de l'association.</span></span>
          </a>
          <a class="press-photo" href="resilience-agriculture.html">
            <img src="assets/img/horizon.webp" alt="Un acacia au coucher du soleil" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>La terre</strong><span>La Petite Côte, du fleuve aux champs.</span></span>
          </a>
          <a class="press-photo" href="resilience-couture.html">
            <img src="assets/img/mains.webp" alt="Un groupe réuni pour un atelier de l'association" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>Atelier collectif</strong><span>Un savoir-faire qui fait vivre.</span></span>
          </a>
          <a class="press-photo" href="resilience-commerce.html">
            <img src="assets/img/peche.webp" alt="Pêcheurs au bord de l'eau" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>Pêche et commerce</strong><span>Les métiers du bord de mer.</span></span>
          </a>
          <a class="press-photo" href="resilience-rencontre.html">
            <img src="assets/img/formation.webp" alt="Réunion de travail de l'association" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>Rencontre</strong><span>Parler aux jeunes là où ils sont.</span></span>
          </a>
          <a class="press-photo" href="resilience-metiers.html">
            <img src="assets/img/chantier.webp" alt="Jeunes sur un chantier collectif" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>Un métier, un avenir</strong><span>La jeunesse qui travaille.</span></span>
          </a>
        </div>
        <p class="press-note">Photographies de l'association, prises sur ses activités.</p>
      </div>
    </section>"""

    body = page_hero(
        "Nos programmes",
        "Sept manières d'accompagner un <em>jeune</em>.",
        "Chaque axe répond à un besoin identifié sur le terrain, à Mbour et à Saly. Tous sont conduits avec les mêmes exigences : un cadre écrit, des professionnels formés, une trace de chaque action.",
        "classe.webp",
        [("Accueil", "index.html"), ("Programmes", None)],
    )
    body += f"""
<div class="subnav"><div class="container subnav__inner">{sub}</div></div>
<section class="section section--tight">
  <div class="container container--narrow text-center">
    <p class="eyebrow" style="justify-content:center">Notre approche</p>
    <h2>Un besoin, une réponse, une preuve.</h2>
    <p class="lede" style="margin:18px auto 0">Nous ne multiplions pas les activités : nous construisons des réponses lisibles, évaluables, transmissibles — pour que chaque jeune accueilli puisse dire ce qui a changé.</p>
  </div>
</section>
<div class="container">{blocks}</div>
{cta_band("Un programme peut changer une trajectoire.", "Les séjours de remobilisation sont notre cœur de métier. Les autres axes en prolongent l'effet, dans la durée.")}
"""
    return page("Programmes", "Sept axes d'intervention pour l'éducation, la santé, la protection et la citoyenneté des jeunes au Sénégal.", "programmes.html", body, active="programmes", og="classe.webp")


# --------------------------------------------------------------------------
# SÉJOURS DE REMOBILISATION
# --------------------------------------------------------------------------
def build_sejours():
    body = page_hero(
        "Cœur de métier",
        "Sortir du cadre, pour <em>se reconstruire</em>.",
        "Les séjours de remobilisation sont des mesures éducatives proposées à des jeunes en grande difficulté. Loin de leur environnement habituel, encadrés par des professionnels, ils retrouvent des repères et un projet de vie.",
        "horizon.webp",
        [("Accueil", "index.html"), ("Programmes", "programmes.html"), ("Séjours de remobilisation", None)],
    )
    body += """
<section class="section">
  <div class="container split split--wide-right">
    <div class="reveal">
      <p class="eyebrow">Le dispositif</p>
      <h2>Éloigner pour mieux revenir.</h2>
    </div>
    <div class="reveal" style="--d:100ms">
      <p class="lede">Un séjour de remobilisation n'est pas une mise à l'écart : c'est un temps construit, avec un début, un cadre et une fin. Le départ crée une distance utile ; le retour, préparé, fait partie du soin.</p>
      <p style="margin-top:20px">Le choix du Sénégal s'appuie sur trois réalités : une immersion culturelle forte qui déplace les repères, un cadre éducatif structuré — ateliers, sport, culture, actions solidaires — et un encadrement professionnel assuré par des éducateurs spécialisés, avec un suivi psychologique et une coordination avec les autorités françaises.</p>
      <blockquote class="pull">« Restaurer la confiance et construire un projet de vie : c'est tout l'objet du séjour. »</blockquote>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="container split split--60">
    <div class="reveal">
      <p class="eyebrow">Le programme</p>
      <h2>Les Comètes de Sisyphe.</h2>
      <p class="lede" style="margin-top:16px">Le dispositif porte un nom. Deux lieux de vie et d'accueil de sept places chacun — dont deux
        réservées au répit ponctuel —, quatorze jeunes de 10 à 21 ans relevant d'une mesure de protection, et un parcours de six mois
        renouvelable, entre la Savoie et la Petite Côte.</p>
      <p style="margin-top:18px">Le nom dit l'essentiel : une comète trace sa trajectoire et disparaît, Sisyphe recommence chaque jour.
        Notre travail est de faire en sorte que le jeune n'ait pas à recommencer seul.</p>
      <p style="margin-top:24px"><a class="link-arrow" href="journal-cometes-de-sisyphe.html">Lire l'article de fond →</a></p>
      <p style="margin-top:10px"><a class="link-arrow" href="partenariat-savoie.html">Notre partenariat avec le Département de la Savoie →</a></p>
    </div>
    <div class="reveal" style="--d:120ms">
      <div class="logos-duo">
        <figure class="logos-duo__cometes">
          <img src="assets/img/cometes-logo.png" alt="Les Comètes de Sisyphe — séjours éducatifs et thérapeutiques, lieu de vie et d'accueil" width="420" height="782" loading="lazy">
        </figure>
        <span class="logos-duo__sep" aria-hidden="true"></span>
        <figure class="logos-duo__savoie">
          <img src="assets/img/logo-savoie.png" alt="Département de la Savoie" width="154" height="137" loading="lazy">
          <figcaption>Avec le soutien du Département</figcaption>
        </figure>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Six mois, un parcours</p>
        <h2>Ce que le jeune vit, <em>étape après étape</em>.</h2>
      </div>
    </div>
    <div class="recit">
      <div class="recit__media">
        <img src="assets/img/etude.webp" alt="Un groupe de jeunes réunit autour d'une table" width="1200" height="900" loading="lazy" decoding="async">
      </div>
      <div class="recit__etapes">
        <div class="recit__etape"><small>Étape 01 — l'arrivée</small><h3>On pose les affaires, on souffle.</h3><p>Pas de projet, pas de question sur le passé. Un lit, un repas, un adulte qui se présente par son prénom. Le reste vient ensuite.</p></div>
        <div class="recit__etape"><small>Étape 02 — le cadre</small><h3>Des horaires, une école, un terrain.</h3><p>Les journées se remplissent : classe, atelier, sport, tâches de la maison. Le cadre n'est pas raconté, il se vit — et il rassure.</p></div>
        <div class="recit__etape"><small>Étape 03 — le séjour</small><h3>Six mois d'activités, de soins et de rencontres.</h3><p>Suivi psychologique, activités culturelles, sorties, engagement collectif. L'équipe observe ce qui tient et ce qui déborde.</p></div>
        <div class="recit__etape"><small>Étape 04 — le retour</small><h3>Un projet écrit, partagé, suivi.</h3><p>Un bilan, un plan d'insertion scolaire ou professionnelle, un lien avec la structure qui a orienté le jeune. On ne repart pas sur le vide.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight bg-sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Objectifs</p>
        <h2>Quatre déplacements attendus.</h2>
      </div>
    </div>
    <div class="org">
      <div class="org__item"><span class="org__tag">01</span><h3>Responsabilisation</h3><p>Développer l'autonomie et le sens des responsabilités par des tâches réelles et une vie collective organisée.</p></div>
      <div class="org__item"><span class="org__tag">02</span><h3>Réinsertion</h3><p>Préparer un projet éducatif ou professionnel réaliste, avec un plan d'action construit avant le retour.</p></div>
      <div class="org__item"><span class="org__tag">03</span><h3>Réduction des risques</h3><p>Prévenir la violence, les addictions et l'isolement par l'écoute et le cadre, plutôt que par la sanction.</p></div>
      <div class="org__item"><span class="org__tag">04</span><h3>Ouverture culturelle</h3><p>Renforcer le respect, la solidarité et la tolérance par la rencontre et la découverte du patrimoine sénégalais.</p></div>
    </div>
  </div>
</section>

<section class="feature">
  <div class="feature__grid">
    <div class="feature__media"><img src="assets/img/etude.webp" alt="Un groupe de jeunes réuni autour d'une table" width="1200" height="900" loading="lazy" decoding="async"></div>
    <div class="feature__body">
      <p class="eyebrow eyebrow--light">Le déroulé</p>
      <h2 style="max-width:14ch">Un cadre écrit, du premier jour au retour.</h2>
      <div class="steps">
        <div class="step"><span class="step__num">01</span><div><h3>Avant le départ</h3><p>Manuel de procédure, checklist complète des tâches, veille sanitaire, plan de sécurité et d'évacuation.</p></div></div>
        <div class="step"><span class="step__num">02</span><div><h3>Pendant le séjour</h3><p>Horaires fixes, tâches collectives, ateliers d'alphabétisation, d'informatique et de communication non violente.</p></div></div>
        <div class="step"><span class="step__num">03</span><div><h3>Chaque semaine</h3><p>Entretiens individuels : suivi psychologique et éducatif, ajustement du projet du jeune.</p></div></div>
        <div class="step"><span class="step__num">04</span><div><h3>Le retour</h3><p>Bilan du séjour, plan de réinsertion, lien avec les services et la famille.</p></div></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">La vie du séjour</p>
        <h2>Le parcours, <em>en images</em>.</h2>
      </div>
    </div>
    <div class="galerie">
      <figure class="galerie__item galerie__item--large galerie__item--haut">
        <img src="assets/img/sejours/danse.webp" alt="Des jeunes dansent ensemble dans une salle commune" width="1080" height="810" loading="lazy" decoding="async">
      </figure>
      <figure class="galerie__item galerie__item--small">
        <img src="assets/img/sejours/jet-ski.webp" alt="Deux jeunes sur un jet-ski au large de la Petite Côte" width="960" height="1280" loading="lazy" decoding="async">
      </figure>
      <figure class="galerie__item galerie__item--large">
        <img src="assets/img/sejours/jeu-collectif.webp" alt="Un groupe de jeunes participe à un jeu collectif en plein air" width="1080" height="608" loading="lazy" decoding="async">
      </figure>
      <figure class="galerie__item galerie__item--small">
        <img src="assets/img/sejours/peche.webp" alt="Un jeune pêche à la ligne sur les rochers de la Petite Côte" width="960" height="1280" loading="lazy" decoding="async">
      </figure>
      <figure class="galerie__item galerie__item--small">
        <img src="assets/img/sejours/monument-dakar.webp" alt="Une jeune devant le Monument de la Renaissance africaine à Dakar" width="720" height="1280" loading="lazy" decoding="async">
      </figure>
      <div class="galerie__note">
        <p class="eyebrow">Ouverture culturelle</p>
        <h3>Le patrimoine comme terrain éducatif.</h3>
        <p>Le Monument de la Renaissance africaine, les marchés, le musée : les sorties culturelles ne sont pas une récréation annexe. Elles rappellent l'histoire, ouvrent la conversation et donnent aux jeunes un autre récit que celui de leurs difficultés.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container split split--top">
    <div class="reveal">
      <p class="eyebrow">Bon à savoir</p>
      <h2>Questions fréquentes.</h2>
      <p class="lede" style="margin-top:16px">Vous êtes une institution, une famille ou un professionnel ? Ces réponses sont un point de départ ; l'équipe complète à l'échange.</p>
    </div>
    <div class="accordion reveal" style="--d:100ms">
      <details open>
        <summary>À qui s'adresse un séjour de remobilisation ?</summary>
        <div class="accordion__body">À des jeunes en grande difficulté — violences, décrochage scolaire, comportements à risque — pour lesquels le maintien dans l'environnement habituel ne permet plus d'avancer. Chaque situation est étudiée individuellement.</div>
      </details>
      <details>
        <summary>Qui encadre les jeunes ?</summary>
        <div class="accordion__body">Une équipe pluridisciplinaire : éducateurs spécialisés, suivi psychologique, coordination avec les autorités françaises et les partenaires sénégalais.</div>
      </details>
      <details>
        <summary>Comment la sécurité est-elle assurée ?</summary>
        <div class="accordion__body">Un manuel de procédure couvre la vie quotidienne, la santé (vaccination, veille sanitaire, suivi des épidémies) et la sécurité (plan d'évacuation d'urgence). Une checklist accompagne chaque étape du séjour. L'ensemble s'inscrit dans la <a class="link-quiet" href="assets/docs/charte-protection-jeunes.pdf">charte d'engagement pour la protection des jeunes</a>.</div>
      </details>
      <details>
        <summary>Et après le séjour ?</summary>
        <div class="accordion__body">Le retour est préparé : bilan, projet éducatif ou professionnel, lien avec les services compétents. Le séjour est un moment du parcours, pas une parenthèse isolée.</div>
      </details>
    </div>
  </div>
</section>
""" + cta_band("Vous accompagnez un jeune concerné ?", "Écrivez-nous : nous étudions chaque situation avec les professionnels et les services compétents.", primary=("Nous écrire", "contact.html"), secondary=("Comprendre nos programmes", "programmes.html")) + newsletter_block()
    return page("Séjours de remobilisation", "Un dispositif éducatif structuré pour les jeunes en grande difficulté, à Saly, au Sénégal.", "sejours-de-remobilisation.html", body, active="programmes", og="horizon.webp")


# --------------------------------------------------------------------------
# DÉPARTEMENT DE LA SAVOIE
# --------------------------------------------------------------------------
def build_savoie():
    body = page_hero(
        "Partenariat",
        "Le Département de la Savoie, <em>financier des séjours de remobilisation</em>.",
        "Le Département de la Savoie est le financier du projet Les Comètes de Sisyphe, porté par Téranga-G Jeunes. À ce jour, ce partenariat constitue la principale source de financement de l'association et de son action au Sénégal.",
        "peche-horizon.webp",
        [("Accueil", "index.html"), ("L'association", "a-propos.html"), ("Département de la Savoie", None)],
    )
    body += """
<section class="section">
  <div class="container split split--60">
    <div class="reveal">
      <p class="eyebrow">Notre partenaire</p>
      <h2>Un engagement qui tient dans la durée.</h2>
      <p class="lede" style="margin-top:16px">Le Département de la Savoie soutient le projet Les Comètes de Sisyphe : deux lieux de vie et d'accueil de sept places chacun, quatorze jeunes de 10 à 21 ans confiés à la protection de l'enfance, et un parcours de six mois renouvelable, entre la Savoie et la Petite Côte.</p>
      <p style="margin-top:18px">Pour Téranga-G Jeunes, ce soutien finance le projet. Il donne à nos deux équipes — celle de l'agglomération chambérienne et celle de Mbour-Saly — les moyens de conduire ces séjours au quotidien : cadre éducatif, soins, scolarité, activités.</p>
      <p style="margin-top:18px">Les jeunes accueillis dans ce cadre sont confiés par le Département de la Savoie et ses structures partenaires. Leur séjour de remobilisation se déroule entre la France et le Sénégal, avec le même cadre écrit et la même exigence de protection.</p>
    </div>
    <div class="reveal" style="--d:120ms">
      <div class="logos-duo">
        <figure class="logos-duo__cometes">
          <img src="assets/img/cometes-logo.png" alt="Les Comètes de Sisyphe — séjours éducatifs et thérapeutiques, lieu de vie et d'accueil" width="420" height="782" loading="lazy">
        </figure>
        <span class="logos-duo__sep" aria-hidden="true"></span>
        <figure class="logos-duo__savoie">
          <img src="assets/img/logo-savoie.png" alt="Département de la Savoie" width="154" height="137" loading="lazy">
          <figcaption>Soutien du Département</figcaption>
        </figure>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight bg-sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Ce que le partenariat rend possible</p>
        <h2>Un cadre complet, <em>pensé pour durer</em>.</h2>
      </div>
    </div>
    <div class="facts facts--four" style="margin-top:26px">
      <div><strong>2</strong><span>lieux de vie et d'accueil de sept places, dont deux réservées au répit ponctuel</span></div>
      <div><strong>14</strong><span>jeunes de 10 à 21 ans, confiés à la protection de l'enfance</span></div>
      <div><strong>6 mois</strong><span>un parcours renouvelable, de la préparation du départ au retour</span></div>
      <div><strong>2</strong><span>sites : l'agglomération chambérienne et la Petite Côte, au Sénégal</span></div>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Les piliers du séjour</p>
        <h2>Accueillir, respirer, <em>apaiser</em>, accompagner.</h2>
      </div>
    </div>
    <div class="org">
      <div class="org__item"><span class="org__tag">01</span><h3>Accueillir</h3><p>Un accueil attentif et chaleureux : un lit, un repas, une équipe qui se présente et un cadre lisible dès les premières heures.</p></div>
      <div class="org__item"><span class="org__tag">02</span><h3>Respirer</h3><p>Le répit : de deux à quinze jours d'écart et de calme, réservés à des jeunes confiés au Département de la Savoie.</p></div>
      <div class="org__item"><span class="org__tag">03</span><h3>Apaiser</h3><p>Sortir des tensions, retrouver un sommeil et des repères, avant que s'ouvre le travail éducatif et thérapeutique.</p></div>
      <div class="org__item"><span class="org__tag">04</span><h3>Accompagner</h3><p>Une approche éducative et thérapeutique conjointe : éducateurs familiaux, équipe mobile médicale, partenaires locaux.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container split split--60">
    <div class="reveal">
      <p class="eyebrow">La Savoie et le Sénégal</p>
      <h2>Un partenariat ancré dans une histoire ancienne.</h2>
      <p class="lede" style="margin-top:16px">Le Département de la Savoie entretient un jumelage avec la ville de Bignona, en Casamance, depuis 1988. Travailler avec les acteurs savoyards de l'éducation et de la protection de l'enfance s'inscrit dans cette histoire.</p>
      <p style="margin-top:18px">L'un des deux lieux de vie du projet est implanté dans l'agglomération chambérienne ; l'autre sur la Petite Côte, au sud-est de Dakar, où Téranga-G Jeunes Sénégal conduit ses programmes.</p>
      <p style="margin-top:24px"><a class="link-arrow" href="sejours-de-remobilisation.html">Découvrir les séjours de remobilisation →</a></p>
    </div>
    <div class="reveal" style="--d:120ms">
      <figure class="carte-savoie">
        <img src="assets/img/carte-savoie.webp" alt="Carte des départements français, le département de la Savoie apparaît en rouge" width="960" height="1048" loading="lazy">
        <figcaption>Le département de la Savoie, en rouge sur la carte de France.</figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="section bg-forest">
  <div class="container container--narrow">
    <p class="eyebrow eyebrow--light">À connaître</p>
    <h2>Le Département aide aussi les jeunes de son territoire.</h2>
    <p class="lede lede--light" style="margin-top:16px">Indépendamment du projet Les Comètes de Sisyphe, le Département de la Savoie porte le Fonds d'aide aux jeunes (FAJ) : une aide aux jeunes en difficulté, âgés de 18 à 25 ans, pour favoriser leur insertion sociale et professionnelle. Elle peut prendre la forme d'un accompagnement et d'une aide financière non remboursable, plafonnée à 900 € sur douze mois.</p>
    <p style="margin-top:26px"><a class="link-arrow" href="https://www.savoie.fr/web/psw_41013/le-fonds-d-aide-aux-jeunes-faj" target="_blank" rel="noopener" style="color:var(--sand)">En savoir plus sur le FAJ, sur savoie.fr →</a></p>
  </div>
</section>
""" + cta_band("Vous êtes une institution, un service, un partenaire ?", "Nous partageons volontiers le cadre du projet, ses résultats et ses perspectives avec tous les acteurs qui soutiennent les jeunes.", primary=("Nous écrire", "contact.html"), secondary=("Voir le projet Les Comètes de Sisyphe", "sejours-de-remobilisation.html")) + newsletter_block()
    return page(
        "Département de la Savoie — soutien aux Comètes de Sisyphe",
        "Le Département de la Savoie, financier du projet Les Comètes de Sisyphe et principale source de financement de Téranga-G Jeunes : un partenariat éducatif et thérapeutique entre la Savoie et le Sénégal.",
        "partenariat-savoie.html", body, active="association", og="peche-horizon.webp")


# --------------------------------------------------------------------------
# IMPACT
# --------------------------------------------------------------------------
def build_impact():
    docs = [
        ("Statuts de l'association", "PDF · 12 juin 2025", "Télécharger", "", "assets/docs/statuts-tgj-senegal.pdf"),
        ("Règlement intérieur", "En cours de finalisation", "À paraître", " --soon", ""),
        ("Rapport d'activité 2026", "Première année d'exercice", "À paraître", " --soon", ""),
        ("Comptes certifiés 2026", "Validation par un auditeur externe", "À paraître", " --soon", ""),
        ("Charte d'engagement pour la protection des jeunes", "PDF · 6 pages · adoptée en novembre 2026", "Télécharger", "", "assets/docs/charte-protection-jeunes.pdf"),
    ]
    rows = "".join(
        (f'<a class="doc" href="{h}" download>' if h else '<div class="doc">')
        + f'<span class="doc__title">{t}</span><span class="doc__meta">{m}</span>'
        + f'<span class="doc__status{cls}">{st}</span>'
        + ("</a>" if h else "</div>")
        for t, m, st, cls, h in docs)
    indicators = [
        ("Jeunes accompagnés", "Nombre de jeunes accueillis dans l'année, par programme."),
        ("Taux de participation", "Présence effective aux activités éducatives et sportives."),
        ("Partenariats actifs", "Conventions signées et opérationnelles."),
        ("Satisfaction des familles", "Enquête annuelle, échelle simple, résultats publiés."),
    ]
    ind = "".join(
        f"""<div class="doc">
        <span class="doc__title">{t}</span>
        <span class="doc__meta">{d}</span>
        <span class="doc__status doc__status--soon">À publier</span>
      </div>""" for t, d in indicators)

    body = page_hero(
        "Impact & transparence",
        "Ce que nous mesurons, <em>ce que nous publions</em>.",
        "Une association crédible ne raconte pas seulement ce qu'elle fait : elle montre ce qui change, et accepte d'être vérifiée. Voici notre cadre de suivi et nos documents.",
        "groupe.webp",
        [("Accueil", "index.html"), ("Impact", None)],
    )
    body += f"""
<section class="section section--tight bg-forest">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow eyebrow--light">Repères 2026</p>
        <h2 style="max-width:18ch">Une première année consacrée aux fondations.</h2>
      </div>
    </div>
    {stats_band()}
  </div>
</section>

<section class="section section--tight bg-sand" id="repartition">
  <div class="container split split--top">
    <div class="reveal">
      <p class="eyebrow">Où va l'argent</p>
      <h2>100 € donnés, <em>78 €</em> aux programmes.</h2>
      <p class="lede" style="margin-top:16px">La répartition est votée en Assemblée générale et présentée chaque année avec le rapport d'activité. Elle se lit en trois lignes, sans note de bas de page.</p>
    </div>
    <div class="reveal" style="--d:100ms">
      <div class="repart">
        <div class="repart__row"><span>Programmes</span><span class="repart__bar"><i style="width:78%"></i></span><span class="repart__pct">78 %</span></div>
        <div class="repart__row"><span>Coordination et suivi</span><span class="repart__bar"><i style="width:14%"></i></span><span class="repart__pct">14 %</span></div>
        <div class="repart__row"><span>Frais de structure</span><span class="repart__bar"><i style="width:8%"></i></span><span class="repart__pct">8 %</span></div>
      </div>
      <p class="small muted" style="margin-top:20px">Repères donnés par la direction en novembre 2026 ; le détail figure sur la page <a href="transparence.html" style="text-decoration:underline">Transparence</a>.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="container split split--top">
    <div class="reveal">
      <p class="eyebrow">Notre cadre de suivi</p>
      <h2>Quatre indicateurs, publiés chaque année.</h2>
      <p class="lede" style="margin-top:16px">Le cadre logique de l'association retient un nombre volontairement limité d'indicateurs, simples à collecter et à comprendre. Les valeurs de la première année seront publiées dans le rapport d'activité 2026.</p>
      <blockquote class="pull">« Un rapport trimestriel, une évaluation annuelle participative : la transparence se construit dans le temps, pas dans une page. »</blockquote>
    </div>
    <div class="reveal" style="--d:100ms">{ind}</div>
  </div>
</section>

<section class="section section--tight bg-sand" id="documents">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Documents</p>
        <h2>Ce que vous pouvez consulter.</h2>
      </div>
    </div>
    <div class="doc-list">{rows}</div>
    <p class="small muted" style="margin-top:22px">Les documents marqués « à paraître » seront publiés au fur et à mesure de leur adoption. Une question sur un document ? <a class="link-quiet" href="contact.html">Écrivez-nous</a>.</p>
  </div>
</section>

<section class="section">
  <div class="container split">
    <div class="reveal">
      <p class="eyebrow">Gouvernance</p>
      <h2>Qui décide, et comment.</h2>
      <p class="lede" style="margin-top:16px">L'Assemblée générale est souveraine ; le Conseil d'administration dirige entre ses sessions ; le Bureau exécutif met en œuvre. Une Commission de contrôle vérifie les comptes.</p>
      <p style="margin-top:22px"><a class="link-arrow" href="a-propos.html#gouvernance">Voir l'organisation complète {ARROW}</a></p>
    </div>
    <div class="reveal" style="--d:100ms">
      <div class="org">
        <div class="org__item"><span class="org__tag">Décision</span><h3>Assemblée générale</h3><p>Adopte le programme d'action, le budget, les rapports et les statuts.</p></div>
        <div class="org__item"><span class="org__tag">Direction</span><h3>Conseil d'administration</h3><p>6 à 16 membres élus pour 3 ans, renouvelés par tiers chaque année.</p></div>
        <div class="org__item"><span class="org__tag">Exécution</span><h3>Bureau exécutif</h3><p>Huit fonctions élues en son sein par le Conseil d'administration.</p></div>
        <div class="org__item"><span class="org__tag">Contrôle</span><h3>Commission de contrôle</h3><p>Vérifie les comptes avec le commissaire aux comptes désigné.</p></div>
      </div>
    </div>
  </div>
</section>
""" + cta_band("La transparence se finance aussi.", "Soutenir une association, c'est financer sa capacité à rendre compte — pas seulement ses activités.") + newsletter_block()
    return page("Impact & transparence", "Indicateurs suivis, documents publics et gouvernance de Téranga-G Jeunes Sénégal.", "impact.html", body, active="impact", og="dakar.webp")


# --------------------------------------------------------------------------
# AGIR
# --------------------------------------------------------------------------
def build_agir():
    body = page_hero(
        "Agir",
        "Agir, <em>à la mesure</em> de ce que vous pouvez.",
        "Un don, quelques heures, une compétence ou un partenariat : il n'y a pas de petite contribution. Chaque appui est affecté, tracé et raconté.",
        "mains.webp",
        [("Accueil", "index.html"), ("Agir", None)],
    )
    body += """
<section class="section" id="donner">
  <div class="container split split--top">
    <div class="reveal">
      <p class="eyebrow">Faire un don</p>
      <h2>Un don, un usage clair.</h2>
      <p class="lede" style="margin-top:16px">Les dons financent les programmes validés par l'Assemblée générale : séjours de remobilisation, centre de ressources, actions de santé communautaire.</p>
      <ul class="checklist" style="margin-top:26px">
        <li>Chaque don est affecté à un programme, selon le budget approuvé.</li>
        <li>Un reçu vous est adressé pour tout don, quel qu'en soit le montant.</li>
        <li>Téranga-G Jeunes Sénégal n'est pas habilitée à délivrer un reçu fiscal : <strong>un don n'ouvre pas droit à réduction d'impôt</strong>. Nous le disons pour que vous donniez en connaissance de cause.</li>
        <li>Les comptes sont certifiés chaque année par un auditeur externe.</li>
          <li>Une comptabilité tenue dans <strong>Qintens</strong> et un ERP dédié : chaque dépense passe par un circuit de validation.</li>
      </ul>
      <p class="small" style="margin-top:22px;color:var(--stone)">Parité fixe : 1 € = 655,957 FCFA. Les équivalents en dollars sont indicatifs (1 € ≈ 1,08 $) et varient selon le taux du jour.</p>
      <p class="small muted" style="margin-top:14px">Moyens de paiement prévus : Wave, Orange Money, carte bancaire, virement bancaire (Ecobank).</p>
      <p style="margin-top:14px"><a class="link-arrow" href="transparence.html">Où va l'argent, et qui en répond →</a></p>
    </div>
    <div class="reveal" style="--d:100ms">
      <form data-mailto="gorgui.diallo@teranga-g-jeunes.org" data-sujet="Message depuis le site" class="stack-24" novalidate>
        <div>
          <span class="small" style="font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--stone)">Choisir un montant</span>
          <div class="don-grid" style="margin-top:12px">
            <button type="button" class="don-option" data-amount="5000" aria-pressed="false"><strong>5 000</strong><span>FCFA — un kit scolaire</span><em>7,60 € · 8 $</em></button>
            <button type="button" class="don-option" data-amount="15000" aria-pressed="true"><strong>15 000</strong><span>FCFA — une journée d'activité</span><em>22,90 € · 25 $</em></button>
            <button type="button" class="don-option" data-amount="50000" aria-pressed="false"><strong>50 000</strong><span>FCFA — un accompagnement</span><em>76,20 € · 82 $</em></button>
          </div>
        </div>
        <div class="field">
          <label for="don-montant">Montant (FCFA)</label>
          <input id="don-montant" name="montant" type="text" inputmode="numeric" value="15000">
        </div>
        <div class="field">
          <label for="don-affectation">Affecter mon don à</label>
          <select id="don-affectation" name="affectation">
            <option>Séjours de remobilisation</option>
            <option>Éducation &amp; formation</option>
            <option>Santé communautaire</option>
            <option>Résilience économique des jeunes</option>
            <option>Là où les besoins sont les plus urgents</option>
          </select>
        </div>
        <div class="field">
          <label for="don-email">Votre e-mail</label>
          <input id="don-email" name="email" type="email" placeholder="prenom.nom@exemple.sn" autocomplete="email">
        </div>
        <button class="btn btn--block" type="submit">Nous écrire pour donner ARROWICON</button>
        <p class="form-note">Le paiement en ligne (Wave, Orange Money, carte) sera activé prochainement. En attendant, écrivez-nous : nous vous indiquons comment donner, et un reçu vous est adressé. <a class="link-quiet" href="confidentialite.html">Politique de confidentialité</a>.</p>
        <p class="form-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>

<section class="section section--tight bg-sand" id="benevolat">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Bénévolat</p>
        <h2>Donner du temps, transmettre une compétence.</h2>
        <p class="lede" style="margin-top:14px">Le bénévolat est encadré : une convention, une mission écrite, un référent. Parce qu'un engagement clair protège les jeunes comme les bénévoles.</p>
      </div>
      <a class="btn btn--dark" href="contact.html">Proposer ma candidature ARROWICON</a>
    </div>
    <div class="org">
      <div class="org__item"><span class="org__tag">Éducation</span><h3>Accompagnement scolaire</h3><p>Soutien aux devoirs, ateliers de lecture et d'alphabétisation à Saly et à Mbour.</p></div>
      <div class="org__item"><span class="org__tag">Communication</span><h3>Récit &amp; médias</h3><p>Photo, vidéo, rédaction : raconter le terrain sans exposer les jeunes.</p></div>
      <div class="org__item"><span class="org__tag">Gestion</span><h3>Comptabilité &amp; administration</h3><p>Appui au suivi budgétaire, aux rapprochements et aux dossiers de financement.</p></div>
      <div class="org__item"><span class="org__tag">Terrain</span><h3>Animation &amp; sport</h3><p>Encadrement d'activités sportives, culturelles et de plein air, avec l'équipe éducative.</p></div>
    </div>
  </div>
</section>

<section class="section" id="partenaires">
  <div class="container split split--wide-right">
    <div class="reveal">
      <p class="eyebrow">Partenariats</p>
      <h2>Nous ne travaillons pas seuls.</h2>
    </div>
    <div class="reveal" style="--d:100ms">
      <p class="lede">Les mairies de Mbour et de Saly, les services de jeunesse, les écoles et les centres de santé sont nos premiers partenaires. À leurs côtés, les institutions, les fondations et les entreprises peuvent porter des projets structurants.</p>
      <ul class="checklist" style="margin-top:24px">
        <li><strong>Institutions et collectivités</strong> — conventions de coopération, appels à projets.</li>
        <li><strong>Écoles et centres de santé</strong> — actions communes, dépistage, sensibilisation.</li>
        <li><strong>Fondations et bailleurs</strong> — financement de programmes, suivi et reporting.</li>
      </ul>
      <p style="margin-top:26px"><a class="link-arrow" href="contact.html">Prendre contact ARROWICON</a></p>
    </div>
  </div>
</section>

<section class="section section--tight bg-forest" id="entreprises">
  <div class="container split split--top">
    <div>
      <p class="eyebrow eyebrow--light">Entreprises &amp; fondations</p>
      <h2>Associer votre structure à un projet lisible.</h2>
      <p class="lede lede--light" style="margin-top:16px">Mécénat financier, mécénat de compétences, dons en nature : nous construisons chaque partenariat autour d'un objectif mesurable et d'un rapport d'exécution.</p>
    </div>
    <div class="stack-24">
      <div class="doc" style="border-color:var(--line-dark)"><span class="doc__title" style="color:var(--sand)">Mécénat financier</span><span class="doc__meta" style="color:rgba(243,236,223,.6)">Un programme, un budget, un rapport</span><span class="doc__status" style="border-color:var(--line-dark);color:var(--sand)">Sur mesure</span></div>
      <div class="doc" style="border-color:var(--line-dark)"><span class="doc__title" style="color:var(--sand)">Mécénat de compétences</span><span class="doc__meta" style="color:rgba(243,236,223,.6)">Formation, gestion, communication</span><span class="doc__status" style="border-color:var(--line-dark);color:var(--sand)">Sur mesure</span></div>
      <div class="doc" style="border-color:var(--line-dark)"><span class="doc__title" style="color:var(--sand)">Dons en nature</span><span class="doc__meta" style="color:rgba(243,236,223,.6)">Matériel scolaire, informatique, sportif</span><span class="doc__status" style="border-color:var(--line-dark);color:var(--sand)">Sur mesure</span></div>
    </div>
  </div>
</section>
""" + cta_band("Une question avant d'agir ?", "Écrivez-nous : nous répondons sous 72 heures ouvrées, et nous vous orientons vers le bon interlocuteur.") + newsletter_block()
    body = body.replace("ARROWICON", ARROW)
    return page("Agir", "Faire un don, devenir bénévole ou partenaire de Téranga-G Jeunes Sénégal.", "agir.html", body, active="agir", og="mains.webp")


# --------------------------------------------------------------------------
# L'ASSOCIATION
# --------------------------------------------------------------------------
def build_apropos():
    organs = [
        ("Assemblée générale", "Organe souverain", "Réunit tous les membres adhérents. Élit le Conseil d'administration et la Commission de contrôle, adopte le programme d'action, le budget et les rapports."),
        ("Conseil d'administration", "Direction", "6 à 16 membres élus pour trois ans, renouvelables par tiers chaque année. Dirige l'association entre les sessions de l'AG."),
        ("Bureau exécutif", "Exécution", "Élu par le CA en son sein : Président, Vice-président, Secrétaire général et adjoint, Trésorier général et adjoint, secrétariats aux affaires sociales et aux relations extérieures."),
        ("Commission de contrôle", "Contrôle", "Vérifie les comptes avec le commissaire aux comptes désigné par le CA ; mission validée par l'AG."),
        ("Conseil consultatif restreint", "Conseil", "Sept membres au maximum, désignés pour leur expérience : recommandations, regard critique, rayonnement."),
        ("Comités techniques", "Travail", "Éducation, santé, citoyenneté, finances, communication : des groupes de travail thématiques."),
    ]
    org_html = "".join(
        f'<div class="org__item"><span class="org__tag">{tag}</span><h3>{name}</h3><p>{txt}</p></div>'
        for name, tag, txt in organs)

    body = page_hero(
        "L'association",
        "Une association sénégalaise, deux rives, une même promesse.",
        "Téranga-G Jeunes Sénégal est née à Dakar le 12 juin 2025. Elle est la branche sénégalaise de Téranga-G Jeunes, installée à Lyon : deux associations, un seul projet éducatif et thérapeutique.",
        "groupe.webp",
        [("Accueil", "index.html"), ("L'association", None)],
    )
    body += f"""
<section class="section section--tight">
  <div class="container">
    <div class="org">
      <div class="org__item"><span class="org__tag">12 juin 2025</span><h3>Création à Dakar</h3><p>Les statuts sont adoptés en Assemblée générale constitutive, conformément au code des Obligations civiles et commerciales du Sénégal.</p></div>
      <div class="org__item"><span class="org__tag">2025 – 2026</span><h3>Reconnaissance &amp; installation</h3><p>Formalités légales, ouverture des comptes, installation du siège à Sud Foire et de l'antenne opérationnelle à Mbour.</p></div>
      <div class="org__item"><span class="org__tag">2026</span><h3>Première année d'action</h3><p>Lancement des programmes, recrutement de l'équipe, premiers séjours de remobilisation à Saly.</p></div>
      <div class="org__item"><span class="org__tag">Ensuite</span><h3>Montée en puissance</h3><p>Élargissement des programmes, professionnalisation et nouveaux sites à l'étude.</p></div>
    </div>
  </div>
</section>

<section class="section" id="vision">
  <div class="container split split--wide-right">
    <div class="reveal">
      <p class="eyebrow">Vision &amp; mission</p>
      <h2>Une société inclusive, où chaque jeune devient acteur de son avenir.</h2>
    </div>
    <div class="reveal" style="--d:100ms">
      <p class="lede">Notre vision : contribuer à la construction d'une société inclusive où chaque enfant, adolescent et jeune — y compris ceux en situation de multiples vulnérabilités — peut apprendre, s'exprimer, être protégé, soigné, accompagné, écouté.</p>
      <p style="margin-top:20px"><strong>Notre mission :</strong> agir pour que chaque jeune, quel que soit son parcours ou sa condition, ait accès à l'éducation, à la santé, à la protection, à l'inclusion et à des avenirs, dans un esprit de dignité, de respect et de solidarité.</p>
      <p style="margin-top:20px"><strong>Notre but :</strong> promouvoir, protéger et faire respecter les droits fondamentaux des enfants, des adolescents et des jeunes, avec une attention particulière aux jeunes aux besoins complexes confrontés à des vulnérabilités sociales, économiques, relationnelles et de violences.</p>
      <p class="small muted" style="margin-top:24px">Statuts de l'association, article 6 — adoptés le 12 juin 2025.</p>
    </div>
  </div>
</section>

<section class="section section--tight bg-sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Valeurs</p>
        <h2>Cinq mots qui engagent.</h2>
      </div>
    </div>
    <div class="org">
      <div class="org__item"><span class="org__tag">01</span><h3>Fraternité</h3><p>La Téranga : accueillir l'autre comme un proche, sans condition.</p></div>
      <div class="org__item"><span class="org__tag">02</span><h3>Humanisme</h3><p>La dignité de chaque personne comme point de départ et comme fin.</p></div>
      <div class="org__item"><span class="org__tag">03</span><h3>Solidarité</h3><p>Faire ensemble ce qu'aucun ne peut faire seul, entre les deux rives.</p></div>
      <div class="org__item"><span class="org__tag">04</span><h3>Respect</h3><p>Des cadres clairs, des paroles tenues, une écoute réelle.</p></div>
      <div class="org__item"><span class="org__tag">05</span><h3>Non-discrimination</h3><p>Ni le sexe, ni la race, ni la religion, ni l'origine ne conditionnent l'accueil.</p></div>
      <div class="org__item"><span class="org__tag">+</span><h3>Laïcité &amp; neutralité</h3><p>Association apolitique, laïque, indépendante de tout engagement syndical, religieux ou ethnique.</p></div>
    </div>
  </div>
</section>

<section class="section" id="gouvernance">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Gouvernance</p>
        <h2>Des organes définis, des rôles écrits.</h2>
        <p class="lede" style="margin-top:14px">La gouvernance de l'association est conçue pour éviter les chevauchements de responsabilités : chaque instance a un mandat, un calendrier et des décisions tracées.</p>
      </div>
    </div>
    <div class="org">{org_html}</div>
  </div>
</section>


<section class="section section--tight" id="equipe">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">L'équipe</p>
        <h2>Le bureau exécutif.</h2>
        <p class="lede" style="margin-top:14px">Élu par le Conseil d'administration pour trois ans, le Bureau exécutif met en œuvre les programmes et rend compte à l'Assemblée générale.</p>
      </div>
    </div>
    <div class="team">
      <article class="team__card">
        <span class="team__mono"><img src="assets/img/equipe/gorgui-diallo.jpg" alt="Gorgui S. Diallo" loading="lazy"></span>
        <h3>Gorgui S. Diallo</h3>
        <p class="team__role">Président</p>
        <p>Représente l'association, préside le Bureau exécutif et le Conseil d'administration, et porte la relation avec les partenaires et les bailleurs.</p>
      </article>
      <article class="team__card">
        <span class="team__mono"><img src="assets/img/equipe/papa-alassane-ndiaye.jpg" alt="Papa Alassane Ndiaye" loading="lazy"></span>
        <h3>Papa Alassane Ndiaye</h3>
        <p class="team__role">Secrétaire général</p>
        <p>Tient les registres et les procès-verbaux des instances, prépare les convocations et les délibérations soumises à l'Assemblée générale.</p>
      </article>
      <article class="team__card">
        <span class="team__mono"><img src="assets/img/equipe/latgrang-ndiaye.jpg" alt="Latgrang Ndiaye" loading="lazy"></span>
        <h3>Latgrang Ndiaye</h3>
        <p class="team__role">Trésorier</p>
        <p>Tient les comptes, prépare le budget et le rapport financier présentés à l'Assemblée générale, avec la Commission de contrôle.</p>
      </article>
      <article class="team__card">
        <span class="team__mono"><img src="assets/img/equipe/ousseynou-ndiaye.jpg" alt="Ousseynou Ndiaye" loading="lazy"></span>
        <h3>Ousseynou Ndiaye</h3>
        <p class="team__role">Directeur de l'association</p>
        <p>Dirige l'équipe opérationnelle du site de Mbour-Saly : il coordonne les pôles éducatif, logistique et administratif, suit les programmes au quotidien et en rend compte au Bureau exécutif ainsi qu'au financier du projet. Il organise les actions entre Téranga-G Jeunes France et Téranga-G Jeunes Sénégal et assure la continuité de la prise en charge des jeunes envoyés en séjour de remobilisation.</p>
      </article>
    </div>
    <p class="small muted" style="margin-top:34px">Le Bureau exécutif compte huit fonctions statutaires. Quatre sont présentées ici ; les autres — vice-présidence, secrétariat général adjoint, trésorerie adjointe, secrétariats aux affaires sociales et aux relations extérieures — sont pourvues par le Conseil d'administration.</p>
  </div>
</section>

<section class="section section--tight bg-forest" id="deux-rives">
  <div class="container split">
    <div class="reveal">
      <p class="eyebrow eyebrow--light">France – Sénégal</p>
      <h2>Deux associations, un même projet.</h2>
      <p class="lede lede--light" style="margin-top:16px">Téranga-G Jeunes (Lyon) et Téranga-G Jeunes Sénégal (Dakar) partagent les mêmes valeurs, les mêmes méthodes et les mêmes objectifs. Une convention cadre et un comité de pilotage mixte organisent le suivi conjoint des projets.</p>
      <ul class="checklist" style="margin-top:24px">
        <li>Une convention cadre et des conventions spécifiques par projet.</li>
        <li>Un comité de pilotage mixte pour le suivi et la recherche de financements.</li>
        <li>Un calendrier de réunions bilatérales et un protocole de communication.</li>
        <li>Une co-validation des budgets pour les projets conjoints.</li>
      </ul>
    </div>
    <div class="reveal" style="--d:100ms">
      <figure class="media media--43">
        <img src="assets/img/formation.webp" alt="Des membres d'une équipe travaillant ensemble autour d'une table" width="1200" height="900" loading="lazy" decoding="async">
        <figcaption class="media__caption">Coopération horizontale : partager les expériences, pas seulement les moyens.</figcaption>
      </figure>
    </div>
  </div>
</section>
""" + cta_band("Envie de rejoindre l'aventure ?", "Bénévoles, partenaires, financeurs : l'association grandit avec ceux qui partagent sa conviction.") + newsletter_block()
    return page("L'association", "Histoire, vision, valeurs et gouvernance de Téranga-G Jeunes Sénégal.", "a-propos.html", body, active="association", og="groupe.webp")


# --------------------------------------------------------------------------
# JOURNAL
# --------------------------------------------------------------------------
def build_journal():
    body = page_hero(
        "Journal",
        "La vie de l'association.",
        "Décisions de gouvernance, avancées des programmes, rendez-vous : nous documentons ce que nous faisons, y compris ce qui ne marche pas.",
        "bibliotheque.webp",
        [("Accueil", "index.html"), ("Journal", None)],
    )
    body += f"""
<section class="section">
  <div class="container">
    <div class="posts">{journal_cards(3)}</div>
  </div>
</section>

<section class="section section--tight bg-sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">À venir</p>
        <h2>Les prochains rendez-vous.</h2>
      </div>
    </div>
    <div class="doc-list">
      <div class="doc"><span class="doc__title">Assemblée générale ordinaire</span><span class="doc__meta">Dakar · 2027</span><span class="doc__status doc__status--soon">Date à venir</span></div>
      <div class="doc"><span class="doc__title">Forum annuel des partenaires Téranga-G</span><span class="doc__meta">Mbour · 2027</span><span class="doc__status doc__status--soon">Date à venir</span></div>
      <div class="doc"><span class="doc__title">Semaine de la Téranga</span><span class="doc__meta">Saly · 2027</span><span class="doc__status doc__status--soon">Date à venir</span></div>
    </div>
  </div>
</section>
""" + newsletter_block()
    return page("Journal", "Actualités et rendez-vous de Téranga-G Jeunes Sénégal.", "journal.html", body, active="journal", og="bibliotheque.webp")


# --------------------------------------------------------------------------
# CONTACT
# --------------------------------------------------------------------------
def build_contact():
    body = page_hero(
        "Contact",
        "Parlons de ce que nous pouvons faire ensemble.",
        "Une question, un projet, une situation à signaler ? Écrivez-nous. Nous répondons sous 72 heures ouvrées.",
        "",
        [("Accueil", "index.html"), ("Contact", None)],
    )
    body += """
<section class="section">
  <div class="container contact-grid">
    <div>
      <div class="contact-block">
        <h3>Siège — Dakar</h3>
        <p>Résidence Amina, SIPRES II Prolongé<br>Sud Foire, Dakar — Sénégal</p>
      </div>
      <div class="contact-block">
        <h3>Antenne opérationnelle — Mbour</h3>
        <p>Coordination des programmes et des équipes de terrain.</p>
      </div>
      <div class="contact-block">
        <h3>Maison de remobilisation — Saly</h3>
        <p>Accueil des séjours et centre de ressources éducatives.</p>
      </div>
      <div class="contact-block">
        <h3>Écrire</h3>
        <p><a href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a>
        <br><span class="small muted">Gorgui S. Diallo, Président</span></p>
        <p><a href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a>
        <br><span class="small muted">Ousseynou Ndiaye, Directeur de l'association</span></p>
        <p class="small muted" style="margin-top:10px">Pour les partenariats, précisez « Partenariat » en objet.</p>
      </div>
      <div class="contact-block">
        <h3>Téléphone</h3>
        <p><a href="tel:+221338017175">+221 33 801 7175</a> <span class="small muted">(ligne principale)</span></p>
      </div>
    </div>
    <div>
      <form data-mailto="gorgui.diallo@teranga-g-jeunes.org" data-sujet="Message depuis le site" class="stack-24" novalidate>
        <div class="field">
          <label for="c-nom">Nom et prénom</label>
          <input id="c-nom" name="nom" type="text" autocomplete="name" required>
        </div>
        <div class="field">
          <label for="c-email">E-mail</label>
          <input id="c-email" name="email" type="email" autocomplete="email" required>
        </div>
        <div class="field">
          <label for="c-sujet">Objet</label>
          <select id="c-sujet" name="sujet">
            <option>Faire un don</option>
            <option>Devenir bénévole</option>
            <option>Partenariat institutionnel</option>
            <option>Entreprise / fondation</option>
            <option>Presse</option>
            <option>Autre</option>
          </select>
        </div>
        <div class="field">
          <label for="c-message">Message</label>
          <textarea id="c-message" name="message"></textarea>
        </div>
        <button class="btn btn--block" type="submit">Envoyer le message ARROWICON</button>
        <p class="form-note">Le formulaire ouvre votre logiciel de messagerie : le message part depuis votre boîte, sans passer par un service tiers. Vos coordonnées servent uniquement à vous répondre — <a class="link-quiet" href="confidentialite.html">politique de confidentialité</a>.</p>
        <p class="form-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>

<section class="section section--tight" id="programmes-contact">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Contacts</p>
        <h2>Joindre le programme qui vous concerne.</h2>
        <p class="lede" style="margin-top:14px">Chaque programme dispose de sa propre boîte aux lettres. La ligne téléphonique est commune : demandez le programme souhaité.</p>
      </div>
    </div>
    <div class="contacts">
        <a href="mailto:sejours@teranga-g-jeunes.org">
          <strong>Séjours de remobilisation</strong>
          <span>sejours@teranga-g-jeunes.org</span>
          <span>+221 33 801 7175</span>
        </a>
        <a href="mailto:education@teranga-g-jeunes.org">
          <strong>Éducation, formation & sport</strong>
          <span>education@teranga-g-jeunes.org</span>
          <span>+221 33 801 7175</span>
        </a>
        <a href="mailto:prevention@teranga-g-jeunes.org">
          <strong>Prévention & bienveillance</strong>
          <span>prevention@teranga-g-jeunes.org</span>
          <span>+221 33 801 7175</span>
        </a>
        <a href="mailto:sante@teranga-g-jeunes.org">
          <strong>Santé communautaire</strong>
          <span>sante@teranga-g-jeunes.org</span>
          <span>+221 33 801 7175</span>
        </a>
        <a href="mailto:citoyennete@teranga-g-jeunes.org">
          <strong>Citoyenneté & engagement</strong>
          <span>citoyennete@teranga-g-jeunes.org</span>
          <span>+221 33 801 7175</span>
        </a>
        <a href="mailto:alterite@teranga-g-jeunes.org">
          <strong>Altérité & interculturalité</strong>
          <span>alterite@teranga-g-jeunes.org</span>
          <span>+221 33 801 7175</span>
        </a>
    </div>
  </div>
</section>

<section class="section section--tight bg-sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Accès</p>
        <h2>Venir nous voir.</h2>
      </div>
    </div>
    <div class="org">
      <div class="org__item"><span class="org__tag">Dakar</span><h3>Siège</h3><p>Sud Foire, à proximité de SIPRES II. Sur rendez-vous, du lundi au vendredi.</p></div>
      <div class="org__item"><span class="org__tag">Mbour</span><h3>Antenne</h3><p>Coordination des programmes. Visites organisées avec l'équipe de direction.</p></div>
      <div class="org__item"><span class="org__tag">Saly</span><h3>Maison de remobilisation</h3><p>Accueil des séjours. Les visites sont encadrées pour protéger les jeunes accueillis.</p></div>
      <div class="org__item"><span class="org__tag">Horaires</span><h3>Nous joindre</h3><p>Du lundi au vendredi, 9 h – 17 h (GMT). Réponse sous 72 heures ouvrées.</p></div>
    </div>
  </div>
</section>
""" + cta_band("Vous préférez agir tout de suite ?", "Le don en ligne arrive bientôt. En attendant, écrivez-nous : nous vous répondons personnellement.") 
    body = body.replace("ARROWICON", ARROW)
    return page("Contact", "Coordonnées et formulaire de contact de Téranga-G Jeunes Sénégal.", "contact.html", body, active="", og="saly.webp")


# --------------------------------------------------------------------------
# PAGE 404
# --------------------------------------------------------------------------
def build_404():
    body = """
<section class="page-hero" style="min-height:60vh">
  <div class="container page-hero__inner">
    <p class="eyebrow eyebrow--light">Erreur 404</p>
    <h1>Cette page n'existe pas — mais le chemin, lui, existe.</h1>
    <p class="lede lede--light">Le lien est peut-être ancien, ou l'adresse comporte une faute de frappe. Voici par où reprendre.</p>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="org">
      <a class="org__item" href="index.html"><span class="org__tag">01</span><h3>Accueil</h3><p>La mission, les programmes et les trois sites de l'association.</p></a>
      <a class="org__item" href="programmes.html"><span class="org__tag">02</span><h3>Programmes</h3><p>Les sept axes d'intervention, dont les séjours de remobilisation.</p></a>
      <a class="org__item" href="agir.html"><span class="org__tag">03</span><h3>Agir</h3><p>Donner, devenir bénévole ou partenaire.</p></a>
      <a class="org__item" href="contact.html"><span class="org__tag">04</span><h3>Contact</h3><p>Écrire à l'équipe, à Dakar ou à Mbour.</p></a>
    </div>
  </div>
</section>
"""
    return page("Page introuvable", "La page demandée n'existe pas.", "404.html", body,
                active="", noindex=True)



# --------------------------------------------------------------------------
# MENTIONS LÉGALES
# --------------------------------------------------------------------------
def build_accessibilite():
    body = page_hero(
        "Informations & confiance",
        "Lisible, utilisable, <em>pour toutes et tous</em>.",
        "Ce que le site met à votre disposition pour lire et naviguer confortablement — et ce qu'il reste à faire avant un audit formel.",
        "",
        [("Accueil", "index.html"), ("Accessibilité", None)],
    )
    body += """
<section class="section">
  <div class="container container--narrow">
    <p class="eyebrow">01 — Accessibilité</p>
    <p class="lede">Ce site a été conçu pour être lu et utilisé confortablement. Il propose une navigation au clavier, des libellés explicites, un lien d'évitement vers le contenu, des textes alternatifs et des contrastes soignés. Les animations sont discrètes et respectent la préférence système de réduction du mouvement.</p>
    <p style="margin-top:18px">Vous pouvez adapter l'affichage à tout moment avec les préférences de lecture : texte agrandi, contraste renforcé, animations réduites. Vos choix sont mémorisés sur cet appareil, sans compte.</p>
    <p class="access__actions"><button class="btn btn--dark" type="button" data-a11y-open><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M4 7h6M14 7h6M4 12h11M19 12h1M4 17h3M11 17h9"/><circle cx="12" cy="7" r="2"/><circle cx="17" cy="12" r="2"/><circle cx="9" cy="17" r="2"/></svg>Ouvrir les préférences de lecture</button></p>
    <h2>Nos limites, tout de suite.</h2>
    <p style="margin-top:14px">Ce site n'a pas encore fait l'objet d'un audit formel WCAG 2.2 niveau AA ni d'une recette avec des personnes en situation de handicap. C'est une étape indispensable avant sa mise en ligne définitive. Un plan de correction accessible doit être publié, avec une date et une personne de contact.</p>
    <p class="access__encart"><strong>À faire avant publication :</strong> audit d'accessibilité RGAA / WCAG, tests au lecteur d'écran, vérification du contraste de toutes les combinaisons de couleurs et publication d'une déclaration d'accessibilité.</p>
    <p style="margin-top:26px">Un obstacle rencontré ? Écrivez-nous à <a href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a> en précisant la page et l'appareil utilisé.</p>
  </div>
</section>"""
    return page("Accessibilité", "Navigation au clavier, textes alternatifs, préférences de lecture : la dimension d'accessibilité du site et les limites assumées.", "accessibilite.html", body)


def build_mentions():
    body = page_hero(
        "Informations légales",
        "Mentions légales.",
        "Éditeur, hébergement, propriété intellectuelle et droit applicable.",
        "",
        [("Accueil", "index.html"), ("Mentions légales", None)],
    )
    body += """
<section class="section">
  <div class="container container--narrow">
    <div class="legal">
      <p class="legal__meta">Dernière mise à jour : 26 novembre 2026.</p>
      <hr>

      <h2 id="editeur">1. Éditeur du site</h2>
      <p>Le site <strong>teranga-g-jeunes.org</strong> est édité par :</p>
      <ul>
        <li><strong>Association Téranga-G Jeunes Sénégal</strong> (TGJ Sénégal)</li>
        <li>Association à but non lucratif régie par le Code des obligations civiles et commerciales de la République du Sénégal</li>
        <li>Créée le 12 juin 2025 — durée illimitée</li>
        <li>Siège social : Résidence Amina, SIPRES II Prolongé, Sud Foire — Dakar, Sénégal</li>
        <li>Récépissé de déclaration : n° <strong>022593</strong>, délivré le 24 juillet 2025</li>
        <li>NINEA : <strong>12664224</strong></li>
        <li>Courriel : <a class="link-quiet" href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a></li>
        <li>Téléphone : <a class="link-quiet" href="tel:+221338017175">+221 33 801 7175</a></li>
      </ul>
      <p><strong>Directeur de la publication :</strong> M. Gorgui S. Diallo, Président du Bureau exécutif.</p>
      <p>L'association est la branche sénégalaise de Téranga-G Jeunes, installée à Lyon (France).
        Les deux structures partagent un même projet éducatif et thérapeutique, mais constituent
        deux personnes morales distinctes : le présent site relève de la seule association
        sénégalaise.</p>

      <h2 id="hebergement">2. Hébergement</h2>
      <p>Le site est hébergé par :</p>
      <ul>
        <li>Raison sociale : <span class="fill">à compléter</span></li>
        <li>Adresse : <span class="fill">à compléter</span></li>
        <li>Téléphone / contact : <span class="fill">à compléter</span></li>
      </ul>
      <p class="legal__meta">Cette rubrique sera renseignée dès la mise en ligne effective.</p>

      <h2 id="objet">3. Objet du site</h2>
      <p>Le site présente l'objet, les programmes et les activités de l'association, ainsi que les
        modalités pour la soutenir. Il ne constitue ni une offre commerciale, ni un service de
        conseil, ni une promesse de résultat.</p>
      <p>Les informations publiées sont fournies à titre indicatif et peuvent évoluer. Les
        documents officiels (statuts, rapports, comptes) font foi dans leur version signée,
        consultable dans la rubrique <a class="link-quiet" href="impact.html#documents">Documents</a>.</p>

      <h2 id="propriete">4. Propriété intellectuelle</h2>
      <p>Sont la propriété de l'association : le nom et le logo « TERANGA-G JEUNES — SÉNÉGAL »,
        la charte graphique, les textes rédigés pour ce site et son arborescence.</p>
      <p>Les photographies utilisées sont, à la date de publication, des <strong>images
        d'illustration sous licence libre</strong> (Unsplash, Wikimedia Commons). Elles ne
        représentent pas les jeunes accueillis par l'association. Leurs sources et licences sont
        détaillées à la rubrique <a class="link-quiet" href="#credits">Crédits</a>.</p>
      <p>Toute reproduction ou représentation, totale ou partielle, sans autorisation écrite est
        interdite, à l'exception des citations courtes accompagnées d'un lien vers la source.</p>

      <h2 id="liens">5. Liens hypertextes</h2>
      <p>Le site peut renvoyer vers des sites tiers (partenaires, bailleurs, services de paiement).
        L'association n'exerce aucun contrôle sur leur contenu et décline toute responsabilité à
        leur égard.</p>

      <h2 id="donnees">6. Données personnelles</h2>
      <p>Le traitement des données est décrit dans la
        <a class="link-quiet" href="confidentialite.html">politique de confidentialité</a>.</p>

      <h2 id="responsabilite">7. Responsabilité</h2>
      <p>L'association s'efforce d'assurer l'exactitude des informations diffusées et la
        disponibilité du site, sans pouvoir garantir l'absence d'erreur ou d'interruption. Elle ne
        saurait être tenue responsable d'un dommage résultant de l'utilisation du site ou de
        l'impossibilité d'y accéder.</p>

      <h2 id="droit">8. Droit applicable</h2>
      <p>Le présent site est soumis au <strong>droit sénégalais</strong>. Tout litige relatif à son
        utilisation relève des juridictions compétentes de Dakar, sous réserve des règles
        impératives protégeant les consommateurs ou les personnes résidant dans l'Union européenne.</p>

      <h2 id="credits">9. Crédits</h2>
      <ul>
        <li><strong>Photographies d'illustration :</strong> Unsplash (licence Unsplash) et Wikimedia Commons (CC0, CC BY 2.0, CC BY-SA 4.0) — auteurs et pages sources détaillés dans le fichier <em>CREDITS.md</em> livré avec le projet.</li>
        <li><strong>Polices :</strong> Sora (Jonathan Barnbrook et Julián Moncada) et DM Sans (Colophon Foundry), sous licence SIL Open Font License 1.1, auto-hébergées.</li>
        <li><strong>Fond de carte :</strong> Natural Earth, domaine public.</li>
        <li><strong>Développement :</strong> site statique sans bibliothèque tierce, réalisé pour l'association en novembre 2026.</li>
      </ul>

      <h2 id="contact">10. Nous écrire</h2>
      <p>Pour toute question relative au site, à un contenu publié ou à l'exercice de vos droits :
        <a class="link-quiet" href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a>.</p>
    </div>
  </div>
</section>
"""
    return page("Mentions légales", "Éditeur, hébergement, propriété intellectuelle et droit applicable du site Téranga-G Jeunes Sénégal.", "mentions-legales.html", body, active="")


# --------------------------------------------------------------------------
# POLITIQUE DE CONFIDENTIALITÉ
# --------------------------------------------------------------------------
def build_confidentialite():
    body = page_hero(
        "Vos données",
        "Politique de confidentialité.",
        "Quelles données le site traite, pourquoi, combien de temps, et comment exercer vos droits.",
        "",
        [("Accueil", "index.html"), ("Confidentialité", None)],
    )
    body += """
<section class="section">
  <div class="container container--narrow">
    <div class="legal">
      <p class="legal__meta">Dernière mise à jour : 26 novembre 2026.</p>

      <div class="legal__toc">
        <p>Sommaire</p>
        <ol>
          <li><a href="#responsable">Qui est responsable</a></li>
          <li><a href="#donnees">Quelles données sont traitées</a></li>
          <li><a href="#finalites">Pourquoi et sur quelle base</a></li>
          <li><a href="#duree">Combien de temps</a></li>
          <li><a href="#destinataires">Qui y a accès</a></li>
          <li><a href="#cookies">Cookies et traceurs</a></li>
          <li><a href="#droits">Vos droits</a></li>
          <li><a href="#securite">Sécurité</a></li>
          <li><a href="#mineurs">Enfants et jeunes</a></li>
          <li><a href="#modifications">Modifications</a></li>
        </ol>
      </div>

      <p><strong>L'essentiel :</strong> ce site ne dépose aucun cookie, n'utilise aucun outil de
        mesure d'audience et n'enregistre rien sur un serveur. Les formulaires ouvrent simplement
        votre logiciel de messagerie : le message part de votre propre boîte, vers celle de
        l'association.</p>

      <h2 id="responsable">1. Qui est responsable</h2>
      <p>Le responsable du traitement est :</p>
      <ul>
        <li><strong>Association Téranga-G Jeunes Sénégal</strong></li>
        <li>Résidence Amina, SIPRES II Prolongé, Sud Foire — Dakar, Sénégal</li>
        <li><a class="link-quiet" href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a></li>
      </ul>
      <p>Les données reçues sont traitées au Sénégal, dans le cadre de la
        <strong>loi n° 2008-12 du 25 janvier 2008</strong> sur la protection des données à
        caractère personnel. Lorsque des personnes résidant dans l'Union européenne nous
        contactent, nous appliquons également les principes du <strong>RGPD</strong>.</p>

      <h2 id="donnees">2. Quelles données sont traitées</h2>
      <p>Le site ne comporte ni compte utilisateur, ni espace membre, ni base de données. Trois
        situations seulement produisent des données :</p>
      <h3>Formulaire de contact</h3>
      <ul>
        <li>Nom et prénom, adresse e-mail, objet, message — les seules informations que vous saisissez.</li>
        <li>Ces champs ne sont transmis à aucun serveur : votre logiciel de messagerie s'ouvre avec le message prérempli, et c'est vous qui l'envoyez.</li>
      </ul>
      <h3>Lettre d'information</h3>
      <ul>
        <li>Adresse e-mail, pour recevoir deux lettres par an.</li>
        <li>L'inscription se fait directement sur le site. Les adresses sont conservées chez <strong>Brevo</strong>
          (Sendinblue SAS, 7 rue de Madrid, 75008 Paris, France), notre prestataire d'envoi, qui agit comme
          sous-traitant et n'utilise pas ces données pour son compte.</li>
        <li>Une confirmation par e-mail (double opt-in) garantit que l'inscription vient bien du titulaire de l'adresse.</li>
        <li>Chaque lettre contient un lien de désinscription. La suppression est immédiate et définitive.</li>
        <li>Les données ne sont ni revendues, ni cédées, ni utilisées à d'autres fins.</li>
      </ul>
      <h3>Intention de don</h3>
      <ul>
        <li>Montant envisagé, affectation souhaitée, adresse e-mail.</li>
        <li>Aucun paiement n'est effectué sur le site : les modalités vous sont communiquées par échange direct.</li>
      </ul>
      <h3>Ce que le site ne fait pas</h3>
      <ul>
        <li>Aucun cookie, aucun traceur publicitaire, aucune mesure d'audience.</li>
        <li>Aucune création de profil, aucun profilage, aucune décision automatisée.</li>
        <li>Aucune collecte de données de santé, d'origine, de religion ou d'opinion.</li>
      </ul>
      <p class="legal__meta">Comme tout hébergement web, le prestataire technique conserve des
        journaux de connexion (adresse IP, date, page demandée) pour la sécurité et le diagnostic,
        pendant une durée limitée. Ces journaux ne sont pas exploités à des fins de mesure
        d'audience.</p>

      <h2 id="finalites">3. Pourquoi et sur quelle base</h2>
      <ul>
        <li><strong>Répondre à votre message</strong> — base : votre demande, et l'intérêt légitime de l'association à y répondre.</li>
        <li><strong>Envoyer la lettre d'information</strong> — base : votre consentement, retirable à tout moment.</li>
        <li><strong>Organiser un don</strong> — base : l'exécution de votre démarche et nos obligations comptables.</li>
        <li><strong>Tenir nos comptes et justifier nos financements</strong> — base : nos obligations légales.</li>
      </ul>
      <p>Vos données ne sont jamais vendues, louées ou cédées à des fins commerciales.</p>

      <h2 id="duree">4. Combien de temps</h2>
      <ul>
        <li><strong>Messages de contact :</strong> 3 ans après le dernier échange, puis suppression.</li>
        <li><strong>Lettre d'information :</strong> jusqu'à votre désinscription.</li>
        <li><strong>Dons :</strong> la durée légale de conservation des pièces comptables applicable au Sénégal.</li>
      </ul>

      <h2 id="destinataires">5. Qui y a accès</h2>
      <ul>
        <li>Les membres du Bureau exécutif et la trésorerie, dans la limite de ce qui est nécessaire.</li>
        <li>Le prestataire d'hébergement et le fournisseur de messagerie, pour des raisons techniques.</li>
        <li>Aucun autre destinataire. Aucun transfert à des fins commerciales.</li>
      </ul>
      <p>Si la messagerie ou l'hébergement sont situés hors du Sénégal, le transfert se limite aux
        messages que vous nous adressez et s'effectue avec des garanties contractuelles adaptées.</p>

      <h2 id="cookies">6. Cookies et traceurs</h2>
      <p>Ce site ne dépose <strong>aucun cookie</strong> et n'utilise aucun outil de mesure
        d'audience. C'est pourquoi vous ne voyez pas de bandeau de consentement : il n'y aurait
        rien à consentir.</p>
      <p>Les polices de caractères, les styles et les images sont servis depuis le site lui-même :
        aucune requête n'est adressée à un service tiers pendant votre visite.</p>

      <h2 id="droits">7. Vos droits</h2>
      <p>Vous disposez, sur les données vous concernant, des droits suivants :</p>
      <ul>
        <li>accéder à vos données et en obtenir une copie ;</li>
        <li>les faire rectifier si elles sont inexactes ;</li>
        <li>les faire effacer ;</li>
        <li>limiter ou vous opposer à leur traitement ;</li>
        <li>retirer votre consentement à la lettre d'information, à tout moment ;</li>
        <li>demander la portabilité des données que vous nous avez transmises.</li>
      </ul>
      <p>Pour exercer ces droits, écrivez à
        <a class="link-quiet" href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a>
        en précisant votre demande. Nous répondons dans un délai de 30 jours. Une pièce
        d'identité peut être demandée en cas de doute raisonnable sur votre identité.</p>
      <p>Si vous estimez que vos droits ne sont pas respectés, vous pouvez saisir la
        <strong>Commission de protection des données personnelles (CDP)</strong> du Sénégal. Les
        personnes résidant dans l'Union européenne peuvent également saisir leur autorité
        nationale, en France la <strong>CNIL</strong>.</p>

      <h2 id="securite">8. Sécurité</h2>
      <ul>
        <li>Le site est servi exclusivement en HTTPS.</li>
        <li>L'accès aux boîtes de messagerie est protégé par mot de passe et limité aux personnes habilitées.</li>
        <li>Les échanges relatifs aux dons sont traités par les personnes en charge des finances, avec double validation.</li>
      </ul>

      <h2 id="mineurs">9. Enfants et jeunes</h2>
      <p>Le site est un site institutionnel : il ne s'adresse pas aux enfants et ne collecte
        aucune donnée les concernant. Les photographies de jeunes accueillis ne sont publiées
        qu'avec l'autorisation écrite des titulaires de l'autorité parentale, et retirées sur
        simple demande.</p>

      <h2 id="modifications">10. Modifications</h2>
      <p>Cette politique peut être mise à jour, notamment lors de l'ouverture du don en ligne ou de
        la mise en place d'un outil de mesure d'audience. La date de dernière mise à jour figure en
        tête de page. En cas de changement substantiel, une information est publiée dans le
        <a class="link-quiet" href="journal.html">journal</a>.</p>

      <hr>
      <p class="legal__meta">Une question sur cette page ?
        <a class="link-quiet" href="contact.html">Écrivez-nous</a> — nous répondons sous 72 heures ouvrées.</p>
    </div>
  </div>
</section>
"""
    return page("Politique de confidentialité", "Données traitées, finalités, durées de conservation, cookies et droits des personnes — Téranga-G Jeunes Sénégal.", "confidentialite.html", body, active="")



# --------------------------------------------------------------------------
# NOTRE ÉQUIPE
# --------------------------------------------------------------------------
BUREAU = [
    ("GD", "Gorgui S. Diallo", "Président",
     "Gestionnaire d'ONG depuis plus de trente ans, ancien directeur pays d'Africare Sénégal, ancien CEO de PanAfricare et directeur exécutif de SCIS. Il préside le Bureau exécutif, représente l'association auprès des institutions et des bailleurs, et veille à la cohérence du projet entre les deux rives.",
     "assets/img/equipe/gorgui-diallo.jpg"),
    ("PA", "Papa Alassane Ndiaye", "Secrétaire général",
     "Professionnel du développement et de l'ingénierie de projets, Papa Alassane Ndiaye possède plus de 16 ans d'expérience dans la conception et l'accompagnement d'initiatives à fort impact économique et social en Afrique. Titulaire d'un diplôme supérieur d'entrepreneur et d'un master en économie appliquée de l'université de Reims Champagne-Ardenne, il met ses compétences au service de l'entrepreneuriat, de l'insertion des jeunes et du développement durable. Au sein de Téranga-G Jeunes Sénégal, il contribue à la coordination institutionnelle et au renforcement de la gouvernance de l'association.", "assets/img/equipe/papa-alassane-ndiaye.jpg"),
    ("LN", "Latgrang Ndiaye", "Trésorier",
     "Gestionnaire chevronné, plus de trente années d'expérience en administration, finances, logistique, sûreté et sécurité. Il a occupé de hautes fonctions : administrateur pays dans des ONG internationales, chef de département administration et logistique, directeur de filiales, responsable QHSE, expert et instructeur en sûreté de l'aviation civile et en sûreté portuaire au sein d'un groupe international de sûreté, et responsable administratif et financier d'entreprises du BTP, de distribution d'hydrocarbures et de l'événementiel.", "assets/img/equipe/latgrang-ndiaye.jpg"),
    ("ON", "Ousseynou Ndiaye", "Directeur de l'association",
     "Dirige l'équipe opérationnelle du site de Mbour-Saly : il coordonne les pôles éducatif, logistique et administratif, suit les programmes au quotidien et en rend compte au Bureau exécutif ainsi qu'au financier du projet. Il organise les actions entre Téranga-G Jeunes France et Téranga-G Jeunes Sénégal et assure la continuité de la prise en charge des jeunes envoyés en séjour de remobilisation.", "assets/img/equipe/ousseynou-ndiaye.jpg"),
]

BLOCS = [
    ("Responsables Finance – Logistique – Économat", "main",
     "Achats, stocks, moyens généraux et organisation matérielle.",
     [("Responsable logistique & finance", "Responsable logistique & finance", 1),
      ("Responsable logistique – économat", "Responsable logistique – économat", 1)]),
    ("Pôle éducatif", "main",
     "Le cœur du métier : l'accompagnement quotidien des jeunes accueillis.",
     [("Coordonnateur des éducateurs", "Coordonnateur des éducateurs", 1),
      ("Coordinateur des projets individuels", "Coordinateur des projets individuels", 1),
      ("Éducateurs", "Éducateur", 14)]),
    ("Chauffeurs", "chip", "",
     [("Chauffeur coordinateur", "Chauffeur coordinateur", 1),
      ("Chauffeur", "Chauffeur", 1)]),
    ("Veilleurs", "chip", "",
     [("Veilleurs", "Veilleur", 3)]),
    ("Secrétariat & Administration", "side",
     "Accueil, dossiers, ressources humaines et comptabilité.",
     [("Assistante administrative et RH", "Assistante administrative et RH", 1),
      ("Comptable", "Comptable", 1)]),
    ("Maîtresses de maison", "side",
     "Le cadre de vie et les repères du quotidien.",
     [("Maîtresses de maison", "Maîtresse de maison", 3)]),
]

PERSONNES_CONNUES = {
    "Éducateur": [
        {"nom": "Assane Seck", "role": "Éducateur",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/assane-seck.jpg"},
        {"nom": "Marietou Ngaide", "role": "Éducatrice",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/marietou-ngaide.jpg"},
        {"nom": "Mintou Fall", "role": "Éducatrice",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/mintou-fall.jpg"},
        {"nom": "Abiboulaye Sene", "role": "Éducateur",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/abiboulaye-sene.jpg"},
        {"nom": "Ndella Thiaw", "role": "Éducatrice",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/ndella-thiaw.jpg"},
        {"nom": "Ndeye Aicha Gueye", "role": "Éducatrice",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/ndeye-aicha-gueye.jpg"},
        {"nom": "Rama Ka", "role": "Éducatrice",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/rama-ka.jpg"},
        {"nom": "Félicien Matar Ndione", "role": "Éducateur",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/felicien-matar-ndione.jpg"},
        {"nom": "Jean Pascal Amariha Tendeng", "role": "Éducateur",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/jean-pascal-tendeng.jpg"},
        {"nom": "Pape Alioune Ndiaye", "role": "Éducateur",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/pape-alioune-ndiaye.jpg"},
        {"nom": "Mouhamadou Moustapha Sonko", "role": "Éducateur",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/mouhamadou-sonko.jpg"},
        {"nom": "Ngagne Ba", "role": "Éducateur",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/ngagne-ba.jpg"},
        {"nom": "Mbaye Diouf", "role": "Éducateur",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/mbaye-diouf.jpg"},
        {"nom": "Amadou Mbaye Diouf", "role": "Éducateur",
         "bio": "Accompagne les jeunes au quotidien au sein du pôle éducatif de Mbour : scolarité, activités et vie de groupe.",
         "photo": "assets/img/equipe/amadou-mbaye-diouf.jpg"},
    ],
    "Maîtresse de maison": [
        {"nom": "Aicha Fall", "role": "Maîtresse de maison",
         "bio": "Veille au cadre de vie de la maison : repas, hygiène, repères du quotidien et sécurité des jeunes accueillis.",
         "photo": "assets/img/equipe/aicha-fall.jpg"},
        {"nom": "Khadidiatou Gueye", "role": "Maîtresse de maison",
         "bio": "Veille au cadre de vie de la maison : repas, hygiène, repères du quotidien et sécurité des jeunes accueillis.",
         "photo": "assets/img/equipe/khadidiatou-gueye.jpg"},
        {"nom": "Awa Coly", "role": "Maîtresse de maison",
         "bio": "Veille au cadre de vie de la maison : repas, hygiène, repères du quotidien et sécurité des jeunes accueillis.",
         "photo": "assets/img/equipe/awa-coly.jpg"},
    ],
    "Coordonnateur des éducateurs": [{
        "nom": "Famara Diatta",
        "role": "Coordonnateur des éducateurs",
        "bio": "Coordonne l'équipe des éducateurs du site de Mbour : organisation des journées, suivi des jeunes et cohérence des accompagnements entre les pôles.",
        "photo": "assets/img/equipe/famara-diatta.jpg",
    }],
    "Assistante administrative et RH": [{
        "nom": "Yacine Sall",
        "role": "Assistante administrative et RH",
        "bio": "Assure l'accueil, le suivi des dossiers et la gestion administrative et humaine de l'association : contrats, suivi des présences, organisation interne et lien avec les familles et les partenaires.",
        "photo": "assets/img/equipe/yacine-sall.jpg",
    }],
    "Coordinateur des projets individuels": [{
        "nom": "Sarafina Diedhiou",
        "role": "Coordinatrice des projets individuels",
        "bio": "Coordination des projets individualisés des jeunes, pour sécuriser les parcours vers l'autonomie. Intervention comme tiers neutre dans les médiations familiales, afin de rétablir le dialogue. Accompagnement global articulant suivi socio-éducatif et résolution des conflits.",
        "photo": "assets/img/equipe/sarafina-diedhiou.jpg",
    }],
    "Responsable logistique & finance": [{
        "nom": "Woula Sanou Ndiaye",
        "role": "Responsable logistique et finance",
        "bio": "Responsable logistique et finance : achats, stocks, moyens généraux et organisation matérielle du site, avec le suivi budgétaire et la justification des dépenses qui en découlent.",
        "photo": "assets/img/equipe/woula-sanou-ndiaye.jpg",
    }],
    "Comptable": [{
        "nom": "Gora Ndiaye",
        "bio": "Comptable professionnel avec plus de 23 années d'expérience, il tient les comptes de l'association, prépare les états financiers et veille au respect des procédures comptables et fiscales.",
        "photo": "assets/img/equipe/gora-ndiaye.jpg",
    }],
    "Veilleur": [
        {"nom": "Dame Diop", "role": "Veilleur",
         "bio": "Assure la surveillance de la maison et des abords, de nuit comme de jour, pour que les jeunes accueillis dorment et vivent en sécurité.",
         "photo": "assets/img/equipe/dame-diop.jpg"},
    ],
    "Chauffeur coordinateur": [
        {"nom": "Aliou Faye", "role": "Chauffeur coordinateur",
         "bio": "Coordonne les déplacements de l'équipe et des jeunes entre Mbour, Saly et Dakar, et veille à l'entretien des véhicules.",
         "photo": "assets/img/equipe/aliou-faye.jpg"},
    ],
    "Chauffeur": [
        {"nom": "Diene Dione", "role": "Chauffeur",
         "bio": "Assure les trajets des jeunes et des équipes entre Mbour, Saly et Dakar. Un poste de confiance, au contact direct des enfants.",
         "photo": "assets/img/equipe/diene-dione.jpg"},
    ],
}

EXPERTS = [
    ("Médecin spécialiste", "Expert national", "Séjours éducatifs"),
    ("Médecin spécialiste", "Experte nationale", "Séjours éducatifs"),
    ("Médecin spécialiste", "Experte internationale — France", "Séjours éducatifs · TÀMBALI"),
]


def build_equipe():
    bureau = "".join(f"""
      <article class="bio">
        <span class="team__mono">{f'<img src="{photo}" alt="{nom}" loading="lazy">' if photo else mono}</span>
        <h3>{nom}</h3>
        <p class="team__role">{role}</p>
        <p>{texte}</p>
        <button type="button" class="bio__link" data-fiche-nom="{nom}" data-fiche-role="{role}"
          data-fiche-pole="Bureau exécutif" data-fiche-bio="{texte}" data-fiche-photos="{photo}">Voir la fiche</button>
      </article>""" for mono, nom, role, texte, photo in BUREAU)

    def tuile(titre, intro, postes, style):
        lignes = ""
        visages = []
        for iposte, (pluriel, singulier, n) in enumerate(postes):
            identifiant = f"poste-{titre[:6]}-{iposte}".replace(" ", "-").lower()
            morceaux = []
            medailles = []
            for k in range(1, n + 1):
                connus = PERSONNES_CONNUES.get(singulier, [])
                connu = connus[k - 1] if k - 1 < len(connus) else {}
                nom_c = connu.get("nom", "")
                role_c = connu.get("role", singulier)
                bio_c = connu.get("bio", "")
                photo_c = connu.get("photo", "")
                if photo_c:
                    visuel = f'<img src="{photo_c}" alt="{nom_c}" loading="lazy">'
                    medailles.append(
                        f'<button type="button" class="medaille" data-fiche-nom="{nom_c}" data-fiche-role="{role_c}"'
                        f' data-fiche-pole="{titre}" data-fiche-count="1" data-fiche-bio="{bio_c}"'
                        f' data-fiche-photos="{photo_c}" aria-label="{nom_c}">'
                        f'<img src="{photo_c}" alt="" loading="lazy"></button>')
                    visages.append(
                        f'<button type="button" class="face" data-fiche-nom="{nom_c}" data-fiche-role="{role_c}"'
                        f' data-fiche-pole="{titre}" data-fiche-count="1" data-fiche-bio="{bio_c}"'
                        f' data-fiche-photos="{photo_c}" aria-label="{nom_c}">'
                        f'<img src="{photo_c}" alt="" loading="lazy"></button>')
                else:
                    visuel = "".join(mot[0] for mot in nom_c.split() if mot)[:2].upper() if nom_c else ""
                nom_affiche = nom_c or role_c
                sous_titre = f'{role_c} · {k}' if (nom_c and n > 1) else (role_c if nom_c else "")
                bloc_photo = f'<span class="personne__photo">{visuel}</span>' if visuel else ""
                morceaux.append(
                    f'<button type="button" class="personne" data-fiche-nom="{nom_c}" data-fiche-role="{role_c}"'
                    f' data-fiche-pole="{titre}" data-fiche-count="1" data-fiche-bio="{bio_c}"'
                    f' data-fiche-photos="{photo_c}">'
                    f'{bloc_photo}'
                    f'<span class="personne__nom">{nom_affiche}</span>'
                    f'<span class="personne__role">{sous_titre}</span></button>')
            faces_html = ""
            if medailles:
                faces_html = '<div class="poste__faces">' + "".join(medailles) + "</div>"
            lignes += (
                f'<li class="poste-item">'
                f'<button type="button" class="poste" aria-expanded="false" aria-controls="{identifiant}">'
                f'<span class="poste__label">{pluriel}</span>'
                f'<span class="poste__count">{n}</span></button>'
                f'{faces_html}'
                f'<div class="poste__list" id="{identifiant}" hidden>{"".join(morceaux)}</div></li>')
        n_total = sum(n for _, _, n in postes)
        classe = {"main": "btile", "chip": "btile btile--chip", "side": "btile"}[style]
        if titre == "Pôle éducatif":
            classe += " btile--forest"
        return f"""
        <article class="{classe}">
          <div class="btile__top">
            <h3>{titre}</h3>
            <span class="btile__count">{n_total}</span>
          </div>
          {f'<p class="btile__intro">{intro}</p>' if intro else ""}
          {f'<div class="btile__faces">{"".join(visages)}</div>' if visages else ""}
          <button type="button" class="btile__toggle" aria-expanded="false" aria-controls="{titre[:6].replace(" ", "-").lower()}-liste">Voir les {n_total} postes</button>
          <ul class="postes" id="{titre[:6].replace(" ", "-").lower()}-liste" hidden>{lignes}</ul>
        </article>"""

    total = 0
    colonne_main, colonne_side = [], []
    for titre, place, intro, postes in BLOCS:
        total += sum(n for _, _, n in postes)
        if place == "main":
            colonne_main.append(tuile(titre, intro, postes, "main"))
        elif place == "side":
            colonne_side.append(tuile(titre, intro, postes, "side"))
        else:
            colonne_main.append(tuile(titre, intro, postes, "chip"))

    # les deux blocs secondaires vont côte à côte sous les éducateurs
    chips = [c for c in colonne_main if "btile--chip" not in c is False]
    principale = [c for c in colonne_main if "btile--chip" not in c]
    secondaires = [c for c in colonne_main if "btile--chip" in c]
    board = f"""
      <div class="board__col">
        <div class="board__dir">
          <h3>Directeur de l'association</h3>
          <button type="button" class="org-chart__nom" data-fiche-nom="Ousseynou Ndiaye"
            data-fiche-role="Directeur de l'association" data-fiche-pole="Direction" data-fiche-photos="assets/img/equipe/ousseynou-ndiaye.jpg"
            data-fiche-bio="Dirige l'équipe opérationnelle du site de Mbour-Saly : il coordonne les pôles éducatif, logistique et administratif, suit les programmes au quotidien et en rend compte au Bureau exécutif ainsi qu'au financier du projet. Il organise les actions entre Téranga-G Jeunes France et Téranga-G Jeunes Sénégal et assure la continuité de la prise en charge des jeunes envoyés en séjour de remobilisation.">Ousseynou Ndiaye</button>
        </div>
        {"".join(principale)}
        <div class="board__chips">{"".join(secondaires)}</div>
      </div>
      <div class="board__col">
        {"".join(colonne_side)}
      </div>"""


    experts = "".join(f"""
      <article class="bio bio--expert">
        <p class="team__role">{statut}</p>
        <h3>{specialite}</h3>
        <p>{domaine}</p>
        <p>Son regard porte sur les protocoles et la qualité de l'accompagnement, jamais sur la gestion quotidienne.</p>
      </article>""" for specialite, statut, domaine in EXPERTS)

    body = page_hero(
        "Notre équipe",
        "Un bureau élu, une direction de site, des professionnels au contact des jeunes.",
        "Téranga-G Jeunes Sénégal réunit trois niveaux : les instances qui décident et rendent compte, l'équipe qui met en œuvre au quotidien à Mbour et Saly, et les experts qui éclairent les choix techniques.",
        "groupe.webp",
        [("Accueil", "index.html"), ("Notre équipe", None)],
    )

    body += f"""
<section class="section">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Gouvernance</p>
        <h2>Le bureau exécutif.</h2>
        <p class="lede" style="margin-top:14px">Élu par le Conseil d'administration pour trois ans, le Bureau exécutif engage l'association et répond de ses actes devant l'Assemblée générale.</p>
      </div>
      <a class="link-arrow" href="a-propos.html#gouvernance">Voir les organes de gouvernance {ARROW}</a>
    </div>
    <div class="bios">{bureau}</div>
  </div>
</section>

<section class="section section--tight bg-sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Le terrain</p>
        <h2>Les professionnels du site de Mbour-Saly.</h2>
        <p class="lede" style="margin-top:14px">{total} postes organisés autour du Directeur, sous l'autorité du Bureau exécutif. Cliquez sur un bloc pour ouvrir le détail des postes, puis sur une personne pour sa fiche.</p>
      </div>
    </div>
    <div class="board">{board}
    </div>
    <p class="small muted" style="margin-top:26px">Les effectifs sont ceux de l'organigramme du site de Mbour-Saly. Ils évoluent avec la montée en charge des programmes et l'ouverture de nouveaux sites.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Conseil scientifique</p>
        <h2>Experts nationaux et internationaux.</h2>
        <p class="lede" style="margin-top:14px">Trois médecins spécialistes — deux femmes et un homme, dont une experte internationale basée en France — accompagnent l'association sur les séjours éducatifs. L'une d'elles intervient également sur le projet TÀMBALI. Leur regard engage la qualité des protocoles, pas la gestion quotidienne.</p>
      </div>
    </div>
    <div class="bios bios--3">{experts}</div>
    <p class="small muted" style="margin-top:26px">Les noms, spécialités et institutions seront publiés après accord des personnes concernées — et, le cas échéant, de leur employeur.</p>
  </div>
</section>

<section class="cta-band">
  <div class="container">
    <p class="eyebrow eyebrow--light" style="justify-content:center">Rejoindre l'équipe</p>
    <h2>On ne recrute pas seulement des diplômes.</h2>
    <p class="lede lede--light">Éducateurs, animateurs, bénévoles, stagiaires : les candidatures se font par écrit, avec un projet motivé. Chaque recrutement suit la <a class="link-quiet" href="protection-enfance.html">politique de protection de l'enfance</a>.</p>
    <a class="btn" href="contact.html">Écrire à l'équipe {ARROW}</a>
    <a class="btn btn--ghost" href="agir.html#benevolat" style="color:var(--sand)">Devenir bénévole</a>
  </div>
</section>
"""
    return page("Notre équipe", "Bureau exécutif, professionnels du site de Mbour-Saly et experts nationaux et internationaux de Téranga-G Jeunes Sénégal.",
                "equipe.html", body, active="association", og="groupe.webp")



# --------------------------------------------------------------------------
# KIT MÉDIA
# --------------------------------------------------------------------------
def build_presse():
    body = page_hero(
        "Kit média",
        "Ressources pour la presse.",
        "Photographies des activités, logos, chiffres clés et contacts : tout ce qu'il faut pour parler de Téranga-G Jeunes Sénégal.",
        "",
        [("Accueil", "index.html"), ("Kit média", None)],
    )

    PHOTOS = [
        ("hero.webp", "Chantier collectif", "Des jeunes de l'association sur un chantier, à Mbour."),
        ("horizon.webp", "L'acacia au coucher du soleil", "Image d'illustration utilisée pour les séjours de remobilisation."),
        ("classe.webp", "Académie de basket", "Séance d'entraînement de l'académie Xamtu-Xamlé, à Mbour."),
        ("plage.webp", "Face à l'horizon", "Un jeune assis face à la mer, en fin de journée."),
        ("culture.webp", "Repas partagé", "Le repas de midi, sous l'abri du site."),
        ("groupe.webp", "Trois jeunes en tenue de sport", "Après une séance, dans les locaux de l'association."),
        ("mains.webp", "Cercle de mains", "Un temps de parole en cercle, lors d'un atelier."),
        ("etude.webp", "Atelier avec les jeunes", "Travail de groupe autour d'une table."),
        ("marche.webp", "La générosité en gestes", "Des gestes simples, pleins de compassion — et si importants."),
        ("chantier.webp", "Travaux du site", "Aménagement des espaces collectifs."),
        ("basket-equipe.webp", "L'équipe Takander", "La section sport-études au tournoi Lans Elite, à Mbour."),
        ("basket-joueur-2.webp", "Un jour coach, un jour joueur", "Le basket, à la fois une passion et un moyen."),
    ]
    galerie = "".join(f"""
      <a class="press-photo" href="assets/img/{f}" data-plein="assets/img/{f}">
        <img src="assets/img/{f}" alt="{titre}" loading="lazy" decoding="async">
        <span class="press-photo__cap"><strong>{titre}</strong><span>{legende}</span></span>
      </a>""" for f, titre, legende in PHOTOS)

    body += f"""
<section class="section">
  <div class="container container--narrow">
    <p class="eyebrow">Qui nous sommes</p>
    <h2>Deux paragraphes, utilisables tels quels.</h2>
    <p class="lede">Née le 12 juin 2025 à Dakar, l'association Téranga-G Jeunes Sénégal est la branche
    sénégalaise de Téranga-G Jeunes, installée à Lyon. Elle accompagne les enfants et les jeunes que la
    maladie, la rupture familiale ou la violence ont éloignés de l'école et des soins, à Mbour, Saly et Mbour-Saly.</p>
    <p class="lede">Son action repose sur cinq axes : séjours de remobilisation, éducation-formation-sport,
    prévention des déviances, santé communautaire et participation citoyenne. L'académie de basketball
    Xamtu-Xamlé, le repérage TÀMBALI et la maison de remobilisation de Saly en sont les programmes phares.</p>
  </div>
</section>

<section class="section bg-sand">
  <div class="container">
    <p class="eyebrow">Chiffres clés</p>
    <h2>Les nombres à retenir.</h2>
    <div class="facts facts--four">
      <div><strong>2025</strong><span>année de création</span></div>
      <div><strong>3</strong><span>sites au Sénégal</span></div>
      <div><strong>200</strong><span>talibés visés par l'académie</span></div>
      <div><strong>2 000</strong><span>enfants repérés par TÀMBALI</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <p class="eyebrow">Photographies</p>
    <h2>La vie de l'association, en images.</h2>
    <p class="lede" style="max-width:62ch">Chaque photo est libre de diffusion pour un usage éditorial,
    avec la mention « © Téranga-G Jeunes Sénégal ». Cliquez pour télécharger le fichier.</p>
    <div class="press-gallery">{galerie}
    </div>
    <p class="press-note"><a class="link-arrow" href="assets/presse/kit-media-teranga-g.zip" download>Télécharger le kit complet — photos, logos et mode d'emploi {ARROW}</a></p>
  </div>
</section>

<section class="section bg-sand">
  <div class="container">
    <p class="eyebrow">Logos</p>
    <h2>Trois versions, aucune retouche.</h2>
    <div class="press-grid">
      <a class="press-card" href="assets/img/logo-color-full.png" download>
        <span class="press-card__type">Logo</span>
        <strong>Logo complet</strong>
        <span>PNG transparent, 703 × 647 px — avec la signature</span>
      </a>
      <a class="press-card" href="assets/img/logo-color-compact.png" download>
        <span class="press-card__type">Logo</span>
        <strong>Logo compact</strong>
        <span>PNG transparent, 703 × 548 px — sans la signature</span>
      </a>
      <a class="press-card" href="assets/img/logo-sand.png" download>
        <span class="press-card__type">Logo</span>
        <strong>Version monochrome</strong>
        <span>PNG transparent — pour les fonds sombres</span>
      </a>
    </div>
  </div>
</section>

<section class="section bg-forest">
  <div class="container container--narrow">
    <p class="eyebrow eyebrow--light">Contacts presse</p>
    <h2>À qui s'adresser.</h2>
    <p class="lede lede--light">Pour toute interview, reportage ou demande d'images :</p>
    <p class="press-contact"><a href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a><br><span>Gorgui S. Diallo, Président</span></p>
    <p class="press-contact"><a href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a><br><span>Ousseynou Ndiaye, Directeur de l'association</span></p>
    <p class="press-contact"><a href="tel:+221338017175">+221 33 801 7175</a><br><span>Du lundi au vendredi</span></p>
  </div>
</section>

<section class="section">
  <div class="container container--narrow">
    <p class="eyebrow">Règles d'usage</p>
    <h2>Ce que nous demandons.</h2>
    <ul class="checklist">
      <li>Ne pas déformer, recadrer abusivement ni modifier les couleurs du logo.</li>
      <li>Conserver une zone de respiration autour du logo, au moins égale à la hauteur du baobab.</li>
      <li>Créditer les photographies : « © Téranga-G Jeunes Sénégal ».</li>
      <li>Ne pas publier une photo où un jeune est identifiable sans notre accord écrit : nous vérifions les autorisations parentales avant de vous transmettre le fichier.</li>
      <li>Nous signaler toute correction : une erreur publiée se corrige plus vite quand on nous prévient.</li>
    </ul>
  </div>
</section>
"""
    return page("Kit média", "Photographies des activités, logos, chiffres clés et contacts presse de Téranga-G Jeunes Sénégal.",
                "presse.html", body, active="association", og="horizon.webp")



# --------------------------------------------------------------------------
# TRANSPARENCE
# --------------------------------------------------------------------------
def build_transparence():
    body = page_hero(
        "Transparence",
        "Où va l'argent, et qui en répond.",
        "Identité légale, budget des programmes, gouvernance et documents : ce qu'une fondation, un bailleur ou un donateur vérifie avant de s'engager.",
        "",
        [("Accueil", "index.html"), ("Transparence", None)],
    )
    body += """
<section class="section">
  <div class="container container--narrow">
    <p class="eyebrow">Identité légale</p>
    <h2>Une association déclarée, identifiable.</h2>
    <div class="facts facts--four" style="margin-top:26px">
      <div><strong>022593</strong><span>récépissé, 24 juillet 2025</span></div>
      <div><strong>12664224</strong><span>NINEA</span></div>
      <div><strong>12 juin 2025</strong><span>date de création</span></div>
      <div><strong>Dakar</strong><span>siège social</span></div>
    </div>
    <p class="lede" style="margin-top:26px">Association à but non lucratif régie par le Code des obligations civiles et commerciales de la République du Sénégal, créée à durée illimitée. Siège : Résidence Amina, SIPRES II Prolongé, Sud Foire — Dakar.</p>
  </div>
</section>

<section class="section bg-sand">
  <div class="container">
    <p class="eyebrow">Budget des programmes</p>
    <h2>Les enveloppes, programme par programme.</h2>
    <p class="lede" style="max-width:62ch;margin-bottom:30px">Budgets prévisionnels présentés aux partenaires. Ils couvrent les charges directes des programmes, la coordination et le suivi — hors frais de structure du siège.</p>
    <div class="press-grid">
      <div class="press-card">
        <span class="press-card__type">Académie Xamtu-Xamlé</span>
        <strong>265 360 000 FCFA</strong>
        <span>36 mois · pilote de 12 mois · 200 talibés, 600 élèves, 80 enfants en Baby Basket</span>
      </div>
      <div class="press-card">
        <span class="press-card__type">TÀMBALI</span>
        <strong>56 710 000 FCFA</strong>
        <span>15 mois · 12 villages · 2 000 enfants repérés, 80 professionnels formés</span>
      </div>
      <div class="press-card">
        <span class="press-card__type">Séjours de remobilisation</span>
        <strong>Sur dons affectés</strong>
        <span>Maison de Saly : accueil, scolarité, santé, vie de la maison</span>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container container--narrow">
    <p class="eyebrow">Où va un don</p>
    <h2>Ce que finance un versement.</h2>
    <ul class="checklist" style="margin-top:22px">
      <li><strong>78 %</strong> aux programmes : repas, scolarité, santé, encadrement sportif.</li>
      <li><strong>14 %</strong> à la coordination et au suivi des jeunes.</li>
      <li><strong>8 %</strong> aux frais de structure : comptabilité, assurances, banque.</li>
    </ul>
    <p class="small muted" style="margin-top:22px">Répartition cible de l'exercice en cours. Elle est présentée chaque année à l'Assemblée générale et jointe au rapport d'activité.</p>
  </div>
</section>

<section class="section bg-forest">
  <div class="container container--narrow">
    <p class="eyebrow eyebrow--light">Gouvernance</p>
    <h2>Qui décide, qui contrôle.</h2>
    <p class="lede lede--light">L'Assemblée générale élit le Bureau exécutif pour trois ans. Le Bureau engage l'association et rend compte de ses actes devant l'Assemblée. Un Conseil d'administration et une Commission de contrôle assurent le suivi.</p>
    <p class="lede lede--light" style="margin-top:18px">Le président est le directeur de la publication. Les comptes sont présentés chaque année et soumis à un auditeur externe.</p>
    <p style="margin-top:26px"><a class="link-arrow" href="a-propos.html#gouvernance" style="color:var(--sand)">Voir les organes de gouvernance →</a></p>
  </div>
</section>

<section class="section bg-sand">
  <div class="container">
    <p class="eyebrow">Nos outils</p>
    <h2>Une gestion outillée, pas improvisée.</h2>
    <p class="lede" style="max-width:70ch;margin-top:16px">La confiance se gagne aussi sur la méthode. Téranga-G Jeunes Sénégal s'est dotée d'un
      système d'information professionnel : la comptabilité est tenue dans <strong>Qintens</strong>, et l'ensemble de la gestion
      passe par un <strong>ERP conçu pour nos traitements</strong>, qui fonctionne en mode client-serveur.</p>

    <div class="outils">
      <div class="outil"><span class="outil__k">Pilotage</span><span class="outil__v">Tableau de bord, alertes</span></div>
      <div class="outil"><span class="outil__k">Programmes</span><span class="outil__v">Programmes, projets</span></div>
      <div class="outil"><span class="outil__k">Planification</span><span class="outil__v">Activités et tâches</span></div>
      <div class="outil"><span class="outil__k">Vie des sites</span><span class="outil__v">Présences, jeunes</span></div>
      <div class="outil"><span class="outil__k">Cantine</span><span class="outil__v">Repas, effectifs</span></div>
      <div class="outil"><span class="outil__k">Gestion du courrier</span><span class="outil__v">Arrivée, départ, registre</span></div>
      <div class="outil"><span class="outil__k">Ressources humaines</span><span class="outil__v">Dossiers, paie</span></div>
      <div class="outil"><span class="outil__k">Finances</span><span class="outil__v">Budgets, dépenses</span></div>
      <div class="outil"><span class="outil__k">Stocks &amp; achats</span><span class="outil__v">Magasins, fournisseurs</span></div>
      <div class="outil"><span class="outil__k">Validations</span><span class="outil__v">Approbations des dépenses</span></div>
    </div>

    <p class="outils__note"><strong>Traçabilité</strong> Chaque dépense suit un circuit d'approbation tracé. Les données sont hébergées sur nos serveurs
      et accessibles aux seules personnes habilitées ; les comptes sont présentés chaque année et soumis à un auditeur externe.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <p class="eyebrow">Documents</p>
    <h2>Les pièces à consulter.</h2>
    <div class="press-grid">
      <a class="press-card" href="assets/docs/statuts-tgj-senegal.pdf" download>
        <span class="press-card__type">PDF</span>
        <strong>Statuts de l'association</strong>
        <span>Version en vigueur, adoptée en 2025</span>
      </a>
      <a class="press-card" href="assets/docs/charte-protection-jeunes.pdf" download>
        <span class="press-card__type">PDF</span>
        <strong>Charte de protection des jeunes</strong>
        <span>Engagements et procédures de signalement</span>
      </a>
      <a class="press-card" href="contact.html">
        <span class="press-card__type">Sur demande</span>
        <strong>Rapport d'activité et comptes</strong>
        <span>Communiqués chaque année aux donateurs et partenaires</span>
      </a>
    </div>
    <p class="press-note">Une question sur les comptes ou un projet de financement ? <a class="link-quiet" href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a></p>
  </div>
</section>
"""
    return page("Transparence", "Identité légale, budget des programmes, gouvernance et documents de Téranga-G Jeunes Sénégal.",
                "transparence.html", body, active="association", og="plage.webp")



# --------------------------------------------------------------------------
# MERCI
# --------------------------------------------------------------------------


# --------------------------------------------------------------------------
# PROTECTION DE L'ENFANCE
# --------------------------------------------------------------------------
def build_protection():
    corps = """
<section class="section">
  <div class="container">
    <div class="split split--60">
      <div>
        <p class="eyebrow">Notre engagement</p>
        <h2>La confiance <em>se protège</em>, elle ne se décrète pas.</h2>
        <p class="lede" style="margin-top:16px">Les jeunes que nous accueillons — enfants confiés, adolescents en remobilisation, jeunes majeurs vulnérables —
          sont exposés à des risques que nous ne pouvons pas ignorer. Téranga-G Jeunes Sénégal a donc adopté,
          une <strong>charte d'engagement pour la protection des jeunes</strong>, approuvée par le Conseil d'administration et
          opposable à toute personne qui agit en son nom.</p>
        <p style="margin-top:18px">Cette charte s'inspire de la Politique de protection contre l'exploitation, les abus et le harcèlement
          sexuels du Partenariat mondial pour l'éducation (GPE, 2021) et des normes internationales les plus exigeantes. Elle vaut
          engagement réciproque : elle protège les jeunes, et elle engage celles et ceux qui les accompagnent.</p>
        <p style="margin-top:18px"><strong>Dans notre modèle, chaque jeune accueilli est sous la charge de deux éducateurs,
          24 heures sur 24 et 7 jours sur 7.</strong> Chacun de nos employés a signé cette charte. Un point focal a été nommé
          pour veiller à la protection des enfants.</p>
        <p style="margin-top:26px"><a class="link-arrow" href="assets/docs/charte-protection-jeunes.pdf" download>Télécharger la charte (PDF, 6 pages) →</a></p>
      </div>
      <div>
        <div class="alerte">
          <p class="alerte__k">Signaler une préoccupation</p>
          <p class="alerte__t">Un doute, un fait, une alerte — même sans preuve.</p>
          <p class="alerte__p">Toute personne peut signaler : un membre de l'équipe, un bénévole, un partenaire, un parent,
            un jeune, un voisin. Le signalement peut être <strong>anonyme</strong>. Aucune représaille n'est tolérée.</p>
          <p class="alerte__mail"><a href="mailto:protection@teranga-g-jeunes.org">protection@teranga-g-jeunes.org</a></p>
          <p class="alerte__tel">Par téléphone : <a href="tel:+221338017175">+221 33 801 7175</a> — ou en direct et sur WhatsApp :
            <a href="tel:+221785391220">+221 78 539 1220</a>.</p>
          <p class="alerte__p" style="margin-top:14px">En cas de <strong>danger immédiat</strong>, prévenez-nous sans attendre
            sur l'un de ces deux numéros.</p>
          <p class="alerte__p" style="margin-top:14px">Aucune photographie de jeune n'est publiée sans autorisation écrite,
            conservée au siège de l'association.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section bg-sand">
  <div class="container">
    <p class="eyebrow">Ce que nous nous engageons à faire</p>
    <h2>Six obligations, tenues par la gouvernance.</h2>
    <div class="engagements">
      <div class="engagement"><span class="engagement__n">01</span><h3>Un point focal désigné</h3>
        <p>Le Conseil d'administration nomme un point focal protection, avec un mandat écrit, du temps dédié et un accès direct à la direction.</p></div>
      <div class="engagement"><span class="engagement__n">02</span><h3>Une analyse des risques</h3>
        <p>Chaque année, par activité et par public. Un registre des risques est tenu et des mesures de sauvegarde sont intégrées à chaque projet.</p></div>
      <div class="engagement"><span class="engagement__n">03</span><h3>Un recrutement vigilant</h3>
        <p>Identité, références professionnelles et, lorsque la loi le permet, casier judiciaire vérifiés. Déclaration sur l'honneur exigée.</p></div>
      <div class="engagement"><span class="engagement__n">04</span><h3>Une formation obligatoire</h3>
        <p>Toute personne au contact des jeunes est formée avant sa prise de fonction, puis sensibilisée chaque année.</p></div>
      <div class="engagement"><span class="engagement__n">05</span><h3>Des règles de proximité</h3>
        <p>Encadrement à deux adultes, espaces ouverts, aucune relation privée hors cadre, photographies soumises à autorisation.</p></div>
      <div class="engagement"><span class="engagement__n">06</span><h3>Une redevabilité publique</h3>
        <p>La politique, les mécanismes et les résultats sont communiqués, dans les limites de la confidentialité due aux personnes.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container container--narrow">
    <p class="eyebrow">Le traitement d'un signalement</p>
    <h2>Ce qui se passe, concrètement.</h2>
    <ol class="etapes">
      <li><strong>Réception — 24 heures.</strong> Le signalement est transmis au point focal sans délai, au plus tard dans les 24 heures.</li>
      <li><strong>Accusé de réception — 48 heures.</strong> La personne qui signale est informée que sa démarche a été reçue.</li>
      <li><strong>Évaluation préliminaire — 5 jours ouvrés.</strong> Les faits sont examinés par des personnes non impliquées.</li>
      <li><strong>Mesures conservatoires.</strong> Éloignement de la personne mise en cause, suspension à titre conservatoire, renforcement de l'accompagnement du jeune.</li>
      <li><strong>Enquête indépendante</strong> si les faits sont crédibles — dans le respect de la présomption d'innocence et de la confidentialité.</li>
      <li><strong>Décision motivée et notifiée</strong>, avec possibilité de recours interne. En cas d'infraction, l'association accompagne la victime dans le dépôt de plainte et coopère avec la justice.</li>
    </ol>
    <p class="small muted" style="margin-top:24px">Chaque signalement est consigné dans un registre confidentiel et sécurisé, tenu par le point focal, dans le respect de la loi sénégalaise sur les données personnelles.</p>
  </div>
</section>

<section class="bandeau-citation">
  <div>
    <blockquote>« Peu importe la longueur de la nuit, le jour viendra. »</blockquote>
    <cite>Proverbe africain</cite>
  </div>
</section>

<section class="section bg-forest">
  <div class="container">
    <div class="split split--60">
      <div>
        <p class="eyebrow eyebrow--light">Notre conviction</p>
        <h2 style="color:var(--sand)">Le silence protège les auteurs, jamais les enfants.</h2>
        <p class="lede lede--light" style="margin-top:16px">Signaler n'est pas dénoncer. C'est un acte de protection. Notre charte prévoit
          explicitement qu'aucune personne ne peut faire l'objet de représailles pour un signalement effectué de bonne foi, même
          s'il s'avère infondé.</p>
        <p class="lede lede--light" style="margin-top:14px">Les jeunes eux-mêmes sont informés de ce droit, dans un langage adapté à leur âge,
          à leur arrivée dans nos dispositifs.</p>
      </div>
      <div>
        <p class="eyebrow eyebrow--light">Documents</p>
        <p style="margin-top:10px"><a class="link-arrow" href="assets/docs/charte-protection-jeunes.pdf" download style="color:var(--sand)">Charte de protection des jeunes — v1.0 →</a></p>
        <p style="margin-top:18px"><a class="link-arrow" href="assets/docs/statuts-tgj-senegal.pdf" download style="color:var(--sand)">Statuts de l'association →</a></p>
        <p style="margin-top:18px"><a class="link-arrow" href="transparence.html" style="color:var(--sand)">Transparence et comptes →</a></p>
      </div>
    </div>
  </div>
</section>
"""
    return page(
        "Protection de l'enfance",
        "Charte de protection des jeunes de Téranga-G Jeunes Sénégal : engagements, règles de conduite, signalement confidentiel et traitement des alertes.",
        "protection-enfance.html",
        page_hero(
            "Protection de l'enfance",
            "Une politique écrite, un point focal, un canal de signalement.",
            "Parce que la confiance que les jeunes nous accordent est la condition première de toute action éducative, nous nous sommes donné des règles opposables — et un endroit où dire ce qui ne va pas.",
            "groupe.webp",
            [("Accueil", "index.html"), ("Protection de l'enfance", None)],
        ) + corps,
        active="association",
    )




# --------------------------------------------------------------------------
# QUESTIONS FRÉQUENTES
# --------------------------------------------------------------------------
FAQ = [
    ("Où va l'argent que je donne ?",
     "78 % vont directement aux programmes — repas, scolarité, santé, encadrement sportif. 14 % financent la coordination et le suivi des jeunes. "
     "8 % couvrent les frais de structure : comptabilité, assurances, banque. Cette répartition est présentée chaque année à l'Assemblée générale "
     "et jointe au rapport d'activité. Le détail figure sur la page Transparence."),
    ("Comment faire un don ?",
     "Le paiement en ligne n'est pas encore ouvert : nous finalisons le branchement avec un prestataire de paiement mobile et bancaire. En attendant, "
     "écrivez-nous depuis la page Agir en précisant le montant et le programme que vous souhaitez soutenir — nous vous envoyons les coordonnées bancaires "
     "et un reçu. À partir de 2027, un don en ligne sera possible en carte, Wave et Orange Money."),
    ("Puis-je parrainer un jeune en particulier ?",
     "Pas encore. Le parrainage individuel demande un cadre juridique et un suivi que nous ne sommes pas en mesure de garantir aujourd'hui : "
     "il est à l'étude pour 2027. Un don affecté à un programme — l'académie Xamtu-Xamlé, par exemple — produit le même effet, sans lien individuel "
     "avec un enfant."),
    ("Comment devenir bénévole ?",
     "Écrivez-nous depuis la page Contact, avec un mot sur ce que vous savez faire et le temps que vous pouvez donner. "
     "Les besoins sont variés : accompagnement scolaire, comptabilité, communication, traduction, soutien aux activités de terrain. "
     "Toute personne rejoignant l'association signe la charte de protection des jeunes et fournit les pièces demandées."),
    ("Qu'est-ce qu'un séjour de remobilisation ?",
     "C'est une mesure éducative destinée à des jeunes en grande difficulté : violences, décrochage scolaire, comportements à risque. "
     "Le jeune est éloigné temporairement de son environnement habituel, encadré par des professionnels, pour retrouver des repères et construire un projet. "
     "Il ne s'agit ni d'une sanction, ni d'un placement : le séjour prépare un retour, avec un bilan et un plan de réinsertion."),
    ("Comment un jeune est-il accueilli chez vous ?",
     "Les jeunes nous sont adressés par les services sociaux, les établissements scolaires, les centres de santé, les associations partenaires "
     "ou leur famille. Chaque situation est examinée avant l'accueil : nous ne prenons pas en charge un jeune sans un cadre clair, "
     "un référent identifié et l'accord de son représentant légal."),
    ("Comment signaler une préoccupation ?",
     "Écrivez à protection@teranga-g-jeunes.org, ou appelez le +221 33 801 7175. Le signalement peut être anonyme et aucune représaille "
     "n'est tolérée. En cas de danger immédiat pour un enfant, alertez d'abord les services d'urgence, puis informez-nous. "
     "La procédure complète est décrite sur la page Protection de l'enfance."),
    ("Comment devenir partenaire ?",
     "Collectivités, écoles, centres de santé, entreprises, fondations : écrivez-nous depuis la page Agir, en précisant ce que vous proposez. "
     "Nous privilégions les partenariats opérationnels — un dispositif commun, un financement fléché, un mécénat de compétences — "
     "aux soutiens symboliques."),
    ("L'association est-elle officiellement reconnue ?",
     "Oui. Téranga-G Jeunes Sénégal a été créée le 12 juin 2025 à Dakar et déclarée sous le récépissé n° 022593 du 24 juillet 2025. "
     "Son NINEA est le 12664224. Son siège est à la Résidence Amina, SIPRES II Prolongé, Sud Foire, Dakar. "
     "Les statuts sont téléchargeables sur le site."),
    ("Comment recevoir la lettre d'information ?",
     "Inscrivez votre adresse dans le formulaire en bas de page. Vous recevrez deux lettres par an, pas davantage : les avancées des programmes, "
     "les comptes rendus de terrain et les rendez-vous de l'association. La désinscription se fait en un clic, sans justification."),
]


def build_faq():
    jsonld_faq = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
{"@type":"Question","name":"Où va l'argent que je donne ?","acceptedAnswer":{"@type":"Answer","text":"78 % vont aux programmes, 14 % à la coordination et au suivi des jeunes, 8 % aux frais de structure. Le détail figure sur la page Transparence."},
{"@type":"Question","name":"Comment faire un don ?","acceptedAnswer":{"@type":"Answer","text":"Le paiement en ligne n'est pas encore ouvert. Écrivez-nous depuis la page Agir : nous envoyons les coordonnées bancaires et un reçu."},
{"@type":"Question","name":"Puis-je parrainer un jeune en particulier ?","acceptedAnswer":{"@type":"Answer","text":"Pas encore : le parrainage individuel est à l'étude pour 2027. Un don affecté à un programme produit le même effet."},
{"@type":"Question","name":"Comment devenir bénévole ?","acceptedAnswer":{"@type":"Answer","text":"Écrivez-nous depuis la page Contact. Toute personne rejoignant l'association signe la charte de protection des jeunes."},
{"@type":"Question","name":"Qu'est-ce qu'un séjour de remobilisation ?","acceptedAnswer":{"@type":"Answer","text":"Une mesure éducative qui éloigne temporairement un jeune en difficulté de son environnement, avec un encadrement professionnel et un projet de retour."},
{"@type":"Question","name":"Comment signaler une préoccupation ?","acceptedAnswer":{"@type":"Answer","text":"Par courriel à protection@teranga-g-jeunes.org ou par téléphone au +221 33 801 7175. Le signalement peut être anonyme."},
{"@type":"Question","name":"L'association est-elle officiellement reconnue ?","acceptedAnswer":{"@type":"Answer","text":"Oui : créée le 12 juin 2025 à Dakar, récépissé n° 022593 du 24 juillet 2025, NINEA 12664224."},
{"@type":"Question","name":"Comment recevoir la lettre d'information ?","acceptedAnswer":{"@type":"Answer","text":"En inscrivant votre adresse dans le formulaire en bas de page. Deux lettres par an, désinscription en un clic."}
]}
</script>"""
    items = "".join(
        f"""      <details class="faq__item">
        <summary class="faq__q">{q}</summary>
        <div class="faq__a"><p>{r}</p></div>
      </details>
""" for q, r in FAQ
    )

    jsonld = "{" + ",".join(
        '{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}'
        % (repr(q).replace("'", '"'), repr(r.replace("\n", " ")).replace("'", '"'))
        for q, r in FAQ
    ) + "}"

    corps = f"""
<section class="section">
  <div class="container container--narrow">
    <p class="eyebrow">Les réponses courtes</p>
    <h2>Dix questions qu'on nous pose.</h2>
    <div class="faq">
{items}    </div>
  </div>
</section>

<section class="section section--tight bg-sand">
  <div class="container container--narrow">
    <p class="eyebrow">Et si la réponse n'y est pas</p>
    <h2>Écrivez-nous, c'est plus simple.</h2>
    <p class="lede" style="margin-top:14px">Une question sur un don, un partenariat, une situation particulière : nous répondons sous 48 heures ouvrées.</p>
    <p style="margin-top:24px"><a class="link-arrow" href="contact.html">Nous écrire →</a>
      <a class="link-quiet" href="protection-enfance.html" style="margin-left:26px">Signaler une préoccupation</a></p>
  </div>
</section>
{jsonld_faq}
"""
    return page(
        "Questions fréquentes",
        "Les réponses courtes aux questions les plus posées à Téranga-G Jeunes Sénégal : dons, bénévolat, séjours de remobilisation, partenariats, signalements.",
        "faq.html",
        page_hero(
            "Questions fréquentes",
            "Dix questions, dix réponses <em>courtes</em>.",
            "Ce qu'on nous demande le plus souvent : l'argent, les dons, les séjours, les partenariats, les signalements. Si votre question n'est pas là, écrivez-nous.",
            "bibliotheque.webp",
            [("Accueil", "index.html"), ("Questions fréquentes", None)],
        ) + corps,
        active="",
    )




# --------------------------------------------------------------------------
# JOURNAL — articles
# --------------------------------------------------------------------------
def charger_articles():
    """Lit contenu/journal/*.md — un fichier par article."""
    articles = []
    dossier = CONTENU / "journal"
    if not dossier.exists():
        return articles
    for f in sorted(dossier.glob("*.md")):
        meta, corps = lire_frontmatter(f)
        paragraphes = [b.strip() for b in re.split(r"\n\s*\n", corps) if b.strip()]
        articles.append(dict(
            slug=meta.get("slug") or (f.stem + ".html"),
            tag=meta.get("rubrique", "Journal"),
            date=meta.get("date", ""),
            titre=meta.get("titre", f.stem),
            chapo=meta.get("chapeau", ""),
            image=meta.get("image", "bibliotheque.webp"),
            texte=paragraphes,
        ))
    articles.sort(key=lambda a: a.get("ordre", ""), reverse=True)
    return articles


ARTICLES = charger_articles()


def build_articles():
    sorties = []
    for a in ARTICLES:
        paragraphes = "".join(f"<p>{t}</p>" for t in a["texte"])
        corps = f"""
<section class="section" style="padding-top:clamp(104px,8vw,132px)">
  <div class="container container--narrow">
    <p class="detail__back"><a class="link-quiet" href="journal.html">← Journal</a></p>
    <p class="eyebrow">{a['tag']} · {a['date']}</p>
    <h1 class="detail__title">{a['titre']}</h1>
    <p class="detail__lead">{a['chapo']}</p>
    <figure class="detail__figure detail__figure--texte" style="margin-top:32px">
      <img src="assets/img/{a['image']}" alt="" width="1200" height="800" loading="lazy">
    </figure>
    <div class="detail__text">{paragraphes}</div>
    <p class="detail__cta">
      <a class="link-arrow" href="journal.html">Tous les articles →</a>
      <a class="link-quiet" href="agir.html#donner">Soutenir l'association</a>
    </p>
  </div>
</section>
"""
        sorties.append(page(a["titre"], a["chapo"], a["slug"], corps, active="journal", og=a["image"]))
    return sorties


def build_merci():
    body = page_hero(
        "Merci",
        "C'est noté.",
        "Votre adresse est enregistrée. Un e-mail de confirmation vient de vous être envoyé : cliquez sur le lien qu'il contient pour valider votre inscription.",
        "",
        [("Accueil", "index.html"), ("Merci", None)],
    )
    body += """
<section class="section">
  <div class="container container--narrow">
    <p class="eyebrow">Et maintenant</p>
    <h2>Trois façons d'aller plus loin.</h2>
    <ul class="checklist" style="margin-top:22px">
      <li><a class="link-quiet" href="programmes.html">Découvrir les sept programmes</a> et ce qu'ils changent au quotidien.</li>
      <li><a class="link-quiet" href="transparence.html">Voir où va l'argent</a> et comment les comptes sont tenus.</li>
      <li><a class="link-quiet" href="agir.html#donner">Soutenir l'association</a>, par un don ou quelques heures.</li>
    </ul>
    <p style="margin-top:30px"><a class="link-arrow" href="index.html">Retour à l'accueil {ARROW}</a></p>
  </div>
</section>
"""
    return page("Merci", "Inscription confirmée à la lettre d'information de Téranga-G Jeunes Sénégal.",
                "merci.html", body, active="", noindex=True)




# --------------------------------------------------------------------------
# Pages de détail — programme Résilience économique
# --------------------------------------------------------------------------
METIERS = [
    dict(
        slug="resilience-agriculture.html",
        titre="Une ferme agricole moderne",
        photo="assets/img/horizon.webp",
        alt="Un acacia au coucher du soleil",
        chapeau="Une ferme de démonstration et un centre de formation : faire de la terre un métier d'avenir, "
                "pas une activité de subsistance.",
        texte=[
            "Le programme prévoit l'installation d'une <strong>ferme agricole moderne</strong> doublée d'un "
            "<strong>centre de démonstration technique et de formation professionnelle</strong>. On n'y apprend pas "
            "la théorie : on voit pousser, on compare deux itinéraires culturaux, on mesure un rendement.",
            "Les jeunes NEET — ni en emploi, ni en études, ni en formation — y acquièrent les gestes de "
            "l'agroécologie : préparation du sol, semis, irrigation économe, compostage, protection naturelle des "
            "cultures. La formation débouche sur une parcelle, un emploi salarié ou une activité de transformation.",
            "L'agriculture est le premier employeur du pays. C'est aussi le secteur que la Vision Sénégal 2050 et la "
            "Stratégie nationale de développement 2025-2029 identifient comme le socle de la souveraineté "
            "alimentaire.",
        ],
    ),
    dict(
        slug="resilience-couture.html",
        titre="Un centre d'incubation des métiers",
        photo="assets/img/mains.webp",
        alt="Un groupe réuni pour un atelier de l'association",
        chapeau="Un lieu, des machines, un accompagnement : transformer un savoir-faire en activité qui fait vivre.",
        texte=[
            "Le <strong>centre d'incubation aux métiers et à l'entrepreneuriat</strong> accueille les jeunes porteurs "
            "d'initiatives économiques — couture, artisanat, transformation agroalimentaire, alimentation durable.",
            "L'accompagnement couvre la chaîne entière : techniques de production, de transformation, de "
            "conservation et de stockage, puis commercialisation. Un jeune qui sait coudre ne sait pas forcément "
            "calculer un prix de revient ni tenir un carnet de commandes : c'est là que l'incubation intervient.",
            "Chaque parcours associe un accompagnement technique et un appui financier, pour que l'activité créée "
            "entre dans une chaîne de production réelle, avec des clients et des fournisseurs identifiés.",
        ],
    ),
    dict(
        slug="resilience-commerce.html",
        titre="Centrales d'achat et épiceries mobiles",
        photo="assets/img/peche.webp",
        alt="Pêcheurs au bord de l'eau",
        chapeau="Aller au-devant des producteurs comme des acheteurs : la logistique qui crée le débouché.",
        texte=[
            "Produire ne suffit pas. Sans débouché, une récolte pourrit et un atelier ferme. Le programme développe "
            "des <strong>centrales d'achat mobiles</strong> et des <strong>épiceries mobiles</strong> qui rapprochent "
            "l'offre de la demande, dans les villages comme dans les quartiers.",
            "Le principe est simple : grouper les volumes, garantir un prix stable au producteur, et vendre au plus "
            "près des familles. La pêche, la transformation artisanale et le maraîchage sont les premiers secteurs "
            "concernés.",
            "Ces tournées créent aussi des emplois : chauffeurs, gestionnaires de stock, vendeurs. C'est le maillon "
            "qui manque le plus souvent aux filières locales.",
        ],
    ),
    dict(
        slug="resilience-numerique.html",
        titre="Un centre d'étude et de conseil",
        photo="assets/img/etude.webp",
        alt="Jeunes réunis autour d'une table de travail",
        chapeau="Documenter, conseiller, outiller : l'économie numérique au service des métiers de la terre et de la mer.",
        texte=[
            "Le programme prévoit un <strong>centre d'étude, de conseil et de documentation</strong> consacré à "
            "l'agroécologie, à l'agriculture biologique, à l'économie numérique et à la pêche.",
            "Son rôle : produire des données fiables — prix, rendements, saisonnalité — et les mettre à disposition "
            "des jeunes, des groupements et des collectivités. Une décision de production prise à l'aveugle coûte "
            "cher.",
            "Le centre forme aussi aux usages numériques : gestion simplifiée d'une activité, vente en ligne, "
            "communication, paiement mobile. Ce sont aujourd'hui des compétences d'employabilité immédiate.",
        ],
    ),
    dict(
        slug="resilience-rencontre.html",
        titre="Un territoire pour nourrir",
        photo="assets/img/formation.webp",
        alt="Réunion de travail de l'association",
        chapeau="Le TPN — Territoire Pour Nourrir : faire d'un territoire un système alimentaire cohérent.",
        texte=[
            "Le concept de <strong>Territoire Pour Nourrir</strong> part d'une idée simple : la sécurité alimentaire "
            "ne se décrète pas commune par commune, elle se construit à l'échelle d'un territoire.",
            "Concrètement, il s'agit de mettre autour de la table les jeunes, les femmes, les producteurs, les "
            "commerçants et les collectivités pour coordonner production, transformation, distribution et "
            "consommation locale.",
            "Le TPN sert de cadre de concertation et de suivi : quels produits, quels volumes, quels circuits courts, "
            "quels emplois créés. C'est ce qui donne à l'ensemble sa cohérence et sa durée.",
        ],
    ),
    dict(
        slug="resilience-metiers.html",
        titre="De la formation à l'insertion",
        photo="assets/img/chantier.webp",
        alt="Jeunes sur un chantier collectif",
        chapeau="Accompagner jusqu'à l'activité : le dernier kilomètre de l'insertion, celui où tout se joue.",
        texte=[
            "Former ne suffit pas. Le programme engage un <strong>accompagnement technique et financier</strong> pour "
            "que chaque jeune formé entre réellement dans une chaîne de production.",
            "Cela passe par un financement de démarrage, un suivi régulier sur le terrain, et un lien direct avec les "
            "entreprises et coopératives du territoire. Le jeune n'est pas laissé seul avec son diplôme.",
            "C'est à ce prix qu'un environnement économique devient attrayant — et qu'il peut inverser les dynamiques "
            "migratoires : quand un métier nourrit sa famille, on ne part plus.",
        ],
    ),
]


def build_metiers():
    ecrits = []
    for m in METIERS:
        paragraphes = "".join(f"<p>{t}</p>" for t in m["texte"])
        body = f"""
<section class="detail">
  <div class="container">
    <p class="detail__back"><a class="link-quiet" href="programmes.html#resilience">← Axe 07 · Résilience économique des jeunes</a></p>
    <figure class="detail__figure">
      <img src="{m['photo']}" alt="{m['alt']}" width="1200" height="900" fetchpriority="high">
    </figure>
    <div class="container--narrow" style="padding:0">
      <h1 class="detail__title">{m['titre']}</h1>
      <p class="detail__lead">{m['chapeau']}</p>
      <div class="detail__text">{paragraphes}</div>
      <p class="detail__cta">
        <a class="link-arrow" href="agir.html#donner">Soutenir ce programme {ARROW}</a>
        <a class="link-quiet" href="programmes.html#resilience">Voir tout le programme</a>
      </p>
    </div>
  </div>
</section>
"""
        ecrits.append(page(m["titre"] + " — Résilience économique", m["chapeau"], m["slug"], body, active="programmes"))
    return ecrits


def main():
    pages = [
        page("Accueil", "Téranga-G Jeunes Sénégal : éducation, santé, protection et citoyenneté pour les enfants et les jeunes au Sénégal.", "index.html", home_body(), active="", og="hero-og.webp", preload_hero=True),
        build_programmes(),
        build_sejours(),
        build_savoie(),
        build_impact(),
        build_agir(),
        build_apropos(),
        build_journal(),
        build_contact(),
        build_404(),
        build_mentions(),
        build_confidentialite(),
        build_equipe(),
        build_presse(),
        build_transparence(),
        build_merci(),
        build_protection(),
        build_faq(),
        build_accessibilite(),
    ] + build_articles() + build_metiers()
    (SITE / "version.txt").write_text(
        f"version={VERSION_SITE}\npages={len(pages)}\n", encoding="utf-8")

    # Ancienne adresse du programme : page de redirection (l'hébergeur actuel
    # ne lit ni le .htaccess ni le fichier _redirects).
    (SITE / "sejours-de-rupture.html").write_text("""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Séjours de remobilisation — Téranga-G Jeunes Sénégal</title>
<link rel="canonical" href="https://teranga-g-jeunes.org/sejours-de-remobilisation.html">
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url=sejours-de-remobilisation.html">
<script>location.replace("sejours-de-remobilisation.html" + location.search + location.hash);</script>
</head>
<body>
<p><a href="sejours-de-remobilisation.html">Aller à la page « Séjours de remobilisation »</a></p>
</body>
</html>
""", encoding="utf-8")
    for p in pages:
        print(f"  écrit  {p.name:28s} {p.stat().st_size/1024:6.1f} Ko")


def _build_en():
    """Construit site/en/ après la version française."""
    try:
        import build_en
        build_en.main()
    except Exception as e:  # noqa: BLE001
        import traceback
        print("  version anglaise : ECHEC —", e)
        traceback.print_exc()


if __name__ == "__main__":
    main()
    _build_en()

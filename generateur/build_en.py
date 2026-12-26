# -*- coding: utf-8 -*-
"""
Version anglaise du site — construite dans site/en/.

Six pages : home, about, programmes, impact, get-involved, contact.
Le gabarit (en-tête, pied de page, feuille de style) est le même que la
version française ; seuls les textes et les chemins changent (../assets/).
"""

import pathlib

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent / "site"
EN = SITE / "en"

SITE_URL = "https://teranga-g-jeunes.org"
CSS_V = "20261226A"
NAV_V = "20261225j"
A11Y_V = "20261225a"
ARROW = ('<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
         'stroke-width="1.6" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9" stroke-linecap="round" '
         'stroke-linejoin="round"/></svg>')

# page anglaise -> page française correspondante
PAIRES = {
    "index.html": "index.html",
    "about.html": "a-propos.html",
    "programmes.html": "programmes.html",
    "impact.html": "impact.html",
    "get-involved.html": "agir.html",
    "contact.html": "contact.html",
    "accessibility.html": "accessibilite.html",
}

NAV_EN = [
    ("about", "About", "about.html", [
        ("THE ASSOCIATION", [
            ("Who we are", "about.html#who", "Two associations, one project, since June 2025."),
            ("Vision and values", "about.html#vision", "Young people are a country's first force for change."),
            ("Governance", "about.html#governance", "A board, written rules, dated mandates."),
        ]),
        ("PROTECTION", [
            ("Child protection", "about.html#protection", "A written policy, a focal point, a reporting channel."),
            ("France – Senegal", "about.html#rives", "Lyon and Dakar, a single chain of decision."),
        ]),
    ], ("More about us", "about.html")),
    ("programmes", "Programmes", "programmes.html", [
        ("THE DISPOSITIVE", [
            ("Remobilisation stays", "programmes.html#sejours", "Two homes, fourteen young people, six renewable months."),
        ]),
        ("THE SEVEN AREAS", [
            ("Remobilisation stays", "programmes.html#sejours", "Two homes, fourteen young people, six renewable months."),
            ("Education, training and sport", "programmes.html#education", "Schooling, guidance, the Xamtu-Xamlé academy."),
            ("Prevention and safeguarding", "programmes.html#prevention", "Spot early, support, open another path."),
            ("Community health", "programmes.html#health", "Close care, screening, families."),
            ("Citizenship and engagement", "programmes.html#citizenship", "Learning to take one's place in the city."),
            ("Otherness and interculturality", "programmes.html#otherness", "Meeting the other as a method."),
            ("Economic resilience", "programmes.html#resilience", "A trade, an income, a place in the economy."),
        ]),
    ], ("All programmes", "programmes.html")),
    ("impact", "Impact", "impact.html", None, None),
    ("get-involved", "Get involved", "get-involved.html", None, None),
    ("contact", "Contact", "contact.html", None, None),
]


# --------------------------------------------------------------------------
# Gabarit
# --------------------------------------------------------------------------
def head(title, desc, slug):
    canonical = f"{SITE_URL}/en/{'' if slug == 'index.html' else slug[:-5]}"
    fr = PAIRES.get(slug, "index.html")
    fr_url = SITE_URL + "/" if fr == "index.html" else f"{SITE_URL}/{fr[:-5]}"
    xdef = (f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/">\n'
            if slug == "index.html" else "")
    return f"""<!-- Téranga-G Jeunes Sénégal — English version -->
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Téranga-G Jeunes Sénégal</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#12342C">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="fr" href="{fr_url}">
<link rel="alternate" hreflang="en" href="{canonical}">
{xdef}<meta property="og:type" content="website">
<meta property="og:site_name" content="Téranga-G Jeunes Sénégal">
<meta property="og:locale" content="en_GB">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE_URL}/assets/img/hero-og-partage.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="../assets/fonts/sora-variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../assets/fonts/dm-sans-variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/css/site.css?v={CSS_V}">
<link rel="stylesheet" href="../assets/css/navigation-rc.css?v={NAV_V}">
<link rel="icon" href="../assets/img/favicon.png?v=20261226a" type="image/png" sizes="256x256">
<link rel="apple-touch-icon" href="../assets/img/apple-touch-icon.png" sizes="180x180">
<script src="../assets/js/site.js?v={CSS_V}" defer></script>
<script src="../assets/js/navigation-rc.js?v={NAV_V}" defer></script>
<script src="../assets/js/accessibilite.js?v={A11Y_V}" defer></script>
</head>
<body>
<a class="skip-link" href="#contenu">Skip to content</a>"""


def topbar(slug):
    fr = PAIRES.get(slug, "index.html")
    fr_href = "../" + fr
    return f"""
<div class="topbar">
  <div class="container topbar__inner">
    <div class="topbar__contact">
      <a href="mailto:gorgui.diallo@teranga-g-jeunes.org">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="M3 7l9 6 9-6" stroke-linecap="round"/></svg>
        gorgui.diallo@teranga-g-jeunes.org
      </a>
      <a href="tel:+221338017175">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M6.2 3.5h3l1.5 4-2 1.5a12 12 0 006.3 6.3l1.5-2 4 1.5v3c0 1.1-.9 2-2 2A17 17 0 014.2 5.5c0-1.1.9-2 2-2z" stroke-linejoin="round"/></svg>
        +221 33 801 7175
      </a>
    </div>
    <div class="topbar__right">
      <span class="topbar__label">Follow us:</span>
      <div class="topbar__social">
        <a href="#" aria-label="Facebook"><svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 22v-8h2.7l.4-3.1h-3.1V8.9c0-.9.25-1.5 1.55-1.5h1.65V4.6c-.29-.04-1.27-.12-2.41-.12-2.39 0-4.02 1.46-4.02 4.14v2.31H7.5V14h2.76v8h3.24z"/></svg></a>
        <a href="#" aria-label="Instagram"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></svg></a>
        <a href="#" aria-label="LinkedIn"><svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.5 8.8h3.2V20H4.5zM6.1 3.6a1.9 1.9 0 110 3.8 1.9 1.9 0 010-3.8zM10 8.8h3.1v1.5c.5-.9 1.6-1.8 3.3-1.8 2.6 0 3.6 1.6 3.6 4.3V20h-3.2v-6.2c0-1.5-.5-2.3-1.7-2.3-1.1 0-1.9.8-1.9 2.3V20H10z"/></svg></a>
        <a href="#" aria-label="YouTube"><svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.6 7.5a2.6 2.6 0 00-1.8-1.8C18.1 5.2 12 5.2 12 5.2s-6.1 0-7.8.5A2.6 2.6 0 002.4 7.5 27 27 0 002 12a27 27 0 00.4 4.5 2.6 2.6 0 001.8 1.8c1.7.5 7.8.5 7.8.5s6.1 0 7.8-.5a2.6 2.6 0 001.8-1.8A27 27 0 0022 12a27 27 0 00-.4-4.5zM10 15V9l5.2 3z"/></svg></a>
      </div>
      <span class="topbar__lang"><a href="{fr_href}">FR</a><a href="#" aria-current="true">EN</a></span>
    </div>
  </div>
</div>"""


NAV_EN_TITRES = {
    "THE ASSOCIATION": "The association",
    "PROTECTION": "Protection",
    "THE DISPOSITIVE": "The dispositif",
    "THE SEVEN AREAS": "The seven areas",
}
NAV_EN_DESC = {
    "THE ASSOCIATION": "Two associations, one project, since June 2025.",
    "PROTECTION": "A written policy, a focal point, a reporting channel.",
    "THE DISPOSITIVE": "Two homes, fourteen young people, six renewable months.",
    "THE SEVEN AREAS": "From education to economic resilience, our seven programmes.",
}
NAV_EN_HREF = {
    "THE ASSOCIATION": "about.html",
    "PROTECTION": "about.html#protection",
    "THE DISPOSITIVE": "programmes.html#sejours",
    "THE SEVEN AREAS": "programmes.html",
}
SOCIAL_ICONS_EN = (
    '<a href="#" aria-label="Facebook"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor"><path d="M13.5 22v-8h2.7l.4-3.1h-3.1V8.9c0-.9.25-1.5 1.55-1.5h1.65V4.6c-.29-.04-1.27-.12-2.41-.12-2.39 0-4.02 1.46-4.02 4.14v2.31H7.5V14h2.76v8h3.24z"/></svg></a>'
    '<a href="#" aria-label="Instagram"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></svg></a>'
    '<a href="#" aria-label="LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor"><path d="M4.5 8.8h3.2V20H4.5zM6.1 3.6a1.9 1.9 0 110 3.8 1.9 1.9 0 010-3.8zM10 8.8h3.1v1.5c.5-.9 1.6-1.8 3.3-1.8 2.6 0 3.6 1.6 3.6 4.3V20h-3.2v-6.2c0-1.5-.5-2.3-1.7-2.3-1.1 0-1.9.8-1.9 2.3V20H10z"/></svg></a>'
    '<a href="#" aria-label="YouTube"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor"><path d="M21.6 7.5a2.6 2.6 0 00-1.8-1.8C18.1 5.2 12 5.2 12 5.2s-6.1 0-7.8.5A2.6 2.6 0 002.4 7.5 27 27 0 002 12a27 27 0 00.4 4.5 2.6 2.6 0 001.8 1.8c1.7.5 7.8.5 7.8.5s6.1 0 7.8-.5a2.6 2.6 0 001.8-1.8A27 27 0 0022 12a27 27 0 00-.4-4.5zM10 15V9l5.2 3z"/></svg></a>'
)


COL_ICONS_EN = {
    "THE ASSOCIATION": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M3 21h18"/><path d="M5 21V9l7-5 7 5v12"/><path d="M9 21v-6h6v6"/></svg>',
    "PROTECTION": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 3 5 6v6c0 4.4 3 7.6 7 9 4-1.4 7-4.6 7-9V6l-7-3z"/><path d="m9 12 2 2 4-4"/></svg>',
    "THE DISPOSITIVE": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="5" cy="6" r="2"/><circle cx="19" cy="18" r="2"/><path d="M7 6h7a3 3 0 0 1 0 6h-4a3 3 0 0 0 0 6h7"/></svg>',
    "THE SEVEN AREAS": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="4" y="4" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1"/></svg>',
}


def header(active, slug):
    if not active and slug == "contact.html":
        active = "contact"
    items = ""
    for key, label, href, groupes, pied in NAV_EN:
        cur_li = " is-current" if active == key else ""
        cur = ' aria-current="page"' if active == key else ""
        if groupes:
            colonnes = ""
            for titre, liens in groupes:
                liste = "".join(f'<li><a href="{u}">{tt}</a></li>' for tt, u, _d in liens)
                extra = " rcm-col--wide" if (key == "programmes" and titre == "THE SEVEN AREAS") else ""
                colonnes += (
                    f'<div class="rcm-col{extra}">'
                    f'<a class="rcm-col__head" href="{NAV_EN_HREF.get(titre, href)}"><span class="rcm-col__ico" aria-hidden="true">{COL_ICONS_EN.get(titre, "")}</span>{NAV_EN_TITRES.get(titre, titre)}</a>'
                                        f'<ul class="rcm-col__links">{liste}</ul>'
                    '</div>'
                )
            items += f"""
        <li class="rcm-nav__item rcm-nav__item--has-panel{cur_li}" data-rcm-item>
          <a class="rcm-nav__link" href="{href}"{cur}>{label}</a>
          <button class="rcm-nav__expander" type="button" aria-expanded="false" aria-controls="rcm-panel-{key}" aria-label="Submenu: {label}"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg></button>
          <div class="rcm-panel" id="rcm-panel-{key}" aria-hidden="true" inert>
            <div class="rcm-panel__inner">
              <div class="rcm-cols">{colonnes}</div>
            </div>
          </div>
        </li>"""
        else:
            items += f'<li class="rcm-nav__item{cur_li}"><a class="rcm-nav__link" href="{href}"{cur}>{label}</a></li>'
    fr = "../" + PAIRES.get(slug, "index.html")
    brandcur = ' aria-current="page"' if slug == "index.html" else ""
    return f"""
<header class="rcm-head" data-header>
  <div class="rcm-util" aria-label="Contact details">
    <div class="rcm-util__inner">
      <ul class="rcm-util__contact" aria-label="Reach us">
        <li class="rcm-util__mail"><a href="mailto:o.ndiaye@teranga-g-jeunes.org"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m3.5 7 8.5 6 8.5-6"/></svg><span>o.ndiaye@teranga-g-jeunes.org</span></a></li>
        <li class="rcm-util__tel"><a href="tel:+221338017175"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6.2 3.5h3l1.5 4-2 1.5a12 12 0 0 0 6.3 6.3l1.5-2 4 1.5v3c0 1.1-.9 2-2 2A17 17 0 0 1 4.2 5.5c0-1.1.9-2 2-2z"/></svg><span>+221 33 801 7175</span></a></li>
      </ul>
      <div class="rcm-util__right">
        <div class="rcm-util__social">
          <span class="rcm-util__follow">Follow us</span>
          {SOCIAL_ICONS_EN}
        </div>
        <div class="rcm-util__lang" role="group" aria-label="Site language"><a href="{fr}">FR</a><a href="{slug}" aria-current="true">EN</a></div>
        <div class="rcm-util__a11y">
          <button class="rcm-util__btn" type="button" data-a11y-open><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M4 7h6M14 7h6M4 12h11M19 12h1M4 17h3M11 17h9"/><circle cx="12" cy="7" r="2"/><circle cx="17" cy="12" r="2"/><circle cx="9" cy="17" r="2"/></svg><span>Reading comfort</span></button>
          <a class="rcm-util__link" href="accessibility.html">Accessibility</a>
        </div>
      </div>
    </div>
  </div>
  <div class="rcm-bar">
    <div class="rcm-bar__inner">
      <a class="rcm-brand" href="index.html" aria-label="Téranga-G Jeunes Sénégal, home"{brandcur}>
        <img src="../assets/img/logo-3d.webp?v=20261221" alt="" aria-hidden="true" width="640" height="524" decoding="async" fetchpriority="high">
        <span class="rcm-brand__name">Téranga-G Jeunes<small>Dakar · Mbour · Saly</small></span>
      </a>
      <nav class="rcm-nav" id="rcm-nav" aria-label="Main navigation">
        <div class="rcm-mtop">
          <a class="rcm-mtop__brand" href="index.html" aria-label="Téranga-G Jeunes Sénégal, home"><img src="../assets/img/logo-3d.webp?v=20261221" alt="Téranga-G Jeunes Sénégal" width="640" height="524"><span class="rcm-mtop__name">Téranga-G Jeunes</span></a>
          <button class="rcm-close" type="button" data-rcm-close aria-label="Close menu"><span class="rcm-close__text">Close</span><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="m6 6 12 12M18 6 6 18"/></svg></button>
        </div>
        <ul class="rcm-mutils" aria-label="Useful links">
          <li><a href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a></li>
          <li><a href="tel:+221338017175">+221 33 801 7175</a></li>
          <li><a href="contact.html">Contact us <span class="rcm-mutils__arrow" aria-hidden="true">→</span></a></li>
          <li><button class="rcm-mutils__btn" type="button" data-a11y-open><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M4 7h6M14 7h6M4 12h11M19 12h1M4 17h3M11 17h9"/><circle cx="12" cy="7" r="2"/><circle cx="17" cy="12" r="2"/><circle cx="9" cy="17" r="2"/></svg>Reading comfort</button></li>
          <li><a href="accessibility.html">Accessibility</a></li>
        </ul>
        <ul class="rcm-nav__list">
          {items}
        </ul>
        <div class="rcm-mfoot">
          <a class="rcm-mcta" href="get-involved.html#donate">Donate <span class="rcm-mcta__arrow" aria-hidden="true">→</span></a>
        </div>
      </nav>
      <div class="rcm-actions">
        <a class="rcm-cta" href="get-involved.html#donate">Donate</a>
        <button class="rcm-burger" type="button" data-rcm-burger aria-controls="rcm-nav" aria-expanded="false" aria-label="Open menu"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
      </div>
    </div>
  </div>
</header>"""


def footer():
    return f"""
<footer class="footer">
  <div class="container">
    <div class="footer__wrap">
      <div class="footer__brand">
        <a class="footer__logo-link" href="index.html"><img class="footer__logo" src="../assets/img/logo-3d.webp?v=20261221" alt="Téranga-G Jeunes Sénégal" width="640" height="524"></a>
        <p class="footer__tagline">Senegalese association for education, health and the protection of children and young people. The Senegalese branch of Téranga-G Jeunes (Lyon, France).</p>
      </div>
      <div class="footer__bloc">
        <img class="footer__mark" src="../assets/img/logo-sand.webp" alt="" aria-hidden="true" loading="lazy">
        <div class="footer__top">
      <div>
        <h3>The association</h3>
        <ul>
          <li><a href="about.html#who">Who we are</a></li>
          <li><a href="about.html#vision">Vision and values</a></li>
          <li><a href="about.html#governance">Governance</a></li>
          <li><a href="about.html#protection">Child protection</a></li>
          <li><a href="about.html#rives">France – Senegal</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h3>Programmes</h3>
        <ul><li><a href="programmes.html#sejours">Remobilisation stays</a></li>
          <li><a href="programmes.html#education">Education, training and sport</a></li>
          <li><a href="programmes.html#prevention">Prevention and safeguarding</a></li>
          <li><a href="programmes.html#health">Community health</a></li>
          <li><a href="programmes.html#citizenship">Citizenship and engagement</a></li>
          <li><a href="programmes.html#otherness">Otherness and interculturality</a></li>
          <li><a href="programmes.html#resilience">Economic resilience</a></li></ul>
      </div>
      <div>
        <h3>Act</h3>
        <ul>
          <li><a href="get-involved.html#donate">Donate</a></li>
          <li><a href="get-involved.html#volunteer">Volunteer</a></li>
          <li><a href="get-involved.html#partners">Become a partner</a></li>
          <li><a href="get-involved.html#companies">Companies and foundations</a></li>
        </ul>
        <div class="footer__social" style="margin-top:18px">
          <a href="#" aria-label="Facebook"><svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 22v-8h2.7l.4-3.1h-3.1V8.9c0-.9.25-1.5 1.55-1.5h1.65V4.6c-.29-.04-1.27-.12-2.41-.12-2.39 0-4.02 1.46-4.02 4.14v2.31H7.5V14h2.76v8h3.24z"/></svg></a>
          <a href="#" aria-label="Instagram"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></svg></a>
          <a href="#" aria-label="LinkedIn"><svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.5 8.8h3.2V20H4.5zM6.1 3.6a1.9 1.9 0 110 3.8 1.9 1.9 0 010-3.8zM10 8.8h3.1v1.5c.5-.9 1.6-1.8 3.3-1.8 2.6 0 3.6 1.6 3.6 4.3V20h-3.2v-6.2c0-1.5-.5-2.3-1.7-2.3-1.1 0-1.9.8-1.9 2.3V20H10z"/></svg></a>
        </div>
        <h3 class="footer__h-contact">Contact</h3>
        <p class="footer__contact"><a href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a><br><a href="tel:+221338017175">+221 33 801 7175</a></p>
        <p class="footer__city">Dakar &amp; Mbour, Senegal</p>
      </div>
      </div>
      </div>
    </div>
    <div class="footer__bottom">
      <p>© 2026 Association Téranga-G Jeunes Sénégal — Dakar. All rights reserved.</p>
      <p><a href="{SITE_URL}/mentions-legales.html">Legal notice (FR)</a> · <a href="{SITE_URL}/confidentialite.html">Privacy (FR)</a> · <a href="{SITE_URL}/">Version française</a> · <a href="accessibility.html">Accessibility</a></p>
    </div>
  </div>
</footer>"""


_MINI = EN.parent / "assets" / "img" / "mini"


def _minis(html):
    import re as _re
    def remplacer(m):
        balise = m.group(0)
        if 'loading="lazy"' not in balise:
            return balise
        mm = _re.search(r'src="((?:\.\./)?assets/img/)([A-Za-z0-9_\-]+)\.webp"', balise)
        if not mm:
            return balise
        nom = mm.group(2)
        if not (_MINI / (nom + ".webp")).exists():
            return balise
        return balise.replace(mm.group(0), 'src="%smini/%s.webp"' % (mm.group(1), nom))
    return _re.sub(r"<img[^>]*>", remplacer, html)


def _sans_ext_url(u):
    frag = ""
    for i, c in enumerate(u):
        if c in "#?":
            u, frag = u[:i], u[i:]
            break
    if not u.endswith(".html"):
        return u + frag
    base = u[:-5]
    if base == "index":
        base = "./"
    elif base.endswith("/index"):
        base = base[:-5]
    return base + frag


def _sans_ext(html):
    import re as _re
    return _re.sub(r'(\b(?:href|content)=")([^"]+?\.html(?:[#?][^"]*)?)(")',
                   lambda m: m.group(1) + _sans_ext_url(m.group(2)) + m.group(3), html)


def page(title, desc, slug, body, active=""):
    html = _minis(head(title, desc, slug) + header(active, slug) + f'\n<main id="contenu">\n{body}\n</main>\n' + footer() + '\n<a class="don-fixe" href="get-involved.html">Donate</a>')
    html = _sans_ext(html)
    EN.mkdir(parents=True, exist_ok=True)
    (EN / slug).write_text(html, encoding="utf-8")


def cta(title, text, primary=("Donate", "get-involved.html#donate"),
        secondary=("Become a partner", "get-involved.html#partners")):
    return f"""
<section class="cta-band">
  <div class="container">
    <p class="eyebrow eyebrow--light" style="justify-content:center">Take action</p>
    <h2>{title}</h2>
    <p class="lede lede--light">{text}</p>
    <a class="btn" href="{primary[1]}">{primary[0]} {ARROW}</a>
    <a class="btn btn--ghost" href="{secondary[1]}" style="color:var(--sand)">{secondary[0]}</a>
  </div>
</section>"""


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------
def build_index():
    stats = "".join(f"""<div class="stat"><div class="stat__num">{n}</div>
        <div class="stat__label"><strong style="color:var(--sand);display:block;margin-bottom:4px">{lab}</strong>{txt}</div></div>"""
                    for n, lab, txt in [
                        ("2", "countries", "Senegal and France, joined in one educational and therapeutic project."),
                        ("7", "areas of work", "From education to health, from prevention to citizenship."),
                        ("3", "sites in Senegal", "Dakar (head office), Mbour (outreach), Saly (residential home)."),
                        ("2026", "first year of action", "Consolidate the foundations, launch the programmes, report back."),
                    ])

    axes = [
        ("01", "Remobilisation stays", "Leaving daily life behind to rebuild."),
        ("02", "Education, training and sport", "School, training and sport as routes to independence."),
        ("03", "Prevention and safeguarding", "Sport, music and theatre as education."),
        ("04", "Community health", "Screen earlier, support better: mental health and neurodevelopment."),
        ("05", "Citizenship and engagement", "Youth clubs that speak up."),
        ("06", "Otherness and interculturality", "Meeting the other as a method."),
        ("07", "Economic resilience", "Train, fund, integrate: a local economy that keeps its young people."),
    ]
    cartes = "".join(f"""<a class="card reveal" href="programmes.html">
        <figure class="card__figure"><span class="card__num">{n}</span></figure>
        <div class="card__body"><h3 class="card__title">{t}</h3><p class="card__text">{d}</p></div></a>""" for n, t, d in axes)

    actions = "".join(f"""<a class="action reveal" href="{h}">
        <h3>{t}</h3><p>{d}</p><span class="action__link">Learn more {ARROW}</span></a>"""
                      for t, d, h in [
                          ("Donate", "A one-off or regular gift, allocated to programmes and approved by the general assembly.", "get-involved.html#donate"),
                          ("Volunteer", "Time, a skill: tutoring, communication, accounting, fieldwork.", "get-involved.html#volunteer"),
                          ("Become a partner", "Local authorities, schools, health centres, associations: build shared answers.", "get-involved.html#partners"),
                          ("Companies and foundations", "Financial or in-kind support, skills: attach your organisation to a legible project.", "get-involved.html#companies"),
                      ])

    body = f"""
<section class="hero hero--plein">
  <div class="hero__scene">
    <div class="hero__photo">
      <img src="../assets/img/hero-chantier.webp" alt="" width="1800" height="1223" fetchpriority="high" decoding="async">
    </div>
    <div class="hero__scrim" aria-hidden="true"></div>
    <div class="hero__contenu">
      <p class="hero__kicker">Téranga-G Jeunes<span>Dakar · Mbour · Saly</span></p>
      <h1>Grow, learn, <em>move forward</em>.</h1>
      <p class="hero__lede">Education, health, protection and citizenship: we stand beside children and adolescents whose lives have been fractured, with one conviction — young people are a country's first force for change.</p>
      <div class="hero__actions">
        <a class="btn btn--light" href="programmes.html">Discover our programmes {ARROW}</a>
        <a class="btn btn--ghost" href="contact.html">I need help</a>
      </div>
    </div>
  </div>
  <aside class="hero__strip">
    <picture>
      <source media="(max-width: 860px)" srcset="../assets/img/hero-grille.webp">
      <img src="../assets/img/hero-filmstrip.webp" alt="Four scenes from the remobilisation stay: the flags, the haircut, the building site and the dance." width="467" height="956" decoding="async">
    </picture>
  </aside>
</section>

<section class="section section--tight bg-forest">
  <div class="container"><div class="stats">{stats}</div></div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Who we are</p>
        <h2 class="h2">Téranga is not a word: it is a way of welcoming.</h2>
      </div>
      <p class="lede">Born in Dakar on 12 June 2025, Téranga-G Jeunes Sénégal is the Senegalese branch of Téranga-G Jeunes, based in Lyon. Two associations, one educational and therapeutic project, run simultaneously in both countries.</p>
    </div>
  </div>
</section>

<section class="section bg-sand">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text">
        <p class="eyebrow">Our work</p>
        <h2 class="h2">Seven areas, one objective.</h2>
      </div>
      <p class="lede">Our seven programmes are not seven silos: they form a single path. School and vocational training open the way; sport builds confidence; economic resilience prepares a trade and an income.</p>
    </div>
    <div class="cards">{cartes}</div>
  </div>
</section>

<section class="section section--tight bg-sand">
  <div class="container">
    <div class="section-head"><div class="section-head__text">
      <p class="eyebrow">Act</p><h2 class="h2">Your support opens doors.</h2>
    </div></div>
    <div class="actions">{actions}</div>
  </div>
</section>
{cta("Your support opens doors.", "A gift, a skill, a partnership: every contribution becomes time of welcome, hours of class, care.")}"""
    page("Home", "Senegalese association for education, health, protection and citizenship, for children and young people in Dakar, Mbour and Saly.", "index.html", body)


def build_about():
    body = f"""
<section class="page-hero">
  <div class="page-hero__media"><img src="../assets/img/bibliotheque.webp" alt="" width="1600" height="900" loading="eager" decoding="async"></div>
  <div class="container page-hero__inner">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span style="opacity:1;color:rgba(243,236,223,.8)">About</span></nav>
    <p class="eyebrow eyebrow--light">The association</p>
    <h1>Two associations, one project.</h1>
    <p class="lede lede--light">Téranga-G Jeunes has worked since 2020 in Lyon with children placed by French child protection services. Its Senegalese branch, created in Dakar in June 2025, runs the same educational and therapeutic project in Senegal.</p>
  </div>
</section>

<section class="section" id="who">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text"><p class="eyebrow">Who we are</p><h2 class="h2">A Senegalese association, rooted in two countries.</h2></div>
      <p class="lede">We welcome children entrusted to us, adolescents in crisis and vulnerable young adults — those whom illness, family breakdown or violence have pushed away from school and from care.</p>
    </div>
    <p class="lede" style="margin-top:26px">We work within the framework of the International Convention on the Rights of the Child, with particular attention to young people with complex needs. Our method is simple: a stable home, adults who stay, and a project that belongs to the young person.</p>
  </div>
</section>

<section class="section section--tight bg-sand" id="vision">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text"><p class="eyebrow">Vision and values</p><h2 class="h2">Dignity, evidence, continuity.</h2></div>
    </div>
    <div class="cards">
      <div class="card"><div class="card__body"><h3 class="card__title">Dignity</h3><p class="card__text">We show young people who act, never misery in close-up. Every photograph and every testimony is authorised.</p></div></div>
      <div class="card"><div class="card__body"><h3 class="card__title">Evidence</h3><p class="card__text">Every figure is sourced. Every promise is kept, or explained. Our accounts are published each year.</p></div></div>
      <div class="card"><div class="card__body"><h3 class="card__title">Continuity</h3><p class="card__text">Young people are accompanied over months, not sessions. The same adults, from arrival to exit.</p></div></div>
    </div>
  </div>
</section>

<section class="section" id="governance">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text"><p class="eyebrow">Governance</p><h2 class="h2">Written rules, dated mandates.</h2></div>
      <p class="lede">A board of directors, an executive committee of four office holders, an annual general assembly. Statutes filed in Dakar, a recognised association (receipt No. 022593).</p>
    </div>
  </div>
</section>

<section class="section section--tight" id="protection">
  <div class="container">
    <div class="section-head">
      <div class="section-head__text"><p class="eyebrow">Child protection</p><h2 class="h2">A written policy, a focal point, a reporting channel.</h2></div>
      <p class="lede">The confidence young people place in us is the first condition of any educational action. Our protection policy is binding on everyone acting in the association's name.</p>
    </div>
    <p class="lede" style="margin-top:24px">To report a concern: <a href="mailto:protection@teranga-g-jeunes.org">protection@teranga-g-jeunes.org</a> — or by telephone on +221 33 801 7175, asking for the protection focal point.</p>
  </div>
</section>

<section class="section section--tight bg-forest" id="rives">
  <div class="container">
    <p class="eyebrow eyebrow--light">France – Senegal</p>
    <h2 class="h2" style="color:var(--sand)">One chain of decision, two legal frameworks.</h2>
    <p class="lede lede--light">Actions carried out in France fall under French regulation; actions in Senegal under Senegalese regulation, in particular for human resources. This rigour is what makes the arrangements legible to the services that entrust young people to us.</p>
  </div>
</section>
{cta("Come and see.", "A visit, a conversation, a question about our methods: we answer within 48 hours.")}"""
    page("About", "Who we are, our vision, our governance and our child protection policy.", "about.html", body, "about")


def build_programmes():
    axes = [
        ("sejours", "01", "Remobilisation stays", "horizon.webp",
         "An educational placement for young people in serious difficulty: violence, school dropout, "
         "risky behaviour. The aim is to take them away from their usual environment, trigger a positive "
         "shift, restore trust and build a life plan.",
         ["Strong cultural immersion: a radical change of bearings, discovering solidarity and respect.",
          "A structured educational setting: teaching, sport and humanitarian activities.",
          "Professional supervision: specialist educators, psychological follow-up, coordination with the "
          "French authorities, under our child protection charter.",
          "Preparing the return: an end-of-stay review and a plan for reintegration."],
         "sejours@teranga-g-jeunes.org"),
        ("education", "02", "Education, training and sport", "classe.webp",
         "School is the first door back; a trade is the second. Around both, sport gives young people "
         "a place where they are seen, trusted and held to a standard.",
         ["Tutoring and return to school, guidance, vocational training.",
          "The Xamtu-Xamlé basketball academy, opened in Mbour.",
          "The sport-studies section: school in the morning, training in the afternoon.",
          "Baby Basket for the youngest and Seniors for the oldest: a pathway, not a trial."],
         "education@teranga-g-jeunes.org"),
        ("prevention", "03", "Prevention and safeguarding", "marche.webp",
         "Spot early, frame, offer another path. The street must not be the only option left to a "
         "fifteen-year-old.",
         ["Presence in the neighbourhoods, evenings and weekends.",
          "Sport, music and theatre workshops: a place to be seen and heard.",
          "Family mediation and referral to the right service.",
          "Partnerships with schools, health centres and the social services."],
         "prevention@teranga-g-jeunes.org"),
        ("health", "04", "Community health", "mains.webp",
         "TÀMBALI works on mental health and neurodevelopment with the families of Mbour and Saly: "
         "screening, referral, and a follow-up that does not stop at the consultation.",
         ["Screening and referral with health centres.",
          "Psychological consultations for children and adolescents.",
          "Parent groups and awareness sessions.",
          "Training for local professionals."],
         "sante@teranga-g-jeunes.org"),
        ("citizenship", "05", "Citizenship and engagement", "groupe.webp",
         "Learning to take one's place in the city: rights, duties, and the habit of speaking up "
         "in front of adults.",
         ["Youth clubs run by the young people themselves.",
          "Civic projects: clean-ups, awareness campaigns, neighbourhood events.",
          "Meeting elected officials and institutions.",
          "A place for girls, who are often the first to be kept at home."],
         "contact@teranga-g-jeunes.org"),
        ("otherness", "06", "Otherness and interculturality", "horizon.webp",
         "Meeting the other, understanding difference, living together: the exact opposite of "
         "relegation.",
         ["Exchanges between Lyon and Dakar.",
          "Shared projects between French and Senegalese young people.",
          "Languages, cooking, music: culture as a common ground.",
          "A look at migration that starts from those who live it."],
         "contact@teranga-g-jeunes.org"),
        ("resilience", "07", "Economic resilience", "chantier.webp",
         "A trade, an income, a place in the production chain: leaving assistance behind and "
         "standing on one's own.",
         ["Vocational training: sewing, digital trades, agriculture, fishing, commerce.",
          "Micro-finance and support towards employment.",
          "Support for young entrepreneurs.",
          "A network of local employers and craftspeople."],
         "resilience@teranga-g-jeunes.org"),
    ]

    fleche = ('<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M4 12L12 4M12 4H5.5M12 4v6.5" '
              'stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

    blocs = ""
    for cle, num, titre, img, lede, points, mail in axes:
        li = "".join(f"<li>{p}</li>" for p in points)
        blocs += f"""
    <section class="axis" id="{cle}">
      <div class="axis__col">
        <div class="axis__media reveal"><img src="../assets/img/{img}" alt="" width="1200" height="900" loading="lazy" decoding="async"></div>
      </div>
      <div class="reveal" style="--d:100ms">
        <span class="axis__num">Area {num}</span>
        <h2>{titre}</h2>
        <p class="lede">{lede}</p>
        <ul class="checklist">{li}</ul>
        <p class="axis__contact">Contact: <a href="mailto:{mail}">{mail}</a> &middot; <a href="tel:+221338017175">+221 33 801 7175</a></p>
        <p style="margin-top:28px"><a class="link-arrow" href="get-involved.html">Support this programme {fleche}</a></p>
      </div>
    </section>"""

    basket = [
        ("basket-equipe", "The Takander team", "Lans Elite tournament, Mbour."),
        ("basket-groupe", "The sport-studies section", "The players signed for the season."),
        ("basket-joueur-1", "On the court", "Before the game, on the outdoor court."),
        ("basket-joueur-2", "Number 25", "The sport-studies jersey."),
        ("basket-navetanes-equipe", "Navétanes 2026", "The team lined up before a game, in Mbour."),
        ("basket-navetanes-action", "Under the floodlights", "A group-stage game in the evening."),
        ("basket-navetanes-duel", "The duel", "Two players, one court."),
        ("basket-navetanes-match", "Before the restart", "The bench, the crowd, the heat."),
    ]
    cartes = "".join(f"""
          <a class="press-photo" href="#" data-plein="../assets/img/{f}.webp">
            <img src="../assets/img/{f}.webp" alt="{t}" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>{t}</strong><span>{c}</span></span>
          </a>""" for f, t, c in basket)

    metiers = [
        ("etude", "Study room", "The association's collective work."),
        ("horizon", "The land", "The Petite Côte, from river to fields."),
        ("mains", "Collective workshop", "A skill that makes a living."),
        ("peche", "Fishing and trade", "Trades of the shoreline."),
        ("formation", "Meeting", "Talking to young people where they are."),
        ("chantier", "A trade, a future", "Young people at work."),
    ]
    cartes2 = "".join(f"""
          <a class="press-photo" href="#" data-plein="../assets/img/{f}.webp">
            <img src="../assets/img/{f}.webp" alt="{t}" loading="lazy" decoding="async">
            <span class="press-photo__cap"><strong>{t}</strong><span>{c}</span></span>
          </a>""" for f, t, c in metiers)

    return page(
        "Programmes",
        "Seven areas of work in Mbour and Saly: remobilisation stays, education and sport, prevention, "
        "community health, citizenship, otherness and economic resilience.",
        "programmes.html",
        body=f"""
<section class="page-hero">
  <div class="page-hero__media"><img src="../assets/img/classe.webp" alt="" width="1600" height="900" loading="eager" decoding="async"></div>
  <div class="container page-hero__inner">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span style="opacity:1;color:rgba(243,236,223,.8)">Programmes</span></nav>
    <p class="eyebrow eyebrow--light">Our programmes</p>
    <h1 class="page-hero__title">Seven areas, one path.</h1>
    <p class="page-hero__lead">School and training open the way; sport builds confidence; economic resilience
    prepares a trade. Around this base, health, prevention, citizenship and otherness keep the young person standing.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="container">
    <div class="split">
      <div class="reveal">
        <p class="eyebrow">How it fits together</p>
        <h2>One need, one response, one proof.</h2>
      </div>
      <div class="reveal" style="--d:120ms">
        <p class="lede">A young person never arrives with a single problem. The seven areas are not seven
        silos: they form one pathway, and the same young person is often accompanied on several at once.
        It is that continuity, more than any single scheme, that produces lasting change.</p>
        <p style="margin-top:22px"><a class="link-arrow" href="#sejours">Start with the first area {fleche}</a></p>
      </div>
    </div>
  </div>
</section>
{blocs}

    <section class="section bg-sand" id="sport-etudes">
      <div class="container">
        <p class="eyebrow">Sport-studies</p>
        <h2>The first steps of the academy.</h2>
        <p class="lede" style="max-width:64ch">Before the Xamtu-Xamlé academy opens, the sport-studies section
        has entered its team in the Mbour tournaments — Lans Elite, then the Navétanes 2026. Eight images
        from these first competitions.</p>
        <div class="press-gallery press-gallery--four">{cartes}
        </div>
      </div>
    </section>

    <section class="section bg-sand" id="resilience-images">
      <div class="container">
        <p class="eyebrow">In pictures</p>
        <h2>Work, land, market.</h2>
        <div class="press-gallery press-gallery--strip">{cartes2}
        </div>
      </div>
    </section>

<section class="cta-band">
  <div class="container cta-band__inner">
    <div>
      <p class="eyebrow eyebrow--light">Get involved</p>
      <h2>A programme can change a trajectory.</h2>
      <p>One hour, one skill, one donation: every contribution lands in one of these seven areas.</p>
    </div>
    <div class="cta-band__actions">
      <a class="btn btn--solid" href="get-involved.html">Support the association {fleche}</a>
    </div>
  </div>
</section>
""", active="programmes")


def build_impact():
    body = f"""
<section class="page-hero">
  <div class="page-hero__media"><img src="../assets/img/horizon.webp" alt="" width="1600" height="900" loading="eager" decoding="async"></div>
  <div class="container page-hero__inner">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span style="opacity:1;color:rgba(243,236,223,.8)">Impact</span></nav>
    <p class="eyebrow eyebrow--light">Impact</p>
    <h1>What we change, and how we prove it.</h1>
    <p class="lede lede--light">Numbers, documents, accounts. We publish what we do, what it costs and what it produces — including what does not work.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head"><div class="section-head__text">
      <p class="eyebrow">2026</p><h2 class="h2">A first year of foundations.</h2>
    </div>
    <p class="lede">2026 is the year the association consolidates its foundations, launches its programmes and sets up its reporting. We would rather publish a small, true number than a large, uncertain one.</p></div>
    <div class="cards" style="margin-top:34px">
      <div class="card"><div class="card__body"><h3 class="card__title">14 places</h3><p class="card__text">Two homes of seven places, in Savoie and on the Petite Côte.</p></div></div>
      <div class="card"><div class="card__body"><h3 class="card__title">28 professionals</h3><p class="card__text">From the night watchman to the coordinator: one team, two countries.</p></div></div>
      <div class="card"><div class="card__body"><h3 class="card__title">100% allocated</h3><p class="card__text">Gifts are allocated to programmes approved by the general assembly, and a receipt is issued.</p></div></div>
    </div>
  </div>
</section>

<section class="section section--tight bg-sand">
  <div class="container">
    <div class="section-head"><div class="section-head__text">
      <p class="eyebrow">Transparency</p><h2 class="h2">Documents, accounts, reports.</h2>
    </div>
    <p class="lede">Statutes, activity report, accounts: the reference documents are published in French on the French site.</p></div>
    <p style="margin-top:24px"><a class="btn" href="{SITE_URL}/transparence.html">Transparency (FR) {ARROW}</a></p>
  </div>
</section>
{cta("Ask us anything.", "A figure, a method, a doubt: we answer precisely, and in public when the question concerns everyone.")}"""
    page("Impact", "Our results, our figures and our transparency documents.", "impact.html", body, "impact")


def build_get_involved():
    body = f"""
<section class="page-hero">
  <div class="page-hero__media"><img src="../assets/img/mains.webp" alt="" width="1600" height="900" loading="eager" decoding="async"></div>
  <div class="container page-hero__inner">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span style="opacity:1;color:rgba(243,236,223,.8)">Get involved</span></nav>
    <p class="eyebrow eyebrow--light">Get involved</p>
    <h1>Your support opens doors.</h1>
    <p class="lede lede--light">A gift, a skill, a partnership: every contribution becomes time of welcome, hours of class, care.</p>
  </div>
</section>

<section class="section" id="donate">
  <div class="container">
    <div class="section-head"><div class="section-head__text">
      <p class="eyebrow">Donate</p><h2 class="h2">A one-off or regular gift.</h2>
    </div>
    <p class="lede">Gifts are allocated to the programmes approved by the general assembly. A receipt is issued, whatever the amount. For a transfer, write to us and we will send the association's bank details.</p></div>
    <p style="margin-top:26px"><a class="btn" href="mailto:gorgui.diallo@teranga-g-jeunes.org?subject=Donation">Write to us to donate {ARROW}</a></p>
  </div>
</section>

<section class="section section--tight bg-sand" id="volunteer">
  <div class="container">
    <div class="section-head"><div class="section-head__text">
      <p class="eyebrow">Volunteer</p><h2 class="h2">Time and skills.</h2>
    </div>
    <p class="lede">Tutoring, communication, accounting, fieldwork in Mbour or Dakar: we match what you can offer with what the association needs, and we say clearly when we have nothing to offer you.</p></div>
  </div>
</section>

<section class="section" id="partners">
  <div class="container">
    <div class="section-head"><div class="section-head__text">
      <p class="eyebrow">Partners</p><h2 class="h2">Local authorities, schools, health centres.</h2>
    </div>
    <p class="lede">We build shared answers with public and associative partners: referrals, screening, schooling, training. A partnership starts with a conversation, not a convention.</p></div>
  </div>
</section>

<section class="section section--tight bg-sand" id="companies">
  <div class="container">
    <div class="section-head"><div class="section-head__text">
      <p class="eyebrow">Companies and foundations</p><h2 class="h2">Attach your organisation to a legible project.</h2>
    </div>
    <p class="lede">Financial support, skills-based sponsorship, in-kind gifts. Each programme has a documented cost, a named manager and a report at the end of the year.</p></div>
  </div>
</section>
{cta("Talk to us.", "One hour with the founder, no commitment: we tell you whether we are the right association for what you want to do — or not.")}"""
    page("Get involved", "Donate, volunteer, become a partner or a corporate supporter of Téranga-G Jeunes Sénégal.", "get-involved.html", body, "get-involved")


def build_accessibility():
    body = f"""
<section class="page-hero">
  <div class="container page-hero__inner">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span style="opacity:1;color:rgba(243,236,223,.8)">Accessibility</span></nav>
    <p class="eyebrow eyebrow--light">Information &amp; trust</p>
    <h1>Readable, usable, <em>for everyone</em>.</h1>
    <p class="lede lede--light">What the site offers so you can read and browse comfortably — and what remains to be done before a formal audit.</p>
  </div>
</section>
<section class="section">
  <div class="container container--narrow">
    <p class="eyebrow">01 — Accessibility</p>
    <p class="lede">This site is designed to be read and used comfortably. It offers keyboard navigation, explicit labels, a skip link to the content, alternative texts and careful contrasts. Animations are discreet and respect the system's reduced-motion preference.</p>
    <p style="margin-top:18px">You can adapt the display at any time with the reading preferences: larger text, stronger contrast, reduced animations. Your choices are saved on this device, with no account.</p>
    <p class="access__actions"><button class="btn btn--dark" type="button" data-a11y-open><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M4 7h6M14 7h6M4 12h11M19 12h1M4 17h3M11 17h9"/><circle cx="12" cy="7" r="2"/><circle cx="17" cy="12" r="2"/><circle cx="9" cy="17" r="2"/></svg>Open reading preferences</button></p>
    <h2>Our limits, straight away.</h2>
    <p style="margin-top:14px">This site has not yet undergone a formal WCAG 2.2 AA audit or a test session with people with disabilities. This is an essential step before its final launch. An accessible remediation plan must be published, with a date and a contact person.</p>
    <p class="access__encart"><strong>To do before publication:</strong> RGAA / WCAG accessibility audit, screen-reader tests, checking contrast across every colour combination and publishing an accessibility statement.</p>
    <p style="margin-top:26px">An obstacle? Write to <a href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a>, stating the page and device used.</p>
  </div>
</section>"""
    return page("Accessibility", "Keyboard navigation, alternative texts, reading preferences: the site's accessibility dimension and its acknowledged limits.", "accessibility.html", body)


def build_contact():
    body = f"""
<section class="page-hero">
  <div class="page-hero__media"><img src="../assets/img/marche.webp" alt="" width="1600" height="900" loading="eager" decoding="async"></div>
  <div class="container page-hero__inner">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span style="opacity:1;color:rgba(243,236,223,.8)">Contact</span></nav>
    <p class="eyebrow eyebrow--light">Contact</p>
    <h1>Write to us, we answer within 48 hours.</h1>
    <p class="lede lede--light">A question about a gift, a partnership, a young person's situation: one address, and a named person at the other end.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cards">
      <div class="card"><div class="card__body">
        <h3 class="card__title">Head office</h3>
        <p class="card__text">Résidence Amina, SIPRES II Prolongé<br>Sud Foire — Dakar, Senegal</p>
      </div></div>
      <div class="card"><div class="card__body">
        <h3 class="card__title">Write</h3>
        <p class="card__text"><a href="mailto:gorgui.diallo@teranga-g-jeunes.org">gorgui.diallo@teranga-g-jeunes.org</a><br>
        Protection: <a href="mailto:protection@teranga-g-jeunes.org">protection@teranga-g-jeunes.org</a></p>
      </div></div>
      <div class="card"><div class="card__body">
        <h3 class="card__title">Call</h3>
        <p class="card__text"><a href="tel:+221338017175">+221 33 801 7175</a><br>Monday to Friday, 9 am – 6 pm (GMT)</p>
      </div></div>
    </div>
    <p style="margin-top:34px"><a class="btn" href="mailto:gorgui.diallo@teranga-g-jeunes.org">Write to us {ARROW}</a></p>
  </div>
</section>
{cta("Come and see.", "A visit to Mbour or Dakar can be arranged. We will tell you honestly what can and cannot be shown.")}"""
    page("Contact", "Contact Téranga-G Jeunes Sénégal: address in Dakar, email and telephone.", "contact.html", body, "contact")


def main():
    EN.mkdir(parents=True, exist_ok=True)
    build_index()
    build_about()
    build_programmes()
    build_impact()
    build_get_involved()
    build_contact()
    build_accessibility()
    print("  version anglaise : 6 pages dans site/en/")


if __name__ == "__main__":
    main()

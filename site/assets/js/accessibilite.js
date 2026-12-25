/* Téranga-G Jeunes Sénégal — Confort de lecture & accessibilité.
   Préférences stockées uniquement dans ce navigateur (localStorage).
   Aucune requête réseau, aucun compte, aucune donnée envoyée. */
(function () {
  "use strict";
  var CLE = "teranga.accessibilite.v1";
  var en = (document.documentElement.lang || "fr").toLowerCase().indexOf("en") === 0;
  var TEXTES = en ? {
    eyebrow: "Reading comfort",
    titre: "Adapt the site to your rhythm.",
    intro: "Your preferences are saved on this device only.",
    lignes: [
      ["Larger text", "A more generous body text for easier reading."],
      ["Stronger contrast", "More contrasted text and borders."],
      ["Reduce motion", "Removes movements and transitions."]
    ],
    reset: "Reset",
    note: "The site also respects your system's “reduce motion” setting.",
    fermer: "Close"
  } : {
    eyebrow: "Confort de lecture",
    titre: "Adaptez le site à votre rythme.",
    intro: "Vos préférences sont enregistrées sur cet appareil uniquement.",
    lignes: [
      ["Texte plus grand", "Un corps de texte plus généreux pour faciliter la lecture."],
      ["Contraste renforcé", "Des textes et des bordures plus contrastés."],
      ["Réduire les animations", "Supprime les mouvements et les transitions."]
    ],
    reset: "Réinitialiser",
    note: "Le site respecte aussi le réglage « réduire les animations » de votre système.",
    fermer: "Fermer"
  };
  var CLES = ["texte", "contraste", "animations"];
  var etat = { texte: false, contraste: false, animations: false };

  function lire() {
    try {
      var v = JSON.parse(window.localStorage.getItem(CLE) || "{}") || {};
      CLES.forEach(function (k) { etat[k] = !!v[k]; });
    } catch (e) { /* stockage indisponible : préférences par défaut */ }
  }
  function ecrire() {
    try { window.localStorage.setItem(CLE, JSON.stringify(etat)); } catch (e) { /* ignoré */ }
  }
  function appliquer() {
    var r = document.documentElement;
    r.classList.toggle("a11y-texte", etat.texte);
    r.classList.toggle("a11y-contraste", etat.contraste);
    r.classList.toggle("a11y-anim", etat.animations);
    var d = document.getElementById("a11y");
    if (d) {
      CLES.forEach(function (k) {
        var b = d.querySelector('[data-a11y="' + k + '"]');
        if (b) b.setAttribute("aria-checked", etat[k] ? "true" : "false");
      });
    }
  }

  function construire() {
    var d = document.createElement("dialog");
    d.className = "a11y";
    d.id = "a11y";
    d.setAttribute("aria-labelledby", "a11y-titre");
    var lignes = "";
    CLES.forEach(function (k, i) {
      lignes +=
        '<li class="a11y__ligne">' +
          '<div class="a11y__texte">' +
            '<span class="a11y__nom" id="a11y-nom-' + k + '">' + TEXTES.lignes[i][0] + '</span>' +
            '<span class="a11y__desc">' + TEXTES.lignes[i][1] + '</span>' +
          '</div>' +
          '<button class="a11y__switch" type="button" role="switch" aria-checked="false" ' +
            'aria-labelledby="a11y-nom-' + k + '" data-a11y="' + k + '">' +
            '<span class="a11y__knob"></span>' +
          '</button>' +
        '</li>';
    });
    d.innerHTML =
      '<button class="a11y__close" type="button" aria-label="' + TEXTES.fermer + '">' +
        '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="m6 6 12 12M18 6 6 18"/></svg>' +
      '</button>' +
      '<p class="a11y__eyebrow">' + TEXTES.eyebrow + '</p>' +
      '<h2 class="a11y__titre" id="a11y-titre">' + TEXTES.titre + '</h2>' +
      '<p class="a11y__intro">' + TEXTES.intro + '</p>' +
      '<ul class="a11y__liste">' + lignes + '</ul>' +
      '<div class="a11y__actions">' +
        '<button class="a11y__reset" type="button">' + TEXTES.reset + '</button>' +
        '<p class="a11y__note">' + TEXTES.note + '</p>' +
      '</div>';
    document.body.appendChild(d);

    d.addEventListener("click", function (ev) {
      if (ev.target === d) { d.close(); return; }
      var sw = ev.target.closest ? ev.target.closest("[data-a11y]") : null;
      if (sw) {
        var k = sw.getAttribute("data-a11y");
        if (CLES.indexOf(k) !== -1) {
          etat[k] = !etat[k];
          appliquer();
          ecrire();
        }
        return;
      }
      if (ev.target.closest && ev.target.closest(".a11y__reset")) {
        CLES.forEach(function (k2) { etat[k2] = false; });
        appliquer();
        ecrire();
        return;
      }
      if (ev.target.closest && ev.target.closest(".a11y__close")) d.close();
    });
    return d;
  }

  function ouvrir() {
    var d = document.getElementById("a11y") || construire();
    appliquer();
    if (typeof d.showModal === "function") {
      if (!d.open) d.showModal();
    } else if (!d.open) {
      d.setAttribute("open", "");
    }
  }

  function initialiser() {
    lire();
    appliquer();
    document.addEventListener("click", function (ev) {
      var t = ev.target.closest ? ev.target.closest("[data-a11y-open]") : null;
      if (!t) return;
      ev.preventDefault();
      ouvrir();
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initialiser);
  } else {
    initialiser();
  }
})();

/* ==========================================================================
   TÉRANGA-G JEUNES SÉNÉGAL — comportements d'interface
   Vanilla JS, aucune dépendance. ~5 Ko minifié.
   ========================================================================== */
(function () {
  "use strict";

  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* --- En-tête : état solide au scroll ---------------------------------- */
  var header = document.querySelector(".header");
  var hero = document.querySelector(".hero, .page-hero");

  function onScroll() {
    if (!header) return;
    var threshold = hero ? Math.min(hero.offsetHeight - 120, 420) : 40;
    header.classList.toggle("is-solid", window.scrollY > threshold);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* --- Méga-menu : clavier + survol ------------------------------------- */
  var items = Array.prototype.slice.call(document.querySelectorAll(".nav__item--has-mega"));

  function closeAll(except) {
    items.forEach(function (item) {
      if (item === except) return;
      item.classList.remove("is-open");
      var btn = item.querySelector(".nav__link");
      if (btn) btn.setAttribute("aria-expanded", "false");
    });
  }

  items.forEach(function (item) {
    var btn = item.querySelector(".nav__link");
    var panel = item.querySelector(".mega");
    if (!btn || !panel) return;
    var closeTimer;

    function open() {
      clearTimeout(closeTimer);
      closeAll(item);
      item.classList.add("is-open");
      btn.setAttribute("aria-expanded", "true");
    }
    function close() {
      item.classList.remove("is-open");
      btn.setAttribute("aria-expanded", "false");
    }

    btn.addEventListener("click", function (e) {
      e.preventDefault();
      if (item.classList.contains("is-open")) { close(); } else { open(); }
    });
    item.addEventListener("mouseenter", function () {
      if (window.matchMedia("(hover: hover)").matches) open();
    });
    item.addEventListener("mouseleave", function () {
      if (window.matchMedia("(hover: hover)").matches) {
        closeTimer = setTimeout(close, 180);
      }
    });
    item.addEventListener("focusin", function () { if (document.activeElement !== btn) open(); });
    item.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { close(); btn.focus(); }
    });
  });

  document.addEventListener("click", function (e) {
    if (!e.target.closest(".nav__item--has-mega")) closeAll(null);
  });

  /* --- Tiroir mobile ---------------------------------------------------- */
  var burger = document.querySelector(".burger");
  var drawer = document.querySelector(".drawer");
  var drawerClose = document.querySelector(".drawer__close");

  function setDrawer(open) {
    if (!drawer) return;
    drawer.classList.toggle("is-open", open);
    drawer.setAttribute("aria-hidden", open ? "false" : "true");
    document.body.style.overflow = open ? "hidden" : "";
    if (burger) burger.setAttribute("aria-expanded", open ? "true" : "false");
    if (open && drawerClose) drawerClose.focus();
  }
  if (burger) burger.addEventListener("click", function () { setDrawer(true); });
  if (drawerClose) drawerClose.addEventListener("click", function () { setDrawer(false); });
  if (drawer) {
    drawer.addEventListener("keydown", function (e) {
      if (e.key === "Escape") setDrawer(false);
    });
  }

  /* --- Révélations au scroll ------------------------------------------- */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-in");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("is-in"); });
  }

  /* --- Compteurs -------------------------------------------------------- */
  var counters = document.querySelectorAll("[data-count]");
  if (counters.length && "IntersectionObserver" in window && !reduce) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var el = entry.target;
        var target = parseFloat(el.getAttribute("data-count"));
        var suffix = el.getAttribute("data-suffix") || "";
        var start = performance.now();
        var dur = 1100;
        function tick(now) {
          var p = Math.min((now - start) / dur, 1);
          var eased = 1 - Math.pow(1 - p, 3);
          el.textContent = Math.round(target * eased).toLocaleString("fr-FR") + suffix;
          if (p < 1) requestAnimationFrame(tick);
        }
        requestAnimationFrame(tick);
        co.unobserve(el);
      });
    }, { threshold: 0.5 });
    counters.forEach(function (el) { co.observe(el); });
  }

  /* --- Sous-navigation : lien actif ------------------------------------- */
  var sublinks = document.querySelectorAll(".subnav a[href^='#']");
  if (sublinks.length) {
    var sections = Array.prototype.map.call(sublinks, function (a) {
      return document.querySelector(a.getAttribute("href"));
    });
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        sublinks.forEach(function (a) {
          a.classList.toggle("is-active", a.getAttribute("href") === "#" + entry.target.id);
        });
      });
    }, { rootMargin: "-30% 0px -60% 0px" });
    sections.forEach(function (s) { if (s) so.observe(s); });
  }

  /* --- Formulaires : repli mailto (aucun serveur, aucun tiers) ---------- */
  document.querySelectorAll("form[data-mailto]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var status = form.querySelector(".form-status");

      /* Si une URL Brevo est renseignée, on envoie chez Brevo au lieu du mailto */
      var brevo = form.getAttribute("data-brevo");
      if (brevo) {
        var donnees = new FormData(form);
        /* Brevo attend le champ EMAIL (majuscules) */
        if (!donnees.get("EMAIL") && donnees.get("email")) {
          donnees.set("EMAIL", donnees.get("email"));
        }
        if (!donnees.get("EMAIL")) {
          var champMail = form.querySelector("input[type='email']");
          if (champMail) donnees.set("EMAIL", champMail.value.trim());
        }
        fetch(brevo, { method: "POST", body: donnees, mode: "no-cors" })
          .then(function () {
            if (status) {
              status.style.color = "var(--forest)";
              status.textContent = "Merci, votre inscription est enregistrée.";
            }
            form.reset();
          })
          .catch(function () {
            if (status) {
              status.style.color = "var(--terracotta)";
              status.textContent = "L'envoi a échoué. Réessayez dans un instant.";
            }
          });
        return;
      }

      var to = form.getAttribute("data-mailto");
      var sujet = form.getAttribute("data-sujet") || "Message depuis le site";
      var lignes = [];

      function val(name) {
        var champ = form.querySelector("[name='" + name + "']");
        return champ && champ.value ? champ.value.trim() : "";
      }

      if (form.getAttribute("data-email-only")) {
        var email = val("email");
        lignes.push("Adresse : " + email);
        lignes.push("");
        lignes.push("Merci de m'inscrire à la lettre d'information de Téranga-G Jeunes Sénégal.");
      } else {
        ["nom", "email", "montant", "affectation", "sujet", "message"].forEach(function (name) {
          var valeur = val(name);
          if (valeur) lignes.push(name.charAt(0).toUpperCase() + name.slice(1) + " : " + valeur);
        });
      }

      var lien = "mailto:" + to
        + "?subject=" + encodeURIComponent(sujet)
        + "&body=" + encodeURIComponent(lignes.join("\n"));
      window.location.href = lien;
      if (status) {
        status.style.color = "var(--terracotta)";
        status.textContent = "Votre logiciel de messagerie s'ouvre. Si rien ne se passe, écrivez à " + to + ".";
      }
    });
  });

  /* --- Don : sélection du montant --------------------------------------- */
  var donOptions = document.querySelectorAll(".don-option");
  donOptions.forEach(function (btn) {
    btn.addEventListener("click", function () {
      donOptions.forEach(function (b) { b.setAttribute("aria-pressed", "false"); });
      btn.setAttribute("aria-pressed", "true");
      var field = document.querySelector("#don-montant");
      if (field) field.value = btn.getAttribute("data-amount") || "";
    });
  });



  /* --- Organigramme : déplier une fonction ----------------------------- */
  document.querySelectorAll(".poste[aria-expanded], .btile__toggle[aria-expanded]").forEach(function (bouton) {
    bouton.addEventListener("click", function () {
      var ouvert = bouton.getAttribute("aria-expanded") === "true";
      bouton.setAttribute("aria-expanded", ouvert ? "false" : "true");
      var cible = bouton.getAttribute("aria-controls");
      var liste = cible ? document.getElementById(cible) : bouton.nextElementSibling;
      if (liste) { liste.hidden = ouvert; }
    });
  });
  /* --- Fiches personnes : photo + biographie --------------------------- */
  var fiche = document.getElementById("fiche");
  if (fiche) {
    var photo = document.getElementById("fiche-photo");
    var nom = document.getElementById("fiche-nom");
    var role = document.getElementById("fiche-role");
    var pole = document.getElementById("fiche-pole");
    var bio = document.getElementById("fiche-bio");
    var note = document.getElementById("fiche-note");

    function initiales(texte) {
      return (texte || "?")
        .split(/\s+/)
        .filter(function (mot) { return mot.length > 2 && /^[A-ZÀ-Ý]/.test(mot); })
        .slice(0, 2)
        .map(function (mot) { return mot.charAt(0); })
        .join("") || "?";
    }

    document.querySelectorAll("[data-fiche-nom]").forEach(function (declencheur) {
      declencheur.addEventListener("click", function () {
        var nomTexte = declencheur.getAttribute("data-fiche-nom") || "";
        var compte = parseInt(declencheur.getAttribute("data-fiche-count") || "1", 10);
        var photos = (declencheur.getAttribute("data-fiche-photos") || "")
          .split(",").map(function (v) { return v.trim(); }).filter(Boolean);

        nom.textContent = nomTexte || "Nom à compléter";
        role.textContent = declencheur.getAttribute("data-fiche-role") || "";
        pole.textContent = declencheur.getAttribute("data-fiche-pole") || "";
        bio.textContent = declencheur.getAttribute("data-fiche-bio")
          || "Biographie à compléter : formation, parcours professionnel, années d'expérience.";

        photo.innerHTML = "";
        if (photos.length) {
          var img = document.createElement("img");
          img.alt = nomTexte;
          /* portrait détouré sur plaque sable, avec repli sur la photo d'origine */
          var detoure = photos[0].replace("/equipe/", "/equipe/detoure/");
          img.addEventListener("error", function () { img.src = photos[0]; });
          img.src = detoure;
          photo.appendChild(img);
        } else {
          photo.textContent = initiales(nomTexte);
        }

        var aBio = !!(declencheur.getAttribute("data-fiche-bio") || "").trim();
        note.textContent = photos.length
          ? (photos.length > 1 ? photos.length + " personnes" : "")
          : (compte > 1 ? compte + " personnes — photos et biographies à venir"
                        : (aBio ? "Photo à venir" : "Photo et biographie à venir"));

        if (typeof fiche.showModal === "function") { fiche.showModal(); fiche.focus(); }
      });
    });

    fiche.querySelector(".fiche__close").addEventListener("click", function () { fiche.close(); });
    fiche.addEventListener("click", function (e) {
      if (e.target === fiche) { fiche.close(); }
    });
  }
  /* --- Année dans le pied de page --------------------------------------- */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();

  /* --- Sous-titres : repli intégré (fonctionne aussi en file://) ------- */
  document.querySelectorAll("video").forEach(function (video) {
    var source = video.parentElement.querySelector('script[type="text/plain"]');
    if (!source) return;
    var piste = video.textTracks[0];

    function activer() {
      Array.prototype.forEach.call(video.textTracks, function (t) {
        if (t.label === "Français") t.mode = "showing";
      });
    }

    /* En local (file://), Chrome bloque le fichier .vtt : on le remplace par une piste intégrée */
    if (location.protocol !== "file:") { activer(); return; }

    Array.prototype.forEach.call(video.querySelectorAll('track[src$=".vtt"]'), function (t) {
      t.remove();
    });

    var url = URL.createObjectURL(new Blob([source.textContent], { type: "text/vtt" }));
    var nouvelle = document.createElement("track");
    nouvelle.kind = "subtitles";
    nouvelle.label = "Français";
    nouvelle.srclang = "fr";
    nouvelle.src = url;
    nouvelle.addEventListener("load", activer);
    video.appendChild(nouvelle);
    activer();
  });


/* --- Visionneuse : les photos s'ouvrent au lieu de se telecharger ------ */
(function () {
  var boite = document.getElementById("visionneuse");
  if (!boite) return;
  var image = boite.querySelector("img");

  document.addEventListener("click", function (e) {
    var lien = e.target.closest ? e.target.closest("[data-plein]") : null;
    if (!lien) return;
    e.preventDefault();
    var vignette = lien.querySelector("img");
    image.src = lien.getAttribute("data-plein");
    image.alt = vignette ? vignette.alt : "";
    if (typeof boite.showModal === "function") boite.showModal();
    else boite.setAttribute("open", "");
  });

  boite.addEventListener("click", function (e) {
    if (e.target === boite) boite.close();
  });
  var fermer = boite.querySelector(".visionneuse__fermer");
  if (fermer) fermer.addEventListener("click", function () { boite.close(); });
})();


/* Récit au défilement : chaque étape s'éclaire quand elle entre à l'écran */
(function () {
  var etapes = document.querySelectorAll(".recit__etape");
  if (!etapes.length || !("IntersectionObserver" in window)) {
    for (var i = 0; i < etapes.length; i++) etapes[i].classList.add("is-vu");
    return;
  }
  var obs = new IntersectionObserver(function (entrees) {
    entrees.forEach(function (e) {
      if (e.isIntersecting) e.target.classList.add("is-vu");
    });
  }, { rootMargin: "-25% 0px -35% 0px", threshold: 0.01 });
  etapes.forEach(function (el) { obs.observe(el); });
})();


/* --- Compteurs de la bande de chiffres ----------------------------------- */
(function () {
  var compteurs = document.querySelectorAll(".stat__num[data-count]");
  if (!compteurs.length) return;
  if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  if (!("IntersectionObserver" in window)) return;

  function compte(el) {
    var cible = parseInt(el.getAttribute("data-count"), 10);
    if (isNaN(cible)) return;
    var debut = null, duree = 620;
    function pas(ts) {
      if (!debut) debut = ts;
      var t = Math.min(1, (ts - debut) / duree);
      var v = Math.round(cible * (1 - Math.pow(1 - t, 3)));
      el.textContent = String(v);
      if (t < 1) requestAnimationFrame(pas);
      else el.textContent = String(cible);
    }
    el.textContent = "0";
    requestAnimationFrame(pas);
  }

  var obs = new IntersectionObserver(function (entrees) {
    entrees.forEach(function (e) {
      if (e.isIntersecting) { compte(e.target); obs.unobserve(e.target); }
    });
  }, { threshold: 0.6 });
  compteurs.forEach(function (c) { obs.observe(c); });
})();

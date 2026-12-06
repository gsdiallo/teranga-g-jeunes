/* Assistante Téranga-G — accueil des visiteurs, FAQ déterministe.
   Aucune clé, aucune requête réseau, aucun contenu stocké.
   Les images de pose sont optionnelles : sans elles, la médaille du logo s'affiche. */
(function () {
  "use strict";

  var SCRIPT = document.currentScript;
  var IMG = SCRIPT ? new URL("../img/assistante/", SCRIPT.src).href : "assets/img/assistante/";
  var LOGO = SCRIPT ? new URL("../img/favicon.png", SCRIPT.src).href : "assets/img/favicon.png";

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function norm(s) {
    return String(s).toLowerCase()
      .normalize ? String(s).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "")
        : String(s).toLowerCase();
  }

  /* --- Ce qu'elle sait : les sept programmes et les séjours ------------- */

  var FAQ = [
    {
      id: "sejours",
      kw: ["sejour", "sejours", "rupture", "placement", "accueil", "cometes", "sisyphe", "lieu de vie"],
      a: "Les séjours de rupture s'appellent <strong>Les Comètes de Sisyphe</strong> : deux lieux de vie de sept places chacun — en Savoie et sur la Petite Côte — pour quatorze jeunes de 10 à 21 ans relevant d'une mesure de protection, sur un parcours de six mois renouvelable.",
      links: [["sejours-de-rupture.html", "La page des séjours"]]
    },
    {
      id: "equipe",
      kw: ["equipe", "encadrement", "educateur", "educateurs", "maitresse", "nuit", "quotidien"],
      a: "Chaque jeune est suivi par deux éducateurs, vingt-quatre heures sur vingt-quatre et sept jours sur sept. L'équipe réunit éducateurs familiaux, maîtresses de maison, veilleurs de nuit, instituteur et équipe médicale.",
      links: [["sejours-de-rupture.html", "Le cadre des séjours"], ["equipe.html", "L'équipe"]]
    },
    {
      id: "education",
      kw: ["ecole", "education", "scolarite", "formation", "apprentissage", "classe", "institutrice"],
      a: "L'école et la formation professionnelle ouvrent la voie : scolarité, remise à niveau, orientation, formation qualifiante. C'est le premier des sept axes.",
      links: [["programmes.html#education", "Éducation et formation"]]
    },
    {
      id: "sport",
      kw: ["sport", "basket", "xamtu", "xamle", "sport-etudes", "baby basket", "football", "entrainement"],
      a: "Le sport est un outil d'insertion et de reconnaissance sociale : l'académie <strong>Xamtu-Xamlé</strong>, la section sport-études et le Baby Basket pour les plus jeunes. On y apprend la discipline, l'appartenance et la confiance en soi.",
      links: [["programmes.html#sport-etudes", "Sport et académie"]]
    },
    {
      id: "resilience",
      kw: ["resilience", "metier", "metiers", "couture", "commerce", "numerique", "emploi", "revenu", "formation pro"],
      a: "La résilience économique prépare un métier, un revenu et une place dans la chaîne de production : ateliers couture, commerce, numérique et métiers manuels.",
      links: [["programmes.html#resilience", "Résilience économique"]]
    },
    {
      id: "sante",
      kw: ["sante", "soins", "medical", "medecin", "tambali", "depistage", "psychologue", "maladie"],
      a: "La santé communautaire prend soin du corps et de l'esprit, du repérage à l'accompagnement. Le projet pilote <strong>TÀMBALI</strong> teste un dispositif de dépistage précoce des troubles du neurodéveloppement.",
      links: [["programmes.html#sante", "Santé communautaire"]]
    },
    {
      id: "prevention",
      kw: ["prevention", "deviance", "deviances", "risque", "rue", "delinquance", "drogue"],
      a: "La prévention des déviances sociales réduit les comportements à risque par l'éducation, l'écoute et des cadres de vie qui donnent des repères — aux jeunes comme aux professionnels qui les encadrent.",
      links: [["programmes.html#prevention", "Prévention des déviances"]]
    },
    {
      id: "citoyennete",
      kw: ["citoyennete", "engagement", "participation", "droits", "devoirs", "citoyen"],
      a: "La participation citoyenne : les jeunes sont partie prenante de toutes les actions qui les concernent. Leur point de vue fait partie de la décision comme du projet.",
      links: [["programmes.html#citoyennete", "Participation citoyenne"]]
    },
    {
      id: "alterite",
      kw: ["alterite", "interculturalite", "rencontre", "difference", "france", "senegal", "culture"],
      a: "L'altérité et l'interculturalité : la rencontre avec l'autre fait partie de la vie quotidienne, entre le Sénégal et la France. C'est une manière d'apprendre son identité avec les autres.",
      links: [["programmes.html#alterite", "Altérité et interculturalité"]]
    },
    {
      id: "programmes",
      kw: ["programme", "programmes", "axes", "sept", "7 axes", "action", "actions"],
      a: "Sept programmes, un seul parcours : éducation et formation, sport, résilience économique, santé communautaire, prévention des déviances, citoyenneté, altérité.",
      links: [["programmes.html", "Les sept programmes"]]
    },
    {
      id: "ou",
      kw: ["ou", "adresse", "mbour", "saly", "dakar", "siege", "locales", "localises", "situe", "situes",
        "etes-vous", "etes", "trouver", "venir", "rendre"],
      a: "Nous sommes à Dakar — Résidence Amina, Sipres II Prolongé, Sud Foire — et sur le terrain à Mbour et Saly. Téléphone : +221 33 801 7178.",
      links: [["contact.html", "Nous contacter"]]
    },
    {
      id: "don",
      kw: ["don", "donner", "donation", "soutenir", "soutien", "argent", "virement", "aider"],
      a: "Un don ponctuel ou régulier finance directement les programmes : repas, scolarité, santé, encadrement sportif. La page Agir détaille les façons de donner.",
      links: [["agir.html#donner", "Faire un don"]]
    },
    {
      id: "benevolat",
      kw: ["benevole", "benevolat", "volontaire", "temps", "competence", "stage"],
      a: "Le bénévolat, c'est du temps ou une compétence : accompagnement scolaire, communication, comptabilité, terrain. Écrivez-nous en disant ce que vous savez faire.",
      links: [["agir.html#benevolat", "Devenir bénévole"]]
    },
    {
      id: "partenaire",
      kw: ["partenaire", "partenariat", "entreprise", "fondation", "mecenat", "collectivite", "subvention"],
      a: "Collectivités, écoles, centres de santé, associations, entreprises et fondations : nous construisons des réponses communes. La page Agir présente le cadre.",
      links: [["agir.html#partenaires", "Devenir partenaire"]]
    },
    {
      id: "equipe_page",
      kw: ["qui", "bureau", "president", "tresorier", "secretaire", "gouvernance", "association"],
      a: "L'association est née le 12 juin 2025 à Dakar. Le bureau exécutif et le conseil d'administration sont présentés sur la page L'association.",
      links: [["a-propos.html", "Qui nous sommes"], ["equipe.html", "L'équipe"]]
    }
  ];

  /* Sujets sur lesquels elle ne répond jamais elle-même. */
  var SENSIBLE = ["signal", "signaler", "signalement", "danger", "abus", "maltraitance", "violence", "urgence", "menace", "harcel", "inquiet", "peur"];
  var REPONSE_SENSIBLE =
    "Je ne traite pas ce sujet dans la conversation : il doit aller à une personne.<br><br>" +
    "Écrivez à <a href=\"mailto:protection@teranga-g-jeunes.org\">protection@teranga-g-jeunes.org</a> " +
    "ou appelez le <a href=\"tel:+221338017178\">+221 33 801 7178</a> en demandant le point focal protection.<br><br>" +
    "En cas de danger immédiat pour un enfant, alertez d'abord les services d'urgence, puis informez-nous.";

  function linksHTML(entry) {
    var links = entry.links || [];
    if (!links.length) return "";
    return '<div class="ta-links">' + links.map(function (l) {
      return '<a href="' + esc(l[0]) + '">' + esc(l[1]) + " →</a>";
    }).join("") + "</div>";
  }

  function findEntry(q) {
    var n = norm(q);
    if (!n) return null;
    for (var s = 0; s < SENSIBLE.length; s++) {
      if (n.indexOf(SENSIBLE[s]) !== -1) return { id: "sensible", sensible: true };
    }
    var best = null, bestScore = 0;
    FAQ.forEach(function (e) {
      var score = 0;
      e.kw.forEach(function (k) {
        var nk = norm(k);
        if (nk.length > 2 && n.indexOf(nk) !== -1) score += nk.length > 5 ? 3 : 2;
      });
      if (score > bestScore) { bestScore = score; best = e; }
    });
    return bestScore >= 2 ? best : null;
  }

  /* --- Le widget -------------------------------------------------------- */

  var wrap = document.createElement("div");
  wrap.className = "ta";
  wrap.innerHTML =
    '<button class="ta-launcher" type="button" aria-label="Ouvrir la conversation avec Aïda" aria-expanded="false">' +
      '<span class="ta-launcher__fig">' +
        '<img class="ta-launcher__img" alt="" width="96" height="128" hidden>' +
        '<span class="ta-launcher__medaille"><img src="' + esc(LOGO) + '" alt="" width="52" height="52"></span>' +
      '</span>' +
      '<span class="ta-launcher__label">Une question ?</span>' +
    '</button>' +
    '<section class="ta-panel" role="dialog" aria-label="Aïda, assistante virtuelle" aria-modal="false" hidden>' +
      '<header class="ta-head">' +
        '<span class="ta-head__fig"><img class="ta-avatar" alt="" width="38" height="52" hidden>' +
          '<span class="ta-head__medaille"><img src="' + esc(LOGO) + '" alt="" width="26" height="26"></span></span>' +
        '<div class="ta-head__text"><strong>Aïda</strong><span>Assistante virtuelle</span></div>' +
        '<button class="ta-close" type="button" aria-label="Fermer">×</button>' +
      '</header>' +
      '<div class="ta-messages" role="log" aria-live="polite"></div>' +
      '<div class="ta-chips"></div>' +
      '<form class="ta-form">' +
        '<label class="sr-only" for="ta-input">Votre question</label>' +
        '<input id="ta-input" class="ta-input" type="text" autocomplete="off" placeholder="Votre question…" maxlength="300">' +
        '<button class="ta-send" type="submit" aria-label="Envoyer">' +
          '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>' +
        '</button>' +
      '</form>' +
      '<p class="ta-note">Aïda répond automatiquement. Pour une question personnelle, <a href="contact.html">écrivez-nous</a>.</p>' +
    '</section>';
  document.body.appendChild(wrap);

  var launcher = wrap.querySelector(".ta-launcher");
  var panel = wrap.querySelector(".ta-panel");
  var messages = wrap.querySelector(".ta-messages");
  var chips = wrap.querySelector(".ta-chips");
  var form = wrap.querySelector(".ta-form");
  var input = wrap.querySelector(".ta-input");
  var closeBtn = wrap.querySelector(".ta-close");
  var imgL = wrap.querySelector(".ta-launcher__img");
  var imgA = wrap.querySelector(".ta-avatar");
  /* Les poses sont optionnelles : un seul essai, puis on garde la médaille. */
  var POSES = null;

  function setFigure(name) {
    if (!imgL || POSES === false) return;
    var src = IMG + name + ".webp";
    if (imgL.getAttribute("src") !== src) {
      imgL.src = src;
      imgA.src = src;
      imgL.hidden = false;
      imgA.hidden = false;
      wrap.classList.add("has-figure");
    }
  }
  imgL.addEventListener("load", function () { POSES = true; });
  imgL.addEventListener("error", function () {
    POSES = false;
    imgL.hidden = true;
    imgA.hidden = true;
    wrap.classList.remove("has-figure");
  });

  var REST_MS = 30000;
  var restTimer = null;
  function scheduleRest() {
    clearTimeout(restTimer);
    if (panel.classList.contains("is-open")) return;
    restTimer = setTimeout(function () {
      if (panel.classList.contains("is-open")) return;
      launcher.classList.add("is-resting");
      setFigure("assise");
    }, REST_MS);
  }
  function wake() {
    launcher.classList.remove("is-resting");
    setFigure("debout");
    scheduleRest();
  }

  function scrollDown() { messages.scrollTop = messages.scrollHeight; }

  function addBot(html) {
    var el = document.createElement("div");
    el.className = "ta-msg ta-msg--bot";
    el.innerHTML = html;
    messages.appendChild(el);
    scrollDown();
  }
  function addUser(text) {
    var el = document.createElement("div");
    el.className = "ta-msg ta-msg--user";
    el.textContent = text;
    messages.appendChild(el);
    scrollDown();
  }

  function renderChips(list) {
    chips.innerHTML = "";
    (list || []).forEach(function (q) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "ta-chip";
      b.textContent = q;
      b.addEventListener("click", function () { send(q); });
      chips.appendChild(b);
    });
  }

  function answer(question) {
    var entry = findEntry(question);
    if (entry && entry.sensible) {
      addBot(REPONSE_SENSIBLE);
      renderChips(["Les séjours de rupture", "Comment aider ?"]);
      return;
    }
    if (entry) {
      setFigure(question.length > 24 ? "lit" : "repond");
      addBot("<p>" + entry.a + "</p>" + linksHTML(entry));
      setTimeout(function () { if (!panel.classList.contains("is-open")) setFigure("debout"); }, 2200);
    } else {
      setFigure("repond");
      addBot("<p>Je n'ai pas la réponse dans mes fiches. Posez-moi une question sur les sept programmes " +
        "ou sur les séjours de rupture — ou <a href=\"contact.html\">écrivez-nous</a>, nous répondons sous 48 heures.</p>");
    }
    renderChips(["Les séjours de rupture", "Les sept programmes", "Où êtes-vous ?"]);
  }

  function send(text) {
    var q = (text || "").trim();
    if (!q) return;
    addUser(q);
    input.value = "";
    setFigure("ecrit");
    setTimeout(function () { answer(q); }, 420);
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    send(input.value);
  });

  function openPanel() {
    panel.hidden = false;
    panel.classList.add("is-open");
    launcher.setAttribute("aria-expanded", "true");
    wrap.classList.add("is-open");
    wake();
    if (!messages.childElementCount) {
      addBot("<p>Bonjour et bienvenue. Je suis <strong>Aïda</strong>, l'assistante virtuelle de " +
        "Téranga-G Jeunes Sénégal. Je réponds à vos questions sur nos <strong>sept programmes</strong> " +
        "et sur les <strong>séjours de rupture</strong>.</p>");
      renderChips(["Les séjours de rupture", "Les sept programmes", "Comment aider ?"]);
    }
    input.focus();
    layoutPanel();
  }
  function closePanel() {
    panel.classList.remove("is-open");
    panel.hidden = true;
    launcher.setAttribute("aria-expanded", "false");
    wrap.classList.remove("is-open");
    setFigure("debout");
    scheduleRest();
  }
  launcher.addEventListener("click", function (e) {
    if (wrap.dataset.suppress === "1") { e.preventDefault(); e.stopPropagation(); return; }
    if (panel.classList.contains("is-open")) closePanel(); else openPanel();
  });
  closeBtn.addEventListener("click", closePanel);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && panel.classList.contains("is-open")) closePanel();
  });

  /* --- Déplacement : souris, doigt, position mémorisée ------------------- */

  var POS_KEY = "teranga.assistante.pos.v1";
  var dragging = false, moved = false, sx = 0, sy = 0, ox = 0, oy = 0;

  function clamp(v, min, max) { return Math.min(Math.max(v, min), max); }
  function bounds() {
    var w = wrap.offsetWidth || 104, h = wrap.offsetHeight || 140;
    return { maxX: Math.max(8, window.innerWidth - w - 12), maxY: Math.max(8, window.innerHeight - h - 12) };
  }
  function layoutPanel() {
    if (panel.hidden) return;
    var r = wrap.getBoundingClientRect();
    var pw = Math.min(392, window.innerWidth - 20);
    var ph = Math.min(600, window.innerHeight - 40);
    panel.style.left = clamp(r.left, 10, Math.max(10, window.innerWidth - pw - 10)) + "px";
    panel.style.right = "auto";
    panel.style.height = ph + "px";
    var top = r.top > window.innerHeight / 2 ? Math.max(10, r.top - 14 - ph)
      : Math.min(r.bottom + 14, Math.max(10, window.innerHeight - ph - 10));
    panel.style.top = top + "px";
    panel.style.bottom = "auto";
  }
  function place(x, y, remember) {
    var b = bounds();
    x = clamp(x, 8, b.maxX);
    y = clamp(y, 8, b.maxY);
    wrap.style.left = x + "px";
    wrap.style.top = y + "px";
    wrap.style.right = "auto";
    wrap.style.bottom = "auto";
    wrap.classList.add("is-placed");
    layoutPanel();
    if (remember) {
      try { localStorage.setItem(POS_KEY, JSON.stringify({ x: Math.round(x), y: Math.round(y) })); } catch (e) {}
    }
  }
  function resetPos() {
    try { localStorage.removeItem(POS_KEY); } catch (e) {}
    wrap.classList.remove("is-placed");
    wrap.style.left = wrap.style.top = "";
    panel.style.left = panel.style.top = panel.style.height = "";
  }

  launcher.addEventListener("pointerdown", function (e) {
    if (e.pointerType === "mouse" && e.button !== 0) return;
    var r = wrap.getBoundingClientRect();
    sx = e.clientX; sy = e.clientY; ox = r.left; oy = r.top;
    moved = false; dragging = true;
    wrap.classList.add("is-dragging");
    try { launcher.setPointerCapture(e.pointerId); } catch (err) {}
  });
  launcher.addEventListener("pointermove", function (e) {
    if (!dragging) return;
    var dx = e.clientX - sx, dy = e.clientY - sy;
    if (!moved && Math.abs(dx) + Math.abs(dy) < 7) return;
    moved = true;
    e.preventDefault();
    place(ox + dx, oy + dy, false);
  });
  function endDrag() {
    if (!dragging) return;
    dragging = false;
    wrap.classList.remove("is-dragging");
    if (moved) {
      var r = wrap.getBoundingClientRect();
      place(r.left, r.top, true);
      wrap.dataset.suppress = "1";
      setTimeout(function () { delete wrap.dataset.suppress; }, 350);
    }
  }
  launcher.setAttribute("title", "Glissez-moi pour me déplacer — cliquez pour discuter");
  launcher.addEventListener("dragstart", function (e) { e.preventDefault(); });
  launcher.addEventListener("pointerup", endDrag);

  /* Repli pour les navigateurs ou environnements ou les Pointer Events
     ne partent pas : on refait le glissement avec les evenements souris. */
  var pointeurVu = false, sourisSecours = false;
  launcher.addEventListener("pointerdown", function () { pointeurVu = true; }, true);

  launcher.addEventListener("mousedown", function (e) {
    if (pointeurVu || (e.button !== 0 && e.button !== undefined)) return;
    var r = wrap.getBoundingClientRect();
    sx = e.clientX; sy = e.clientY; ox = r.left; oy = r.top;
    moved = false; dragging = true; sourisSecours = true;
    wrap.classList.add("is-dragging");
    e.preventDefault();
  });
  document.addEventListener("mousemove", function (e) {
    if (!sourisSecours || !dragging) return;
    var dx = e.clientX - sx, dy = e.clientY - sy;
    if (!moved && Math.abs(dx) + Math.abs(dy) < 7) return;
    moved = true;
    e.preventDefault();
    place(ox + dx, oy + dy, false);
  });
  document.addEventListener("mouseup", function () {
    if (!sourisSecours) return;
    sourisSecours = false;
    endDrag();
  });
  document.addEventListener("selectstart", function (e) { if (dragging) e.preventDefault(); });
  launcher.addEventListener("pointercancel", endDrag);
  window.addEventListener("pointerup", endDrag, true);
  window.addEventListener("blur", endDrag);
  launcher.addEventListener("contextmenu", function (e) { e.preventDefault(); resetPos(); });
  window.addEventListener("resize", function () {
    if (wrap.classList.contains("is-placed")) {
      var r = wrap.getBoundingClientRect();
      place(r.left, r.top, false);
    }
  });

  (function restore() {
    var saved = null;
    try { saved = JSON.parse(localStorage.getItem(POS_KEY) || "null"); } catch (e) {}
    if (saved && typeof saved.x === "number" && typeof saved.y === "number") place(saved.x, saved.y, false);
  })();

  setFigure("debout");
  scheduleRest();
})();

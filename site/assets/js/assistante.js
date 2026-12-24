/* Assistante Téranga-G — accueil des visiteurs, FAQ déterministe.
   Aucune clé, aucune requête réseau, aucun contenu stocké.
   Les images de pose sont optionnelles : sans elles, la médaille du logo s'affiche. */
(function () {
  "use strict";

  var SCRIPT = document.currentScript;
  var IMG = SCRIPT ? new URL("../img/assistante/", SCRIPT.src).href : "assets/img/assistante/";
  /* Incrémenter dès qu\'une pose change : contourne le cache du navigateur. */
  var IMG_V = "20261217a";
  var LOGO = SCRIPT ? new URL("../img/favicon.png", SCRIPT.src).href : "assets/img/favicon.png";
  var AVATAR = IMG + "avatar.webp";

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

  /* --- Ce qu'elle sait : tout le site ---------------------------------- */

  var FAQ = [
    {
      id: "politesse",
      kw: ["bonjour", "salut", "bonsoir", "coucou", "hello", "salam", "bonne journee", "bonne soiree"],
      a: "Bonjour et bienvenue ! Je suis Aïda, l'assistante de Téranga-G Jeunes Sénégal. Je peux vous renseigner sur les sept programmes, les séjours de remobilisation, les dons, le bénévolat, la gouvernance et les documents de l'association.",
      links: [["programmes.html", "Les sept programmes"]]
    },
    {
      id: "remerciement",
      kw: ["merci", "au revoir", "a bientot", "bonne continuation", "super", "parfait", "d'accord"],
      a: "Avec plaisir. Je reste à votre disposition — et si votre question demande une personne, écrivez-nous : nous répondons sous 48 à 72 heures ouvrées.",
      links: [["contact.html", "Nous écrire"]]
    },
    /* Identité */
    {
      id: "association",
      kw: ["teranga", "association", "presentation", "presenter", "qu'est-ce que", "qui etes", "existe", "creee", "creation"],
      a: "<strong>Téranga-G Jeunes Sénégal</strong> est la branche sénégalaise de Téranga-G Jeunes, installée à Lyon. Association à but non lucratif régie par le Code des obligations civiles et commerciales du Sénégal, créée le <strong>12 juin 2025 à Dakar</strong>, pour une durée illimitée. Sept programmes, trois sites : Dakar (siège), Mbour (antenne), Saly (maison de remobilisation).",
      links: [["a-propos.html", "Qui nous sommes"]]
    },
    {
      id: "legal",
      kw: ["recepisse", "ninea", "numero", "legal", "legale", "declaree", "reconnue", "association reconnue",
        "official", "enregistree", "registre", "association declaree"],
      a: "Association déclarée : <strong>récépissé n° 022593</strong> du 24 juillet 2025, <strong>NINEA 12664224</strong>, création le 12 juin 2025, siège à Dakar. Les statuts sont téléchargeables sur la page Transparence.",
      links: [["transparence.html", "Identité légale"]]
    },
    {
      id: "france",
      kw: ["france", "lyon", "branche", "deux associations", "francais", "paris"],
      a: "Deux associations, un même projet : Téranga-G Jeunes à Lyon, et sa branche sénégalaise à Dakar. Les séjours se déroulent entre la Savoie, en France, et la Petite Côte, au Sénégal.",
      links: [["a-propos.html", "La relation France – Sénégal"]]
    },
    {
      id: "sites",
      kw: ["sites", "mbour", "saly", "dakar", "siege", "antenne", "maison de remobilisation", "locaux", "bureaux", "adresse",
        "ou", "situe", "situes", "situee", "localisation", "trouver", "venir", "situees"],
      a: "Trois lieux : <strong>Dakar</strong> (siège, Résidence Amina, SIPRES II Prolongé, Sud Foire), <strong>Mbour</strong> (antenne opérationnelle, programmes et équipes de terrain) et <strong>Saly</strong> (maison de remobilisation et centre de ressources éducatives).",
      links: [["contact.html", "Nous situer"]]
    },
    {
      id: "publics",
      kw: ["public", "jeunes", "enfants", "ages", "age", "adolescents", "accueillez", "beneficiaires", "protection de l'enfance", "mesure"],
      a: "Nous accueillons des enfants confiés, des adolescents en remobilisation et de jeunes majeurs vulnérables — de <strong>10 à 21 ans</strong> pour les séjours, relevant d'une mesure de protection de l'enfance et présentant des difficultés multiples.",
      links: [["sejours-de-remobilisation.html", "Le dispositif"]]
    },
    {
      id: "chiffres",
      kw: ["chiffres", "combien", "nombre", "statistiques", "bilan", "2026", "premiere annee"],
      a: "Repères 2026 : <strong>2 pays</strong>, <strong>7 axes d'intervention</strong>, <strong>3 sites</strong> au Sénégal, et une première année consacrée aux fondations. Les indicateurs (jeunes accompagnés, participation, partenariats, satisfaction des familles) seront publiés dans le rapport d'activité 2026.",
      links: [["impact.html", "Impact et repères"]]
    },
    {
      id: "valeurs",
      kw: ["valeurs", "approche", "methode", "conviction", "philosophie", "principe", "pourquoi"],
      a: "Un besoin, une réponse, une preuve : nous ne multiplions pas les activités, nous construisons des réponses lisibles, évaluables et transmissibles — pour que chaque jeune puisse dire ce qui a changé.",
      links: [["a-propos.html", "Vision et valeurs"]]
    },

    /* Les sept programmes */
    {
      id: "programmes",
      kw: ["programme", "programmes", "axes", "sept", "7 axes", "que faites", "actions", "activites"],
      a: "Sept programmes : <strong>séjours de remobilisation</strong>, <strong>éducation et sport</strong>, <strong>prévention des déviances</strong>, <strong>santé communautaire</strong>, <strong>participation citoyenne</strong>, <strong>altérité et interculturalité</strong>, <strong>résilience économique</strong>. Ce ne sont pas sept silos : un même jeune est souvent accompagné sur plusieurs axes.",
      links: [["programmes.html", "Les sept programmes"]]
    },
    {
      id: "sejours",
      kw: ["sejour", "sejours", "remobilisation", "rupture", "cometes", "sisyphe", "placement", "eloigner", "lieu de vie"],
      a: "Les séjours de remobilisation s'appellent <strong>Les Comètes de Sisyphe</strong> : deux lieux de vie et d'accueil de <strong>sept places</strong> chacun — dont deux réservées au répit ponctuel —, <strong>quatorze jeunes de 10 à 21 ans</strong> relevant d'une mesure de protection, et un parcours de <strong>six mois renouvelable</strong>, entre la Savoie et la Petite Côte.",
      links: [["sejours-de-remobilisation.html", "La page des séjours"], ["journal-cometes-de-sisyphe.html", "L'article de fond"]]
    },
    {
      id: "sejours-pourquoi",
      kw: ["pourquoi le senegal", "senegal", "immersion", "depaysement", "culturel", "eloignement"],
      a: "Le Sénégal s'appuie sur trois réalités : une <strong>immersion culturelle forte</strong> qui déplace les repères, un <strong>cadre éducatif structuré</strong> (ateliers, sport, culture, actions solidaires) et un <strong>encadrement professionnel</strong> avec éducateurs spécialisés, suivi psychologique et coordination avec les autorités françaises.",
      links: [["sejours-de-remobilisation.html", "Pourquoi le Sénégal"]]
    },
    {
      id: "sejours-encadrement",
      kw: ["encadrement", "encadre", "encadrer", "encadres", "educateur", "educateurs", "equipe", "nuit", "veilleur", "quotidien", "adultes"],
      a: "Chaque jeune est suivi par <strong>deux éducateurs, 24 heures sur 24 et 7 jours sur 7</strong>. L'équipe réunit éducateurs familiaux, maîtresses de maison, veilleurs de nuit, instituteur et une équipe médicale — psychiatre, infirmier, psychologue.",
      links: [["sejours-de-remobilisation.html", "L'équipe du séjour"], ["equipe.html", "Les métiers"]]
    },
    {
      id: "sejours-retour",
      kw: ["retour", "apres", "apres le sejour", "que se passe", "ensuite", "reinsertion", "reinserer", "fin du sejour", "projet de vie"],
      a: "Le retour est préparé dès le premier jour : bilan du séjour et plan d'action pour la réinsertion, construits avec le jeune et les partenaires. Le séjour a un début, un cadre et une fin.",
      links: [["sejours-de-remobilisation.html", "Objectifs et retour"]]
    },
    {
      id: "sejours-contact",
      kw: ["inscrire", "orienter", "adresser un jeune", "dossier", "admission", "place disponible", "integrer"],
      a: "L'accueil relève d'une mesure de protection et d'une orientation institutionnelle : écrivez à <a href=\"mailto:sejours@teranga-g-jeunes.org\">sejours@teranga-g-jeunes.org</a> ou appelez le +221 33 801 7175. Nous étudions chaque situation avec les services concernés.",
      links: [["sejours-de-remobilisation.html", "Le dispositif"], ["contact.html", "Nous écrire"]]
    },
    {
      id: "education",
      kw: ["ecole", "education", "scolarite", "formation", "apprentissage", "classe", "instituteur", "talibes", "eleves"],
      a: "L'école et la formation professionnelle ouvrent la voie : scolarité, remise à niveau, orientation, formation qualifiante. Le programme phare est l'<strong>académie de basketball Xamtu-Xamlé</strong> ; le budget prévisionnel couvre 200 talibés, 600 élèves et 80 enfants en Baby Basket.",
      links: [["programmes.html#education", "Éducation et formation"]]
    },
    {
      id: "sport",
      kw: ["sport", "basket", "basketball", "xamtu", "xamle", "sport-etudes", "baby basket", "entrainement", "football"],
      a: "Le sport est un outil d'insertion et de reconnaissance sociale : l'académie <strong>Xamtu-Xamlé</strong>, la section sport-études et le <strong>Baby Basket</strong> pour les 4-5 ans. On y apprend la discipline, l'appartenance et la confiance en soi.",
      links: [["programmes.html#sport-etudes", "Sport et académie"]]
    },
    {
      id: "resilience",
      kw: ["resilience", "metier", "metiers", "couture", "commerce", "numerique", "emploi", "revenu", "formation professionnelle", "atelier"],
      a: "La résilience économique prépare un métier, un revenu et une place dans la chaîne de production : ateliers <strong>couture, commerce, numérique, agriculture, métiers manuels</strong>. L'objectif : sortir de l'assistance et tenir debout.",
      links: [["programmes.html#resilience", "Résilience économique"]]
    },
    {
      id: "sante",
      kw: ["sante", "soin", "soins", "medical", "medecin", "maladie", "depistage", "psychologue", "psychiatre", "infirmier"],
      a: "La santé communautaire prend soin du corps et de l'esprit, du repérage à l'accompagnement : soins de proximité, prévention, accompagnement des familles. La santé est une condition d'apprentissage, pas un supplément.",
      links: [["programmes.html#sante", "Santé communautaire"]]
    },
    {
      id: "tambali",
      kw: ["tambali", "villages", "neurodeveloppement", "autisme", "handicap", "depistage precoce"],
      a: "<strong>TÀMBALI</strong> est le projet de santé communautaire : <strong>15 mois</strong>, <strong>12 villages</strong>, <strong>2 000 enfants repérés</strong> et <strong>80 professionnels formés</strong>, pour un budget de 56 710 000 FCFA. Il teste un dispositif de dépistage précoce des troubles du neurodéveloppement.",
      links: [["programmes.html#sante", "TÀMBALI"]]
    },
    {
      id: "prevention",
      kw: ["prevention", "deviance", "deviances", "delinquance", "drogue", "rue", "risque", "bienveillance"],
      a: "La prévention des déviances sociales réduit les comportements à risque par l'éducation, l'écoute et des cadres de vie qui donnent des repères — repérer tôt, encadrer, proposer une autre trajectoire : la rue ne doit pas être la seule issue.",
      links: [["programmes.html#prevention", "Prévention et bienveillance"]]
    },
    {
      id: "citoyennete",
      kw: ["citoyennete", "engagement", "participation", "droits", "devoirs", "citoyen", "democratie"],
      a: "La participation citoyenne : les jeunes sont partie prenante des actions qui les concernent — apprendre à prendre sa place dans la cité et à s'y faire entendre. Leur point de vue fait partie de la décision.",
      links: [["programmes.html#citoyennete", "Participation citoyenne"]]
    },
    {
      id: "alterite",
      kw: ["alterite", "interculturalite", "difference", "rencontre", "migration", "identite", "diversite"],
      a: "L'altérité et l'interculturalité : rencontrer l'autre, comprendre sa différence, vivre ensemble. C'est le contraire exact de la relégation — et cela s'apprend au quotidien, entre le Sénégal et la France.",
      links: [["programmes.html#alterite", "Altérité et interculturalité"]]
    },

    /* Dons et argent */
    {
      id: "don",
      kw: ["don", "dons", "donner", "donation", "soutenir", "soutien", "argent", "financer", "contribuer"],
      a: "Un don, ponctuel ou régulier, finance les programmes validés par l'Assemblée générale. Chaque don est <strong>affecté à un programme</strong> selon le budget approuvé, et un <strong>reçu</strong> vous est adressé, quel qu'en soit le montant.",
      links: [["agir.html#donner", "Faire un don"]]
    },
    {
      id: "don-ou-va",
      kw: ["ou va l'argent", "repartition", "pourcentage", "78", "frais de structure", "utilisation"],
      a: "<strong>78 %</strong> vont directement aux programmes (repas, scolarité, santé, encadrement sportif), <strong>14 %</strong> à la coordination et au suivi des jeunes, <strong>8 %</strong> aux frais de structure (comptabilité, assurances, banque). Cette répartition est présentée chaque année à l'Assemblée générale.",
      links: [["transparence.html", "Où va l'argent"]]
    },
    {
      id: "don-moyens",
      kw: ["payer", "paiement", "wave", "orange money", "carte", "virement", "ecobank", "iban", "en ligne"],
      a: "Le paiement en ligne n'est pas encore ouvert. Moyens prévus : <strong>Wave, Orange Money, carte bancaire, virement (Ecobank)</strong> ; un don en ligne sera possible à partir de 2027. En attendant, écrivez-nous depuis la page Agir : nous vous envoyons les coordonnées et un reçu.",
      links: [["agir.html#donner", "Donner maintenant"]]
    },
    {
      id: "don-montants",
      kw: ["combien donner", "combien coute", "montant", "5000", "15000", "50000", "prix", "cout", "coute", "euros"],
      a: "Trois repères : <strong>5 000 FCFA</strong> (7,60 € · 8 $) un kit scolaire ; <strong>15 000 FCFA</strong> (22,90 € · 25 $) une journée d'activité ; <strong>50 000 FCFA</strong> (76,20 € · 82 $) un accompagnement. Parité fixe : 1 € = 655,957 FCFA.",
      links: [["agir.html#donner", "Choisir un montant"]]
    },
    {
      id: "parrainage",
      kw: ["parrainage", "parrainer", "parrain", "filleul", "adopter un enfant"],
      a: "Le parrainage individuel n'est <strong>pas encore possible</strong> : il demande un cadre juridique et un suivi que nous ne pouvons pas garantir aujourd'hui. Il est à l'étude pour 2027. Un don affecté à un programme produit le même effet, sans lien individuel avec un enfant.",
      links: [["faq.html", "Les questions fréquentes"]]
    },
    {
      id: "budget",
      kw: ["budget", "budgets", "financement", "enveloppe", "fcfa", "cout du programme"],
      a: "Budgets prévisionnels : <strong>académie Xamtu-Xamlé 265 360 000 FCFA</strong> sur 36 mois (pilote de 12 mois) et <strong>TÀMBALI 56 710 000 FCFA</strong> sur 15 mois. Les séjours de remobilisation sont financés sur dons affectés.",
      links: [["transparence.html", "Budget des programmes"]]
    },
    {
      id: "fiscalite",
      kw: ["fiscal", "fiscale", "deduction", "deductible", "impot", "recu fiscal", "reduction d'impot"],
      a: "Nous délivrons un reçu pour tout don. La déduction fiscale dépend du pays de résidence du donateur : écrivez-nous, nous vous indiquons le cadre applicable à votre situation.",
      links: [["contact.html", "Nous écrire"]]
    },

    /* S'engager */
    {
      id: "benevolat",
      kw: ["benevole", "benevoles", "benevolat", "volontaire", "volontariat", "donner du temps", "aider", "m'aider"],
      a: "Le bénévolat est encadré : une <strong>convention</strong>, une <strong>mission écrite</strong>, un <strong>référent</strong>. Écrivez-nous avec ce que vous savez faire et le temps que vous pouvez donner.",
      links: [["agir.html#benevolat", "Devenir bénévole"]]
    },
    {
      id: "benevolat-missions",
      kw: ["missions", "accompagnement scolaire", "communication", "comptabilite", "animation", "soutien scolaire", "traduction"],
      a: "Quatre familles de missions : <strong>éducation</strong> (soutien scolaire, alphabétisation à Saly et Mbour), <strong>communication</strong>, <strong>gestion</strong> (comptabilité, dossiers de financement) et <strong>terrain</strong> (animation sportive et culturelle).",
      links: [["agir.html#benevolat", "Les missions"]]
    },
    {
      id: "partenaire",
      kw: ["partenaire", "partenariat", "collectivite", "ecole partenaire", "centre de sante", "convention", "subvention"],
      a: "Collectivités, écoles, centres de santé, associations : nous construisons des réponses communes, avec des conventions et un cadre écrit. La page Agir présente le cadre, le détail est sur la page Partenaires.",
      links: [["agir.html#partenaires", "Devenir partenaire"]]
    },
    {
      id: "entreprise",
      kw: ["entreprise", "fondation", "mecenat", "rse", "mecene", "sponsor", "mecenat financier"],
      a: "Mécénat financier, compétences ou dons en nature : associer votre structure à un projet lisible, avec un budget, des indicateurs et un rapport. Écrivez-nous en précisant « Partenariat » en objet.",
      links: [["agir.html#entreprises", "Entreprises et fondations"]]
    },
    {
      id: "stage",
      kw: ["stage", "stagiaire", "emploi", "recrutement", "travailler", "candidature", "cv", "poste"],
      a: "Nous ne publions pas d'offres en continu : écrivez-nous avec votre parcours et ce que vous cherchez. Toute personne rejoignant l'association signe la charte de protection des jeunes et fournit les pièces demandées.",
      links: [["contact.html", "Candidature spontanée"]]
    },
    {
      id: "adhesion",
      kw: ["adherer", "adhesion", "membre", "cotisation", "devenir membre"],
      a: "Pour adhérer, écrivez-nous depuis la page Contact : nous vous indiquons les conditions d'adhésion et le calendrier de la prochaine Assemblée générale.",
      links: [["contact.html", "Nous écrire"]]
    },

    /* Gouvernance et transparence */
    {
      id: "gouvernance",
      kw: ["gouvernance", "qui decide", "assemblee generale", "conseil d'administration", "bureau", "commission de controle", "organes"],
      a: "L'<strong>Assemblée générale</strong> est souveraine et élit le <strong>Bureau exécutif</strong> pour trois ans ; un <strong>Conseil d'administration</strong> dirige entre ses sessions et une <strong>Commission de contrôle</strong> vérifie les comptes. Le président est le directeur de la publication.",
      links: [["transparence.html", "Gouvernance"], ["equipe.html", "Le bureau exécutif"]]
    },
    {
      id: "bureau",
      kw: ["president", "secretaire", "tresorier", "directeur", "bureau executif", "gorgui", "latgrang", "papa alassane", "ousseynou",
        "dirige", "diriger", "qui dirige", "responsable du bureau"],
      a: "<strong>Gorgui S. Diallo</strong> président · <strong>Papa Alassane Ndiaye</strong> secrétaire général · <strong>Latgrang Ndiaye</strong> trésorier · <strong>Ousseynou Ndiaye</strong> directeur de l'association. Chaque fiche est détaillée sur la page de l'équipe.",
      links: [["equipe.html", "L'équipe"]]
    },
    {
      id: "documents",
      kw: ["document", "documents", "statuts", "rapport d'activite", "comptes", "audit", "charte", "pdf", "telecharger"],
      a: "Consultables : les <strong>statuts</strong> (PDF, 12 juin 2025) et la <strong>charte de protection des jeunes</strong> (PDF, 6 pages, adoptée en novembre 2026). Le <strong>rapport d'activité 2026</strong>, les <strong>comptes certifiés</strong> et le règlement intérieur seront publiés dès leur validation.",
      links: [["transparence.html", "Documents"], ["impact.html", "Ce que nous publions"]]
    },
    {
      id: "audit",
      kw: ["auditeur", "audit", "audites", "audite", "certifies", "certification", "comptes", "controle des comptes", "comptabilite"],
      a: "Les comptes sont certifiés chaque année par un <strong>auditeur externe</strong> et présentés à l'Assemblée générale. La comptabilité est tenue dans <strong>Qintens</strong>, et la gestion passe par un ERP dédié : chaque dépense suit un circuit de validation.",
      links: [["transparence.html", "Nos outils"]]
    },
    {
      id: "indicateurs",
      kw: ["indicateur", "indicateurs", "resultats", "impact", "evaluation", "suivi", "mesurer"],
      a: "Quatre indicateurs, publiés chaque année : <strong>jeunes accompagnés</strong>, <strong>taux de participation</strong>, <strong>partenariats actifs</strong> et <strong>satisfaction des familles</strong>. Un rapport trimestriel et une évaluation annuelle participative complètent le dispositif.",
      links: [["impact.html", "Notre cadre de suivi"]]
    },

    /* Protection */
    {
      id: "protection",
      kw: ["protection", "charte", "sauvegarde", "point focal", "enfance", "droits de l'enfant"],
      a: "Une politique écrite, un point focal nommé, un canal de signalement : la charte d'engagement a été adoptée en <strong>novembre 2026</strong>, approuvée par le Conseil d'administration et opposable à toute personne qui agit au nom de l'association. Six obligations, tenues par la gouvernance.",
      links: [["protection-enfance.html", "Protection de l'enfance"]]
    },
    {
      id: "protection-signaler",
      kw: ["signaler", "signalement", "alerter", "soupcon", "point focal protection"],
      a: "Toute personne peut signaler : un membre de l'équipe, un bénévole, un partenaire, un parent, un jeune, un voisin — le signalement peut être <strong>anonyme</strong>, aucune représaille n'est tolérée. Écrivez à <a href=\"mailto:protection@teranga-g-jeunes.org\">protection@teranga-g-jeunes.org</a> ou appelez le +221 33 801 7175 en demandant le point focal protection.",
      links: [["protection-enfance.html", "Comment signaler"]]
    },

    /* Contact et pratique */
    {
      id: "contact",
      kw: ["contact", "contacter", "telephone", "appeler", "email", "mail", "numero", "joindre", "parler"],
      a: "Téléphone : <a href=\"tel:+221338017175\">+221 33 801 7175</a>. Écrire : <strong>gorgui.diallo@</strong> (président), <strong>o.ndiaye@</strong> (directeur), ou la boîte du programme qui vous concerne (sejours@, education@, prevention@, sante@, citoyennete@, alterite@) — toutes en <strong>@teranga-g-jeunes.org</strong>. Réponse sous 48 à 72 heures ouvrées.",
      links: [["contact.html", "Tous les contacts"]]
    },
    {
      id: "visite",
      kw: ["visiter", "visite", "rendez-vous", "horaires", "ouvert", "venir", "accueillir", "sur place"],
      a: "Le siège de Dakar se visite <strong>sur rendez-vous, du lundi au vendredi</strong>. Les visites à Mbour et à Saly sont organisées avec l'équipe du programme concerné : écrivez-nous d'abord.",
      links: [["contact.html", "Venir nous voir"]]
    },
    {
      id: "presse",
      kw: ["presse", "journaliste", "media", "kit media", "logo", "photos", "interview", "reportage"],
      a: "Un kit média est disponible : logos, photos libres de diffusion pour un usage éditorial avec la mention « © Téranga-G Jeunes Sénégal », et les éléments de présentation. Pour une interview, écrivez-nous en précisant « Presse ».",
      links: [["presse.html", "Kit média"], ["contact.html", "Contact presse"]]
    },
    {
      id: "reseaux",
      kw: ["facebook", "instagram", "linkedin", "tiktok", "youtube", "reseaux sociaux", "compte", "abonner"],
      a: "Nous sommes sur Facebook, Instagram, LinkedIn, YouTube et TikTok — <strong>@terangajeunes</strong> (et @terangag.sn sur TikTok). Le site reste la référence : chiffres, statuts et transparence y sont publiés.",
      links: [["presse.html", "Ressources"]]
    },
    {
      id: "journal",
      kw: ["journal", "actualite", "actualites", "article", "articles", "blog", "nouvelle", "feuille de route"],
      a: "Trois publications à ce jour : la <strong>feuille de route 2026</strong> (12 novembre 2026), le <strong>calendrier des instances</strong> (28 octobre 2026) et l'article de fond sur les <strong>Comètes de Sisyphe</strong> (avril 2025).",
      links: [["journal.html", "Le journal"]]
    },
    {
      id: "site",
      kw: ["site", "navigation", "page", "trouver", "ou est", "cherche", "rubrique", "menu"],
      a: "Les entrées principales : <strong>Programmes</strong> (les sept axes), <strong>Impact</strong> (ce que nous mesurons), <strong>Agir</strong> (don, bénévolat, partenariat), <strong>L'association</strong> (qui nous sommes, gouvernance), <strong>Journal</strong> et <strong>Contact</strong>. Le pied de page donne accès aux documents et à la transparence.",
      links: [["programmes.html", "Programmes"], ["agir.html", "Agir"]]
    }
  ];

  /* Sujets qui ne se traitent pas dans une conversation automatique. */
  var SENSIBLE = ["signalement", "signaler", "je veux signaler", "danger", "abus", "maltraitance",
    "violence", "urgence", "menace", "harcel", "inquiet", "peur", "suicide", "fugue", "battu"];
  var REPONSE_SENSIBLE =
    "Je ne traite pas ce sujet dans la conversation : il doit aller à une personne.<br><br>" +
    "Écrivez à <a href=\"mailto:protection@teranga-g-jeunes.org\">protection@teranga-g-jeunes.org</a> " +
    "ou appelez le <a href=\"tel:+221338017175\">+221 33 801 7175</a> en demandant le point focal protection. " +
    "Le signalement peut être anonyme et aucune représaille n'est tolérée.<br><br>" +
    "En cas de danger immédiat pour un enfant, alertez d'abord les services d'urgence, puis informez-nous.";

  var LIENS_COURTS = { "a-propos": "Qui nous sommes", "programmes": "Les programmes", "agir": "Agir",
    "impact": "Impact", "transparence": "Transparence", "equipe": "L'équipe", "contact": "Contact",
    "presse": "Kit média", "journal": "Le journal", "faq": "Questions fréquentes",
    "protection-enfance": "Protection de l'enfance", "sejours-de-remobilisation": "Séjours de remobilisation" };

  function linksHTML(entry) {
    var links = entry.links || [];
    if (!links.length) return "";
    return '<div class="ta-links">' + links.map(function (l) {
      return '<a href="' + esc(l[0]) + '">' + esc(l[1]) + " →</a>";
    }).join("") + "</div>";
  }

  /* Un mot court (« ou », « don ») ne compte que s'il est un mot entier ;
     une expression de plusieurs mots compte double. */
  function compte(n, mot) {
    if (!mot) return 0;
    if (mot.indexOf(" ") !== -1) return n.indexOf(mot) !== -1 ? 4 : 0;
    if (mot.length <= 3) {
      var re = new RegExp("(^|[^a-z0-9])" + mot.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "([^a-z0-9]|$)");
      return re.test(n) ? 2 : 0;
    }
    if (n.indexOf(mot) === -1) return 0;
    return mot.length >= 6 ? 3 : 2;
  }

  function net(s) {
    return norm(s).replace(/[’']/g, " ").replace(/[^a-z0-9 ]+/g, " ").replace(/\s+/g, " ").trim();
  }

  function noter(question) {
    var n = net(question);
    var classement = [];
    FAQ.forEach(function (e) {
      var score = 0;
      e.kw.forEach(function (k) { score += compte(n, net(k)); });
      if (score > 0) classement.push({ e: e, s: score });
    });
    classement.sort(function (a, b) { return b.s - a.s; });
    return classement;
  }

  function findEntry(q) {
    var n = norm(q);
    if (!n) return null;
    for (var s = 0; s < SENSIBLE.length; s++) {
      if (n.indexOf(SENSIBLE[s]) !== -1) return { id: "sensible", sensible: true };
    }
    var classement = noter(q);
    if (!classement.length) return null;
    /* il faut au moins deux points : un mot significatif reconnu */
    return classement[0].s >= 2 ? classement[0].e : null;
  }

  function suggestions(q) {
    return noter(q).slice(0, 3).map(function (c) {
      return "En savoir plus : " + (LIENS_COURTS[(c.e.links && c.e.links[0] ? c.e.links[0][0] : "").split("#")[0].replace(".html", "")] || "ce sujet");
    });
  }

  /* --- Le widget -------------------------------------------------------- */

  document.documentElement.classList.add("ta-on");
  var wrap = document.createElement("div");
  wrap.className = "ta";
  wrap.innerHTML =
    '<button class="ta-launcher" type="button" aria-label="Ouvrir la conversation avec Aïda" aria-expanded="false">' +
      '<span class="ta-launcher__fig">' +
        '<img class="ta-launcher__img" src="' + esc(AVATAR) + '" alt="" width="132" height="132">' +
        '<span class="ta-launcher__medaille"><img src="' + esc(LOGO) + '" alt="" width="40" height="40"></span>' +
      '</span>' +
      '<span class="ta-launcher__text">' +
        '<span class="ta-launcher__label">Une question ?</span>' +
        '<span class="ta-launcher__name">Demandez à Aïda</span>' +
      '</span>' +
      '<span class="ta-launcher__icon" aria-hidden="true">' +
        '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12a7.6 7.6 0 0 1-7.6 7.6H8.4L4 22v-5.4A7.6 7.6 0 0 1 11.6 4h.8A7.6 7.6 0 0 1 20 11.6Z"/></svg>' +
      '</span>' +
    '</button>' +
    '<p class="ta-bubble" aria-hidden="true">' +
      '<span class="ta-bubble__short">Moi c\'est Aïda, une question\u00a0?</span>' +
      '<span class="ta-bubble__greet">Bonjour, je suis Aïda, l\'assistante virtuelle de Téranga-G Jeunes Sénégal. ' +
        'Comment puis-je vous assister\u00a0?<em>Cliquez ici</em></span>' +
    '</p>' +
    '<div class="ta-veil" hidden></div>' +
    '<section class="ta-panel" role="dialog" aria-label="Aïda, assistante virtuelle" aria-modal="false" hidden>' +
      '<div class="ta-stage"><img class="ta-stage__img" alt="" hidden></div>' +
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
  var imgS = wrap.querySelector(".ta-stage__img");
  var veil = wrap.querySelector(".ta-veil");
  var bubble = wrap.querySelector(".ta-bubble");
  /* Les poses sont optionnelles : un seul essai, puis on garde la médaille. */
  var POSES = null;

  function setFigure(name) {
    if (!imgA || POSES === false) return;
    var src = IMG + name + ".webp?v=" + IMG_V;
    if (imgA.getAttribute("src") !== src) {
      imgA.src = src;
      imgA.hidden = false;
      if (imgS) { imgS.src = src; imgS.hidden = false; }
    }
  }
  var greetTimer = setTimeout(function () {
    if (panel.classList.contains("is-open")) return;
    if (wrap.classList.contains("is-replie")) return;
    wrap.classList.add("is-greet");
  }, 3000);
  if (bubble) {
    bubble.addEventListener("click", function () {
      clearTimeout(greetTimer);
      openPanel();
    });
  }

  imgL.addEventListener("load", function () { POSES = true; wrap.classList.add("has-figure"); });
  imgL.addEventListener("error", function () {
    POSES = false;
    imgL.hidden = true;
    imgA.hidden = true;
    if (imgS) imgS.hidden = true;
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
      renderChips(["Les séjours de remobilisation", "Comment aider ?"]);
      return;
    }
    if (entry) {
      setFigure(question.length > 24 ? "lit" : "repond");
      addBot("<p>" + entry.a + "</p>" + linksHTML(entry));
      setTimeout(function () { if (!panel.classList.contains("is-open")) setFigure("debout"); }, 2200);
    } else {
      setFigure("repond");
      addBot("<p>Je n'ai pas cette réponse dans mes fiches. Essayez un des sujets ci-dessous — " +
        "ou <a href=\"contact.html\">écrivez-nous</a>, nous répondons sous 48 heures ouvrées.</p>");
      renderChips(["Les sept programmes", "Faire un don", "Qui dirige l'association ?", "Nous contacter"]);
      return;
    }
    renderChips(["Les séjours de remobilisation", "Faire un don", "Où êtes-vous ?"]);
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

  var walkTimer = null;
  function openPanel() {
    wrap.classList.remove("is-greet");
    panel.hidden = false;
    panel.classList.add("is-open");
    var large = window.innerWidth >= 900 && POSES !== false;
    panel.classList.toggle("is-sheet", large);
    fitPanel();
    if (veil) veil.hidden = !large;
    launcher.setAttribute("aria-expanded", "true");
    wrap.classList.add("is-open");
    wake();
    if (!messages.childElementCount) {
      addBot("<p>Bonjour et bienvenue. Je suis <strong>Aïda</strong>, l'assistante virtuelle de " +
        "Téranga-G Jeunes Sénégal. Je réponds à vos questions sur nos <strong>sept programmes</strong> " +
        "et sur les <strong>séjours de remobilisation</strong>.</p>");
      renderChips(["Les séjours de remobilisation", "Les sept programmes", "Comment aider ?"]);
    }
    input.focus();
    layoutPanel();
    /* Elle arrive en marchant, puis s'installe face au visiteur. */
    if (POSES !== false) {
      setFigure("marche");
      clearTimeout(walkTimer);
      walkTimer = setTimeout(function () {
        if (panel.classList.contains("is-open")) setFigure("debout");
      }, 1600);
    }
  }
  function closePanel() {
    panel.classList.remove("is-open");
    panel.classList.remove("is-sheet");
    panel.hidden = true;
    if (veil) veil.hidden = true;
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
  if (veil) veil.addEventListener("click", closePanel);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && panel.classList.contains("is-open")) closePanel();
  });

  /* Les boutons et pastilles de la page ouvrent Aïda, et posent la question si besoin. */
  document.addEventListener("click", function (e) {
    var cible = e.target && e.target.closest ? e.target.closest("[data-ta-open], [data-ta-ask]") : null;
    if (!cible) return;
    e.preventDefault();
    var q = cible.getAttribute("data-ta-ask");
    if (!panel.classList.contains("is-open")) openPanel();
    if (q) setTimeout(function () { send(q); }, 320);
  });

  /* --- Déplacement : souris, doigt, position mémorisée ------------------- */

  var POS_KEY = "teranga.assistante.pos.v1";
  var dragging = false, moved = false, sx = 0, sy = 0, ox = 0, oy = 0;

  function clamp(v, min, max) { return Math.min(Math.max(v, min), max); }
  function bounds() {
    var w = wrap.offsetWidth || 236, h = wrap.offsetHeight || 78;
    return { maxX: Math.max(8, window.innerWidth - w - 12), maxY: Math.max(8, window.innerHeight - h - 12) };
  }
  function layoutPanel() {
    if (panel.hidden) return;
    var r = wrap.getBoundingClientRect();
    if (panel.classList.contains("is-sheet")) {
      /* Le panneau large se pose à côté du personnage, jamais par-dessus. */
      var pw = Math.min(960, window.innerWidth - 40);
      var ph = Math.min(680, window.innerHeight - 48);
      panel.style.width = pw + "px";
      panel.style.height = ph + "px";
      var gauche;
      if (r.left + r.width / 2 < window.innerWidth / 2) {
        gauche = r.right + 20;
        if (gauche + pw > window.innerWidth - 10) gauche = window.innerWidth - 10 - pw;
      } else {
        gauche = r.left - 20 - pw;
        if (gauche < 10) gauche = 10;
      }
      gauche = Math.max(10, Math.min(gauche, window.innerWidth - 10 - pw));
      var haut = Math.max(10, Math.min(r.top, window.innerHeight - 10 - ph));
      panel.style.left = Math.round(gauche) + "px";
      panel.style.top = Math.round(haut) + "px";
      panel.style.right = "auto";
      panel.style.bottom = "auto";
      fitPanel();
      return;
    }
    var pw = Math.min(392, window.innerWidth - 20);
    var ph = Math.min(600, window.innerHeight - 40);
    panel.style.left = clamp(r.left, 10, Math.max(10, window.innerWidth - pw - 10)) + "px";
    panel.style.right = "auto";
    panel.style.height = ph + "px";
    var top = r.top > window.innerHeight / 2 ? Math.max(10, r.top - 14 - ph)
      : Math.min(r.bottom + 14, Math.max(10, window.innerHeight - ph - 10));
    panel.style.top = top + "px";
    panel.style.bottom = "auto";
    fitPanel();
  }
  /* Ramène le panneau dans la fenêtre, quelle que soit la position du personnage. */
  function fitPanel() {
    if (panel.hidden) return;
    panel.style.marginLeft = panel.style.marginTop = "";
    var r = panel.getBoundingClientRect();
    var dx = 0, dy = 0;
    if (r.left < 10) dx = 10 - r.left;
    else if (r.right > window.innerWidth - 10) dx = window.innerWidth - 10 - r.right;
    if (r.top < 10) dy = 10 - r.top;
    else if (r.bottom > window.innerHeight - 10) dy = window.innerHeight - 10 - r.bottom;
    if (dx) panel.style.marginLeft = Math.round(dx) + "px";
    if (dy) panel.style.marginTop = Math.round(dy) + "px";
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
    panel.style.left = panel.style.top = panel.style.height = panel.style.marginLeft = panel.style.marginTop = "";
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

  /* --- Repli : des qu'on quitte le haut de la page, elle devient discrete --- */
  var replie = null;
  function ajusterRepli() {
    var y = window.scrollY || window.pageYOffset || 0;
    var seuil = Math.min(window.innerHeight * 0.35, 320);
    var doit = y > seuil;
    if (doit !== replie) {
      replie = doit;
      wrap.classList.toggle("is-replie", doit);
      if (doit) wrap.classList.remove("is-greet");
    }
  }
  window.addEventListener("scroll", ajusterRepli, { passive: true });
  ajusterRepli();

  setFigure("debout");
  scheduleRest();
})();

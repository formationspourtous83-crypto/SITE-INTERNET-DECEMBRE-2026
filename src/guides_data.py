# Contenu des guides PDF gratuits Mind Impact.
# Règle : aucun chiffre de gain inventé. Les gains sont décrits qualitativement, avec la façon de les mesurer chez soi.

COMMUN_DONNEES = [
    "N’utilisez que les outils d’IA autorisés par votre entreprise, et vérifiez leurs conditions d’utilisation des données.",
    "Ne saisissez jamais de données personnelles (salariés, clients), de données financières non publiées ni d’informations couvertes par un engagement de confidentialité dans un outil grand public.",
    "Anonymisez : remplacez les noms, montants et références par des éléments fictifs avant de demander de l’aide à l’IA.",
    "Relisez et vérifiez toujours : l’IA peut se tromper avec assurance. La décision et la responsabilité restent humaines.",
    "Écrivez une règle commune d’usage, même courte, pour que chacun sache ce qui est permis.",
]

MESURE = ("Comment mesurer le gain chez vous : choisissez une tâche, chronométrez-la trois fois avec votre méthode habituelle, "
          "puis trois fois avec l’IA, relecture et corrections comprises. Comparez le temps total et la qualité du résultat. "
          "Si la relecture annule le gain, ajustez ou abandonnez cet usage : c’est aussi une bonne décision.")

GUIDES = {
 "pme": {
  "titre": "10 tâches chronophages que l’IA peut simplifier dans votre PME",
  "public": "Pour les dirigeants de PME qui veulent savoir par où commencer",
  "intro": ("Dans la plupart des PME, l’IA est déjà là : quelques collaborateurs l’utilisent, chacun de son côté. "
            "Ce guide recense dix tâches du quotidien où elle aide vraiment, avec pour chacune une situation concrète, "
            "ce que l’IA prend en charge, ce que vous pouvez en attendre et la précaution à prendre."),
  "taches": [
   ("Les comptes rendus de réunion", "Après chaque réunion, quelqu’un passe du temps à remettre ses notes au propre.", "À partir des notes ou d’une transcription autorisée, l’IA structure décisions, actions, responsables et échéances.", "Un compte rendu diffusé plus vite, plus homogène, et des actions mieux suivies.", "Relire avant diffusion ; pas de transcription sans l’accord des participants."),
   ("Les e-mails délicats ou répétitifs", "Relances, réponses à une réclamation, refus poli : des messages qui prennent du temps à bien formuler.", "L’IA propose une première version claire, au ton adapté, à partir du contexte et de l’objectif.", "Moins de temps devant la page blanche, des messages plus nets.", "Ne pas copier de données client ; adapter et valider avant envoi."),
   ("La préparation des réunions", "Ordre du jour flou, réunions qui s’éternisent.", "L’IA aide à formuler les objectifs, l’ordre du jour, les questions à trancher et les documents à préparer.", "Des réunions plus courtes et plus décisionnelles.", "Garder la main sur les priorités : l’IA propose, vous décidez."),
   ("Les synthèses de documents longs", "Un rapport, un appel d’offres ou un contrat à lire rapidement.", "L’IA résume, liste les points clés, les échéances et les questions à poser.", "Une première lecture plus rapide pour repérer l’essentiel.", "Vérifier chaque point important dans le document source ; ne pas confier de document confidentiel à un outil non autorisé."),
   ("Les procédures et modes opératoires", "Les savoir-faire sont dans la tête de quelques personnes.", "À partir d’explications orales ou de notes, l’IA rédige une procédure claire, étape par étape.", "Des procédures enfin écrites, utiles pour intégrer les nouveaux arrivants.", "Faire valider la procédure par la personne qui fait réellement la tâche."),
   ("Les offres et propositions commerciales", "Chaque proposition repart d’un ancien document qu’on adapte à la main.", "L’IA adapte une trame validée au contexte du client et reformule les bénéfices.", "Des propositions plus personnalisées, préparées plus vite.", "Vérifier prix, délais et engagements : l’IA ne connaît pas vos conditions."),
   ("Les annonces de recrutement et l’intégration", "Rédiger une annonce attractive ou un livret d’accueil prend du temps.", "L’IA rédige une première version à partir du poste, des missions et de vos valeurs.", "Des annonces plus claires, un accueil mieux préparé.", "Relire pour éviter tout critère discriminatoire ; ne jamais confier l’évaluation des candidats à l’IA."),
   ("La communication interne", "Notes de service, messages d’équipe, informations à faire passer clairement.", "L’IA reformule un message pour qu’il soit compris par tous, en version courte ou détaillée.", "Moins de malentendus, des messages lus jusqu’au bout.", "Garder votre ton et vérifier que le fond n’a pas changé."),
   ("Les tableaux de suivi et commentaires de chiffres", "Commenter un tableau de bord ou un écart prend du temps chaque mois.", "L’IA propose une lecture des écarts et une formulation claire à partir des chiffres que vous fournissez.", "Des commentaires plus lisibles pour l’équipe ou la banque.", "Le tableur reste la source des chiffres : vérifier chaque montant cité."),
   ("La veille et la recherche d’idées", "Pas le temps de suivre son marché ou de préparer un nouveau projet.", "L’IA aide à structurer une veille, à comparer des options et à lister des pistes à étudier.", "Une réflexion mieux préparée avant de décider.", "Vérifier les sources : l’IA peut inventer des références."),
  ],
  "action": "Demain, choisissez une seule tâche de cette liste, celle qui vous agace le plus. Faites-la une fois avec l’IA, en anonymisant les informations, puis comparez avec votre méthode habituelle. Une tâche bien choisie vaut mieux que dix outils testés.",
 },
 "ceo": {
  "titre": "L’IA pour les dirigeants : 10 usages pour décider mieux et gagner du temps",
  "public": "Pour les dirigeants, DG et membres de comités de direction",
  "intro": ("Un dirigeant n’a pas besoin de maîtriser tous les outils. Il a besoin de savoir où l’IA l’aide à décider, "
            "à communiquer et à piloter, et de poser un cadre pour ses équipes. Voici dix usages concrets."),
  "taches": [
   ("Préparer une décision", "Un choix important à faire, avec plusieurs options et peu de temps.", "L’IA aide à lister les options, les critères, les risques et les questions à se poser, en séparant faits et hypothèses.", "Une décision mieux préparée, des angles morts repérés.", "La décision reste la vôtre ; vérifier les faits avancés."),
   ("Rédiger une note stratégique", "Formaliser une orientation pour le comité de direction ou les associés.", "L’IA structure vos idées en une note claire : contexte, enjeux, options, recommandation.", "Une note plus lisible, rédigée plus vite.", "Ne pas saisir d’informations stratégiques confidentielles dans un outil non autorisé."),
   ("Préparer un entretien difficile", "Un recadrage, une négociation, une annonce sensible.", "L’IA aide à préparer les messages clés, les objections possibles et les réponses.", "Une prise de parole plus sereine et mieux construite.", "Anonymiser la situation ; garder votre jugement sur la personne."),
   ("Synthétiser les remontées du terrain", "Comptes rendus, e-mails, enquêtes internes : trop d’informations dispersées.", "L’IA regroupe les thèmes récurrents, les irritants et les signaux faibles.", "Une vision plus claire de ce qui se passe dans l’entreprise.", "Données anonymisées uniquement ; vérifier les conclusions sur le terrain."),
   ("Préparer les comités et les conseils", "Des dossiers à préparer, des ordres du jour à tenir.", "L’IA aide à construire l’ordre du jour, les points de décision et la synthèse à envoyer en amont.", "Des réunions de direction plus courtes et plus utiles.", "Contrôler les chiffres et les engagements mentionnés."),
   ("Communiquer un changement", "Annoncer une réorganisation, un projet ou un nouvel outil aux équipes.", "L’IA aide à formuler le pourquoi, le quoi et le comment, et à anticiper les questions.", "Un message qui donne du sens et limite les rumeurs.", "Relire avec un manager de terrain pour vérifier le ton."),
   ("Explorer un marché ou un projet", "Une idée de développement à étudier rapidement.", "L’IA aide à structurer l’analyse : clients, concurrents, risques, questions à valider.", "Un premier cadrage plus rapide avant d’investir du temps.", "Vérifier toutes les données de marché auprès de sources fiables."),
   ("Prendre la parole", "Discours, présentation à un client, intervention publique.", "L’IA propose un plan, des messages clés et des exemples.", "Une intervention mieux construite en moins de temps.", "Garder votre style : un discours trop générique se remarque."),
   ("Poser le cadre IA de l’entreprise", "Les équipes utilisent l’IA sans règles communes.", "L’IA aide à rédiger une première charte d’usage : outils autorisés, données interdites, relecture obligatoire.", "Un cadre clair qui sécurise et encourage les bons usages.", "Faire relire la charte par un juriste ou votre DPO si nécessaire."),
   ("Piloter l’adoption", "Savoir si l’IA change vraiment le travail des équipes.", "L’IA aide à définir quelques indicateurs simples et à préparer un point mensuel.", "Une transformation pilotée, pas subie.", "Mesurer le temps total, relecture comprise, pas seulement l’impression de gain."),
  ],
  "action": "Demain, prenez une décision que vous devez trancher cette semaine. Demandez à l’IA de lister les options, les critères et les risques, en anonymisant le contexte. Comparez avec votre propre analyse : ce qui manquait est souvent le plus utile.",
 },
 "finance": {
  "titre": "L’IA pour les financiers : 10 usages pour fiabiliser et accélérer vos analyses",
  "public": "Pour les DAF, contrôleurs de gestion, comptables et responsables financiers",
  "intro": ("Dans les fonctions financières, l’IA ne remplace ni le tableur ni le logiciel comptable. Elle aide à analyser, "
            "expliquer et rédiger, à condition de garder une règle d’or : les chiffres viennent toujours de vos outils, jamais de l’IA."),
  "taches": [
   ("Commenter un reporting mensuel", "Chaque mois, des heures passent à rédiger les commentaires de gestion.", "À partir des écarts que vous fournissez, l’IA propose une formulation claire et structurée.", "Des commentaires plus lisibles, préparés plus vite.", "Rapprocher chaque chiffre cité de sa source."),
   ("Expliquer un écart budgétaire", "La direction demande pourquoi le réel s’écarte du budget.", "L’IA aide à lister les causes possibles et les questions à poser aux opérationnels.", "Une analyse d’écart plus complète.", "Vérifier chaque explication avec les responsables concernés."),
   ("Préparer une note pour la direction ou la banque", "Une note de synthèse financière à rédiger rapidement.", "L’IA structure la note : situation, points d’attention, recommandations.", "Une communication financière plus claire pour des non-financiers.", "Aucune donnée non publiée dans un outil non autorisé."),
   ("Écrire des formules et des macros", "Une formule complexe ou une automatisation de tableur à construire.", "L’IA propose la formule ou le script et explique son fonctionnement.", "Moins de temps perdu sur la syntaxe.", "Tester sur des données fictives avant usage réel."),
   ("Documenter les procédures de clôture", "Les étapes de clôture reposent sur la mémoire de quelques personnes.", "L’IA rédige une procédure pas à pas à partir de vos explications.", "Une clôture plus sereine, des remplacements facilités.", "Faire valider par la personne qui réalise la clôture."),
   ("Préparer les relances clients", "Les relances d’impayés sont chronophages et délicates.", "L’IA propose des modèles de relance graduée, courtois puis fermes.", "Des relances plus régulières et mieux formulées.", "Ne pas saisir les données nominatives ; valider avant envoi."),
   ("Analyser un contrat ou des conditions générales", "Repérer rapidement les clauses financières d’un contrat.", "L’IA liste échéances, pénalités, indexations et points à vérifier.", "Une première lecture plus rapide.", "Contrat anonymisé ; validation par un juriste pour toute décision."),
   ("Préparer des scénarios", "Simuler plusieurs hypothèses pour un budget ou un investissement.", "L’IA aide à structurer les hypothèses et les questions à se poser.", "Des scénarios mieux construits.", "Les calculs se font dans le tableur, pas dans l’IA."),
   ("Vulgariser pour les équipes", "Expliquer la marge, le BFR ou la trésorerie à des managers.", "L’IA propose des explications simples avec des exemples.", "Des managers qui comprennent mieux les enjeux financiers.", "Vérifier l’exactitude des définitions."),
   ("Faire une veille réglementaire", "Suivre les évolutions fiscales et comptables.", "L’IA aide à résumer un texte et à lister ses conséquences possibles.", "Une veille mieux organisée.", "Toujours vérifier dans les sources officielles : l’IA peut se tromper sur le droit en vigueur."),
  ],
  "action": "Demain, prenez le commentaire de votre dernier reporting. Donnez à l’IA les écarts principaux (sans nom de client ni donnée sensible) et demandez une proposition de commentaire. Comparez avec le vôtre et notez le temps gagné, relecture comprise.",
 },
 "avocats": {
  "titre": "L’IA pour les avocats : 10 usages compatibles avec le secret professionnel",
  "public": "Pour les avocats, juristes et cabinets d’avocats",
  "intro": ("Pour un avocat, la question n’est pas seulement de gagner du temps : c’est de le faire sans jamais compromettre "
            "le secret professionnel ni la fiabilité du conseil. Ce guide présente dix usages, chacun avec la précaution qui le rend compatible "
            "avec vos obligations déontologiques."),
  "taches": [
   ("Structurer l’analyse d’un dossier", "Un dossier complexe à démêler rapidement.", "À partir d’un résumé anonymisé, l’IA propose un plan d’analyse : faits, questions juridiques, points à vérifier.", "Une première structuration plus rapide.", "Jamais de nom, de pièce ou d’élément identifiant dans un outil non sécurisé."),
   ("Préparer un premier jet de courrier", "Courriers aux clients ou aux confrères, souvent proches les uns des autres.", "L’IA rédige une première version à partir de vos instructions et d’une trame validée.", "Moins de temps sur la rédaction répétitive.", "Relecture et signature par l’avocat, toujours."),
   ("Comparer des clauses", "Comparer plusieurs versions d’un contrat ou des clauses types.", "L’IA met en regard les différences et signale les points d’attention.", "Une revue plus rapide des écarts.", "Clauses anonymisées ; vérification ligne à ligne."),
   ("Vulgariser pour le client", "Expliquer une procédure ou un risque à un client non juriste.", "L’IA reformule en langage clair, avec des exemples.", "Des clients mieux informés, moins de questions répétées.", "Vérifier que la simplification ne change pas le sens juridique."),
   ("Préparer une plaidoirie ou une réunion", "Organiser ses arguments et anticiper les objections.", "L’IA aide à structurer les arguments et à lister les objections adverses possibles.", "Une préparation plus complète.", "L’IA ne remplace pas votre stratégie ; données anonymisées."),
   ("Résumer de la doctrine ou un texte", "Un texte long à lire avant un rendez-vous.", "L’IA résume les points clés et les questions ouvertes.", "Une première lecture accélérée.", "Toujours vérifier dans la source : les références inventées existent."),
   ("Rédiger des contenus pour le cabinet", "Articles, newsletters, posts : peu de temps pour communiquer.", "L’IA propose un plan et une première version à partir de vos idées.", "Une communication plus régulière.", "Respecter les règles déontologiques de communication de la profession."),
   ("Organiser le cabinet", "Procédures internes, check-lists, accueil des collaborateurs.", "L’IA rédige des procédures et des check-lists à partir de vos pratiques.", "Un cabinet mieux organisé, une intégration facilitée.", "Faire valider par les associés."),
   ("Préparer les rendez-vous clients", "Lister les questions et les pièces à demander.", "L’IA propose une liste de questions et de documents selon le type de dossier.", "Des premiers rendez-vous plus efficaces.", "Adapter à chaque client ; aucune donnée personnelle saisie."),
   ("Encadrer l’usage de l’IA au cabinet", "Collaborateurs et stagiaires utilisent l’IA sans cadre.", "L’IA aide à rédiger une politique interne : outils autorisés, données interdites, relecture obligatoire.", "Un usage sécurisé et assumé.", "Vérifier la conformité avec les recommandations de votre Ordre et le RGPD."),
  ],
  "action": "Demain, prenez un courrier type que vous rédigez souvent. Créez une trame anonymisée et demandez à l’IA une première version. Mesurez le temps total, relecture comprise, et décidez si cet usage mérite d’entrer dans vos habitudes.",
 },
}

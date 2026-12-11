"""Contenu des pages. Chaque entrée : (chemin, titre, description, corps HTML, accueil?)."""
from layout import ARROW, cta_end, route_head, EMAIL, PHONE_DISPLAY, PHONE_LINK, CALENDLY, GOOGLE_AVIS, NDA, TVA_MENTION, EXT

A = ARROW

SUIVI = ('<div class="ux-callout"><strong>Après l’intervention, le suivi continue.</strong>'
         '<p>Les participants initiaux bénéficient d’un accompagnement et de mises à jour sur demande, '
         'gratuits et illimités sur les usages travaillés ensemble. Demandes par le formulaire, par SMS ou par e-mail ; '
         'premier retour sous deux jours ouvrés.</p>'
         f'<a class="textlink" href="/referent-ia/">Comprendre la différence avec le Référent IA{A}</a></div>')

SAMPLE_AUDIT = ('<div class="sample" id="synthese"><p class="micro">Exemple de restitution · Données illustratives</p>'
                '<h3>Relances de devis : savoir qui relancer et quand</h3><dl>'
                '<dt>Constat</dt><dd>Les devis et échanges sont dispersés ; le commercial doit reconstituer le contexte avant de relancer.</dd>'
                '<dt>Piste retenue</dt><dd>Partir du registre des devis, préparer un brouillon avec les informations autorisées, puis faire valider le destinataire et le message par le commercial.</dd>'
                '<dt>Piste écartée</dt><dd>Ne pas automatiser l’envoi : une relance inadaptée peut fragiliser la relation.</dd>'
                '<dt>Premier test</dt><dd>Comparer quelques relances similaires, avec et sans aide, sans modifier le processus d’envoi.</dd>'
                '<dt>Indicateurs</dt><dd>Temps total de préparation et de relecture, corrections nécessaires et relances effectivement réalisées.</dd></dl></div>')

SAMPLE_BILAN = ('<div class="sample" id="bilan"><p class="micro">Exemple de bilan · Données illustratives</p>'
                '<h3>Relances de devis : que garder après les essais ?</h3><dl>'
                '<dt>Ce que l’équipe compare</dt><dd>Temps total de préparation, corrections apportées au brouillon et validation du contexte avant envoi.</dd>'
                '<dt>Constat</dt><dd>Le brouillon aide quand le dernier échange est bien consigné. Si les informations sont dispersées, le temps de vérification peut annuler l’intérêt.</dd>'
                '<dt>Décision</dt><dd>Garder la préparation assistée sur les dossiers documentés. Pour les autres, conserver le traitement habituel et revoir la collecte d’informations.</dd>'
                '<dt>Ce qui reste à l’équipe</dt><dd>Un modèle de brouillon, la règle de validation avant envoi et les conditions d’un nouvel essai.</dd></dl></div>')

ROUTE_MAP = ('<ol class="route-map">'
             '<li><a href="/methode/#diagnostiquer"><span>01</span>Diagnostiquer</a></li>'
             '<li><a href="/methode/#former"><span>02</span>Former</a></li>'
             '<li><a href="/methode/#experimenter"><span>03</span>Expérimenter</a></li>'
             '<li><a href="/methode/#mettre-en-oeuvre"><span>04</span>Mettre en œuvre</a></li>'
             '<li><a href="/methode/#adopter"><span>05</span>Adopter</a></li>'
             '<li><a href="/methode/#mesurer"><span>06</span>Mesurer</a></li></ol>')

OFFER_CARDS = (
    '<div class="ux-grid offers-4">'
    '<article class="ux-card"><p class="micro">Pour analyser une tâche en détail</p><h3>Audit approfondi</h3><p><strong>590 €</strong> · Une tâche examinée, une synthèse d’une page et une restitution pour décider quoi tester.</p>'
    f'<a class="textlink" href="/audit-approfondi/">Voir l’Audit approfondi{A}</a></article>'
    '<article class="ux-card"><p class="micro">Le cœur de l’accompagnement</p><h3>Parcours d’adoption IA</h3><p><strong>À partir de 3 900 €</strong> · Deux à trois usages, une équipe : tester, mettre en œuvre, installer les nouvelles habitudes et mesurer à J+30, J+60 et J+90.</p>'
    f'<a class="textlink" href="/parcours-adoption/">Voir le parcours{A}</a></article>'
    '<article class="ux-card"><p class="micro">Pour monter en compétence</p><h3>Formations-action par métier</h3><p><strong>1 190 € la journée de 7 h</strong> · 8 personnes au maximum, sur les tâches réelles de l’équipe : direction, finance, RH, juridique ou commercial.</p>'
    f'<a class="textlink" href="/formations/">Voir les formations{A}</a></article>'
    '<article class="ux-card"><p class="micro">Dans la durée</p><h3>Référent IA</h3><p><strong>490 € par mois</strong> · Un interlocuteur qui connaît votre entreprise : visio mensuelle, plan d’action, assistance par e-mail et veille, sans recruter un responsable IA.</p>'
    f'<a class="textlink" href="/referent-ia/">Voir le Référent IA{A}</a></article>'
    '</div>'
    f'<p class="form-note">{TVA_MENTION}. Conférences et sensibilisation : <a href="/conferences/">voir les thèmes</a>.</p>')


PREUVES = ('<section class="proof-strip"><div class="wrap"><ul>'
           f'<li><a href="{GOOGLE_AVIS}"{EXT}><strong>5,0/5</strong><span>30 avis Google</span></a></li>'
           '<li><strong>≈ 1 300</strong><span>personnes formées en IA et soft skills</span></li>'
           '<li><strong>13 ans</strong><span>auprès des équipes en entreprise</span></li>'
           '<li><strong>Organisme déclaré</strong><span>formations finançables par votre OPCO via un partenaire certifié Qualiopi</span></li>'
           '</ul></div></section>')

CLIENTS = ('<section class="chapter"><div class="wrap"><p class="eyebrow">Ils m’ont fait confiance</p>'
           '<h2>Ils m’ont confié la formation de leurs équipes</h2>'
           '<ul class="client-names"><li>LVMH</li><li>Cartier</li><li>Fédération Française de Football</li><li>Carrefour</li><li>Canal+</li><li>France Télévisions</li><li>Clients publics</li></ul>'
           '<p class="form-note">En direct ou via des organismes partenaires.</p>'
           '<div class="ux-grid reviews">'
           '<figure class="review"><blockquote>« Un accompagnement professionnel, à l’écoute et parfaitement adapté à mes besoins. Les conseils sont concrets, motivants […] »</blockquote><figcaption>Lila L. · avis Google, mai 2026</figcaption></figure>'
           '<figure class="review"><blockquote>« Formation et formateur très agréable, pédagogique. Formation permettant l’individualisation. »</blockquote><figcaption>Stefan B. · avis Google, octobre 2026</figcaption></figure>'
           '<figure class="review"><blockquote>« Formateur hyper sympa, professionnel, pédagogue, je recommande, foncez ! »</blockquote><figcaption>Sab D. · avis Google, octobre 2026</figcaption></figure>'
           '</div>'
           f'<a class="textlink" href="{GOOGLE_AVIS}"{EXT}>Lire les 30 avis Google (5,0/5){A}</a></div></section>')

FRISE = ('<ol class="frise">'
         '<li><span>Jour 1</span><h3>Premiers usages</h3><p>Chaque participant repart avec deux cas d’usage adaptés à son poste, au moins un usage testé sur une tâche réelle, des prompts réutilisables et des consignes de vérification et de confidentialité.</p></li>'
         '<li><span>J+30</span><h3>Point d’usage</h3><p>Ce qui est réellement utilisé, ce qui bloque, ce qu’il faut ajuster.</p></li>'
         '<li><span>J+60</span><h3>Premier bilan chiffré</h3><p>Comparaison avec les indicateurs définis au départ : temps consacré, délais, volume produit ou qualité des livrables.</p></li>'
         '<li><span>J+90</span><h3>Bilan d’adoption</h3><p>Les usages qui tiennent, ceux à corriger, et les prochaines étapes.</p></li></ol>')

ENGAGEMENT = ('<div class="ux-callout engagement"><strong>Notre engagement au bilan des 90 jours</strong>'
              '<p>Si les indicateurs définis ensemble ne montrent aucune amélioration, la mission n’est pas considérée comme terminée. Nous analysons les causes : pertinence du cas d’usage, méthode, utilisation réelle, conditions de mise en œuvre.</p>'
              '<ul><li>Si l’écart vient de notre accompagnement ou d’un livrable qui ne répond pas au besoin défini : corrections sans facturation supplémentaire.</li>'
              '<li>Si les conditions étaient réunies mais que les résultats restent insuffisants : une séance corrective offerte pour relancer la démarche.</li></ul>'
              '<p>Nous ne promettons pas de remboursement automatique : les résultats dépendent aussi de l’implication de l’entreprise. Notre principe : ne pas vous laisser seul face aux difficultés, et ne pas considérer une mission réussie simplement parce que la formation a eu lieu.</p></div>')

DONNEES = ('<section class="chapter" id="donnees"><div class="wrap"><p class="eyebrow">Confidentialité</p><h2>Vos données restent protégées</h2>'
           '<p class="lede">Développer l’IA sans apprendre aux équipes à protéger les informations de l’entreprise serait irresponsable. La sécurité fait partie de l’accompagnement, pas d’une annexe.</p>'
           '<div class="ux-grid">'
           '<article class="ux-card"><h3>Sensibiliser</h3><p>Les risques liés au partage de données avec les outils d’IA, expliqués sur vos cas réels.</p></article>'
           '<article class="ux-card"><h3>Délimiter</h3><p>Les informations confidentielles qui ne doivent jamais aller dans un outil non autorisé.</p></article>'
           '<article class="ux-card"><h3>Encadrer</h3><p>Des bonnes pratiques selon les outils retenus par l’entreprise, et une charte interne d’usage adaptée à vos règles.</p></article>'
           '<article class="ux-card"><h3>Vérifier</h3><p>La relecture des réponses générées et une supervision humaine maintenue.</p></article></div>'
           '<p class="support-line">Un accord de confidentialité peut être signé selon la mission. L’objectif n’est jamais d’utiliser l’IA à tout prix, mais de permettre aux équipes d’en tirer de la valeur sans compromettre la confidentialité de leur organisation.</p></div></section>')

AI_ACT = ('<section class="chapter tint" id="reglement-ia"><div class="wrap"><p class="eyebrow">Règlement européen sur l’IA</p><h2>Former vos équipes, et pouvoir le démontrer</h2>'
          '<p class="lede">Depuis le 2 février 2025, l’article 4 du règlement européen sur l’IA demande aux entreprises qui utilisent l’IA de veiller à ce que leurs collaborateurs disposent d’une maîtrise suffisante de ces outils. L’accompagnement vous aide à documenter les actions engagées.</p>'
          '<ul class="checks"><li>Une formation adaptée aux usages professionnels et au niveau des collaborateurs.</li>'
          '<li>Un suivi des personnes formées : dates, durées, contenus abordés.</li>'
          '<li>Une attestation individuelle de participation.</li>'
          '<li>Une charte d’utilisation responsable de l’IA, personnalisée selon vos règles.</li></ul>'
          '<p class="form-note">Mind Impact accompagne cette préparation et cette montée en compétences, sans se substituer à un conseil juridique ni garantir votre conformité réglementaire.</p></div></section>')

LUNDI = ('<h2>Ce qui change le lundi matin</h2><p class="lede">Des méthodes directement applicables, pas seulement des connaissances sur l’IA. Trois exemples d’usages travaillés en formation :</p>'
         '<div class="ux-grid">'
         '<article class="ux-card"><h3>Un compte rendu exploitable plus vite</h3><p>À partir de ses notes ou d’une transcription autorisée, le collaborateur fait structurer décisions, actions, responsables et échéances. Il relit et valide avant diffusion.</p></article>'
         '<article class="ux-card"><h3>Une réponse client mieux préparée</h3><p>Avec une trame définie par l’entreprise, l’IA aide à préparer une réponse claire et adaptée. Le collaborateur vérifie les informations et garde la décision finale.</p></article>'
         '<article class="ux-card"><h3>Plus de page blanche</h3><p>E-mail, note interne, synthèse : le collaborateur donne le contexte et l’objectif, obtient une première version, puis la corrige et l’adapte.</p></article></div>'
         '<p class="support-line">Les gains se mesurent chez vous : nous relevons la situation de départ, puis nous comparons après la mise en pratique. Outils travaillés : ChatGPT, Gemini, Claude, Copilot, ou ceux déjà en place dans votre entreprise.</p>')


TARIFS = ('<section class="chapter" id="tarifs"><div class="wrap"><h2>Les tarifs en un coup d’œil</h2>'
          '<div class="table-wrap"><table class="tarifs"><thead><tr><th>Offre</th><th>Pour qui</th><th>Ce que vous obtenez</th><th>Durée</th><th>Prix</th></tr></thead><tbody>'
          '<tr><th><a href="/audit-flash/">Audit Flash</a></th><td>Dirigeant qui se pose des questions</td><td>Une ou deux pistes concrètes et un avis franc</td><td>30 min</td><td><strong>Offert</strong></td></tr>'
          '<tr><th><a href="/audit-approfondi/">Audit approfondi</a></th><td>Dirigeant qui veut prioriser</td><td>Une tâche analysée, une synthèse d’une page, le premier test à mener</td><td>1 semaine</td><td><strong>590 €</strong>, déduits si vous poursuivez sous 30 jours</td></tr>'
          '<tr><th><a href="/formations/">Formation-action métier</a></th><td>DRH, managers</td><td>Deux cas d’usage par personne, un usage testé sur une tâche réelle</td><td>7 h, 8 personnes max</td><td><strong>1 190 €</strong> la journée, finançable par votre OPCO</td></tr>'
          '<tr><th><a href="/parcours-adoption/">Parcours d’adoption</a></th><td>Une équipe, 2 ou 3 usages</td><td>Des pratiques reprises et mesurées à J+90</td><td>3 mois</td><td>À partir de <strong>3 900 €</strong></td></tr>'
          '<tr><th><a href="/referent-ia/">Référent IA</a></th><td>Dirigeant qui veut piloter sans recruter</td><td>Visio mensuelle, plan d’action, assistance, veille</td><td>3 mois minimum</td><td><strong>490 €</strong> par mois</td></tr>'
          '</tbody></table></div>'
          f'<p class="form-note">{TVA_MENTION}. Pour une équipe de 8 personnes, un parcours d’adoption commence à 3 900 € ; le budget exact est fixé avant tout engagement. Conférences : <a href="/conferences/">sur demande</a>.</p></div></section>')


def facts(items):
    return '<div class="offer-facts">' + "".join(f'<section><h3>{h}</h3><p>{p}</p></section>' for h, p in items) + '</div>'


def faq(q, a):
    return f'<details class="ux-faq"><summary>{q}</summary><p>{a}</p></details>'


# ---------------------------------------------------------------- Accueil
HOME = f"""
<header class="new-hero dark"><div class="wrap hero-grid"><div><p class="eyebrow">Pour les dirigeants de TPE et PME</p>
<h1>L’IA qui transforme <strong>le travail.</strong></h1>
<p class="lede">Mind Impact aide les entreprises à intégrer durablement l’IA dans leur fonctionnement, de la décision du dirigeant jusqu’à son adoption par les équipes. Nous ne nous contentons pas de former à ChatGPT : nous transformons les méthodes de travail, avec un accompagnement humain et des résultats mesurés.</p>
<div class="actions"><a class="btn gold" href="{CALENDLY}"{EXT}>Être rappelé dans la journée{A}</a><a class="textlink" href="/audit-approfondi/">Découvrir l’Audit approfondi{A}</a></div></div>
<aside class="work-note"><p class="micro">Exemple · Relances de devis</p><h2>Avant d’automatiser, vérifiez que le travail s’améliore.</h2><dl><dt>Ce que l’IA prépare</dt><dd>Un brouillon à partir du dernier échange autorisé.</dd><dt>Ce que l’équipe garde</dt><dd>La vérification du contexte, du destinataire et de l’envoi.</dd><dt>Ce que l’on compare</dt><dd>Le temps total et les corrections, avant et après l’essai.</dd></dl></aside></div></header>
{PREUVES}
<section class="chapter"><div class="wrap"><p class="eyebrow">Le constat</p><h2>Vous utilisez déjà l’IA. Votre façon de travailler a-t-elle changé ?</h2>
<div class="ux-grid"><article class="ux-card"><h3>Des usages dispersés</h3><p>Chacun teste dans son coin, avec ses propres méthodes. La qualité varie et rien n’est partagé.</p></article>
<article class="ux-card"><h3>Des formations sans suite</h3><p>L’équipe a vu les outils. Trois semaines plus tard, les habitudes d’avant sont revenues.</p></article>
<article class="ux-card"><h3>Des gains invisibles</h3><p>Personne ne sait dire ce que l’IA a réellement changé dans le temps passé, la qualité ou les délais.</p></article></div><p class="support-line"><strong>Il ne s’agit pas d’adopter l’IA parce que tout le monde en parle. Il s’agit de ne pas passer à côté de ce qu’elle peut concrètement améliorer dans votre entreprise.</strong> Commencez par deux ou trois tâches : tester, former, mesurer.</p></div></section>

<section class="chapter tint"><div class="wrap"><p class="eyebrow">Notre différence</p><h2>Le problème n’est pas l’outil. C’est l’adoption.</h2>
<p class="lede">Beaucoup d’acteurs forment, auditent ou automatisent. Nous travaillons aussi sur ce qui décide si une équipe change vraiment sa manière de travailler : les habitudes, le rôle du manager et la coopération.</p>
<div class="ux-grid"><article class="ux-card"><h3>1. Partir du travail réel</h3><p>Nous observons les tâches qui prennent du temps avant de parler d’outil. L’outil vient en dernier.</p></article>
<article class="ux-card"><h3>2. Agir sur les comportements</h3><p>Routines au poste, règle commune portée par le manager, résistances traitées une à une : c’est là que l’adoption se joue.</p></article>
<article class="ux-card"><h3>3. Mesurer avant d’étendre</h3><p>Un indicateur choisi avant le test, une comparaison honnête après. On garde, on ajuste ou on arrête.</p></article></div>
<a class="textlink" href="/methode/#leviers">Voir les leviers humains de l’adoption{A}</a></div></section>

<section class="chapter"><div class="wrap"><p class="eyebrow">Nos offres</p><h2>Par où voulez-vous commencer ?</h2>
{OFFER_CARDS}
<p class="support-line"><strong>Après l’intervention :</strong> les participants initiaux peuvent revenir vers Frédéric sur les usages travaillés, gratuitement et sans limite de durée. <a href="/faq/#suivi">Voir les modalités</a>.</p></div></section>

<section class="chapter tint"><div class="wrap"><h2>Voici ce que vous recevez après un Audit approfondi</h2>{SAMPLE_AUDIT}
<a class="textlink" href="/audit-approfondi/">Voir le périmètre de l’Audit approfondi{A}</a></div></section>

<section class="chapter"><div class="wrap"><p class="eyebrow">Ce que vous voyez, et quand</p><h2>Des résultats dès le premier jour, un bilan à 90 jours</h2>{FRISE}
<h2 class="mt">La méthode, du diagnostic à la mesure</h2>{ROUTE_MAP}
<a class="textlink" href="/methode/">Voir qui fait quoi à chaque étape{A}</a></div></section>

<section class="chapter tint"><div class="wrap"><p class="eyebrow">Pour qui</p><h2>Même méthode, décisions différentes selon votre rôle</h2>
<div class="ux-grid"><article class="ux-card"><h3>Dirigeants de TPE et PME</h3><p>Récupérez du temps sur une tâche précise et vérifiez la valeur avant d’investir plus largement.</p><a class="textlink" href="/pour-qui/#dirigeants">Commencer par un Audit approfondi{A}</a></article>
<article class="ux-card"><h3>DRH et responsables formation</h3><p>Faites monter les équipes en compétence sur leurs propres tâches, avec un cadre d’usage clair et une reprise au poste.</p><a class="textlink" href="/pour-qui/#drh">Voir l’approche RH{A}</a></article>
<article class="ux-card"><h3>Managers et responsables métiers</h3><p>Transformez des essais individuels en une pratique d’équipe qui tient dans la durée.</p><a class="textlink" href="/pour-qui/#managers">Faire adopter une pratique{A}</a></article></div></div></section>

<section class="chapter"><div class="wrap media-split"><figure><img src="/assets/frederic-conference.webp" alt="Frédéric Zammit sur scène lors d’une masterclass sur les compétences humaines" width="1100" height="994" loading="lazy"></figure><div><p class="eyebrow">Qui vous accompagne</p><h2>Du terrain à l’IA</h2><p class="lede">Frédéric Zammit, fondateur de Mind Impact : 13 ans de formateur, environ 1 300 personnes formées en IA et soft skills, et un passé de dirigeant de 12 points de vente puis de 3 restaurants. Vous avez un seul interlocuteur, du premier échange au bilan.</p><blockquote class="bio-quote">« Je ne change pas les outils. Je change la façon de travailler avec eux. »</blockquote><a class="textlink" href="/a-propos/">Voir le parcours de Frédéric{A}</a></div></div></section>
{CLIENTS}
{cta_end()}
"""

# ---------------------------------------------------------------- Offres
OFFRES = f"""
{route_head("Nos offres", "Ce que nous faisons, combien ça coûte, combien de temps ça prend", "Tous les prix sont affichés. Commencer petit, vérifier la valeur, puis installer durablement les usages qui marchent.")}
{TARIFS}
<section class="chapter"><div class="wrap"><h2>Choisissez selon votre besoin</h2>{OFFER_CARDS}
<p class="support-line"><strong>Le premier échange de 30 minutes est gratuit.</strong> Il sert à comprendre votre situation et à vérifier si l’une de ces offres est pertinente. L’analyse d’une tâche et la restitution écrite relèvent de l’Audit approfondi.</p></div></section>
<section class="chapter tint"><div class="wrap"><h2>Ce que nous mobilisons pendant une mission</h2><p class="lede">Les six étapes décrivent notre méthode, pas six offres à acheter. Nous retenons celles qui servent votre objectif.</p>{ROUTE_MAP}
<p class="support-line">Les managers relais et la conduite du changement font partie de la méthode, pas d’offres à acheter en plus. <a href="/methode/#leviers">Voir les leviers humains</a>.</p></div></section>
<section class="chapter"><div class="wrap"><h2>Ce sur quoi vous pouvez compter</h2>{FRISE}{ENGAGEMENT}
<p class="support-line"><strong>Démarrage :</strong> nous visons trois semaines après validation du devis, selon le planning. Nous limitons volontairement le nombre de missions menées en parallèle pour rester disponibles. Interventions en Île-de-France et partout en France, en présentiel ou à distance au même tarif ; hors Île-de-France, déplacements aux frais réels validés avec vous.</p></div></section>
{cta_end()}
"""

# ---------------------------------------------------------------- Audit approfondi
AUDIT = f"""
{route_head("Nos offres", "Audit approfondi", "Vous voyez des pertes de temps, sans savoir ce qui mérite un test. En une semaine, vous savez où investir, et sur quoi ne pas lancer de projet.")}
<section class="chapter"><div class="wrap"><h2>La fiche en un coup d’œil</h2>
{facts([
 ("Pour qui", "Dirigeants et responsables métiers qui doivent prioriser."),
 ("Ce qui est inclus", "Une tâche ou un processus, un entretien de 45 à 60 minutes avec le dirigeant ou le responsable de la tâche, et l’analyse de deux ou trois exemples autorisés."),
 ("Déroulement", "Observer le travail → comparer les opportunités → choisir le premier test."),
 ("Livrable", "Une synthèse d’une page : constat, pistes retenues ou écartées, premier test et indicateur à suivre. Elle est commentée lors de la restitution."),
 ("Résultat recherché", "Une décision éclairée sur le premier chantier, et la liste de ce qui ne mérite pas d’investissement."),
 ("Durée et format", "20 à 30 minutes de restitution, en visio ou sur place ; date convenue avant le démarrage."),
 ("Tarif", f"590 € ({TVA_MENTION}). Déduits de la première mission signée dans les 30 jours suivant la restitution, formation comprise."),
 ("Ce qui n’est pas inclus", "La formation et le déploiement ne font pas partie de l’Audit approfondi."),
])}
{faq("Peut-on se limiter à une seule tâche ?", "Oui. L’Audit approfondi part d’une seule tâche et débouche sur un premier test concret.")}
{faq("Faut-il transmettre des données confidentielles ?", "Non. Des exemples anonymisés ou des données fictives suffisent pour l’analyse.")}
{SAMPLE_AUDIT}</div></section>
{cta_end("Voyons si l’Audit approfondi correspond à votre entreprise.", motif="Audit approfondi", label="Demander un Audit approfondi")}
"""

# ---------------------------------------------------------------- Parcours d'adoption
PARCOURS = f"""
{route_head("Nos offres", "Parcours d’adoption IA", "Deux à trois usages prioritaires dans une même équipe : on teste, on met en œuvre, on installe les nouvelles habitudes et on mesure ce qui a changé.")}
<section class="chapter"><div class="wrap"><h2>La fiche en un coup d’œil</h2>
{facts([
 ("Pour qui", "Dirigeants et DRH qui veulent passer d’essais individuels à une pratique d’équipe."),
 ("Ce qui est inclus", "Diagnostic de l’équipe, formation-action sur ses tâches, essais comparés, réglages simples, accompagnement du manager et bilan mesuré."),
 ("Point de départ", "Vous avez déjà lancé des essais ? Nous partons de ce que l’équipe a testé. Sinon, nous choisissons ensemble les usages prioritaires."),
 ("Livrables", "Un bilan par usage, les modèles et règles documentés dans le périmètre convenu, et une décision pour la suite."),
 ("Résultat recherché", "Des usages réellement repris par l’équipe, avec un indicateur suivi avant et après."),
 ("Temps à prévoir", "Environ 7 heures au total par collaborateur, réparties sur la durée du parcours."),
 ("Tarif", f"À partir de 3 900 €, sur proposition après cadrage ({TVA_MENTION}). Périmètre, calendrier et budget sont fixés avant engagement."),
])}
<h2>Ce que votre équipe doit prévoir</h2>
<ol class="handoffs"><li><div><h3>Nommer un référent et fournir des exemples autorisés</h3><p>Le manager choisit l’équipe et les tâches à examiner. Les collaborateurs montrent comment ils travaillent aujourd’hui et ce qui bloque.</p></div></li>
<li><div><h3>Prévoir des moments de test et de validation</h3><p>Frédéric prépare les modèles, réalise les réglages simples convenus et guide les essais. Votre entreprise garde la main sur les accès ; son référent informatique valide les outils. Les collaborateurs testent et relisent les résultats.</p></div></li>
<li><div><h3>Installer la nouvelle habitude, sans tout faire reposer sur le manager</h3><p>Le manager fixe une règle commune et garde son rôle de décision. Un relais IA interne, volontaire et accompagné, anime un rituel de 15 minutes par semaine pour partager usages, difficultés et progrès. Pendant 90 jours, Frédéric accompagne ce relais et ajuste les usages qui coincent.</p></div></li>
<li><div><h3>Décider au bilan, usage par usage</h3><p>Frédéric et l’équipe comparent le temps total, les corrections et la qualité. Le manager décide de garder, d’ajuster, d’étendre ou d’arrêter chaque usage.</p></div></li></ol>
<div class="scope-note"><h3>Ce qui peut être configuré</h3><p>Modèles et réglages simples. Un scénario entre deux applications autorisées peut être inclus si les accès et le périmètre sont validés. Les migrations, développements et intégrations complexes sont cadrés séparément, avec un partenaire si besoin.</p></div>
<h2>Le calendrier des résultats</h2>{FRISE}{ENGAGEMENT}
{SUIVI}
<a class="textlink" href="/cas-clients/#bilan">Voir un exemple de bilan{A}</a></div></section>
{cta_end("Parlons de votre équipe et des usages à installer.", motif="Faire adopter des usages IA", label="Parler de mon équipe")}
"""

# ---------------------------------------------------------------- Formations
FORMATIONS = f"""
{route_head("Nos offres", "Formations-action IA par métier", "Votre équipe a besoin de savoir utiliser l’IA sur son propre travail, pas de voir une démonstration.")}
<section class="chapter"><div class="wrap"><h2>La fiche en un coup d’œil</h2>
{facts([
 ("Pour qui", "Dirigeants, managers, fonctions support et équipes métiers."),
 ("Ce qui est inclus", "Exercices sur les tâches du métier : produire, analyser, synthétiser, rechercher, préparer. Règles de confidentialité et de validation humaine."),
 ("Déroulement", "Choisir les exercices avec votre référent → pratiquer → relire → prévoir la reprise au poste de travail."),
 ("Ce que chacun emporte dès le jour 1", "Deux cas d’usage adaptés à son poste, au moins un usage testé sur une tâche réelle, des prompts et une méthode réutilisables, des consignes de vérification et de confidentialité."),
 ("Résultat recherché", "Réaliser une tâche avec l’IA et savoir vérifier le résultat sans dépendre du formateur."),
 ("Durée et format", "Une journée (7 h), 8 personnes au maximum, en présentiel ou à distance au même tarif. Pratique majoritaire, sur ChatGPT, Gemini, Claude, Copilot ou vos outils."),
 ("Tarif", f"1 190 € la journée ({TVA_MENTION}). Hors Île-de-France, déplacements aux frais réels validés avec vous."),
 ("Financement", "Formations finançables par votre OPCO via un organisme partenaire certifié Qualiopi. Attestation individuelle de participation remise à chaque participant."),
 ("Ce qui n’est pas inclus", "Le déploiement d’un processus ou l’intégration technique, qui relèvent du parcours d’adoption."),
])}
{faq("L’équipe s’entraîne-t-elle sur ses propres cas ?", "Oui, sur des données d’exercice ou des documents autorisés par votre entreprise.")}
{LUNDI}
{SUIVI}
<h2>Cinq formations métier</h2><div class="ux-grid">
<article class="ux-card"><h3>Direction et stratégie</h3><p>Organiser une veille, comparer des options et expliciter les hypothèses avant une décision. <strong>Mise en pratique :</strong> une note de décision qui distingue faits, hypothèses et points à vérifier.</p></article>
<article class="ux-card"><h3>Finance et reporting</h3><p>Préparer les commentaires de gestion, expliquer les écarts, rendre les rapports lisibles. Le tableur reste la source des chiffres. <strong>Mise en pratique :</strong> un commentaire de reporting dont chaque chiffre est rapproché de sa source.</p></article>
<article class="ux-card"><h3>Ressources humaines</h3><p>Supports d’intégration, communications internes, trames d’entretien, sans déléguer l’évaluation des personnes à l’outil. <strong>Mise en pratique :</strong> un support d’intégration vérifié avec une grille de relecture RH.</p></article>
<article class="ux-card"><h3>Juridique</h3><p>Structurer l’analyse d’un dossier, comparer des clauses, préparer une première note, avec confidentialité et validation par le juriste. <strong>Mise en pratique :</strong> une grille de comparaison reliée à ses sources.</p></article>
<article class="ux-card"><h3>Équipes commerciales</h3><p>Préparer relances, argumentaires et rendez-vous, structurer les comptes rendus clients. Validation humaine avant tout envoi. <strong>Mise en pratique :</strong> une relance personnalisée et sa règle de relecture.</p></article></div></div></section>
{cta_end("Construisons la journée autour des tâches de votre équipe.", motif="Former mon équipe", label="Demander un programme")}
"""

# ---------------------------------------------------------------- Référent IA
REFERENT = f"""
{route_head("Nos offres", "Référent IA", "Les usages utiles s’essoufflent quand personne ne les pilote. Le Référent IA vous donne un point d’appui régulier pour les garder vivants et en ouvrir de nouveaux.")}
<section class="chapter"><div class="wrap"><h2>La fiche en un coup d’œil</h2>
{facts([
 ("Pour qui", "Dirigeants et managers qui veulent piloter leurs usages IA sans recruter."),
 ("Ce qui est inclus chaque mois", "Une visioconférence stratégique de 60 minutes, un plan d’action priorisé et actualisé, une assistance par e-mail (réponse sous deux jours ouvrés), une veille personnalisée, la correction et l’amélioration de vos prompts, le suivi de l’utilisation des solutions en place. Jusqu’à 2 h 30 d’intervention cumulée par mois."),
 ("Pour le dirigeant", "Définir vos priorités IA, repérer les opportunités, éclairer les décisions d’investissement et de déploiement, piloter l’adoption par les équipes et prendre du recul sur les transformations de votre organisation."),
 ("Déroulement", "Choisir les usages à suivre → convenir d’une cadence → revoir les résultats et décider des actions suivantes."),
 ("Livrables", "Une synthèse mensuelle : priorités, actions convenues, indicateurs suivis."),
 ("Résultat recherché", "Des usages qui progressent au lieu de s’essouffler, et les prochains tests choisis à bon escient."),
 ("Engagement", "Accessible sans mission préalable. Engagement initial de 3 mois, puis reconduction mensuelle, résiliable sans frais avec un préavis d’un mois."),
 ("Tarif", f"490 € par mois ({TVA_MENTION})."),
 ("Ce qui n’est pas inclus", "Les développements spécifiques, automatisations complexes et formations complémentaires font l’objet d’une proposition séparée."),
])}
{faq("Dois-je m’abonner pour obtenir de l’aide après une intervention ?", "Non. Le suivi gratuit couvre les usages travaillés ensemble, sans abonnement. Le Référent IA ajoute un pilotage planifié, de la veille et l’exploration de nouveaux usages, sans avoir à recruter un responsable IA à temps plein.")}
</div></section>
{cta_end("Voyons si un Référent IA est utile pour votre entreprise.", motif="Échanger sur le Référent IA", label="En parler 30 minutes")}
"""

# ---------------------------------------------------------------- Méthode
METHODE = f"""
{route_head("Méthode et adoption", "Nous ne commençons pas par l’IA. Nous commençons par votre travail.", "Une tâche, un test, une décision. À chaque étape, chacun sait ce qu’il fait.")}
<section class="chapter"><div class="wrap"><h2>Six étapes, des rôles explicites</h2>{ROUTE_MAP}
<ol class="handoffs">
<li id="diagnostiquer"><div><h3>Diagnostiquer</h3><p>Frédéric et le référent observent la tâche, rencontrent les personnes qui la font et repèrent les irritants. Le dirigeant choisit la priorité et le point de comparaison.</p></div></li>
<li id="former"><div><h3>Former</h3><p>Frédéric anime. Les collaborateurs s’exercent sur leurs situations réelles et conviennent de ce qui doit être relu.</p></div></li>
<li id="experimenter"><div><h3>Expérimenter</h3><p>L’équipe compare un essai au processus actuel, sur des cas comparables et sans ignorer les corrections.</p></div></li>
<li id="mettre-en-oeuvre"><div><h3>Mettre en œuvre</h3><p>Frédéric réalise les réglages convenus. Le référent valide les accès, les utilisateurs testent ; les intégrations spécialisées restent hors périmètre standard.</p></div></li>
<li id="adopter"><div><h3>Adopter</h3><p>Le manager fixe une règle commune avec l’équipe. Un relais IA interne anime un rituel hebdomadaire de 15 minutes. Les obstacles rencontrés au poste de travail sont traités un par un.</p></div></li>
<li id="mesurer"><div><h3>Mesurer</h3><p>Frédéric et l’équipe confrontent temps, qualité et corrections au point de départ, à J+30, J+60 et J+90. Le manager décide de la suite.</p></div></li></ol>
<h2 class="mt">Le calendrier des résultats</h2>{FRISE}</div></section>
<section class="chapter tint" id="leviers"><div class="wrap"><p class="eyebrow">Ce qui fait la différence</p><h2>Les leviers humains de l’adoption</h2>
<p class="lede">Une entreprise peut avoir les meilleurs outils du marché : si les équipes ne savent pas quand les utiliser ni pourquoi changer leurs habitudes, rien ne bouge. Nous travaillons donc aussi sur les personnes.</p>
<div class="ux-grid">
<article class="ux-card"><h3>Les habitudes</h3><p>Une nouvelle pratique tient si elle s’insère dans une routine existante. Nous la rattachons à un moment précis de la semaine de travail.</p></article>
<article class="ux-card"><h3>Le rôle du manager</h3><p>Sans règle commune portée par le manager, chacun revient à ses réflexes. Nous l’aidons à fixer et faire vivre cette règle.</p></article>
<article class="ux-card"><h3>La coopération</h3><p>Partager ses modèles, relire ceux des autres, signaler ce qui ne marche pas : nous aidons l’équipe à le faire en confiance.</p></article>
<article class="ux-card"><h3>Les profils</h3><p>Tout le monde n’adopte pas au même rythme ni pour les mêmes raisons. Nous adaptons la façon d’embarquer chacun.</p></article>
<article class="ux-card"><h3>Les résistances</h3><p>Une réticence mérite d’être comprise avant d’être traitée. Nous écoutons les inquiétudes, expliquons la place de l’humain, partons d’une tâche simple choisie avec la personne, puis accompagnons dans la durée.</p></article>
<article class="ux-card"><h3>La mesure partagée</h3><p>Une équipe adopte ce qu’elle voit fonctionner. Un indicateur simple, suivi ensemble, vaut mieux qu’une promesse.</p></article></div>
</div></section>
<section class="chapter" id="reticences"><div class="wrap"><p class="eyebrow">Un collaborateur réticent n’est pas un obstacle</p><h2>Quatre étapes pour embarquer chacun</h2>
<ol class="handoffs">
<li><div><h3>Écouter et comprendre</h3><p>Perte d’emploi, expertise dévalorisée, doute sur ses compétences ou sur la confidentialité : il faut trouver l’origine réelle du blocage, sans minimiser l’inquiétude.</p></div></li>
<li><div><h3>Expliquer la place de l’humain</h3><p>L’IA n’est ni un remplaçant ni une solution miracle. Nous montrons ce qu’elle peut prendre en charge, ses limites, et ce qui demande toujours le jugement et la responsabilité du collaborateur.</p></div></li>
<li><div><h3>Partir d’une tâche simple, choisie avec lui</h3><p>Une tâche quotidienne, chronophage et peu risquée. Un premier essai ensemble, comparé à sa méthode habituelle : c’est lui qui juge ce qui lui apporte quelque chose.</p></div></li>
<li><div><h3>Accompagner dans la durée</h3><p>Du temps pour s’approprier, des réponses aux questions, des méthodes ajustées. Et une direction qui explique les objectifs et les conséquences de la transformation.</p></div></li></ol>
<p class="support-line">On ne fait pas adopter l’IA par obligation ou par effet de mode. On donne aux collaborateurs les moyens d’en comprendre l’utilité, d’en maîtriser les limites et de constater par eux-mêmes ce qu’elle améliore.</p></div></section>
{DONNEES}
{AI_ACT}
<section class="chapter" id="lecon"><div class="wrap"><p class="eyebrow">Retour d’expérience</p><h2>Ce que j’ai appris d’un projet qui n’a pas abouti</h2>
<div class="profile-copy"><p>Un hypermarché m’a sollicité : plusieurs collaborateurs voulaient utiliser l’IA pour la rédaction, la communication, l’organisation et le traitement de certaines informations. Leur intérêt était réel.</p>
<p>Mais il manquait l’essentiel : l’accord et l’implication de la direction. Sans cadre commun, sans validation des usages et sans soutien hiérarchique, le projet ne pouvait pas avancer durablement. Avec le recul, j’aurais dû consacrer davantage de temps au cadrage initial et vérifier que les décideurs étaient prêts à accompagner la démarche.</p>
<blockquote class="bio-quote">L’adoption de l’IA ne commence pas par le choix d’un outil ou la formation des collaborateurs. Elle commence par l’adhésion de la direction et la définition d’un cadre partagé.</blockquote>
<p>Depuis, je suis toujours le même ordre : échange avec le dirigeant, besoins métiers, validation des usages possibles, implication des équipes, puis formation et accompagnement. Il vaut mieux retarder un projet que lancer une démarche qui n’a pas les conditions pour réussir.</p></div></div></section>
<section class="chapter"><div class="wrap"><h2>Nos limites</h2><p class="lede">Mind Impact n’est ni un cabinet de cybersécurité, ni un cabinet juridique, ni une entreprise de services numériques. Si un besoin technique ou réglementaire spécialisé apparaît, nous vous orientons vers des partenaires compétents.</p></div></section>
{cta_end()}
"""

# ---------------------------------------------------------------- Pour qui
POURQUI = f"""
{route_head("Pour qui", "Même méthode, décisions différentes selon votre rôle", "Dirigeant, DRH ou manager : vous n’attendez pas la même chose de l’IA. Voici par où commencer, et avec qui nous ne travaillons pas.")}
<section class="chapter" id="dirigeants"><div class="wrap"><p class="eyebrow">Dirigeants de TPE et PME</p><h2>Récupérer du temps, et savoir ce que ça rapporte avant d’investir</h2>
<div class="ux-grid"><article class="ux-card"><h3>Votre situation</h3><p>Votre agenda est plein, vos équipes testent l’IA chacune de leur côté, et vous ne voulez pas lancer un projet lourd sans visibilité.</p></article>
<article class="ux-card"><h3>Ce que nous faisons</h3><p>Nous ciblons une tâche concrète, nous testons sur des cas réels et nous mesurons. Vous décidez ensuite, preuves en main.</p></article>
<article class="ux-card"><h3>Par où commencer</h3><p>L’Audit approfondi : 590 €, déduits si vous poursuivez dans les 30 jours.</p><a class="textlink" href="/audit-approfondi/">Voir l’Audit approfondi{A}</a></article></div></div></section>
<section class="chapter tint" id="drh"><div class="wrap"><p class="eyebrow">DRH et responsables formation</p><h2>Faire monter les équipes en compétence, et vérifier que ça change le travail</h2>
<div class="ux-grid"><article class="ux-card"><h3>Votre situation</h3><p>Vous devez développer les compétences IA, encadrer les usages et rassurer sur les données, tout en emportant l’adhésion des salariés.</p></article>
<article class="ux-card"><h3>Ce que nous faisons</h3><p>Des formations-action sur les tâches réelles, des règles d’usage claires, puis un accompagnement de la mise en pratique et de l’adoption.</p></article>
<article class="ux-card"><h3>Par où commencer</h3><p>Une formation-action par métier, ou un parcours d’adoption pour une équipe pilote.</p><a class="textlink" href="/formations/">Voir les formations{A}</a></article></div></div></section>
<section class="chapter" id="managers"><div class="wrap"><p class="eyebrow">Managers et responsables métiers</p><h2>Rendre du temps à l’équipe sans lui ajouter une charge</h2>
<div class="ux-grid"><article class="ux-card"><h3>Votre situation</h3><p>Réunions, comptes rendus, reporting : l’équipe manque de temps, et chaque nouveauté est vécue comme une contrainte de plus.</p></article>
<article class="ux-card"><h3>Ce que nous faisons</h3><p>Nous partons de vos tâches, nous construisons avec l’équipe une pratique simple et nous vous aidons à la faire tenir.</p></article>
<article class="ux-card"><h3>Par où commencer</h3><p>Le parcours d’adoption, sur deux à trois usages prioritaires. Vous n’avez pas à tout porter seul : un relais IA interne et Frédéric prennent le relais pendant 90 jours.</p><a class="textlink" href="/parcours-adoption/">Voir le parcours{A}</a></article></div></div></section>
<section class="chapter tint" id="secteurs"><div class="wrap"><p class="eyebrow">Le terrain, de l’intérieur</p><h2>Des contraintes que je connais pour les avoir vécues</h2>
<div class="ux-grid"><article class="ux-card"><h3>Commerce et retail</h3><p>Directeur régional d’un réseau de 12 points de vente : enjeux commerciaux, managériaux et opérationnels.</p></article>
<article class="ux-card"><h3>Restauration</h3><p>Création et gestion de trois établissements, jusqu’à 25 collaborateurs : exploitation, management, relation client.</p></article>
<article class="ux-card"><h3>Formation professionnelle</h3><p>13 ans de formation et d’accompagnement, environ 1 300 personnes formées en IA et soft skills.</p></article></div>
<p class="support-line">C’est pourquoi j’adapte les usages de l’IA aux métiers et aux processus réels de chaque entreprise, plutôt que de proposer une formation standardisée.</p></div></section>
<section class="chapter" id="refus"><div class="wrap"><p class="eyebrow">Pour être clair dès le départ</p><h2>Les missions que nous refusons</h2>
<div class="ux-grid"><article class="ux-card"><h3>Remplacer des collaborateurs</h3><p>Les projets dont le seul objectif est de remplacer des personnes par l’IA. Nous croyons à l’amélioration du travail et à la complémentarité entre l’humain et l’IA.</p></article>
<article class="ux-card"><h3>Sans implication de la direction</h3><p>L’adoption ne peut pas reposer uniquement sur les salariés ou sur un formateur extérieur. Elle demande un engagement minimal du dirigeant et un cadre partagé.</p></article>
<article class="ux-card"><h3>Les formations hors sol</h3><p>Montrer des outils ou dérouler un catalogue de fonctionnalités ne change pas le travail. Nous partons des métiers, des difficultés quotidiennes et de vos objectifs.</p></article></div>
<p class="support-line"><strong>L’IA ne doit pas être une formation de plus. Elle doit devenir un véritable levier d’amélioration pour l’entreprise et pour ceux qui y travaillent.</strong></p></div></section>
{cta_end()}
"""

# ---------------------------------------------------------------- Exemples
EXEMPLES = f"""
{route_head("Exemples", "À quoi ressemblent nos livrables", "Une synthèse avant le test, un bilan après le test. Ces exemples illustrent le format de nos restitutions.")}
<section class="chapter"><div class="wrap"><h2>Un Audit approfondi sur les relances de devis</h2>{SAMPLE_AUDIT}
<a class="textlink" href="/audit-approfondi/">Voir l’offre Audit approfondi{A}</a></div></section>
<section class="chapter tint"><div class="wrap"><h2>Après le test : le bilan</h2>{SAMPLE_BILAN}
<a class="textlink" href="/parcours-adoption/">Voir le parcours d’adoption{A}</a></div></section>
{cta_end()}
"""

# ---------------------------------------------------------------- À propos
APROPOS = f"""
{route_head("À propos", "Frédéric Zammit", "Fondateur de Mind Impact. Formateur depuis 13 ans, ancien dirigeant opérationnel, conférencier.")}
<section class="chapter"><div class="wrap"><h2>Du terrain à l’IA</h2><div class="media-split portrait-split"><figure><img src="/assets/frederic-portrait.webp" alt="Portrait de Frédéric Zammit, fondateur de Mind Impact" width="800" height="586"></figure><div><blockquote class="bio-quote">Je ne viens pas de l’IA pour parler de technologie. Je viens du terrain pour aider les équipes à changer leur manière de travailler.</blockquote></div></div>
<div class="profile-copy"><p>Je suis Frédéric Zammit, fondateur et président de Mind Impact. Depuis 13 ans, je forme et j’accompagne des équipes : environ 1 300 personnes formées en IA et en soft skills.</p>
<p>Avant de former, j’ai dirigé un réseau régional de 12 points de vente et 86 collaborateurs, puis créé et géré trois restaurants avec jusqu’à 25 collaborateurs. Je connais les objectifs, les priorités, les résistances au changement et la nécessité d’obtenir des résultats sans compliquer le quotidien.</p>
<p>Je forme aujourd’hui à l’IA générative et aux compétences relationnelles : dirigeants, équipes RH et finance, managers, formateurs. Mes clients m’ont confié la formation de leurs équipes, en direct ou via des organismes partenaires : LVMH, Cartier, Fédération Française de Football, Carrefour, Canal+, France Télévisions et des clients publics.</p>
<figure class="wide-photo"><img src="/assets/frederic-conference.webp" alt="Frédéric Zammit en conférence" width="1100" height="994" loading="lazy"></figure>
<h3>Certifications</h3><ul><li>DISC et Five Behaviors, Discernys (2026)</li><li>Formations IA (Gemini, Claude, ChatGPT), SLN Academy (2026)</li><li>Coaching professionnel, CEF MindSkills (2024)</li><li>Accompagnement au changement et animation à distance, MB Institut (2023)</li></ul>
<h3>Conférences</h3><p>Geopost (2026), Campus Condorcet (2024), ENSUP (2021), Formavar (2019), Vitamine (2017). <a href="/conferences/">Voir les thèmes de conférence</a>.</p>
<h3>Un interlocuteur unique</h3><p>Mind Impact est une structure à taille humaine : je m’occupe moi-même de la relation, de l’analyse des besoins, de la conception et de l’accompagnement. Si je suis indisponible, vous êtes informé immédiatement et nous trouvons ensemble une solution : report, réorganisation du calendrier ou, si nous l’avons convenu, un partenaire de confiance avec qui je travaille depuis plus de 13 ans. Mon engagement : ne jamais vous laisser sans visibilité ni solution.</p>
<p>Ce que je cherche après une intervention : une pratique que votre équipe reprend sans moi, et dont elle sait juger l’utilité. Pas une dépendance à Mind Impact.</p>
<p class="form-note">Déclaration d’activité enregistrée sous le numéro {NDA} auprès du préfet de région d’Île-de-France. Cet enregistrement ne vaut pas agrément de l’État.</p></div>
{SUIVI}</div></section>
{cta_end()}
"""

# ---------------------------------------------------------------- FAQ
FAQ = f"""
{route_head("Questions fréquentes", "Questions fréquentes", "Les réponses pour choisir votre point de départ, comprendre ce que vous achetez et savoir sur quoi compter ensuite.")}
<section class="chapter"><div class="wrap">
<section class="faq-group"><h2>Choisir le bon point de départ</h2>
{faq("Nous avons déjà payé une formation IA qui n’a rien changé. Pourquoi serait-ce différent ?", "Parce que nous ne nous arrêtons pas à la formation. Nous partons de vos tâches réelles, un relais interne fait vivre la pratique chaque semaine, et nous revenons à J+30, J+60 et J+90 pour mesurer ce qui a changé. Si l’écart vient de notre accompagnement, nous corrigeons sans facturer.")}
{faq("Je n’ai pas encore de projet IA. Puis-je vous contacter ?", "Oui. L’échange gratuit de 30 minutes sert à comprendre votre activité et à repérer une piste utile, sans choisir d’outil ni préparer de dossier.")}
{faq("Le premier échange m’engage-t-il ?", "Non. Vous repartez avec une piste à explorer ou vous décidez de ne pas aller plus loin. L’analyse d’une tâche et la restitution écrite relèvent de l’Audit approfondi.")}
{faq("Quelle différence entre l’Audit Flash offert et l’Audit approfondi ?", "L’Audit Flash offert est un échange de 30 minutes pour parler de vos envies et de votre projet. L’Audit approfondi, à 590 €, analyse une tâche en détail et vous remet une synthèse écrite avec le premier test à mener.")}
{faq("Comment choisir entre Audit approfondi, formation et parcours d’adoption ?", "L’Audit approfondi éclaire une décision. La formation développe une compétence métier. Le parcours met en pratique, installe et mesure plusieurs usages avec une équipe.")}
</section>
<section class="faq-group"><h2>Comprendre ce que vous achetez</h2>
{faq("Que comprend l’Audit approfondi à 590 € ?", "Une tâche, un entretien de 45 à 60 minutes, l’analyse de deux ou trois exemples autorisés, une synthèse d’une page et 20 à 30 minutes de restitution.")}
{faq("Si je poursuis, que deviennent les 590 € ?", "Ils sont déduits de la première mission signée dans les 30 jours suivant la restitution, y compris s’il s’agit d’une formation.")}
{faq("Faut-il acheter un nouvel outil ?", "Pas nécessairement. Nous partons des outils déjà autorisés dans votre entreprise. Si un nouvel outil est pertinent, ses conditions d’usage et ses coûts sont vérifiés avant le test.")}
{faq("Qui configure les outils ?", "Mind Impact prépare les modèles, réalise des réglages simples et documente la pratique. Votre entreprise garde la main sur les accès. Les intégrations complexes sont cadrées à part.")}
</section>
<section class="faq-group"><h2>Données et résultats</h2>
{faq("Peut-on commencer sans transmettre de données confidentielles ?", "Oui. Un premier échange ne demande aucun document. Un essai peut démarrer avec des données fictives ou des exemples anonymisés.")}
{faq("Comment protégez-vous nos données ?", "La confidentialité fait partie de l’accompagnement : sensibilisation aux risques, liste des informations à ne jamais confier à un outil non autorisé, bonnes pratiques selon vos outils, vérification humaine des réponses. Un accord de confidentialité peut être signé, et nous recommandons une charte interne d’usage de l’IA adaptée à vos règles.")}
{faq("Le règlement européen sur l’IA nous concerne-t-il ?", "Depuis le 2 février 2025, l’article 4 demande aux entreprises qui utilisent l’IA de veiller à la maîtrise de ces outils par leurs collaborateurs. Nous fournissons un suivi des personnes formées, des attestations individuelles et une charte personnalisée pour documenter vos actions, sans nous substituer à un conseil juridique ni garantir votre conformité.")}
{faq("Comment savez-vous si l’IA apporte vraiment quelque chose ?", "Nous choisissons un indicateur avant le test : temps total, corrections, qualité ou fréquence d’usage. Nous comparons des cas similaires. Si la relecture annule le gain ou si personne ne reprend la pratique, on ajuste ou on arrête.")}
{faq("Et si le bilan à 90 jours ne montre aucun progrès ?", "Nous analysons les causes avec vous. Si l’écart vient de notre accompagnement ou d’un livrable inadapté, nous corrigeons sans facturation supplémentaire. Si les conditions étaient réunies mais que les résultats restent insuffisants, nous offrons une séance corrective. Il n’y a pas de remboursement automatique : les résultats dépendent aussi de l’implication de l’entreprise.")}
{faq("Quand verrons-nous les premiers résultats ?", "Dès le premier jour : chaque participant repart avec deux cas d’usage adaptés à son poste et au moins un usage testé sur une tâche réelle. Point d’usage à J+30, premier bilan chiffré à J+60, bilan d’adoption à J+90.")}
</section>
<section class="faq-group"><h2>IA, emploi et équipes</h2>
{faq("Est-ce que l’IA va me permettre de réduire mes effectifs ?", "Elle peut faire évoluer vos besoins en compétences, votre organisation et parfois vos effectifs. Mais nous ne vous promettons pas de réduire votre masse salariale. Nous identifions d’abord les tâches à améliorer, les gains réellement accessibles et leurs conséquences sur l’organisation. Les projets dont le seul but est de remplacer des collaborateurs, nous les refusons.")}
{faq("Que dites-vous aux collaborateurs inquiets pour leur métier ?", "Que leurs interrogations sont légitimes. L’IA aide à rédiger, analyser, organiser ou rechercher plus vite, mais elle a besoin de leur expertise pour vérifier, décider, contextualiser et assumer les résultats. Nous ne leur expliquons pas que rien ne changera : nous les aidons à comprendre ces changements et à y prendre leur place.")}
{faq("Nos managers n’ont pas le temps de porter la démarche. Comment faire ?", "L’accompagnement ne repose pas sur leur seule disponibilité : un rituel de 15 minutes par semaine, un relais IA interne volontaire et accompagné, et un relais Mind Impact pendant 90 jours. Le manager garde la décision et le soutien. Sans aucune ressource interne, nous adaptons le dispositif dès le diagnostic, mais une adoption durable demande un minimum de soutien de l’entreprise.")}
</section>
<section class="faq-group"><h2>Organisation pratique</h2>
{faq("Combien coûte une journée de formation ?", f"1 190 € la journée de 7 heures, pour 8 personnes au maximum ({TVA_MENTION}). Les formations sont finançables par votre OPCO via un organisme partenaire certifié Qualiopi.")}
{faq("Intervenez-vous hors Île-de-France ou à distance ?", "Oui, partout en France, en présentiel comme à distance. La distance est au même tarif quand le programme et le niveau d’accompagnement sont équivalents. Hors Île-de-France, les frais de déplacement et d’hébergement sont facturés aux frais réels, après votre accord.")}
{faq("Sous quel délai pouvez-vous démarrer ?", "Nous visons un démarrage trois semaines après validation du devis, selon le planning. Nous limitons volontairement le nombre de missions en parallèle pour garder une disponibilité réelle.")}
{faq("Que se passe-t-il si Frédéric est indisponible ?", "Vous êtes informé immédiatement et une solution est trouvée avec vous : report, réorganisation du calendrier ou, si vous l’avez accepté, un partenaire de confiance. Vous n’êtes jamais laissé sans visibilité ni solution.")}
{faq("À qui appartiennent les livrables ?", "Les documents propres à votre entreprise (charte, procédures, prompts personnalisés, trames, supports) vous restent, avec un droit d’usage interne permanent : vous pouvez les adapter et les transmettre, y compris aux nouveaux arrivants. Mind Impact garde ses méthodes, modèles génériques et outils préexistants. Des sessions d’intégration complémentaires sont possibles.")}
</section>
<section class="faq-group" id="suivi"><h2>Après l’intervention</h2>
{faq("Qui bénéficie du suivi gratuit et illimité ?", "Les participants initiaux, sans abonnement et sans date de fin, pour les usages travaillés ensemble. Le suivi ne couvre pas la formation d’une nouvelle équipe ni le déploiement d’un nouvel usage.")}
{faq("Comment vous joindre et sous quel délai ?", "Par le formulaire, par SMS ou par e-mail. Le premier retour est prévu sous deux jours ouvrés.")}
{faq("Quand une demande devient-elle une nouvelle mission ?", "Une nouvelle équipe à former, un nouvel usage à déployer ou une migration dépassent le suivi gratuit. Frédéric vous le signale et propose un devis avant tout travail facturable.")}
{faq("Quelle différence avec le Référent IA ?", "Le suivi gratuit répond aux questions des participants. Le Référent IA, à 490 € par mois, ajoute un pilotage planifié : une visio stratégique de 60 minutes, un plan d’action, de la veille et l’amélioration des usages, jusqu’à 2 h 30 par mois. Le suivi ne remplace pas non plus le bilan de résultats à 90 jours.")}
</section>
<a class="btn" href="{CALENDLY}"{EXT}>Être rappelé dans la journée{A}</a></div></section>
"""

# ---------------------------------------------------------------- Contact
MOTIFS = ["Découvrir l’IA pour mon entreprise", "Audit approfondi", "Améliorer une tâche", "Former mon équipe",
          "Faire adopter des usages IA", "Échanger sur le Référent IA", "Conférence ou sensibilisation",
          "Demander un suivi après intervention", "Autre demande"]
CONTACT = f"""
{route_head("Contact", "Demander un échange gratuit de 30 min", "Pour savoir où l’IA peut aider votre entreprise ou parler d’une tâche précise. Sans engagement.")}
<section class="chapter"><div class="wrap"><div class="ux-callout offert-callout"><strong>Le plus simple : être rappelé</strong><p>Laissez votre nom et votre numéro. Frédéric vous rappelle dans la journée (jours ouvrés) pour convenir ensemble d’un rendez-vous.</p><a class="btn gold" href="{CALENDLY}"{EXT}>Être rappelé dans la journée{A}</a></div>
<h2>Ou envoyez votre demande</h2><div class="contact-grid"><div class="contact-top form-light">
<p class="contact-expect"><strong>Premier retour sous deux jours ouvrés.</strong> Frédéric vous propose ensuite un créneau.</p>
<form action="/envoi.php" method="post" aria-describedby="note-formulaire">
<p class="hp" aria-hidden="true"><label>Ne pas remplir<input type="text" name="site_web" tabindex="-1" autocomplete="off"></label></p>
<label>E-mail professionnel (obligatoire)<input autocomplete="email" maxlength="254" name="email" required type="email"></label>
<label>Motif (obligatoire)<select name="motif" required><option value="">Sélectionnez un motif</option>{"".join(f"<option>{m}</option>" for m in MOTIFS)}</select></label>
<label>Quelle tâche vous fait perdre du temps ? (facultatif)<textarea maxlength="4000" name="message" placeholder="Exemple : nos relances de devis prennent trop de temps." rows="3"></textarea></label>
<details class="optional"><summary>Ajouter vos coordonnées <span>Facultatif</span></summary>
<label>Nom<input autocomplete="name" maxlength="120" name="nom"></label>
<label>Entreprise<input autocomplete="organization" maxlength="150" name="entreprise"></label>
<label>Fonction<input autocomplete="organization-title" maxlength="120" name="fonction"></label>
<label>Taille de l’entreprise<select name="taille"><option value="">Non précisé</option><option>Moins de 10 salariés</option><option>10 à 49 salariés</option><option>50 à 249 salariés</option><option>250 salariés et plus</option></select></label>
<label>Téléphone<input autocomplete="tel" maxlength="30" name="telephone" type="tel"></label></details>
<p class="form-note" id="note-formulaire">Ces informations servent uniquement à répondre à votre demande. N’incluez pas de données confidentielles. <a href="/confidentialite/">Confidentialité</a></p>
<button class="btn" type="submit">Envoyer ma demande</button></form></div>
<aside><h3>Vous préférez écrire ou appeler ?</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a></p>
<h3>Et ensuite ?</h3><p>Pendant l’échange, vous identifiez une piste à explorer ou vous décidez de ne pas aller plus loin. Ce premier échange n’est pas un Audit approfondi.</p>
<p>Basé à Butry-sur-Oise (Val-d’Oise), Frédéric intervient en Île-de-France et partout en France, en présentiel ou à distance.</p></aside></div></div></section>
"""

MERCI = f"""
{route_head("Contact", "Merci, votre demande est envoyée", "Frédéric vous répond sous deux jours ouvrés pour convenir d’un créneau.")}
<section class="chapter"><div class="wrap"><p>En attendant, vous pouvez découvrir <a href="/methode/">notre méthode</a> ou <a href="/cas-clients/">nos cas clients</a>.</p>
<a class="btn" href="/">Retour à l’accueil{A}</a></div></section>
"""

ERREUR = f"""
{route_head("Contact", "Votre demande n’a pas pu être envoyée", "Vérifiez votre adresse e-mail et le motif, puis réessayez. Vous pouvez aussi écrire ou appeler directement.")}
<section class="chapter"><div class="wrap"><p><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a></p>
<a class="btn" href="/contact/">Revenir au formulaire{A}</a></div></section>
"""

# ---------------------------------------------------------------- Cas clients (missions réelles, clients anonymisés à leur demande)
def case(n, secteur, titre, depart, actions, estimation, hypotheses, lecture, id_):
    lis = "".join(f"<li>{a}</li>" for a in actions)
    est = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in estimation)
    return (f'<article class="sample case-real" id="{id_}"><p class="micro">Cas {n} · {secteur} · Client anonymisé à sa demande</p>'
            f'<h3>{titre}</h3><h4>Le point de départ</h4><p>{depart}</p>'
            f'<h4>Ce que nous avons fait</h4><ul>{lis}</ul>'
            f'<h4>Résultats mesurés</h4><dl>{est}</dl><p class="form-note">Base de calcul : {hypotheses}</p>'
            f'<p><strong>Pour le dirigeant :</strong> {lecture}</p></article>')

CASES = [
 case(1, "PME de services", "35 collaborateurs devenus utilisateurs opérationnels de l’IA",
      "Les collaborateurs passaient une partie importante de leur journée à rédiger des e-mails et des comptes rendus, à synthétiser des documents et à préparer des réunions. L’IA était connue, mais les usages restaient individuels et irréguliers. La direction ne voulait pas une formation de plus : elle voulait récupérer du temps de travail.",
      ["Analyse des activités quotidiennes pour repérer les tâches répétitives au meilleur potentiel.",
       "Sélection des usages présentant un intérêt économique.",
       "Formation des 35 collaborateurs à partir de leurs situations professionnelles : e-mails, comptes rendus, synthèses, documents commerciaux.",
       "Méthodes pour obtenir des réponses fiables, contrôler les résultats et éviter les erreurs.",
       "Accompagnement de la transposition des acquis dans le travail quotidien."],
      [("Valeur annuelle du temps récupéré", "32 200 €"), ("Investissement", "9 800 €"), ("Retour sur investissement", "environ 3,7 mois")],
      "réduction de 35 % du temps consacré aux tâches ciblées, valorisée au coût horaire chargé.",
      "l’entreprise n’a pas payé pour apprendre une technologie, mais pour réduire le temps passé sur des tâches à faible valeur et le réaffecter à ses priorités.", "pme-services"),
 case(2, "Industrie agroalimentaire, 120 salariés", "Redonner du temps aux managers pour piloter la production",
      "Les 15 managers du site jonglaient entre pilotage opérationnel, équipes, réunions, reporting et communication interne. Plusieurs heures par semaine partaient dans la production et la reformulation d’informations.",
      ["Préparation des réunions de production et rédaction de comptes rendus structurés.",
       "Transformation de notes en plans d’action et synthèse des remontées terrain.",
       "Préparation des communications internes et structuration des reportings.",
       "Règles de contrôle humain : l’IA ne remplace jamais le jugement du manager, notamment sur la sécurité et la qualité."],
      [("Valeur annuelle récupérée", "45 540 €"), ("Investissement", "18 000 €"), ("Retour sur investissement", "environ 4,7 mois")],
      "15 managers, 4 heures hebdomadaires ciblées, 46 semaines, coût horaire chargé de 55 €, réduction du temps de 30 %.",
      "une heure récupérée par un manager, c’est une heure réinvestie dans la résolution de problèmes et l’animation des équipes.", "industrie"),
 case(3, "Réseau automobile, six concessions", "Transformer le temps administratif des commerciaux en temps de vente",
      "Les commerciaux passaient trop de temps à rédiger des relances, préparer des argumentaires, répondre aux demandes et rechercher des informations, au détriment des échanges clients.",
      ["Parcours de mise en pratique construit autour du cycle de vente.",
       "Relances adaptées au contexte client, argumentaires personnalisés, préparation des rendez-vous.",
       "Reformulation des réponses aux objections et adaptation du discours aux profils clients.",
       "Synthèses et suivis commerciaux, avec validation humaine avant toute communication engageante."],
      [("Temps récupéré", "1 472 heures par an"), ("Valeur de productivité", "55 936 € par an"), ("Investissement", "15 000 €"), ("Retour sur investissement", "environ 3,2 mois")],
      "40 commerciaux, 2 heures hebdomadaires ciblées, coût chargé de 38 €/h, réduction de 40 %.",
      "l’enjeu n’est pas seulement de gagner du temps, mais de le réallouer aux activités qui génèrent du chiffre d’affaires.", "automobile"),
 case(4, "Cabinet de conseil, 18 consultants", "Augmenter la capacité de production sans recruter immédiatement",
      "Les journées des consultants étaient largement absorbées par la préparation des missions, la recherche documentaire, la synthèse et la rédaction de livrables. Le dirigeant y voyait une limite à la croissance.",
      ["Étude du déroulement d’une mission type, de la collecte d’informations à la restitution.",
       "Ateliers sur des situations réelles : synthèses de documents, préparation d’entretiens, plans de restitution, premières versions de recommandations.",
       "Contrôle des sources, confidentialité des données clients et responsabilité du consultant sur la production finale."],
      [("Capacité libérée", "1 656 heures par an"), ("Investissement", "12 500 €")],
      "6 heures hebdomadaires ciblées par consultant, réduction de 30 %, 46 semaines. Cette capacité n’a de valeur commerciale que si elle est réinvestie dans des missions.",
      "la vraie opportunité n’est pas seulement de réduire les coûts, mais d’absorber davantage d’activité sans augmenter les effectifs au même rythme.", "conseil"),
 case(5, "PME multiservices, 50 salariés", "Passer d’une utilisation dispersée à une adoption collective",
      "Plusieurs solutions d’IA étaient déjà utilisées : certains avaient leurs méthodes, d’autres n’utilisaient rien. Pratiques hétérogènes, qualité variable, aucune mesure de la valeur créée.",
      ["Diagnostic des usages existants et des irritants.",
       "Priorisation des opportunités selon la valeur, la facilité de déploiement et les risques.",
       "Formation aux méthodes de travail, à la vérification des résultats et aux limites des outils.",
       "Cas d’usage par fonction : direction, administratif, commercial, RH, management.",
       "Accompagnement des managers pour l’adoption, puis mesure du temps récupéré et du taux d’utilisation."],
      [("Valeur annuelle de capacité libérée", "108 000 €"), ("Investissement", "25 000 €"), ("Retour sur investissement", "environ 2,8 mois")],
      "2 400 heures récupérées sur 12 mois, valorisées à 45 €/h.",
      "la transformation ne consiste pas à multiplier les licences ou les formations, mais à installer des pratiques cohérentes, sécurisées et utiles.", "multiservices"),
]

CAS = f"""
{route_head("Cas clients", "Ce qui a changé chez nos clients", "Cinq missions réalisées par Mind Impact. Les entreprises ont demandé à rester anonymes. Les résultats ont été mesurés ; la base de calcul est indiquée sous chaque cas.")}
<section class="chapter"><div class="wrap"><figure class="review review-main"><blockquote>« Incroyable, j’ai eu l’occasion de faire appel à Frédéric et ses résultats ont été incroyables pour mes équipes. Encore merci. »</blockquote><figcaption>Sébastien Breton, manager de magasin · accompagnement de son équipe à l’IA</figcaption></figure><div class="cases-list">{"".join(CASES)}</div></div></section>
<section class="chapter tint"><div class="wrap"><h2>Nos livrables</h2><p class="lede">Ce que vous recevez concrètement : une synthèse avant le test, un bilan après.</p>{SAMPLE_AUDIT}{SAMPLE_BILAN}</div></section>
{cta_end()}
"""

HOME_CASES = f"""
<section class="chapter"><div class="wrap"><p class="eyebrow">Cas clients</p><h2>Ils ont transformé leur façon de travailler</h2>
<div class="ux-grid">
<article class="ux-card"><p class="micro">PME de services</p><h3>35 collaborateurs passés d’usages individuels à des pratiques d’équipe</h3><p>Valeur du temps récupéré : <strong>32 200 € par an</strong> pour 9 800 € investis.</p><a class="textlink" href="/cas-clients/#pme-services">Lire le cas{A}</a></article>
<article class="ux-card"><p class="micro">Industrie agroalimentaire</p><h3>15 managers qui retrouvent du temps pour piloter la production</h3><p>Valeur mesurée : <strong>45 540 € par an</strong> pour 18 000 € investis.</p><a class="textlink" href="/cas-clients/#industrie">Lire le cas{A}</a></article>
<article class="ux-card"><p class="micro">Réseau automobile</p><h3>40 commerciaux qui consacrent plus de temps à la vente</h3><p>Temps récupéré : <strong>1 472 heures par an</strong>.</p><a class="textlink" href="/cas-clients/#automobile">Lire le cas{A}</a></article></div>
<p class="support-line">Clients anonymisés à leur demande. Base de calcul détaillée dans chaque cas.</p></div></section>
"""
HOME = HOME.replace('<section class="chapter tint"><div class="wrap"><h2>Voici ce que vous recevez après un Audit approfondi</h2>', HOME_CASES + '<section class="chapter tint"><div class="wrap"><h2>Voici ce que vous recevez après un Audit approfondi</h2>')

# ---------------------------------------------------------------- Diagnostic offert + outil d'orientation
OFFERT = "Audit Flash offert (30 min)"
OFFERT_MOTIF = "Audit Flash offert (30 min)"

ORIENT_WIDGET = """
<div class="orient" data-orient>
<form class="orient-form" novalidate>
<fieldset><legend><span>1/4</span> Où en est votre entreprise avec l’IA ?</legend>
<label><input type="radio" name="q1" value="a"> Personne ne l’utilise vraiment</label>
<label><input type="radio" name="q1" value="b"> Quelques personnes testent, chacune de leur côté</label>
<label><input type="radio" name="q1" value="c"> Plusieurs usages existent, mais rien n’est organisé</label>
<label><input type="radio" name="q1" value="d"> Des usages sont installés, nous voulons les faire durer</label></fieldset>
<fieldset><legend><span>2/4</span> Qu’est-ce qui compte le plus pour vous aujourd’hui ?</legend>
<label><input type="radio" name="q2" value="a"> Gagner du temps sur une tâche précise</label>
<label><input type="radio" name="q2" value="b"> Faire monter mes équipes en compétence</label>
<label><input type="radio" name="q2" value="c"> Que les bons usages deviennent une habitude d’équipe</label>
<label><input type="radio" name="q2" value="d"> Savoir par où commencer</label></fieldset>
<fieldset><legend><span>3/4</span> Combien de personnes sont concernées ?</legend>
<label><input type="radio" name="q3" value="a"> Moi, ou une à deux personnes</label>
<label><input type="radio" name="q3" value="b"> Une équipe (3 à 15 personnes)</label>
<label><input type="radio" name="q3" value="c"> Plusieurs équipes ou toute l’entreprise</label></fieldset>
<fieldset><legend><span>4/4</span> Avez-vous repéré la tâche à améliorer ?</legend>
<label><input type="radio" name="q4" value="a"> Oui, précisément</label>
<label><input type="radio" name="q4" value="b"> J’ai quelques idées</label>
<label><input type="radio" name="q4" value="c"> Pas encore</label></fieldset>
<p class="orient-error" role="alert" hidden>Répondez aux quatre questions pour voir la recommandation.</p>
<button class="btn" type="submit">Voir ce qui me correspond</button>
<p class="form-note">Rien n’est enregistré ni envoyé : le calcul se fait dans votre navigateur.</p>
</form>
<div class="orient-result" aria-live="polite" hidden></div>
</div>
<script>
(()=>{const root=document.querySelector('[data-orient]');if(!root)return;
const R={
 offert:{t:'Commencez par l’Audit Flash offert de 30 minutes',p:'Vous n’avez pas besoin d’acheter quoi que ce soit pour l’instant. Prenez 30 minutes avec Frédéric pour parler de votre activité et de vos envies : vous repartirez avec une ou deux pistes concrètes, que vous pourrez explorer seul si vous le souhaitez.',prep:'Notez deux ou trois tâches qui prennent du temps chaque semaine.',href:'__CAL__',cta:'Être rappelé dans la journée',more:null},
 audit:{t:'L’Audit approfondi est probablement le bon point de départ',p:'Vous savez déjà quelle tâche vous coûte du temps. L’Audit approfondi l’examine de près et vous dit, en une page, ce qui mérite un test et ce qui ne vaut pas l’investissement.',prep:'Rassemblez deux ou trois exemples de cette tâche (anonymisés si besoin).',href:'__CAL__',cta:'En parler d’abord 30 minutes, gratuitement',more:['/audit-approfondi/','Voir le détail de l’Audit approfondi']},
 formation:{t:'Une formation-action par métier semble adaptée',p:'Votre priorité est la compétence de vos équipes. Une journée sur leurs propres tâches, avec une méthode de vérification, leur donne une base solide avant d’aller plus loin.',prep:'Listez les métiers concernés et le nombre de participants.',href:'__CAL__',cta:'Vérifier ensemble en 30 minutes offertes',more:['/formations/','Voir les formations']},
 parcours:{t:'Le parcours d’adoption correspond à votre situation',p:'Des usages existent déjà ou vous visez une équipe entière : l’enjeu n’est plus de découvrir l’IA, mais d’en faire une habitude partagée et mesurée.',prep:'Identifiez l’équipe pilote et la personne qui pourrait jouer le rôle de référent.',href:'__CAL__',cta:'En parler 30 minutes, gratuitement',more:['/parcours-adoption/','Voir le parcours d’adoption']},
 referent:{t:'Le Référent IA vous aidera à faire durer vos usages',p:'Vos usages sont installés. Ce qui compte maintenant, c’est de les garder vivants, de suivre les résultats et de choisir les prochains tests sans y passer vos propres journées.',prep:'Faites la liste des usages en place et de ceux qui s’essoufflent.',href:'__CAL__',cta:'En parler 30 minutes, gratuitement',more:['/referent-ia/','Voir le Référent IA']},
 solo:{t:'À votre échelle, commencez simplement',p:'Pour une ou deux personnes, un accompagnement complet n’est pas forcément rentable. L’Audit Flash offert vous permettra de repérer les usages les plus utiles ; souvent, quelques bonnes pratiques suffisent pour démarrer.',prep:'Notez les tâches que vous aimeriez alléger.',href:'__CAL__',cta:'Être rappelé dans la journée',more:null}};
function pick(a){
 if(a.q1==='d')return 'referent';
 if(a.q3==='a'&&a.q2!=='a')return 'solo';
 if(a.q2==='d'||(a.q4==='c'&&a.q2!=='b'))return 'offert';
 if(a.q2==='b')return 'formation';
 if(a.q2==='c'||(a.q1==='c'&&a.q3!=='a'))return 'parcours';
 if(a.q2==='a'&&a.q4!=='c')return 'audit';
 return 'offert';}
const form=root.querySelector('form'),out=root.querySelector('.orient-result'),err=root.querySelector('.orient-error');
form.addEventListener('submit',e=>{e.preventDefault();const d=new FormData(form),a={};
 for(const k of ['q1','q2','q3','q4'])a[k]=d.get(k);
 if(Object.values(a).some(v=>!v)){err.hidden=false;return}err.hidden=true;
 const r=R[pick(a)];
 out.innerHTML=`<p class="micro">Notre suggestion</p><h3>${r.t}</h3><p>${r.p}</p><p><strong>Pour préparer l’échange :</strong> ${r.prep}</p><div class="actions"><a class="btn gold" href="${r.href}">${r.cta} <span aria-hidden="true">↗</span></a>${r.more?`<a class="textlink" href="${r.more[0]}">${r.more[1]} <span aria-hidden="true">↗</span></a>`:''}</div><p class="form-note">C’est une orientation, pas un devis. Si une autre solution vous convient mieux, même en dehors de Mind Impact, nous vous le dirons.</p><button type="button" class="textlink orient-reset">Refaire le questionnaire</button>`;
 out.hidden=false;form.hidden=true;out.querySelector('.orient-reset').onclick=()=>{form.reset();out.hidden=true;form.hidden=false;};out.scrollIntoView({behavior:'smooth',block:'start'});});
})();
</script>
""".replace("__CAL__", CALENDLY)

ORIENT_HOME = f"""
<section class="chapter tint" id="trouver-mon-offre"><div class="wrap orient-wrap"><div><p class="eyebrow">Une minute pour y voir clair</p><h2>Quelle approche vous correspond ?</h2>
<p class="lede">Quatre questions, une recommandation honnête. Parfois, la bonne réponse est de commencer petit, ou de ne rien acheter du tout.</p></div>
{ORIENT_WIDGET}</div></section>
"""

ORIENTATION = f"""
{route_head("Trouver mon offre", "Quelle approche vous correspond ?", "Quatre questions pour savoir par où commencer. Une orientation honnête, sans engagement et sans enregistrement de vos réponses.")}
<section class="chapter"><div class="wrap">{ORIENT_WIDGET}</div></section>
{cta_end("Vous préférez en parler directement ?", "30 minutes offertes pour échanger sur vos envies et votre projet, sans engagement.", motif=OFFERT_MOTIF, label="Être rappelé dans la journée")}
"""

OFFERT_CARD = ('<aside class="ux-callout offert-callout"><strong>Pour démarrer : l’Audit Flash offert de 30 minutes</strong>'
               '<p>Un échange gratuit avec Frédéric pour parler de vos envies, de votre projet et des tâches qui vous prennent du temps. '
               'Vous repartez avec une ou deux pistes concrètes, que vous travailliez ensuite avec nous ou non.</p>'
               f'<a class="btn gold" href="{CALENDLY}"{EXT}>Être rappelé dans la journée{A}</a> <a class="textlink" href="/audit-flash/">En savoir plus{A}</a> '
               f'<a class="textlink" href="/orientation/">Ou trouver mon offre en 4 questions{A}</a></aside>')

# Insertion dans l'accueil et la page offres
HOME = HOME.replace('<section class="chapter"><div class="wrap"><p class="eyebrow">Le constat</p>', ORIENT_HOME + '<section class="chapter"><div class="wrap"><p class="eyebrow">Le constat</p>')
HOME = HOME.replace('<a class="textlink" href="/audit-approfondi/">Découvrir l’Audit approfondi' + A + '</a></div></div>',
                    '<a class="textlink" href="#trouver-mon-offre">Trouver mon offre en 1 minute' + A + '</a></div></div>')
HOME = HOME.replace('<p class="eyebrow">Nos offres</p><h2>Par où voulez-vous commencer ?</h2>', '<p class="eyebrow">Nos offres</p><h2>Par où voulez-vous commencer ?</h2>' + OFFERT_CARD)
OFFRES = OFFRES.replace('<h2>Choisissez selon votre besoin</h2>', '<h2>Choisissez selon votre besoin</h2>' + OFFERT_CARD)
OFFRES = OFFRES.replace('<p class="support-line"><strong>Le premier échange de 30 minutes est gratuit.</strong> Il sert à comprendre votre situation et à vérifier si l’une de ces offres est pertinente. L’analyse d’une tâche et la restitution écrite relèvent de l’Audit approfondi.</p>',
                        '<p class="support-line">L’Audit Flash offert est un échange. L’analyse détaillée d’une tâche, avec une synthèse écrite, relève de l’Audit approfondi.</p>')
CONTACT = CONTACT.replace(route_head("Contact", "Demander un échange gratuit de 30 min", "Pour savoir où l’IA peut aider votre entreprise ou parler d’une tâche précise. Sans engagement."),
                          route_head("Contact", "Réserver votre Audit Flash offert de 30 minutes", "Un échange gratuit pour parler de vos envies, de votre projet et des tâches qui vous prennent du temps. Sans engagement."))
CONTACT = CONTACT.replace('<option value="">Sélectionnez un motif</option>', f'<option value="">Sélectionnez un motif</option><option>{OFFERT_MOTIF}</option>')


AUDIT_FLASH = f"""
{route_head("Nos offres", "Audit Flash offert : 30 minutes pour parler de votre projet", "Un échange gratuit et sans engagement avec Frédéric Zammit, pour faire le point sur vos envies, vos contraintes et les tâches qui prennent du temps à vos équipes.")}
<section class="chapter"><div class="wrap"><h2>La fiche en un coup d’œil</h2>
{facts([
 ("Pour qui", "Dirigeants, DRH et managers qui se posent des questions sur l’IA, avec ou sans projet défini."),
 ("Ce que nous abordons", "Votre activité, vos envies, ce que vos équipes font déjà avec l’IA, et les tâches qui vous coûtent le plus de temps."),
 ("Ce que vous emportez", "Une ou deux pistes concrètes à explorer, et un avis franc : parfois, la bonne décision est d’attendre ou d’avancer seul."),
 ("Format", "30 minutes en visio ou par téléphone. Laissez votre numéro : Frédéric vous rappelle dans la journée (jours ouvrés) pour fixer le rendez-vous."),
 ("Tarif", "Offert, sans engagement."),
 ("Et ensuite ?", "Si une analyse détaillée est utile, l’Audit approfondi (590 €) examine une tâche de près et vous remet une synthèse écrite. Pourquoi commencer par le dirigeant ? Parce que l’adoption de l’IA commence par l’adhésion de la direction et un cadre partagé."),
])}
<p class="support-line">Pas encore sûr de ce qu’il vous faut ? <a href="/orientation/">Répondez à 4 questions</a> pour une première orientation.</p></div></section>
{cta_end("Parlons de votre projet, simplement.", "30 minutes offertes, sans préparation particulière ni engagement.", motif=OFFERT_MOTIF, label="Être rappelé dans la journée")}
"""


# ---------------------------------------------------------------- Conférences
CONFERENCES = f"""
{route_head("Nos offres", "Conférences et sensibilisation", "Pour un séminaire, une convention ou un événement professionnel : comprendre ce que l’IA change au travail, et donner envie de passer à l’action.")}
<section class="chapter"><div class="wrap"><h2>Quatre thèmes</h2>
<div class="ux-grid offers-4">
<article class="ux-card"><h3>Comprendre les transformations du travail avec l’IA</h3><p>Ce qui change vraiment dans les métiers, ce qui reste humain, et comment s’y préparer.</p></article>
<article class="ux-card"><h3>Dirigeants : passer de la curiosité à l’action</h3><p>Choisir ses premières priorités, poser un cadre, embarquer ses équipes.</p></article>
<article class="ux-card"><h3>IA et collaborateurs : construire une adoption responsable</h3><p>Confidentialité, vérification des résultats, place de chacun : les conditions d’un usage serein.</p></article>
<article class="ux-card"><h3>Les opportunités concrètes de l’IA dans les PME</h3><p>Des exemples de tâches du quotidien, et la façon de mesurer ce qui change.</p></article></div>
<h2>Ils ont accueilli Frédéric Zammit</h2>
<ul class="client-names"><li>Geopost (2026)</li><li>Campus Condorcet (2024)</li><li>ENSUP (2021)</li><li>Formavar (2019)</li><li>Vitamine (2017)</li></ul>
<figure class="wide-photo"><img src="/assets/frederic-conference.webp" alt="Frédéric Zammit en conférence" width="1100" height="994" loading="lazy"></figure>
<p class="support-line">Une conférence sensibilise. Pour que les pratiques changent ensuite, elle peut ouvrir sur une <a href="/formations/">formation-action</a> ou un <a href="/parcours-adoption/">parcours d’adoption</a>.</p></div></section>
{cta_end("Parlons de votre événement.", "Public, durée, format : 30 minutes pour construire l’intervention adaptée.", motif="Conférence ou sensibilisation", label="Réserver un échange de 30 minutes")}
"""


# ---------------------------------------------------------------- Accueil V3 (audit de conversion du 11/12/2026)
DECU = (f'<section class="chapter tint" id="deja-decu"><div class="wrap"><p class="eyebrow">Le cas le plus fréquent</p><h2>Vous avez déjà payé une formation IA qui n’a rien changé ?</h2>'
        '<p class="lede">L’équipe a vu les outils. Trois semaines plus tard, les habitudes d’avant sont revenues. Ce n’est pas un problème d’outil, c’est un problème d’adoption.</p>'
        '<div class="ux-grid offers-4">'
        '<article class="ux-card"><h3>Vos tâches réelles</h3><p>Nous partons de ce qui coûte du temps à vos équipes, pas d’un programme standard.</p></article>'
        '<article class="ux-card"><h3>Un relais interne</h3><p>Un collaborateur volontaire fait vivre la nouvelle pratique chaque semaine, en 15 minutes.</p></article>'
        '<article class="ux-card"><h3>Des bilans à J+30, J+60, J+90</h3><p>Nous revenons mesurer ce qui a vraiment changé, par rapport au point de départ.</p></article>'
        '<article class="ux-card"><h3>Des corrections sans frais</h3><p>Si rien n’a bougé à cause de notre accompagnement, nous corrigeons sans facturer.</p></article></div>'
        '<figure class="review review-main"><blockquote>« Incroyable, j’ai eu l’occasion de faire appel à Frédéric et ses résultats ont été incroyables pour mes équipes. Encore merci. »</blockquote><figcaption>Sébastien Breton, manager de magasin · accompagnement de son équipe à l’IA</figcaption></figure>'
        f'<a class="textlink" href="/methode/">Voir la méthode{A}</a></div></section>')

SITUATIONS = (f'<section class="chapter"><div class="wrap"><p class="eyebrow">Nos offres</p><h2>Trois situations, trois points de départ</h2><div class="ux-grid">'
        f'<article class="ux-card"><p class="micro">Vous ne savez pas par où commencer</p><h3>30 minutes offertes</h3><p>Un échange pour repérer une tâche prioritaire. Si une analyse écrite est utile ensuite : l’Audit approfondi, <strong>590 €</strong>.</p><a class="textlink" href="/audit-flash/">Voir l’Audit Flash{A}</a></article>'
        f'<article class="ux-card"><p class="micro">Vous voulez que vos équipes changent leurs pratiques</p><h3>Formation et adoption</h3><p>Formation-action à <strong>1 190 € la journée</strong> (8 personnes), ou parcours d’adoption <strong>à partir de 3 900 €</strong> avec bilan à 90 jours.</p><a class="textlink" href="/parcours-adoption/">Voir le parcours{A}</a></article>'
        f'<article class="ux-card"><p class="micro">Vos usages existent, vous voulez qu’ils durent</p><h3>Référent IA</h3><p>Un interlocuteur qui connaît votre entreprise, <strong>490 € par mois</strong>, sans recruter.</p><a class="textlink" href="/referent-ia/">Voir le Référent IA{A}</a></article></div>'
        f'<p class="support-line">Tous les tarifs sont détaillés sur <a href="/offres/#tarifs">une seule page</a>. {TVA_MENTION}. Après l’intervention, les participants gardent un suivi gratuit et sans limite de durée sur les usages travaillés.</p></div></section>')

CLIENTS_LIGNE = ('<section class="client-line"><div class="wrap"><p><span>Ils m’ont confié leurs équipes, en direct ou via des organismes partenaires :</span> '
        'LVMH · Cartier · Fédération Française de Football · Carrefour · Canal+ · France Télévisions · clients publics</p></div></section>')

ORIENT_BAS = ORIENT_HOME.replace("Une minute pour y voir clair", "Pas le temps d’un appel ?").replace("<h2>Quelle approche vous correspond ?</h2>", "<h2>Quatre questions pour savoir par où commencer</h2>")

HOME = f"""
<header class="new-hero dark"><div class="wrap hero-grid"><div><p class="eyebrow">L’IA qui transforme le travail</p>
<h1>Vos équipes utilisent l’IA dans leur travail réel. <strong>Vous mesurez ce qui change.</strong></h1>
<p class="lede">Pour les dirigeants et DRH de PME et ETI. Nous partons de deux ou trois tâches qui vous coûtent du temps, nous accompagnons vos équipes jusqu’à l’usage quotidien, et nous faisons le bilan chiffré à 90 jours.</p>
<div class="actions"><a class="btn gold" href="{CALENDLY}"{EXT}>Être rappelé dans la journée{A}</a><a class="textlink" href="/offres/#tarifs">Voir les tarifs{A}</a></div>
<p class="hero-note">Frédéric vous rappelle dans la journée (jours ouvrés) pour fixer un échange de 30 minutes offert. Sans engagement, sans préparation.</p></div>
<aside class="work-note"><p class="micro">Ce que vous voyez, et quand</p><h2>Des résultats dès le premier jour, un bilan à 90 jours.</h2><dl><dt>Jour 1</dt><dd>Chaque participant repart avec deux cas d’usage de son poste et un usage testé sur une tâche réelle.</dd><dt>J+30</dt><dd>Point sur ce qui est vraiment utilisé et ce qui bloque.</dd><dt>J+60</dt><dd>Premier bilan chiffré par rapport au point de départ.</dd><dt>J+90</dt><dd>Bilan d’adoption, et corrections sans frais si notre accompagnement est en cause.</dd></dl></aside></div></header>
{PREUVES}
{CLIENTS_LIGNE}
{DECU}
<section class="chapter"><div class="wrap"><p class="eyebrow">Ce sur quoi vous pouvez compter</p><h2>Un calendrier, et un engagement écrit</h2>{FRISE}{ENGAGEMENT}</div></section>
{HOME_CASES.replace('<section class="chapter">', '<section class="chapter tint">', 1)}
{SITUATIONS}
<section class="chapter tint"><div class="wrap media-split"><figure><img src="/assets/frederic-conference.webp" alt="Frédéric Zammit sur scène lors d’une masterclass sur les compétences humaines" width="1100" height="994" loading="lazy"></figure><div><p class="eyebrow">Qui vous accompagne</p><h2>Un ancien dirigeant, un seul interlocuteur</h2><p class="lede">Frédéric Zammit a dirigé un réseau de 12 points de vente puis trois restaurants avant d’accompagner les équipes. Depuis 13 ans, environ 1 300 personnes formées en IA et soft skills. Vous l’avez en direct, du premier échange au bilan.</p><blockquote class="bio-quote">« Il vaut mieux retarder un projet que lancer une démarche qui n’a pas les conditions pour réussir. »</blockquote><a class="textlink" href="/a-propos/">Voir le parcours de Frédéric{A}</a></div></div></section>
{CLIENTS}
{ORIENT_BAS}
{cta_end("30 minutes pour savoir si nous pouvons vous aider, et vous le dire franchement si ce n’est pas le cas.", label="Être rappelé dans la journée")}
"""


# ---------------------------------------------------------------- Demande de rappel
RAPPEL = f"""
{route_head("Audit Flash offert", "Être rappelé dans la journée", "Laissez votre nom et votre numéro. Frédéric Zammit vous rappelle dans la journée (jours ouvrés) pour convenir d’un échange de 30 minutes offert, en visio ou par téléphone.")}
<section class="chapter"><div class="wrap"><div class="contact-grid"><div class="contact-top form-light">
<form action="/envoi.php" method="post">
<input type="hidden" name="motif" value="Rappel : Audit Flash offert (30 min)">
<p class="hp" aria-hidden="true"><label>Ne pas remplir<input type="text" name="site_web" tabindex="-1" autocomplete="off"></label></p>
<label>Nom et prénom (obligatoire)<input autocomplete="name" maxlength="120" name="nom" required></label>
<label>Téléphone (obligatoire)<input autocomplete="tel" maxlength="30" name="telephone" required type="tel"></label>
<label>Entreprise (facultatif)<input autocomplete="organization" maxlength="150" name="entreprise"></label>
<label>Quand préférez-vous être rappelé ?<select name="creneau"><option>Indifférent</option><option>Matin</option><option>Midi</option><option>Après-midi</option></select></label>
<label>Un mot sur votre projet (facultatif)<textarea maxlength="2000" name="message" rows="3" placeholder="Exemple : nos équipes testent l’IA chacune de leur côté."></textarea></label>
<p class="form-note">Votre numéro sert uniquement à vous rappeler. <a href="/confidentialite/">Confidentialité</a></p>
<button class="btn gold" type="submit">Être rappelé dans la journée{A}</button></form></div>
<aside><h3>Comment ça se passe</h3><p>1. Frédéric vous rappelle dans la journée, les jours ouvrés.<br>2. Vous convenez ensemble d’un créneau de 30 minutes.<br>3. Pendant l’échange, vous parlez de votre activité et repartez avec une ou deux pistes concrètes.</p>
<p>Aucune proposition commerciale ne vous sera envoyée sans que vous l’ayez demandée.</p>
<h3>Vous préférez écrire ?</h3><p><a href="/contact/">Formulaire de contact</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p></aside></div></div></section>
"""

MERCI_RAPPEL = f"""
{route_head("Audit Flash offert", "Merci, Frédéric vous rappelle dans la journée", "Votre demande est bien arrivée. Frédéric vous rappelle dans la journée (jours ouvrés) pour convenir d’un créneau de 30 minutes.")}
<section class="chapter"><div class="wrap"><p>En attendant, vous pouvez découvrir <a href="/methode/">notre méthode</a> ou <a href="/cas-clients/">nos cas clients</a>.</p>
<a class="btn" href="/">Retour à l’accueil{A}</a></div></section>
"""

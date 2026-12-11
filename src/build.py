"""Génère le site statique dans le dossier site/.  Usage : python3 src/build.py"""
import os, pathlib, sys
sys.path.insert(0, os.path.dirname(__file__))
from layout import page, SITE_URL
import pages as P, legal as L


import re as _re
_TAG = _re.compile(r"(<script\b.*?</script>|<style\b.*?</style>|<textarea\b.*?</textarea>|<option\b.*?</option>|<[^>]+>)", _re.S)
_HY = _re.compile(r"([\w’']+(?:-[\w’']+)+[.,;:!?)»]*)")
def insecable(html):
    """Empêche la coupure des mots composés (Île-de-France, e-mail…) en fin de ligne."""
    i = html.find("<body")
    head, body = html[:i], html[i:]
    parts = _TAG.split(body)
    for k in range(0, len(parts), 2):
        parts[k] = _HY.sub(r'<span class="nw">\1</span>', parts[k])
    return head + "".join(parts)

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site"

PAGES = [
    ("/", "Mind Impact | L’IA qui transforme le travail – accompagnement IA pour TPE et PME",
     "Mind Impact aide les dirigeants de TPE et PME à installer durablement l’IA dans le travail de leurs équipes : diagnostic, formation-action, adoption et mesure. Île-de-France et à distance.", P.HOME, True),
    ("/offres/", "Offres d’accompagnement IA pour entreprises | Mind Impact",
     "Formation IA, Accompagnement IA et Référent IA : trois façons de faire progresser votre entreprise avec l’IA, prix affichés. Premier échange de 30 minutes offert.", P.OFFRES, False),
    ("/audit-flash/", "Audit Flash offert : 30 minutes pour faire le point sur l’IA dans votre entreprise | Mind Impact",
     "Un échange gratuit de 30 minutes avec Frédéric Zammit pour parler de vos envies, de votre projet et des tâches qui prennent du temps à vos équipes.", P.AUDIT_FLASH, False),
    ("/audit-approfondi/", "Audit approfondi IA : identifier où l’IA peut vous faire gagner du temps | Mind Impact",
     "En une semaine, savoir où investir avec l’IA et sur quoi ne pas lancer de projet. Une tâche analysée, une synthèse d’une page, 590 € déductibles.", P.AUDIT, False),
    ("/parcours-adoption/", "Accompagnement IA de vos équipes, mesuré à 90 jours | Mind Impact",
     "Deux à trois usages IA testés, mis en œuvre et adoptés par une équipe, avec un bilan mesuré. Accompagnement des managers et des collaborateurs.", P.PARCOURS, False),
    ("/formations/", "Formation IA par métier pour entreprises | Mind Impact",
     "Une journée de formation IA sur les tâches réelles de vos équipes, 1 190 € pour 8 personnes au maximum. Finançable par votre OPCO. Partout en France ou à distance.", P.FORMATIONS, False),
    ("/referent-ia/", "Référent IA externalisé pour PME | Mind Impact",
     "Un interlocuteur IA externalisé pour votre entreprise : visio mensuelle, plan d’action, assistance et veille, 490 € par mois, sans recruter un responsable IA.", P.REFERENT, False),
    ("/methode/", "Méthode : de l’analyse du travail à l’adoption de l’IA | Mind Impact",
     "Diagnostiquer, former, expérimenter, mettre en œuvre, adopter, mesurer : la méthode Mind Impact et les leviers humains qui font tenir les nouveaux usages.", P.METHODE, False),
    ("/pour-qui/", "IA pour dirigeants, DRH et managers | Mind Impact",
     "Dirigeant de TPE-PME, DRH ou manager : par où commencer pour que l’IA améliore réellement le travail de vos équipes.", P.POURQUI, False),
    ("/cas-clients/", "Cas clients : résultats d’accompagnements IA en entreprise | Mind Impact",
     "Cinq missions réalisées par Mind Impact en PME, industrie, réseau automobile et cabinet de conseil, avec leurs résultats mesurés.", P.CAS, False),
    ("/a-propos/", "Frédéric Zammit, fondateur de Mind Impact | Mind Impact",
     "Formateur depuis 13 ans, 1 350 personnes formées à l’IA, ancien dirigeant de 12 points de vente, conférencier : le parcours de Frédéric Zammit.", P.APROPOS, False),
    ("/conferences/", "Conférences sur l’IA et le travail pour entreprises et événements | Mind Impact",
     "Conférences de Frédéric Zammit sur l’IA au travail : transformations des métiers, dirigeants, adoption responsable, opportunités en PME.", P.CONFERENCES, False),
    ("/orientation/", "Trouver l’offre IA adaptée à votre entreprise en 3 questions | Mind Impact",
     "Trois questions pour savoir par où commencer avec l’IA : Formation IA, Accompagnement IA, Référent IA ou Audit Flash offert.", P.ORIENTATION, False),
    ("/faq/", "Questions fréquentes | Mind Impact", "Prix, données, règlement européen sur l’IA, emploi, délais, livrables, suivi : les réponses avant de vous lancer avec Mind Impact.", P.FAQ, False),
    ("/contact/", "Contact : échange gratuit de 30 minutes | Mind Impact",
     "Demandez un échange gratuit de 30 minutes pour identifier où l’IA peut aider votre entreprise. Réponse sous deux jours ouvrés.", P.CONTACT, False),
    ("/rappel/", "Être rappelé dans la journée : Audit Flash offert de 30 minutes | Mind Impact",
     "Laissez votre numéro : Frédéric Zammit vous rappelle dans la journée (jours ouvrés) pour un échange offert de 30 minutes sur l’IA dans votre entreprise.", P.RAPPEL, False),
    ("/merci/", "Demande envoyée | Mind Impact", "Votre demande a bien été envoyée.", P.MERCI, False),
    ("/guides/", "Guides gratuits : l’IA pour les PME, les dirigeants, les financiers et les avocats | Mind Impact",
     "Quatre guides PDF gratuits : 10 usages concrets de l’IA, les précautions pour protéger vos données et une première action à tester dès demain.", P.GUIDES, False),
    ("/merci-guide/", "Votre guide est prêt | Mind Impact", "Téléchargez votre guide.", P.MERCI_GUIDE, False),
    ("/merci-rappel/", "Demande de rappel envoyée | Mind Impact", "Votre demande de rappel a bien été envoyée.", P.MERCI_RAPPEL, False),
    ("/erreur-envoi/", "Erreur d’envoi | Mind Impact", "Votre demande n’a pas pu être envoyée.", P.ERREUR, False),
    ("/cgv/", "Conditions générales de vente | Mind Impact", "Conditions générales de vente des prestations de formation et d’accompagnement IA de Mind Impact.", L.CGV, False),
    ("/mentions-legales/", "Mentions légales | Mind Impact", "Mentions légales du site mindimpact.fr.", L.MENTIONS, False),
    ("/confidentialite/", "Politique de confidentialité | Mind Impact", "Données personnelles collectées par mindimpact.fr et vos droits.", L.CONFIDENTIALITE, False),
    ("/cookies/", "Cookies | Mind Impact", "Le site mindimpact.fr n’utilise aucun cookie de mesure d’audience ni de publicité.", L.COOKIES, False),
]
NOINDEX = {"/merci/", "/merci-rappel/", "/erreur-envoi/", "/merci-guide/"}

for path, title, desc, body, home in PAGES:
    html = page(path, title, desc, body, home)
    if path in NOINDEX:
        html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">')
    dest = OUT / path.strip("/") / "index.html" if path != "/" else OUT / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(insecable(html), encoding="utf-8")

# 404
html404 = page("/404", "Page introuvable | Mind Impact", "Page introuvable.",
               '<header class="route-head"><div class="wrap"><p class="eyebrow">Erreur 404</p><h1>Cette page n’existe pas</h1><p class="lede"><a href="/">Revenir à l’accueil</a></p></div></header>')
(OUT / "404.html").write_text(html404.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">'), encoding="utf-8")

# CSS
css = (ROOT / "src/base.css").read_text() + "\n" + (ROOT / "src/extra.css").read_text()
(OUT / "assets/style.css").write_text(css, encoding="utf-8")

(OUT / "assets/chat.js").write_text((ROOT / "src/chat.js").read_text(), encoding="utf-8")

# sitemap + robots
urls = "".join(f"<url><loc>{SITE_URL}{p}</loc></url>" for p, *_ in PAGES if p not in NOINDEX)
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
import subprocess
subprocess.run([sys.executable, str(ROOT / "src/make_fiches.py")], check=True)
subprocess.run(["node", str(ROOT / "src/guides_pdf.js")], check=True)
print(f"{len(PAGES)+1} pages générées dans {OUT}")

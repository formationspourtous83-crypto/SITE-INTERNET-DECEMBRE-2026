"""Gabarit commun à toutes les pages du site Mind Impact."""

SITE_URL = "https://mindimpact.fr"
EMAIL = "frederic@mindimpact.fr"
PHONE_DISPLAY = "06 20 56 42 12"
PHONE_LINK = "+33620564212"
LINKEDIN = "https://fr.linkedin.com/in/fr%C3%A9d%C3%A9ric-zammit"
CALENDLY = "/rappel/"  # demande de rappel (Calendly retiré le 11/12/2026)
GOOGLE_AVIS = "https://share.google/YVmVzQCQNypN4243W"
NDA = "11950875095"
TVA_MENTION = "TVA non applicable, art. 293 B du CGI"
EXT = ""

ARROW = ' <span aria-hidden="true">↗</span>'

NAV = [
    ("/", "Accueil"),
    ("/offres/", "Offres"),
    ("/methode/", "Méthode"),
    ("/pour-qui/", "Pour qui"),
    ("/cas-clients/", "Cas clients"),
    ("/guides/", "Guides gratuits"),
    ("/a-propos/", "À propos"),
    ("/offres/#tarifs", "Tarifs"),
]


def cta_end(title="Identifions en 30 minutes où l’IA peut améliorer le travail de vos équipes.",
            text="Laissez votre numéro : Frédéric vous rappelle dans la journée (jours ouvrés) pour convenir d’un échange de 30 minutes offert. Sans engagement.",
            motif=None, label="Être rappelé dans la journée", piste=None):
    href = "/contact/?motif=" + (motif or "Audit Flash offert (30 min)")
    rappel = CALENDLY + ("?piste=" + piste.replace(" ", "%20").replace("’", "%E2%80%99") if piste else "")
    return (f'<section class="ux-end dark"><div class="wrap"><h2>{title}</h2><p>{text}</p>'
            f'<div class="actions"><a class="btn gold" href="{rappel}"{EXT}>{label}{ARROW}</a>'
            f'<a class="textlink on-dark" href="{href}">Vous préférez écrire ? Formulaire de contact{ARROW}</a></div></div></section>')


def route_head(eyebrow, h1, lede, crumb=True):
    c = '<a class="crumb" href="/">Accueil</a>' if crumb else ""
    return (f'<header class="route-head"><div class="wrap">{c}<p class="eyebrow">{eyebrow}</p>'
            f'<h1>{h1}</h1><p class="lede">{lede}</p></div></header>')


JSONLD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService",'
          '"name":"Mind Impact","url":"https://mindimpact.fr","logo":"https://mindimpact.fr/assets/logo.webp",'
          '"slogan":"L\u2019IA qui transforme le travail","email":"frederic@mindimpact.fr","telephone":"+33620564212",'
          '"address":{"@type":"PostalAddress","streetAddress":"19 rue Hector Berlioz","postalCode":"95430","addressLocality":"Butry-sur-Oise","addressCountry":"FR"},'
          '"areaServed":"FR","founder":{"@type":"Person","name":"Fr\u00e9d\u00e9ric Zammit"},'
          '"sameAs":["https://fr.linkedin.com/in/fr%C3%A9d%C3%A9ric-zammit"]}</script>')


def nav_links(current):
    out = []
    for href, label in NAV:
        cur = ' aria-current="page"' if ((href == '/' and current == '/') or (href != '/' and current.startswith(href))) and '#' not in href else ""
        out.append(f'<a class="nav-link" href="{href}"{cur}>{label}</a>')
    return "".join(out)


def page(path, title, description, body, home=False):
    canonical = SITE_URL + path
    body_class = ' class="home-page"' if home else ""
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE_URL}/assets/logo.webp">
<meta property="og:locale" content="fr_FR">
<link rel="icon" href="/assets/favicon.webp" type="image/webp">
<link rel="preload" href="/assets/montserrat.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v=20261211g">
{JSONLD if home else ""}
</head>
<body{body_class}>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="ux-bar"><div class="wrap ux-nav"><a aria-label="Mind Impact, accueil" class="brand brand-new brand-head" href="/"><img alt="Mind Impact" height="64" src="/assets/logo.webp" width="81"><span class="brand-slogan">L’IA qui transforme le travail</span></a><nav aria-label="Navigation principale" class="ux-desktop">{nav_links(path)}</nav><a class="btn ux-primary" href="{CALENDLY}"{EXT}>Être rappelé{ARROW}</a><details class="ux-mobile"><summary>Menu</summary><nav aria-label="Navigation mobile">{nav_links(path)}<a class="nav-link" href="/contact/">Contact</a></nav></details></div></header>
<main id="contenu">
{body}
</main>
<footer class="ux-footer"><div class="wrap"><div><a aria-label="Mind Impact, accueil" class="brand brand-new" href="/"><img alt="Mind Impact" height="64" src="/assets/logo.webp" width="81" loading="lazy"></a><p><strong>L’IA qui transforme le travail.</strong></p><p>Butry-sur-Oise (Val-d’Oise) · Île-de-France · Partout en France</p><p><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a></p><p class="legal-mini">Déclaration d’activité enregistrée sous le numéro {NDA} auprès du préfet de région d’Île-de-France. Cet enregistrement ne vaut pas agrément de l’État. Prix indiqués : {TVA_MENTION}.</p></div><nav aria-label="Informations et contact"><a href="/audit-flash/">Audit Flash offert</a><a href="/audit-approfondi/">Audit approfondi</a><a href="/formations/">Formation IA</a><a href="/parcours-adoption/">Accompagnement IA</a><a href="/referent-ia/">Référent IA</a><a href="/conferences/">Conférences</a><a href="/orientation/">Trouver mon offre</a><a href="/guides/">Guides gratuits</a><a href="/faq/">Questions fréquentes</a><a href="/contact/">Contact</a><a href="/cgv/">CGV</a><a href="/mentions-legales/">Mentions légales</a><a href="/confidentialite/">Confidentialité</a><a href="/cookies/">Cookies</a><a href="{LINKEDIN}" rel="noopener">LinkedIn</a></nav></div></footer>
<script>
document.querySelector('.ux-mobile')?.addEventListener('click',e=>{{if(e.target.closest('a'))e.currentTarget.open=false}});
const sel=document.querySelector('select[name=motif]');
const m=new URLSearchParams(location.search).get('motif');
if(sel&&m&&[...sel.options].some(o=>o.value===m))sel.value=m;
</script>
<script src="/assets/chat.js?v=20261211g" defer></script>
</body>
</html>
"""

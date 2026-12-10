"""Pages légales."""
from layout import route_head, EMAIL, PHONE_DISPLAY

MAJ = '<p class="legal-date">Dernière mise à jour : <time datetime="2026-12-10">10 décembre 2026</time></p>'
LINKS = ('<div class="legal-links"><a class="textlink" href="/mentions-legales/">Mentions légales</a>'
         '<a class="textlink" href="/confidentialite/">Confidentialité</a><a class="textlink" href="/cookies/">Cookies</a></div>')
ADRESSE = "19 rue Berlioz, 95430 Butry"
TVA = "[NUMÉRO DE TVA À COMPLÉTER]"
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'


def wrap(h1, lede, body):
    return route_head("Informations légales", h1, lede) + f'<div class="wrap legal-copy">{LINKS}{MAJ}{body}</div>'


MENTIONS = wrap("Mentions légales", "Éditeur, hébergement et conditions d’utilisation du site.", f"""
<section><h3>Éditeur du site</h3><p>Le site <a href="https://mindimpact.fr">https://mindimpact.fr</a> est édité par :</p><dl class="legal-fields">
<dt>Dénomination sociale</dt><dd>MIND IMPACT</dd><dt>Forme juridique</dt><dd>Société par actions simplifiée unipersonnelle (SASU)</dd>
<dt>Capital social</dt><dd>500 €</dd><dt>Siège social</dt><dd>{ADRESSE}</dd>
<dt>SIREN</dt><dd>980 012 264</dd><dt>SIRET</dt><dd>980 012 264 00019</dd><dt>RCS</dt><dd>RCS Pontoise 980 012 264</dd>
<dt>Numéro de TVA intracommunautaire</dt><dd>{TVA}</dd>
<dt>Adresse électronique</dt><dd>{MAIL}</dd><dt>Téléphone</dt><dd>{PHONE_DISPLAY}</dd>
<dt>Directeur de la publication</dt><dd>Frédéric Zammit, président</dd></dl></section>
<section><h3>Hébergement</h3><dl class="legal-fields"><dt>Hébergeur</dt><dd>Hostinger International Ltd</dd>
<dt>Adresse</dt><dd>61 Lordou Vironos Street, 6023 Larnaca, Chypre</dd><dt>Site internet</dt><dd><a href="https://www.hostinger.fr">www.hostinger.fr</a></dd></dl></section>
<section><h3>Activités</h3><ul><li>Conseil et accompagnement des entreprises dans la transformation de leurs pratiques de travail par l’intelligence artificielle.</li>
<li>Formation professionnelle en intelligence artificielle et outils numériques.</li><li>Accompagnement managérial et développement des compétences comportementales.</li></ul></section>
<section><h3>Propriété intellectuelle</h3><p>Les textes, photographies, logos, éléments graphiques et la structure du site sont la propriété de MIND IMPACT ou utilisés avec autorisation. Toute reproduction ou exploitation, totale ou partielle, sans autorisation écrite préalable est interdite, sauf exceptions prévues par la loi.</p></section>
<section><h3>Cas clients</h3><p>Les cas présentés correspondent à des missions réalisées par MIND IMPACT. Les entreprises concernées ont demandé à ne pas être nommées. Les résultats dépendent du contexte de chaque entreprise et ne constituent pas une garantie de résultat.</p></section>
<section><h3>Responsabilité</h3><p>MIND IMPACT s’efforce de publier des informations exactes et à jour, sans pouvoir garantir leur exhaustivité permanente. Les informations du site ont une vocation informative et ne constituent pas une prestation de conseil individualisée.</p></section>
<section><h3>Liens hypertextes</h3><p>Le site peut contenir des liens vers des sites tiers dont MIND IMPACT ne contrôle pas le contenu.</p></section>
<section><h3>Droit applicable</h3><p>Les présentes mentions sont soumises au droit français.</p></section>
""")

CONFIDENTIALITE = wrap("Politique de confidentialité", "Quelles données nous collectons, pourquoi, et quels sont vos droits.", f"""
<section><h3>1. Responsable du traitement</h3><p>MIND IMPACT SASU, {ADRESSE}, représentée par son président, Frédéric Zammit. Contact : {MAIL}.</p></section>
<section><h3>2. Données collectées</h3><p>Le site collecte uniquement les données que vous saisissez dans le formulaire de contact : adresse électronique et motif (obligatoires) ; message, nom, entreprise, fonction, taille de l’entreprise et téléphone (facultatifs).</p>
<p>Le serveur de l’hébergeur enregistre aussi des journaux techniques (adresse IP, date, page demandée) nécessaires à la sécurité et au fonctionnement du site.</p></section>
<section><h3>3. Finalités et bases légales</h3><ul><li><strong>Répondre à votre demande</strong> et organiser un échange : mesures précontractuelles ou intérêt légitime à répondre aux sollicitations professionnelles.</li>
<li><strong>Suivre la relation commerciale</strong> si une mission est engagée : exécution du contrat.</li>
<li><strong>Sécurité du site</strong> : intérêt légitime.</li></ul><p>Le site ne propose pas d’inscription à une lettre d’information et n’utilise pas vos données à des fins publicitaires.</p></section>
<section><h3>4. Destinataires</h3><p>Les données sont destinées à MIND IMPACT. Le formulaire est traité directement sur le serveur de l’hébergeur (Hostinger) et transmis par e-mail à MIND IMPACT, sans service tiers de formulaire. Les données ne sont ni vendues ni louées.</p></section>
<section><h3>5. Durée de conservation</h3><ul><li>Demande sans suite : jusqu’à trois ans après le dernier contact.</li><li>Clients : durée de la relation, puis archivage selon les obligations légales (dix ans pour les pièces comptables).</li><li>Journaux techniques : selon la politique de l’hébergeur.</li></ul></section>
<section><h3>6. Transferts hors Union européenne</h3><p>L’hébergeur Hostinger est établi à Chypre, dans l’Union européenne.</p></section>
<section><h3>7. Vos droits</h3><p>Vous disposez des droits d’accès, de rectification, d’effacement, de limitation, d’opposition et de portabilité, ainsi que du droit de définir des directives sur le sort de vos données après votre décès. Pour les exercer, écrivez à {MAIL}. Réponse sous un mois.</p>
<p>Vous pouvez introduire une réclamation auprès de la CNIL, 3 place de Fontenoy, TSA 80715, 75334 Paris Cedex 07 — <a href="https://www.cnil.fr">www.cnil.fr</a>.</p></section>
<section><h3>8. Sécurité</h3><p>Le site est servi en HTTPS. L’accès aux données est limité à MIND IMPACT. N’envoyez pas de données sensibles ou confidentielles dans le formulaire.</p></section>
""")

COOKIES = wrap("Cookies", "Ce site ne dépose aucun cookie de mesure d’audience ni de publicité.", f"""
<section><h3>1. Cookies utilisés</h3><p>Le site mindimpact.fr n’utilise aucun cookie de mesure d’audience, de publicité ou de réseau social, et ne charge aucun contenu tiers. C’est pourquoi aucun bandeau de consentement ne s’affiche.</p></section>
<section><h3>2. Cookies techniques de l’hébergeur</h3><p>L’hébergeur peut déposer des cookies strictement nécessaires à la sécurité et au fonctionnement du serveur. Ils sont exemptés de consentement.</p></section>
<section><h3>3. Évolutions</h3><p>Si un outil soumis à consentement est ajouté, un bandeau vous permettra d’accepter ou de refuser aussi simplement, et cette page sera mise à jour.</p></section>
<section><h3>4. Contact</h3><p>MIND IMPACT SASU — {MAIL}</p></section>
""")

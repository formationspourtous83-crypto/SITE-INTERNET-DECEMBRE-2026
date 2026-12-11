"""Pages légales."""
from layout import route_head, EMAIL, PHONE_DISPLAY, NDA, TVA_MENTION

MAJ = '<p class="legal-date">Dernière mise à jour : <time datetime="2026-12-11">11 décembre 2026</time></p>'
LINKS = ('<div class="legal-links"><a class="textlink" href="/mentions-legales/">Mentions légales</a>'
         '<a class="textlink" href="/cgv/">CGV</a><a class="textlink" href="/confidentialite/">Confidentialité</a><a class="textlink" href="/cookies/">Cookies</a></div>')
ADRESSE = "19 rue Hector Berlioz, 95430 Butry-sur-Oise"
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'


def wrap(h1, lede, body):
    return route_head("Informations légales", h1, lede) + f'<div class="wrap legal-copy">{LINKS}{MAJ}{body}</div>'


MENTIONS = wrap("Mentions légales", "Éditeur, hébergement et conditions d’utilisation du site.", f"""
<section><h3>Éditeur du site</h3><p>Le site <a href="https://mindimpact.fr">https://mindimpact.fr</a> est édité par :</p><dl class="legal-fields">
<dt>Dénomination sociale</dt><dd>MIND IMPACT</dd><dt>Forme juridique</dt><dd>Société par actions simplifiée unipersonnelle (SASU)</dd>
<dt>Capital social</dt><dd>500 €</dd><dt>Siège social</dt><dd>{ADRESSE}</dd>
<dt>SIREN</dt><dd>980 012 264</dd><dt>SIRET</dt><dd>980 012 264 00019</dd><dt>RCS</dt><dd>RCS Pontoise 980 012 264</dd>
<dt>TVA</dt><dd>{TVA_MENTION} (franchise en base de TVA)</dd>
<dt>Déclaration d’activité de formation</dt><dd>Enregistrée sous le numéro {NDA} auprès du préfet de région d’Île-de-France. Cet enregistrement ne vaut pas agrément de l’État.</dd>
<dt>Adresse électronique</dt><dd>{MAIL}</dd><dt>Téléphone</dt><dd>{PHONE_DISPLAY}</dd>
<dt>Directeur de la publication</dt><dd>Frédéric Zammit, président</dd></dl></section>
<section><h3>Hébergement</h3><dl class="legal-fields"><dt>Hébergeur</dt><dd>Hostinger International Ltd</dd>
<dt>Adresse</dt><dd>61 Lordou Vironos Street, 6023 Larnaca, Chypre</dd><dt>Site internet</dt><dd><a href="https://www.hostinger.fr">www.hostinger.fr</a></dd></dl></section>
<section><h3>Activités</h3><ul><li>Conseil et accompagnement des entreprises dans la transformation de leurs pratiques de travail par l’intelligence artificielle.</li>
<li>Formation professionnelle en intelligence artificielle et outils numériques.</li><li>Conférences et sensibilisation à l’intelligence artificielle.</li></ul></section>
<section><h3>Propriété intellectuelle</h3><p>Les textes, photographies, logos, éléments graphiques et la structure du site sont la propriété de MIND IMPACT ou utilisés avec autorisation. Toute reproduction ou exploitation, totale ou partielle, sans autorisation écrite préalable est interdite, sauf exceptions prévues par la loi.</p></section>
<section><h3>Cas clients</h3><p>Les cas présentés correspondent à des missions réalisées par MIND IMPACT. Les entreprises concernées ont demandé à ne pas être nommées. Les résultats dépendent du contexte de chaque entreprise et ne constituent pas une garantie de résultat.</p></section>
<section><h3>Responsabilité</h3><p>MIND IMPACT s’efforce de publier des informations exactes et à jour, sans pouvoir garantir leur exhaustivité permanente. Les informations du site ont une vocation informative et ne constituent pas une prestation de conseil individualisée.</p></section>
<section><h3>Liens hypertextes</h3><p>Le site peut contenir des liens vers des sites tiers dont MIND IMPACT ne contrôle pas le contenu.</p></section>
<section><h3>Droit applicable</h3><p>Les présentes mentions sont soumises au droit français.</p></section>
""")

CONFIDENTIALITE = wrap("Politique de confidentialité", "Quelles données nous collectons, pourquoi, et quels sont vos droits.", f"""
<section><h3>1. Responsable du traitement</h3><p>MIND IMPACT SASU, {ADRESSE}, représentée par son président, Frédéric Zammit. Contact : {MAIL}.</p></section>
<section><h3>2. Données collectées</h3><p>Le site collecte uniquement les données que vous saisissez dans ses trois formulaires. Formulaire de contact : adresse électronique et motif (obligatoires) ; message, nom, entreprise, fonction, taille de l’entreprise et téléphone (facultatifs). Demande de rappel : nom et téléphone (obligatoires) ; entreprise, créneau préféré et message (facultatifs). Téléchargement d’un guide : adresse électronique (obligatoire) et votre choix d’être recontacté ou non (case facultative, non cochée par défaut).</p>
<p>Le serveur de l’hébergeur enregistre aussi des journaux techniques (adresse IP, date, page demandée) nécessaires à la sécurité et au fonctionnement du site.</p></section>
<section><h3>3. Finalités et bases légales</h3><ul><li><strong>Répondre à votre demande</strong>, vous rappeler et organiser un échange : mesures précontractuelles ou intérêt légitime à répondre aux sollicitations professionnelles.</li>
<li><strong>Vous remettre le guide demandé</strong> : intérêt légitime. Nous ne vous recontactons que si vous avez coché la case prévue à cet effet (consentement, retirable à tout moment par simple e-mail).</li>
<li><strong>Suivre la relation commerciale</strong> si une mission est engagée : exécution du contrat.</li>
<li><strong>Sécurité du site</strong> : intérêt légitime.</li></ul><p>Le site ne propose pas d’inscription à une lettre d’information et n’utilise pas vos données à des fins publicitaires.</p></section>
<section><h3>4. Destinataires</h3><p>Les données sont destinées à MIND IMPACT. Le formulaire est traité directement sur le serveur de l’hébergeur (Hostinger) et transmis par e-mail à MIND IMPACT, sans service tiers de formulaire. Les données ne sont ni vendues ni louées.</p></section>
<section><h3>5. Durée de conservation</h3><ul><li>Demande sans suite : jusqu’à trois ans après le dernier contact.</li><li>Clients : durée de la relation, puis archivage selon les obligations légales (dix ans pour les pièces comptables).</li><li>Journaux techniques : selon la politique de l’hébergeur.</li></ul></section>
<section><h3>6. Hébergement</h3><p>L’hébergeur Hostinger est établi à Chypre, dans l’Union européenne.</p></section>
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


CGV = wrap("Conditions générales de vente", "Conditions applicables aux prestations de formation, d’accompagnement et de conseil de MIND IMPACT auprès des professionnels.", f"""
<section><h3>1. Champ d’application</h3><p>Les présentes conditions générales de vente (CGV) s’appliquent à toutes les prestations de MIND IMPACT SASU, {ADRESSE}, RCS Pontoise 980 012 264 (« Mind Impact »), conclues avec des clients professionnels (« le Client ») : Audit approfondi, Formation IA, Accompagnement IA (parcours d’adoption), Référent IA, conférences et prestations associées. L’Audit Flash de 30 minutes est un échange gratuit qui ne crée aucune obligation. Toute commande vaut acceptation des CGV, qui prévalent sur les conditions d’achat du Client sauf accord écrit contraire.</p></section>
<section><h3>2. Commande</h3><p>Chaque prestation fait l’objet d’une proposition ou d’un devis précisant le périmètre, les livrables, le calendrier et le prix. La commande est ferme à réception du devis signé ou d’un bon de commande, accompagné de l’acompte prévu à l’article 4. Pour les actions de formation, une convention de formation est établie lorsque la réglementation l’exige.</p></section>
<section><h3>3. Prix</h3><p>Les prix sont indiqués en euros. {TVA_MENTION} : Mind Impact bénéficie de la franchise en base de TVA. Tarifs de référence : Formation IA (formation-action) 1 190 € par journée de 7 heures, pour 8 participants au maximum ; Audit approfondi 590 € ; Accompagnement IA (parcours d’adoption) à partir de 3 900 € sur proposition ; Référent IA 490 € par mois. Pour les interventions hors Île-de-France, les frais de déplacement et d’hébergement sont facturés aux frais réels, après accord préalable du Client. Les prestations à distance sont facturées au même tarif lorsque le programme, la durée et le niveau d’accompagnement sont équivalents.</p></section>
<section><h3>4. Paiement</h3><p>Un acompte de 30 % est payable à la commande. Le solde est payable à 30 jours à compter de la date de facture, émise à la fin de la prestation, ou à chaque échéance pour les prestations étalées. Le Référent IA est facturé mensuellement, à terme à échoir. En cas de retard de paiement, des pénalités sont exigibles de plein droit au taux de trois fois le taux d’intérêt légal, ainsi qu’une indemnité forfaitaire pour frais de recouvrement de 40 € (articles L441-10 et D441-5 du Code de commerce). Aucun escompte n’est accordé en cas de paiement anticipé. Lorsque la formation est prise en charge par un OPCO, le Client effectue la demande de prise en charge avant le démarrage ; à défaut d’accord de l’OPCO, le Client reste redevable du prix.</p></section>
<section><h3>5. Report et annulation</h3><p>Le Client peut reporter ou annuler une intervention sans frais jusqu’à 15 jours ouvrés avant la date prévue, par écrit. Au-delà, l’acompte reste acquis à Mind Impact. Une annulation moins de 5 jours ouvrés avant la date, ou l’absence de participants, donne lieu à facturation de 50 % du prix de l’intervention concernée. Si Mind Impact doit reporter une intervention, le Client en est informé immédiatement et une nouvelle date est proposée sans frais ; si aucune date ne convient, les sommes versées pour cette intervention sont remboursées.</p></section>
<section><h3>6. Référent IA</h3><p>L’abonnement Référent IA comprend un engagement initial de trois mois. Il est ensuite reconduit tacitement chaque mois et peut être résilié par écrit, sans frais, avec un préavis d’un mois. Le forfait comprend jusqu’à 2 h 30 d’intervention cumulée par mois ; les heures non utilisées ne sont pas reportées. Les développements spécifiques, automatisations complexes et formations complémentaires font l’objet d’une proposition séparée.</p></section>
<section><h3>7. Obligations des parties</h3><p>Mind Impact est tenue à une obligation de moyens. Le Client s’engage à fournir les informations, accès et exemples nécessaires, à désigner un interlocuteur, à permettre la participation des collaborateurs concernés et à valider les usages en interne. Les résultats dépendent aussi de l’implication du Client et des conditions réelles de mise en œuvre.</p></section>
<section><h3>8. Engagement au bilan des 90 jours</h3><p>Pour les Accompagnements IA, un bilan est réalisé à 90 jours sur les indicateurs définis au démarrage. Si ces indicateurs ne montrent aucune amélioration, Mind Impact analyse les causes avec le Client. Si l’écart résulte de l’accompagnement ou d’un livrable ne répondant pas au besoin défini, Mind Impact effectue les corrections nécessaires sans facturation supplémentaire. Si les conditions de mise en œuvre étaient réunies mais que les résultats restent insuffisants, une séance corrective est offerte. Cet engagement n’ouvre pas droit à un remboursement.</p></section>
<section><h3>9. Suivi après l’intervention</h3><p>Les participants initiaux bénéficient d’un suivi gratuit et sans limite de durée sur les usages travaillés ensemble, par formulaire, SMS ou e-mail, avec un premier retour sous deux jours ouvrés. Ce suivi ne couvre pas la formation de nouvelles équipes ni le déploiement de nouveaux usages, qui font l’objet d’un devis préalable.</p></section>
<section><h3>10. Propriété intellectuelle</h3><p>Les livrables propres au Client (charte d’utilisation de l’IA, procédures, prompts personnalisés, trames et supports opérationnels) lui sont remis avec un droit d’utilisation interne, permanent et non exclusif, après paiement complet. Le Client peut les adapter et les transmettre à ses collaborateurs, y compris futurs. Il ne peut pas les commercialiser ni les diffuser à des tiers. Mind Impact conserve la propriété de ses méthodes, modèles génériques, outils et ressources préexistants.</p></section>
<section><h3>11. Confidentialité et données</h3><p>Chaque partie s’engage à garder confidentielles les informations de l’autre partie dont elle a connaissance pendant la mission. Un accord de confidentialité spécifique peut être signé à la demande du Client. Mind Impact demande à travailler sur des données fictives, anonymisées ou expressément autorisées par le Client. Le traitement des données personnelles est décrit dans la <a href="/confidentialite/">politique de confidentialité</a>.</p></section>
<section><h3>12. Règlement européen sur l’IA</h3><p>Mind Impact aide le Client à documenter la maîtrise de l’IA par ses collaborateurs (suivi des personnes formées, attestations individuelles, charte d’utilisation). Ces éléments ne constituent pas un conseil juridique et ne garantissent pas la conformité réglementaire du Client.</p></section>
<section><h3>13. Responsabilité</h3><p>La responsabilité de Mind Impact est limitée aux dommages directs prouvés et plafonnée au montant payé par le Client pour la prestation concernée. Mind Impact ne peut être tenue responsable des décisions prises par le Client, ni de l’usage fait des outils d’IA et de leurs résultats, qui restent soumis à la vérification humaine.</p></section>
<section><h3>14. Référence commerciale</h3><p>Mind Impact ne cite le nom du Client qu’avec son accord écrit.</p></section>
<section><h3>15. Droit applicable et litiges</h3><p>Les présentes CGV sont soumises au droit français. En cas de différend, les parties recherchent d’abord une solution amiable. À défaut, le litige est porté devant les tribunaux compétents du ressort du siège de Mind Impact.</p></section>
""")

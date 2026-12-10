# Site mindimpact.fr

Site statique de Mind Impact (« L’IA qui transforme le travail »), hébergé chez Hostinger.

## Organisation

| Dossier | Contenu |
| --- | --- |
| `site/` | **Le site prêt à publier** : c’est ce dossier qui va dans `public_html` chez Hostinger. |
| `src/pages.py` | Les textes de toutes les pages. |
| `src/legal.py` | Mentions légales, confidentialité, cookies. |
| `src/layout.py` | En-tête, menu, pied de page, coordonnées. |
| `src/base.css`, `src/extra.css` | Le style (couleurs bleu et or, police Montserrat). |
| `src/build.py` | Régénère le dossier `site/` après une modification. |

Après toute modification dans `src/`, lancer `python3 src/build.py`.

## Mise en ligne sur Hostinger

1. Dans hPanel, ouvrir **Sites web → Gestionnaire de fichiers** du domaine mindimpact.fr.
2. Ouvrir `public_html`, sauvegarder puis vider son contenu actuel.
3. Envoyer tout le contenu du dossier `site/` (y compris le fichier caché `.htaccess`).
4. Vérifier que le certificat SSL est actif (hPanel → Sécurité → SSL).
5. Vérifier que la boîte `frederic@mindimpact.fr` existe dans hPanel (Emails) : le formulaire l’utilise comme expéditeur.
6. Tester le formulaire de contact depuis le site en ligne.

## Formulaire de contact

`site/envoi.php` envoie chaque demande à `frederic@mindimpact.fr`, sans service tiers ni cookie.
Un champ invisible bloque les robots simples.

<?php
// Traitement du formulaire de contact de mindimpact.fr (hébergement Hostinger).
// Envoie la demande par e-mail à l'adresse ci-dessous, puis redirige vers /merci/.
$destinataire = 'frederic@mindimpact.fr';
$expediteur   = 'frederic@mindimpact.fr'; // doit être une adresse du domaine mindimpact.fr

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Location: /contact/'); exit; }
// Piège anti-robots : ce champ invisible doit rester vide.
if (!empty($_POST['site_web'])) { header('Location: /merci/'); exit; }

function champ($nom, $max = 500) {
    $v = isset($_POST[$nom]) ? trim((string)$_POST[$nom]) : '';
    $v = str_replace(["\r", "\0"], '', $v);
    return mb_substr($v, 0, $max);
}
$email = champ('email', 254);
$motif = champ('motif', 120);
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || $motif === '') { header('Location: /erreur-envoi/'); exit; }

$lignes = [
  'Motif'      => $motif,
  'E-mail'     => $email,
  'Nom'        => champ('nom', 120),
  'Entreprise' => champ('entreprise', 150),
  'Fonction'   => champ('fonction', 120),
  'Taille'     => champ('taille', 60),
  'Téléphone'  => champ('telephone', 30),
];
$corps = "Nouvelle demande depuis mindimpact.fr\n\n";
foreach ($lignes as $k => $v) { if ($v !== '') $corps .= "$k : $v\n"; }
$corps .= "\nMessage :\n" . champ('message', 4000) . "\n";

$sujet = '=?UTF-8?B?' . base64_encode('Mind Impact : nouvelle demande (' . $motif . ')') . '?=';
$entetes = "From: Site Mind Impact <$expediteur>\r\n"
         . "Reply-To: $email\r\n"
         . "MIME-Version: 1.0\r\n"
         . "Content-Type: text/plain; charset=UTF-8\r\n";

$ok = mail($destinataire, $sujet, $corps, $entetes);
header('Location: ' . ($ok ? '/merci/' : '/erreur-envoi/'));
exit;

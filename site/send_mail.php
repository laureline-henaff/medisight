<?php
/*
 * Traitement du formulaire de contact (contact.html).
 * Le message est envoyé par email avec la fonction mail() de PHP :
 * l'hébergement doit permettre l'envoi d'emails.
 */

// Adresse qui reçoit les messages du formulaire
const DESTINATAIRE = 'laureline.henaff63@gmail.com';

// Page vers laquelle le visiteur est renvoyé après l'envoi
const PAGE_CONTACT = 'contact.html';

function retour_contact(string $statut): void
{
    header('Location: ' . PAGE_CONTACT . '?envoi=' . $statut, true, 303);
    exit;
}

// Valeur texte d'un champ du formulaire (chaîne vide si absent ou mal formé)
function champ(string $nom): string
{
    $valeur = $_POST[$nom] ?? '';
    return is_string($valeur) ? trim($valeur) : '';
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    retour_contact('erreur');
}

// Champ piège : invisible pour les visiteurs, seuls les robots le remplissent
if (!empty($_POST['site'])) {
    retour_contact('ok');
}

$nom = champ('nom');
$email = champ('email');
$message = champ('message');

// Mêmes limites que les champs du formulaire, en caractères (UTF-8)
$nom_valide = preg_match('/\A[^\x00-\x1F\x7F]{1,50}\z/u', $nom) === 1;
$email_valide = strlen($email) <= 100 && filter_var($email, FILTER_VALIDATE_EMAIL) !== false;
$message_valide = preg_match('/\A.{1,500}\z/us', $message) === 1;

if (!$nom_valide || !$email_valide || !$message_valide) {
    retour_contact('invalide');
}

$sujet = '=?UTF-8?B?' . base64_encode('Message de ' . $nom . ' via medisight') . '?=';
$corps = "Nom : $nom\r\nEmail : $email\r\n\r\n" . preg_replace('/\r\n|\r|\n/', "\r\n", $message) . "\r\n";
$entetes = [
    'MIME-Version' => '1.0',
    'Content-Type' => 'text/plain; charset=UTF-8',
    'Content-Transfer-Encoding' => '8bit',
    'Reply-To' => $email,
];

retour_contact(mail(DESTINATAIRE, $sujet, $corps, $entetes) ? 'ok' : 'erreur');

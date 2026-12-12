# medisight

> Le regard de la technologie sur la santé.

**medisight** est un site web vitrine qui présente les technologies au service de la médecine : intelligence artificielle, robotique, dispositifs connectés et réglementation des dispositifs médicaux.

## Contenu du site

| Page | Description |
| --- | --- |
| `index.html` | Accueil et règles de classification des dispositifs médicaux |
| `our_products.html` | Deep Learning, prothèses, robot chirurgien, imagerie médicale |
| `who_are_we.html` | Présentation : l'IA en santé (exemple d'IBM Watson), objets connectés, applications mobiles et sites web |
| `contact.html` | Formulaire de contact (nom, email, message) |
| `send_mail.php` | Traitement du formulaire de contact : vérifie les champs et envoie le message par email |

### Thématiques abordées

- **Professionnels et matériel** : Deep Learning, prothèses, robots chirurgiens, imagerie médicale et Mabu, un compagnon de soin personnalisé
- **Applications et objets connectés** : applications mobiles, sites web et objets connectés en santé
- **Législation et classification** : règles d'application et règles particulières pour classer un dispositif médical

## Structure du dépôt

Tout le site se trouve dans le dossier `site/` :

```
.
├── README.md
└── site/
    ├── index.html              # pages du site
    ├── our_products.html
    ├── who_are_we.html
    ├── contact.html
    ├── send_mail.php           # traitement du formulaire de contact
    ├── style.css               # feuilles de style
    ├── style-menu.css
    ├── style-polices.css
    ├── bootstrap/
    │   └── css/
    │       └── bootstrap.css   # Bootstrap 5.3.9
    ├── img/
    │   ├── fleche.png          # puce des listes
    │   └── logo_couleur.ico    # icône de l'onglet
    ├── logo_couleur.svg        # logo medisight (source vectorielle)
    ├── logo_couleur.png        # logo medisight
    ├── SciFi.jpg               # image de fond
    └── fond polygone.png
```

## Lancer le site en local

Depuis la racine du dépôt :

```bash
cd site && php -S localhost:8000
```

Puis ouvrez <http://localhost:8000> dans votre navigateur. Le serveur PHP n'est nécessaire que pour le formulaire de contact ; pour les autres pages, il suffit d'ouvrir `index.html` dans le navigateur.

## Formulaire de contact

Les deux versions du formulaire (ordinateur et mobile) envoient leurs données à `send_mail.php`, qui :

1. vérifie les champs : nom (50 caractères maximum), adresse email valide (100 caractères maximum) et message (500 caractères maximum) ;
2. envoie le message par email avec la fonction `mail()` de PHP, avec l'adresse du visiteur en *Reply-To* pour pouvoir lui répondre directement ;
3. renvoie le visiteur sur `contact.html`, qui affiche un message de confirmation ou d'erreur.

Un champ caché sert de piège à robots : les messages qui le remplissent sont ignorés.

Pour l'utiliser en ligne :

- l'hébergement doit exécuter PHP et permettre l'envoi d'emails avec `mail()` ;
- l'adresse qui reçoit les messages se règle dans la constante `DESTINATAIRE`, en haut de `send_mail.php`.

En local, `php -S` n'envoie pas d'emails tant qu'aucun programme d'envoi n'est configuré. Pour voir les messages sans les envoyer, ils peuvent être écrits dans un fichier (commande à lancer depuis `site/`) :

```bash
php -S localhost:8000 -d sendmail_path="tee -a mails.txt > /dev/null"
```

## Technologies

- HTML5 / CSS3
- Bootstrap 5.3.9. Le CSS est inclus dans `site/bootstrap/` et le bundle JavaScript, qui inclut Popper 2, est chargé depuis jsDelivr avec un contrôle d’intégrité.
- PHP (envoi d'emails)

## Suivi des migrations

Le workflow **Migrations Medisight** s’exécute le lundi à 07 h 23 UTC et peut être lancé manuellement depuis l’onglet Actions. Il compare le CSS Bootstrap local et le bundle référencé dans les quatre pages aux versions stables de Bootstrap publiées sur npm. Il crée ou met à jour une issue de suivi si une mise à jour est disponible ou si les versions divergent entre les pages.

Pour mettre à jour Bootstrap, remplacer le CSS local par celui de la nouvelle version, mettre à jour l’URL et l’attribut `integrity` du bundle dans les quatre pages, puis tester le menu mobile.

Le workflow vérifie aussi la syntaxe et les redirections du formulaire avec PHP 8.4, 8.5 et 8.6. Ces vérifications désactivent l’envoi de courriels. Le suivi des versions utilise les fichiers déjà servis par le site et laisse les mises à jour à appliquer en pull request.

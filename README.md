# medisight

> Le regard de la technologie sur la santé.

**medisight** (anciennement *Abstergo's Eye*) est un site web vitrine qui présente les technologies au service de la médecine : intelligence artificielle, robotique, dispositifs connectés et réglementation des dispositifs médicaux.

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

```
.
├── README.md
└── HTML/
    └── CSS/
        └── medisight.zip   # sources du site (HTML, CSS, images, PHP)
```

L'archive contient :

- Les pages HTML (`index.html`, `our_products.html`, `who_are_we.html`, `contact.html`)
- Les feuilles de style (`style.css`, `style-menu.css`, `style-polices.css`)
- Bootstrap 4.0.0 (`bootstrap/css/bootstrap.css`)
- Les visuels (`SciFi.jpg`, `fond polygone.png`, `img/fleche.png`)
- Le logo medisight : `logo_couleur.svg` (source vectorielle), `logo_couleur.png` et `img/logo_couleur.ico` (icône du menu et de l'onglet)
- Le script `send_mail.php`

## Lancer le site en local

```bash
unzip HTML/CSS/medisight.zip -d site
```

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

En local, `php -S` n'envoie pas d'emails tant qu'aucun programme d'envoi n'est configuré. Pour voir les messages sans les envoyer, ils peuvent être écrits dans un fichier :

```bash
php -S localhost:8000 -d sendmail_path="tee -a mails.txt > /dev/null"
```

## Technologies

- HTML5 / CSS3
- Bootstrap 4.0.0 (CSS inclus dans l'archive ; jQuery, Popper.js et le JavaScript de Bootstrap sont chargés depuis un CDN)
- PHP (envoi d'emails)

# Site Athene Noctua

> Sources: Thibaut Charron, 2026-12-30
> Raw: [specs et cadrage](../../raw/projet/2026-12-30-specs-cadrage.md)
> Updated: 2026-12-30

## Objet

Site vitrine de la structure de jeux de plateau et vidéo, en FR (`/fr`) et EN (`/en`). Structure inspirée de https://games.gg/fr/games/, en beaucoup plus simple.

## Contenu

- Barre du haut : logo (retour accueil), bouton « À propos » à deux états (on/off), menu de langue à droite. Pas de liens de section.
- « À propos » n’est pas une popup : son contenu (« Athene Noctua, les jeux fabriqués par Thibaut Charron. » + contact ; le nom ouvre https://thibaut-charron.com dans un nouvel onglet) descend depuis le haut et remplace la page ; le bouton ou le logo le font remonter et reviennent à l’accueil.
- Video games : For Science (ouvre le jeu). Pas de bloc « More to come » (retiré à la maquette, 2026-12-30).
- Board game : Distrikts (fiche sur le modèle de https://thibaut-charron.com/distrikts.html, avec vidéo et règles). Copie de la page : `docs/placeholder/distrikts.html`.
- Mentions légales : site d’un particulier non professionnel (pas de SIRET), seul l’hébergeur est détaillé (OVH SAS, 2 rue Kellermann, 59100 Roubaix, +33 9 72 10 10 07 ; numéro vu sur le forum OVH, pas sur une page officielle) ; contact : thibautcharron0@gmail.com, affiché dans « À propos » ; un clic copie l’adresse (pas de `mailto:`) avec une confirmation en fondu.
- Pages `/fr/mentions/` et `/en/mentions/` (même nom : le menu de langue ne remplace que `/fr/` par `/en/`), liées en pied de page.

## Direction artistique

Logo Athene Noctua (fichiers à la racine du projet), fond uni blanc marbre ou parchemin, visuels très simples comme la page d'accueil de Satchel.

Tout centré : grand logo, menu dessous. Les jeux sont nommés par leur logo, illustrés par une capture (For Science) ou les jetons Conseiller (Distrikts, sources dans `E:\Distrikts\Visual assets\Advisors`). Illustration de la boîte : `E:\Distrikts\Visual assets\Main art\distrikts.jpg` (fond de la carte et page Distrikts).

## Technique

- Low-tech, rien de coûteux : HTML/CSS statique.
- `site/` = racine web, envoyée telle quelle sur OVH (ni build ni framework). Chemins absolus depuis `/`.
- Hébergement OVH (FTP), domaine athenenoctua-games.com.
- Racine : français vers `/fr`, sinon `/en`.
- `/g/forscience` redirige, pour l'instant vers https://thibaut-charron.com/forscience/, plus tard vers un sous-domaine du NAS (ex. jeux.athenenoctua-games.com). OVH mutualisé ne sert pas un jeu du NAS sous la même adresse.
- For Science reste sur thibaut-charron.com (BAI N°1 rejetée, 2026-12-30). Ses sauvegardes sont liées à l'adresse : avant tout déménagement, prévoir export puis import du `.json`.

## Organisation

- [Page Notion](https://app.notion.com/p/446c70aa1b528161ae6dd241b6ed6439) (espace « Espace de Thibaut Charron »), [Backlog](https://app.notion.com/p/446c70aa1b5281baac01d00986c0f033) (préfixe ATN), [Boîte à idées](https://app.notion.com/p/446c70aa1b528124aef6e7b34ac3a812).
- [Repo public](https://github.com/AtheneNoctua-TC/AtheneNoctua-Site).
- Sous-agents : `dev`, `deploiement`.
- Maquette `mockup/index.html` validée le 2026-12-30 : c’est la référence pour le site. Pas de lien Contact en pied de page (seulement les mentions légales). Langue : menu déroulant aligné à droite.
- Favicon : les lettres AN seules, sans la chouette (`mockup/img/favicon.svg`).
- Sources des visuels For Science : `E:\ForScience\Proto tech\for-science\dist\assets\logo` ; capture du jeu : `mockup/img/forscience-jeu.png`.

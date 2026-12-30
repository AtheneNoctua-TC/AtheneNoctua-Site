# Site Athene Noctua

> Sources: Thibaut Charron, 2026-12-30
> Raw: [specs et cadrage](../../raw/projet/2026-12-30-specs-cadrage.md)
> Updated: 2026-12-30

## Objet

Site vitrine de la structure de jeux de plateau et vidéo, en FR (`/fr`) et EN (`/en`). Structure inspirée de https://games.gg/fr/games/, en beaucoup plus simple.

## Contenu

- Barre du haut : sections, « À propos » (« Athene Noctua, les jeux fabriqués par Thibaut Charron. »), langue.
- Video games : For Science (ouvre le jeu) et « More to come ».
- Board game : Distrikts (fiche sur le modèle de https://thibaut-charron.com/distrikts.html, avec vidéo et règles). Copie de la page : `docs/placeholder/distrikts.html`.
- Mentions légales courtes ; contact : thibautcharron0@gmail.com.

## Direction artistique

Logo Athene Noctua (fichiers à la racine du projet), fond uni blanc marbre ou parchemin, visuels très simples comme la page d'accueil de Satchel.

## Technique

- Low-tech, rien de coûteux : HTML/CSS statique.
- Hébergement OVH (FTP), domaine athenenoctua-games.com.
- Racine : français vers `/fr`, sinon `/en`.
- `/g/forscience` redirige, pour l'instant vers https://thibaut-charron.com/forscience/, plus tard vers un sous-domaine du NAS (ex. jeux.athenenoctua-games.com). OVH mutualisé ne sert pas un jeu du NAS sous la même adresse.

## Organisation

- [Page Notion](https://app.notion.com/p/446c70aa1b528161ae6dd241b6ed6439) (espace « Espace de Thibaut Charron »), [Backlog](https://app.notion.com/p/446c70aa1b5281baac01d00986c0f033) (préfixe ATN), [Boîte à idées](https://app.notion.com/p/446c70aa1b528124aef6e7b34ac3a812).
- [Repo public](https://github.com/AtheneNoctua-TC/AtheneNoctua-Site).
- Sous-agents : `dev`, `deploiement`.
- Maquette à valider avant le premier code.

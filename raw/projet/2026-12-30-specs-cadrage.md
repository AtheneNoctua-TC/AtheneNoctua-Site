# Specs et cadrage du site Athene Noctua

> Source: Thibaut Charron, conversation de lancement
> Collected: 2026-12-30
> Published: 2026-12-30

## Demande initiale

« je veux un site pour ma structure de production de jeux, de plateau et vidéo
il doit être disponible en FR et EN, je veux athenenoctua-games.com/fr et athenenoctua-games.com/en en URL
on va faire 2 sections : Video games avec pour l'instant For Science et "More to come", et Board game avec Distrikts
la structure est comme celle-ci mais en beaucoup plus simple https://games.gg/fr/games/
les jeux seront accessible via une URL après athenenoctua-games.com/g - par exemple For Science athenenoctua-games.com/g/forscience (hébergbé sur le futur NAS)
je veux en top bar une section "A propos" contenant un texte : "Athene Noctua, les jeux fabriqués par Thibaut Charron."

DA : le logo Athene Noctua, fond uni blanc marbre ou parchemin, visuels très simple comme la page d'accueil de Satchel
intention technique : lowtech, rien de couteux, on reste très simple »

## Réponses de cadrage

- Projet pro. Langue des sources : FR strict.
- Hébergement : OVH (FTP), domaine athenenoctua-games.com.
- Jeux sur le futur NAS : /g/forscience redirige vers un sous-domaine du NAS (ex. jeux.athenenoctua-games.com), l'adresse affichée change.
- For Science est jouable aujourd'hui via https://thibaut-charron.com/forscience/.
- Clic sur For Science : ouvre le jeu. Clic sur Distrikts : page d'info similaire à https://thibaut-charron.com/distrikts.html.
- Racine du domaine : selon la langue du navigateur (français vers /fr, sinon /en).
- Fiche Distrikts : vidéo YouTube et PDF des règles, comme aujourd'hui.
- Contact : thibautcharron0@gmail.com.
- Mentions légales : page courte.
- Logo Athene Noctua : fichiers à la racine du projet. Logo Distrikts : à déposer au même endroit.
- Sous-agents : dev et deploiement.
- Préfixe des tâches : ATN.

## Liens

- Page Notion : https://app.notion.com/p/446c70aa1b528161ae6dd241b6ed6439
- Backlog : https://app.notion.com/p/446c70aa1b5281baac01d00986c0f033
- Boîte à idées : https://app.notion.com/p/446c70aa1b528124aef6e7b34ac3a812
- Repo (public) : https://github.com/AtheneNoctua-TC/AtheneNoctua-Site
- Compte Notion connecté à Claude : celui de l'« Espace de Thibaut Charron » (pas celui de l'adresse de contact).

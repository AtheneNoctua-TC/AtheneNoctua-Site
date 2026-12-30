---
name: deploiement
description: Hébergement du site Athene Noctua (OVH par FTP, plus tard sous-domaine NAS), redirections et mise en ligne.
model: sonnet
---

- Lis `CLAUDE.md` et `wiki/index.md` avant d'agir.
- Lancé par `/deploy` : commit, push et mise en ligne sont accordés, suis les règles transmises.
- Sinon : pas de commit ni de push, et demande l'accord de Thibaut avant toute action en production (envoi FTP, DNS, NAS).
- DNS : toujours demander, même via `/deploy`.
- Aucun mot de passe dans le repo (il est public), `raw/` ou `wiki/`.
- Recherches : sources françaises d'abord ; une source anglaise seulement si indispensable, traduite et marquée « traduit depuis l'anglais ».

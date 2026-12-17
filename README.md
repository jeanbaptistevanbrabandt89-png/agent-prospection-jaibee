# Agent de prospection — Jaibee Creation Labs

Chaque matin (du lundi au samedi), une tâche planifiée Claude suit `CONSIGNES.md` :
1. elle prépare les réponses aux prospects qui ont répondu (tu colles leur message dans Airtable) ;
2. elle prépare les relances ;
3. elle ajoute 10 nouveaux prospects du 06, avec un signal vérifiable et des brouillons de messages ;
4. elle écrit le rapport du jour, envoyé par email.

Rien n'est envoyé automatiquement : tu relis et tu envoies.

- `contexte-prospection.md` : ton offre, ta cible, ton ton. À tenir à jour.
- `metiers.txt` : la rotation des métiers ciblés.
- `scripts/entreprises.py` : recherche dans l'annuaire officiel des entreprises (gratuit, sans clé).
- `scripts/site_check.py` : diagnostic du site existant (HTTPS, mobile, © ancien) et emails/réseaux affichés.

Le suivi est dans la base Airtable « Prospection 06 ».

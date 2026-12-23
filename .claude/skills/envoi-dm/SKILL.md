---
name: envoi-dm
description: Rédige et prépare des DM personnalisés (prospection ou tunnel commentaire -> DM) selon une charte stricte.
---

# Règles de rédaction
- Longueur max : 3 à 5 lignes courtes, sans jargon, sans compter les trois liens du bas.
- Personnalisation : cite 1 élément concret du profil ou du commentaire. Un élément vérifié, jamais supposé.
- CTA : 1 seule question ouverte ou lien clair, jamais deux.
- Premier message à froid : la question, sans lien dans le texte, puis les trois liens de Jean-Baptiste (Instagram, LinkedIn, Facebook) en bas du message, comme dans CONSIGNES.md. Un autre lien seulement si la personne l'a demandé, par exemple dans le tunnel commentaire -> DM.
- Ton et mots interdits : ceux de `contexte-prospection.md` (vouvoiement, pas de tiret cadratin, pas de gras, pas d'emoji décoratif).
- Relecture : chaque variante passe par le skill `final-review` et `scan.py --channel instagram` (ou `linkedin`).

# Sortie attendue
1. Variante courte (accroche directe)
2. Variante réponse à commentaire (avec rappel du mot-clé), seulement si la personne a commenté
3. Payload JSON optionnel (`recipient_handle`, `platform`, `message`) pour l'étape d'envoi.
   - `platform` : `instagram`, `linkedin` ou `email`.
   - Pour `email`, ajoute `from` (toujours `jaibeecreation@eclipso.eu`) et `subject`, et `recipient_handle` est l'adresse email.

# Canaux
- **Instagram** : DM depuis le compte Jaibee. Lien du profil dans le champ « Instagram ».
- **LinkedIn** : message ou demande de connexion avec note (300 caractères max, donc sans les trois liens). Lien du profil dans « LinkedIn ».
- **Email** : expéditeur jaibeecreation@eclipso.eu. Le « Brouillon email » commence toujours par la ligne `Objet : ...`, puis une ligne vide, puis le texte. Le champ Airtable « Lien envoi email » s'en sert pour ouvrir le message tout prêt.

# Où ranger le résultat
- Variante courte -> champ Airtable « Brouillon DM ».
- Variante commentaire et payload -> champ « Notes ».

# Envoi
L'envoi reste manuel : Jean-Baptiste copie le message et l'envoie lui-même. LinkedIn, Facebook et Instagram interdisent les DM automatisés et peuvent bloquer le compte. Le payload sert à préparer l'envoi, pas à l'automatiser.

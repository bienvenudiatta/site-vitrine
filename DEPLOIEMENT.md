# Deploiement du site ARCHIBUSINESS

Le projet est un site statique multi-pages. Il peut etre heberge tres facilement sur `Netlify` ou `Vercel`.

## Fichiers deja prepares

- `vercel.json` : configuration simple pour Vercel
- `netlify.toml` : configuration simple pour Netlify
- `404.html` : page d'erreur propre

## Option 1 : Hebergement sur Netlify

1. Cree un compte sur `https://netlify.com`
2. Clique sur `Add new site`
3. Choisis `Deploy manually`
4. Glisse tout le dossier du projet dans Netlify
5. Attends la publication

Le site sera disponible avec une URL temporaire du type :

`https://nom-genere.netlify.app`

## Option 2 : Hebergement sur Vercel

1. Cree un compte sur `https://vercel.com`
2. Clique sur `Add New...` puis `Project`
3. Importe le dossier via GitHub ou upload si disponible
4. Laisse les options par defaut
5. Lance le deploiement

Le site sera disponible avec une URL temporaire du type :

`https://nom-du-projet.vercel.app`

## Recommandation pour presentation client

Pour montrer le site rapidement au client avant achat du domaine :

1. heberge d'abord sur Netlify ou Vercel
2. partage le lien temporaire
3. recueille ses retours
4. ajuste le contenu et les images
5. choisis ensuite un nom de domaine final

## Nom de domaine plus tard

Quand le client valide le site :

1. achete un domaine personnalise
2. connecte-le sur Netlify ou Vercel
3. active le certificat SSL gratuit

Exemples de domaine possibles :

- `archibusiness.sn`
- `archibusinessdesign.com`
- `archibusiness-senegal.com`

## Point important sur le formulaire

Le site affiche deja un formulaire de contact avec champ de fichier, mais pour un envoi reel en production il faudra connecter le formulaire a un service comme :

- Netlify Forms
- Formspree
- EmailJS
- un backend personnalise

## Fichiers principaux du projet

- `index.html`
- `a-propos.html`
- `services.html`
- `portfolio.html`
- `contact.html`
- `brochure.html`
- `assets/css/style.css`
- `assets/js/main.js`

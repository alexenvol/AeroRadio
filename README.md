# AeroRadio ✈️

**AeroRadio** est une application web indépendante pour s'entraîner à la phraséologie aéronautique **VFR et IFR**, en **français et en anglais**.

## 🌐 Accéder à l'application

👉 **[Ouvrir AeroRadio](https://alexenvol.github.io/AeroRadio/)**

Aucun compte ChatGPT, aucune connexion OpenAI, aucune clé API et aucun serveur applicatif ne sont nécessaires.

## Fonctionnalités

- Quatre parcours : VFR français, VFR anglais, IFR français et IFR anglais.
- Dialogues pilote-contrôleur en plusieurs échanges, avec progression tour par tour.
- Réponses saisies au clavier ; la dictée vocale n'est activée que si le navigateur expose une reconnaissance vocale locale compatible.
- Bibliothèque audio alimentée automatiquement depuis Wikimedia Commons, avec lecture dans le navigateur et affichage des crédits/licences.
- Exemples de réponses, indices et retours pédagogiques.
- Progression conservée dans le stockage local du navigateur.

## Voix humaines : état actuel

L'interface est prête à lire des fichiers audio locaux référencés dans les scénarios. **Aucun enregistrement humain n'est encore fourni** : le bouton audio l'indique au lieu de jouer une voix synthétique en la présentant comme humaine.

Les enregistrements devront être réalisés par des volontaires ayant donné leur accord pour leur diffusion. Consulter [audio/README.md](audio/README.md) pour le format et le nommage attendus. Aucun extrait de fréquence réelle ne doit être réutilisé sans autorisation.

## Conversation et fonctionnement autonome

Les dialogues et leur logique sont embarqués dans les fichiers JavaScript du site. Les échanges ne nécessitent ni modèle distant ni serveur. La dictée n'est proposée que via le mode local expérimental du navigateur ; si celui-ci n'est pas disponible ou si le pack linguistique local manque, il faut saisir la réponse au clavier. Le fonctionnement de la dictée dépend du navigateur et de son implémentation.

## Évaluation

Le retour actuel vérifie la présence de quelques mots-clés dans la réponse. Il s'agit d'un indicateur pédagogique très élémentaire, pas d'une analyse complète de la phraséologie, de la prononciation ou de la conformité réglementaire.

## Publication

AeroRadio est hébergé gratuitement avec **GitHub Pages**.

- [Ouvrir le site](https://alexenvol.github.io/AeroRadio/)
- [Voir le dépôt GitHub](https://github.com/alexenvol/AeroRadio)
- Le workflow situé dans `.github/workflows/pages.yml` publie le site sur la branche `main`.
- Configuration : **Settings → Pages → Build and deployment → Source : GitHub Actions**.

## Références et sécurité

Les contenus doivent être vérifiés et enrichis à partir des publications officielles applicables, notamment DGAC/DSNA, SIA/AIP, EASA et OACI. Les règles et procédures peuvent évoluer : toujours se référer aux documents officiels à jour.

**AeroRadio est destiné à l'entraînement pédagogique uniquement.** Il ne remplace ni la formation dispensée par un professionnel, ni les publications aéronautiques officielles, et ne doit pas être utilisé pour des communications opérationnelles réelles.

## Licence

À définir.

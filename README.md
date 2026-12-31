# AeroRadio ✈️

**AeroRadio** est une application web indépendante pour s'entraîner à la phraséologie aéronautique **VFR et IFR**, en **français et en anglais**.

## 🌐 Accéder à l'application

👉 **[Ouvrir AeroRadio](https://alexenvol.github.io/AeroRadio/)**

Aucun compte ChatGPT, aucune connexion OpenAI et aucune clé API ne sont nécessaires. L'application est accessible directement depuis un navigateur.

## Fonctionnalités

- **Quatre parcours** : VFR français, VFR anglais, IFR français et IFR anglais.
- **Scénarios d'entraînement** avec messages du contrôleur, indices et exemples de réponses.
- **Écoute des transmissions** grâce à la synthèse vocale disponible sur l'appareil.
- **Réponse au microphone** lorsque la reconnaissance vocale du navigateur est compatible et autorisée.
- **Retour pédagogique** sur les réponses et suivi de progression enregistré localement dans le navigateur.
- Interface web responsive, utilisable sur ordinateur et mobile.

## État de la première version

Cette première version constitue une base fonctionnelle avec huit scénarios d'exemple. La synthèse vocale utilise actuellement les voix du navigateur : des enregistrements humains autorisés et plus réalistes pourront être ajoutés ultérieurement.

Les scénarios et leur analyse sont encore simplifiés. Ils ne constituent pas une validation réglementaire exhaustive de la phraséologie.

## Publication et hébergement

AeroRadio est hébergé gratuitement avec **GitHub Pages**.

- [Ouvrir le site](https://alexenvol.github.io/AeroRadio/)
- [Voir le dépôt GitHub](https://github.com/alexenvol/AeroRadio)
- Le workflow situé dans `.github/workflows/pages.yml` publie automatiquement le site à chaque push sur la branche `main`.
- Pour vérifier la configuration : **Settings → Pages → Build and deployment → Source : GitHub Actions**.

## Technologies

- HTML
- CSS
- JavaScript
- Web Speech API (synthèse et reconnaissance vocale, selon la compatibilité du navigateur)
- GitHub Pages

Aucun serveur applicatif n'est requis. La progression est conservée localement dans le navigateur.

## Références et sécurité

Les contenus pédagogiques doivent être vérifiés et enrichis à partir des publications officielles applicables, notamment DGAC/DSNA, SIA/AIP, EASA et OACI. Les règles et procédures peuvent évoluer : toujours se référer aux documents officiels à jour.

**AeroRadio est destiné à l'entraînement pédagogique uniquement.** Il ne remplace ni la formation dispensée par un professionnel, ni les publications aéronautiques officielles, et ne doit pas être utilisé pour des communications opérationnelles réelles.

## Licence

À définir.

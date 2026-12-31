# AeroRadio ✈️

**AeroRadio** est une application web statique d'entraînement à la phraséologie aéronautique VFR et IFR, en français et en anglais.

## Accès

Après activation de GitHub Pages, le site sera disponible à l'adresse :

https://alexenvol.github.io/AeroRadio/

## Fonctionnalités de cette première version

- Quatre parcours : VFR français, VFR anglais, IFR français et IFR anglais.
- Scénarios courts avec message du contrôleur, indice et exemple de réponse.
- Lecture vocale via la synthèse vocale disponible sur l'appareil (la voix varie selon le navigateur et le système).
- Dictée vocale lorsque l'API de reconnaissance du navigateur est disponible et autorisée.
- Analyse pédagogique simple par mots-clés et progression enregistrée localement dans le navigateur.
- Aucune connexion ChatGPT, aucun compte OpenAI et aucune clé API.

## Développement

Le projet ne nécessite ni installation ni compilation. Ouvrir `index.html` dans un navigateur ou publier le dépôt avec GitHub Pages.

## Publication GitHub Pages

Le workflow `.github/workflows/pages.yml` publie automatiquement le contenu du dépôt sur GitHub Pages à chaque push sur `main`.

Dans GitHub, vérifier dans **Settings → Pages** que la source de publication est **GitHub Actions**.

## Limites importantes

Les scénarios actuels sont des exemples pédagogiques simplifiés, pas une base réglementaire certifiée. Ils doivent être vérifiés et enrichis à partir des publications officielles applicables (DGAC/DSNA, SIA/AIP, EASA et OACI) avant toute présentation comme contenu réglementaire. Ne pas utiliser AeroRadio pour des communications opérationnelles réelles.

La synthèse vocale actuelle est celle du navigateur : elle ne correspond pas encore à des enregistrements humains réalistes. Des enregistrements originaux réalisés avec autorisation pourront être intégrés dans une version ultérieure.

## Licence

À définir.

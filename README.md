# AeroRadio ✈️

**AeroRadio** est une application web indépendante pour s'entraîner à la phraséologie aéronautique **VFR et IFR**, en **français et en anglais**.

## 🌐 Accéder à l'application

👉 **[Ouvrir AeroRadio](https://alexenvol.github.io/AeroRadio/)**

Aucun compte ChatGPT, aucune connexion OpenAI, aucune clé API et aucun serveur applicatif ne sont nécessaires.

## Fonctionnalités

- Quatre parcours : VFR français, VFR anglais, IFR français et IFR anglais.
- Dialogues pilote-contrôleur en plusieurs échanges, avec progression tour par tour.
- Réponses saisies au clavier ; la dictée vocale n'est activée que si le navigateur expose une reconnaissance vocale locale compatible.
- Lecture de démonstration des répliques du contrôleur via la synthèse vocale intégrée au navigateur.
- Interrupteur « Son radio réaliste » pour appliquer un traitement VHF aux fichiers de voix générés : bande passante resserrée, compression, légère saturation et souffle discret.
- Exemples de réponses, indices et retours pédagogiques.
- Progression conservée dans le stockage local du navigateur.

## Voix : démonstration et objectif humain

Le bouton « Écouter la voix » utilise la synthèse vocale fournie par le navigateur pour lire la réplique courante. Il s'agit d'une **voix synthétique de démonstration**, dont le rendu dépend du navigateur et des voix installées sur l'appareil. Ce n'est pas une voix humaine enregistrée ni un clonage vocal.

L'objectif de voix humaines reconstituées à partir d'échantillons nécessitera un modèle de synthèse vocale dédié, des échantillons dont les locuteurs ont explicitement autorisé le clonage, ainsi qu'une étape de génération des fichiers audio. Cette fonctionnalité n'est pas encore intégrée. Aucun enregistrement de fréquence réelle ne doit être réutilisé sans autorisation.

## Conversation et fonctionnement autonome

Les dialogues et leur logique sont embarqués dans les fichiers JavaScript du site. Les échanges et la lecture vocale de démonstration ne nécessitent ni modèle distant ni serveur. La dictée n'est proposée que via le mode local expérimental du navigateur ; si celui-ci n'est pas disponible ou si le pack linguistique local manque, il faut saisir la réponse au clavier. Le fonctionnement de la dictée dépend du navigateur et de son implémentation.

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

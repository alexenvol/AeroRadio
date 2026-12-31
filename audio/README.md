# Bibliothèque audio AeroRadio

AeroRadio enrichit automatiquement sa bibliothèque avec des fichiers audio hébergés sur Wikimedia Commons et redistribuables sous CC0, CC BY ou CC BY-SA.

## Fonctionnement
- Le workflow `.github/workflows/update-audio-library.yml` tourne chaque lundi et peut être lancé manuellement dans GitHub Actions.
- Le script `scripts/update_audio_library.py` recherche des fichiers audio avec des mots-clés liés à l'aviation et aux communications radio.
- Il contrôle le type MIME, l'extension, la taille et la licence déclarée dans les métadonnées Commons.
- Les fichiers retenus sont copiés dans `audio/library/` et décrits dans `audio/library.json`.
- Chaque fiche comporte le titre, l'auteur, la licence, le lien vers la source et le fichier local.

## Licences
CC0, CC BY et CC BY-SA sont acceptées. Pour CC BY, conserver l'attribution. Pour CC BY-SA, respecter également le partage à l'identique lorsqu'une adaptation est distribuée. Les fichiers sont redistribués sous leur licence d'origine ; cela ne place pas le code AeroRadio sous cette licence.

La collecte automatique ne constitue pas une garantie juridique ou éditoriale. Les métadonnées peuvent être erronées ou incomplètes : vérifier la page Commons de chaque enregistrement et ses conditions exactes avant réutilisation. Les contenus non audio, MIDI, fichiers trop volumineux et licences non libres ou ambiguës sont exclus.

## Utilisation
La bibliothèque affichée sur le site sert à écouter des exemples authentiques. Les enregistrements ne sont associés aux répliques des scénarios que si leur correspondance a été vérifiée manuellement. Un enregistrement radio réel peut contenir des indicatifs, des lieux ou des informations qui ne conviennent pas à un exercice pédagogique.

Aucun compte ChatGPT, serveur applicatif ou clé API n'est requis pour les visiteurs. Le téléchargement et la mise à jour de la bibliothèque sont effectués côté GitHub Actions, avant la publication du site.

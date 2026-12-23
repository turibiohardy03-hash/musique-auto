# musique-auto

Un petit outil en Python qui télécharge l'audio (MP3) de musiques YouTube à partir d'une simple liste.

Tu écris tes musiques dans `titres.txt` (une par ligne), tu lances le script, et il fait tout :

1. il cherche chaque musique sur YouTube et affiche la vidéo trouvée ;
2. il enregistre les liens dans `liens_trouves.txt` ;
3. il télécharge l'audio en MP3 dans le dossier `audios/`.

Il retient ce qu'il a déjà téléchargé (`deja_telecharges.txt`) et ne refait jamais deux fois la même musique.

## Ce que tu peux mettre dans `titres.txt`

```
Slander - Love Is Gone Dylan Matthew
Naruto Opening 1 R.O.C.K.S
https://www.youtube.com/watch?v=yctQRe--q6c
```

Chansons, openings d'animés, ou liens YouTube directs. Les lignes qui commencent par `#` sont ignorées.

## Installation

Tu as besoin de [Python](https://www.python.org/downloads/) (coche « Add python.exe to PATH » pendant l'installation), de ffmpeg et de yt-dlp.

```
winget install ffmpeg
pip install yt-dlp
```

Ferme puis rouvre l'invite de commandes après l'installation de ffmpeg.

## Utilisation

```
python musiques_auto.py
```

Un guide détaillé, pas à pas, est disponible dans `lisez-moi.txt`.

## Dépannage rapide

Si les téléchargements échouent d'un coup, mets yt-dlp à jour :

```
pip install -U yt-dlp
```

## Avertissement

Les conditions d'utilisation de YouTube n'autorisent pas le téléchargement de contenus. Utilise cet outil uniquement pour des contenus que tu as le droit de copier ou d'utiliser, et pour un usage personnel. L'auteur n'est pas responsable de l'usage que tu en fais.

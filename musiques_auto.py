from pathlib import Path
from yt_dlp import YoutubeDL

DOSSIER = Path(__file__).parent
FICHIER_TITRES = DOSSIER / "titres.txt"
FICHIER_LIENS = DOSSIER / "liens_trouves.txt"
SORTIE = DOSSIER / "audios"
SORTIE.mkdir(exist_ok=True)

lignes = [l.strip() for l in FICHIER_TITRES.read_text(encoding="utf-8-sig").splitlines()
          if l.strip() and not l.strip().startswith("#")]

if not lignes:
    print("Le fichier titres.txt est vide. Ajoute au moins un titre ou un lien, puis relance.")
    input("Appuie sur Entrée pour fermer...")
    raise SystemExit

# ---------- ÉTAPE 1 : trouver le lien de chaque ligne ----------
print("Étape 1 : recherche des liens...\n")
liens = []
options_recherche = {"quiet": True, "skip_download": True, "extract_flat": True, "noplaylist": True}

with YoutubeDL(options_recherche) as ydl:
    for ligne in lignes:
        if ligne.startswith("http"):
            liens.append(ligne)
            print(f"LIEN  {ligne}\n")
            continue
        try:
            resultat = ydl.extract_info(f"ytsearch1:{ligne}", download=False)
            video = resultat["entries"][0]
            lien = f"https://www.youtube.com/watch?v={video['id']}"
            liens.append(lien)
            print(f"OK  {ligne}\n    -> {video.get('title')}\n    -> {lien}\n")
        except Exception as e:
            print(f"ÉCHEC  {ligne} ({e})\n")

# Pas de doublons, et on garde les liens dans un fichier pour vérifier
liens = list(dict.fromkeys(liens))
FICHIER_LIENS.write_text("\n".join(liens), encoding="utf-8")
print(f"{len(liens)} lien(s) enregistré(s) dans {FICHIER_LIENS.name}\n")

# ---------- ÉTAPE 2 : télécharger les audios ----------
print("Étape 2 : téléchargement des audios...\n")
options_audio = {
    "noplaylist": True,
    "format": "bestaudio/best",
    "outtmpl": str(SORTIE / "%(title)s.%(ext)s"),
    "download_archive": str(DOSSIER / "deja_telecharges.txt"),
    "ignoreerrors": True,
    "postprocessors": [{
        "key": "FFmpegExtractAudio",
        "preferredcodec": "mp3",
        "preferredquality": "192",
    }],
}

with YoutubeDL(options_audio) as ydl:
    ydl.download(liens)

print("\nTerminé. Les audios sont dans :", SORTIE)
input("Appuie sur Entrée pour fermer...")

from pathlib import Path
import shutil

# 1. cd "C:\Users\nome\OneDrive\Desktop\myProject\ordinaFile\File"
# 2. python main.py

immagini = []
video = []
testi = []
audio = []
altro = []

def classificazione(f):
    immagini_formats = [".jpeg", ".png", ".gif", ".bmp", ".tiff", ".webp", ".heif", ".svg", ".ico", ".raw"]
    video_formats = [".mp4", ".avi", ".mov", ".wmv", ".flv", ".mkv", ".webm", ".mpeg", ".3gp", ".ogv"]
    testi_formats = [".txt", ".doc", ".docx", ".pdf", ".rtf", ".odt", ".html", ".md", ".xml", ".json"]
    audio_formats = [".mp3", ".wav", ".aac", ".flac", ".ogg", ".wma", ".aiff", ".alac", ".m4a", ".opus"]

    format = f.suffix.lower()

    if format in immagini_formats:
        immagini.append(f)
    elif format in video_formats:
        video.append(f)
    elif format in testi_formats:
        testi.append(f)
    elif format in audio_formats:
        audio.append(f)
    else:
        altro.append(f)

cartella = Path("C:/Users/rugge/OneDrive/Desktop/myProject/ordinaFile/File")

while True:
    trovata_cartella = False

    for ogg in cartella.iterdir():
        if ogg.is_dir():
            trovata_cartella = True

            for el in ogg.iterdir():
                el.rename(cartella / el.name)

            ogg.rmdir()
            break

    if not trovata_cartella:
        break

for ogg in cartella.iterdir():
    if ogg.is_file():
        classificazione(ogg)

cartella_img = Path("C:/Users/rugge/OneDrive/Desktop/myProject/ordinaFile/File/immagini")
cartella_vd = Path("C:/Users/rugge/OneDrive/Desktop/myProject/ordinaFile/File/video")
cartella_txt = Path("C:/Users/rugge/OneDrive/Desktop/myProject/ordinaFile/File/testi")
cartella_aud = Path("C:/Users/rugge/OneDrive/Desktop/myProject/ordinaFile/File/audio")
cartella_altro = Path("C:/Users/rugge/OneDrive/Desktop/myProject/ordinaFile/File/altro")

cartella_img.mkdir()
cartella_vd.mkdir()
cartella_txt.mkdir()
cartella_aud.mkdir()
cartella_altro.mkdir()

for f in immagini:
    f.rename(cartella_img / f.name)
for f in video:
    f.rename(cartella_vd / f.name)
for f in testi:
    f.rename(cartella_txt / f.name)
for f in audio:
    f.rename(cartella_aud / f.name)
for f in altro:
    if f.name == "code.py":
        pass
    else:
        f.rename(cartella_altro / f.name)

print("FINE!!")

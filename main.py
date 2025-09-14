from pytubefix import YouTube
from pytubefix.cli import on_progress

url = input("Informe a URL do vídeo: ")

yt = YouTube(url, on_progress_callback = on_progress)

print(f"Baixando {yt.title}...")

ys = yt.streams.get_highest_resolution()
ys.download("videos")
"""Copies a finished narration (small mono copy) and its timing from Drive into OUT, for a temporary branch. Usage: voice_fetch.py CHANNEL "FOLDER NAME" OUT"""
import os, subprocess, sys, urllib.request
import drive
ch, name, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
D = drive.Drive(); folder = D.folder(name, D.ensure_tree()[ch])
for n in ("audio.mp3", "timing.json"):
    fid = D.find(n, folder, folder=False)
    req = urllib.request.Request(f"https://www.googleapis.com/drive/v3/files/{fid}?alt=media", headers={"Authorization": f"Bearer {D.token()}"})
    with urllib.request.urlopen(req, timeout=600) as r, open(f"{out}/_{n}", "wb") as f: f.write(r.read())
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{out}/_audio.mp3", "-ac", "1", "-ar", "44100", "-b:a", "96k", f"{out}/audio.mp3"], check=True)
os.replace(f"{out}/_timing.json", f"{out}/timing.json"); os.remove(f"{out}/_audio.mp3"); print("FETCHED", os.path.getsize(f"{out}/audio.mp3"))

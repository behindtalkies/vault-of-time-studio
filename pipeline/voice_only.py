"""Voice only: reads an approved script word for word and puts narration, captions and upload text in Drive.
No pictures are made here (videos are painted on the GPU server). Usage: voice_only.py CHANNEL SCRIPT WORKDIR"""
import concurrent.futures as cf
import json
import os
import re
import subprocess
import sys
import time

import channels
import drive
import lib

ch, script, work = sys.argv[1:4]
CH = channels.CHANNELS[ch]
os.makedirs(f"{work}/a", exist_ok=True)
a = json.load(open(script, encoding="utf-8"))
vid = os.environ.get(CH["voice_env"]) or CH["voice_default"]
secs = [("Opening", a["hook"])] + [(c["title"], c["text"]) for c in a["chapters"]]
units = []  # (chapter, text)
for si, (_, t) in enumerate(secs):
    cur = ""
    for p in [x.strip() for x in t.split("\n") if x.strip()]:
        if cur and len(cur) + len(p) > 420:
            units.append((si, cur)); cur = ""
        cur = (cur + "\n\n" + p).strip()
    if cur:
        units.append((si, cur))
print(len(units), "parts,", sum(len(u[1]) for u in units), "characters", flush=True)


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True, check=True).stdout)


def run(engine):
    def one(i):
        path = f"{work}/a/{engine}_{i:04d}.mp3"
        if not (os.path.exists(path) and os.path.getsize(path) > 1000):
            tmp = path + ".part"
            if engine == "abhi":
                lib.abhi_tts(units[i][1], vid, tmp)
            else:
                open(tmp, "wb").write(lib.tts(units[i][1], vid, language=CH["lang_code"])[0])
            os.replace(tmp, path)
        d = dur(path)
        n = len(units[i][1])
        if not n / 26 < d < n / 7:  # cut short or garbled
            os.remove(path)
            raise RuntimeError(f"part {i}: {d:.1f}s for {n} characters")
        return path
    def safe(i):
        try:
            return one(i)
        except RuntimeError as e:
            print("again:", e, flush=True)
            return one(i)
    with cf.ThreadPoolExecutor(4) as ex:
        return list(ex.map(safe, range(len(units))))


t0 = int(time.time()) - 5
engine = "abhi" if os.environ.get("ABHIBOTS_API_KEY") else "eleven"
try:
    files = run(engine)
except lib.HttpError as e:
    if engine != "abhi" or e.code not in (401, 402, 403, 429):
        raise
    print(f"AbhiBots failed ({e.code}); whole narration switched to ElevenLabs", flush=True)
    engine = "eleven"
    files = run(engine)
finally:
    if engine == "eleven":
        ids = lib.xi_history_ids_since(t0)
        print("deleted from ElevenLabs history:", lib.xi_delete_history(ids), "of", len(ids))

AF = "aresample=44100,aformat=sample_fmts=s16:channel_layouts=mono"
lst, t, starts, srt, timing = [], 0.0, {}, [], []
stamp = lambda s: f"{int(s // 3600):02d}:{int(s // 60) % 60:02d}:{int(s) % 60:02d},{int(s * 1000) % 1000:03d}"
for i, p in enumerate(files):
    si, text = units[i]
    last = i == len(files) - 1 or units[i + 1][0] != si
    gap = 1.5 if last else 0.45
    w = f"{work}/a/n{i:04d}.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af", f"{AF},apad=pad_dur={gap}", w], check=True)
    d = dur(w) - gap
    starts.setdefault(si, t)
    timing.append({"chapter": si, "start": round(t, 3), "end": round(t + d, 3), "text": text})
    sents = [s for s in re.split(r"(?<=[.!?])\s+", text) if s]
    pieces = []
    for s in sents:
        words, line = s.split(), ""
        for x in words:
            if len(line) + len(x) > 84:
                pieces.append(line); line = ""
            line = (line + " " + x).strip()
        if line:
            pieces.append(line)
    tot, pos = sum(len(x) + 2 for x in pieces), 0
    for x in pieces:
        s0 = t + d * pos / tot
        pos += len(x) + 2
        srt.append(f"{len(srt) + 1}\n{stamp(s0)} --> {stamp(t + d * pos / tot)}\n{x}\n")
    t += d + gap
    lst.append(f"file '{os.path.abspath(w)}'")
open(f"{work}/list.txt", "w").write("\n".join(lst))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{work}/list.txt", "-af",
                "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "libmp3lame", "-b:a", "160k",
                f"{work}/audio.mp3"], check=True)
print(f"narration {dur(f'{work}/audio.mp3') / 60:.1f} min with {engine}; captions end {t / 60:.1f} min")
open(f"{work}/captions.srt", "w").write("\n".join(srt))
json.dump(timing, open(f"{work}/timing.json", "w"), ensure_ascii=False, indent=1)
open(f"{work}/script.txt", "w").write("\n\n".join(f"[{n}]\n{x}" for n, x in secs))
clock = lambda s: f"{int(s // 3600)}:{int(s // 60) % 60:02d}:{int(s) % 60:02d}"
marks = "\n".join(f"{clock(starts[i] if i else 0)} {n}" for i, (n, _) in enumerate(secs))
open(f"{work}/upload.txt", "w").write(a.get("upload", "{TITLE}\n\n{CHAPTERS}").replace("{TITLE}", a["title"]).replace("{CHAPTERS}", marks))
print(marks)
d = drive.Drive()
tree = d.ensure_tree()
name = "VOICE READY - " + a["title"].replace("?", "")
f = d.folder(name, tree[ch])
for n, m in (("audio.mp3", "audio/mpeg"), ("captions.srt", "text/plain"), ("script.txt", "text/plain"),
             ("upload.txt", "text/plain"), ("timing.json", "application/json")):
    d.upload(f"{work}/{n}", f, n, m)
print("DELIVERED:", name)

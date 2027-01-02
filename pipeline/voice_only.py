"""Voice only: reads an approved script word for word and puts narration, captions and upload text in Drive.
No pictures are made here (videos are painted on the GPU server). Usage: voice_only.py CHANNEL SCRIPT WORKDIR"""
import concurrent.futures as cf
import json
import os
import re
import subprocess
import sys
import time
import urllib.request

import channels
import drive
import lib

ch, script, work = sys.argv[1:4]
CH = channels.CHANNELS[ch]
os.makedirs(f"{work}/a", exist_ok=True)
a = json.load(open(script, encoding="utf-8"))
vid = a.get("voice_id") or os.environ.get(CH["voice_env"]) or CH.get("voice_default")
if a.get("voice_name"):  # a script may name its narrator: find the id in the ElevenLabs library (read only)
    import urllib.parse
    _v = lib.http("GET", f"{lib.XI}/shared-voices?" + urllib.parse.urlencode({"search": a["voice_name"].split(" - ")[0], "language": "hi", "page_size": 50}),
                  {"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}).get("voices", [])
    print("library voices:", [(v["name"], v["voice_id"]) for v in _v][:20], flush=True)
    vid = next((v["voice_id"] for v in _v if v["name"].strip().lower() == a["voice_name"].lower()), vid)
print("voice id:", vid, flush=True)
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
SAY = {k: str(v).lower() for k, v in (a.get("say") or {}).items()}  # names respelled for the voice only; captions keep the real spelling


SETTAG = ""  # a script may ask for a more expressive read: "voice_stability" (lower = more varied), "voice_style" (higher = more acted)
if a.get("voice_stability") is not None or a.get("voice_style") is not None:
    os.environ["ABHI_STABILITY"] = str(a.get("voice_stability", 0.5)); os.environ["ABHI_STYLE"] = str(a.get("voice_style", 0.15))
    SETTAG = f' |{os.environ["ABHI_STABILITY"]}|{os.environ["ABHI_STYLE"]}|{a.get("voice_take", 1)}'


def spoken(t):
    for k in sorted(SAY, key=len, reverse=True):
        t = re.sub(r"(?<![A-Za-z])" + re.escape(k) + r"(?![A-Za-z])", SAY[k], t)
    return t


import hashlib
print(len(units), "parts,", sum(len(u[1]) for u in units), "characters", flush=True)


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True, check=True).stdout)


# An earlier reading of the same script in Drive: lines that did not change are cut from it, not bought again.
name = "VOICE READY - " + a["title"].replace("?", "")
old = {}
D = drive.Drive()
folder = D.folder(name, D.ensure_tree()[ch])


def fetch(n, to):
    fid = D.find(n, folder, folder=False)
    if not fid:
        return False
    req = urllib.request.Request(f"https://www.googleapis.com/drive/v3/files/{fid}?alt=media",
                                 headers={"Authorization": f"Bearer {D.token()}"})
    with urllib.request.urlopen(req, timeout=600) as r, open(to, "wb") as f:
        f.write(r.read())
    return True


if os.environ.get("REUSE", "yes") == "yes" and fetch("timing.json", f"{work}/old.json") and fetch("audio.mp3", f"{work}/old.mp3"):
    j = json.load(open(f"{work}/old.json"))
    rows = j["parts"] if isinstance(j, dict) else j
    tempo_old = j.get("tempo", 1) if isinstance(j, dict) else 1
    if tempo_old == 1:
        old = {r["text"]: r for r in rows}
hit = sum(len(u[1]) for u in units if u[1] in old and old[u[1]].get("spoken", u[1]) == spoken(u[1]) + SETTAG)
print(f"already recorded: {hit} characters; to record now: {sum(len(u[1]) for u in units) - hit}", flush=True)
if os.environ.get("DRY") == "yes":
    sys.exit(0)


def run(engine):
    def one(i):
        sp = spoken(units[i][1])
        if units[i][1] in old and old[units[i][1]].get("spoken", units[i][1]) == sp + SETTAG:
            r, path = old[units[i][1]], f"{work}/a/old_{i:04d}.wav"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(r["start"]), "-to", str(r["end"] + 0.12), "-i",
                            f"{work}/old.mp3", "-ar", "44100", "-ac", "1", path], check=True)
            return path
        path = f"{work}/a/{engine}_{i:04d}_{hashlib.md5((sp + SETTAG).encode()).hexdigest()[:8]}.mp3"
        if not (os.path.exists(path) and os.path.getsize(path) > 1000):
            tmp = path + ".part"
            if engine == "abhi":
                snd = sp
                if a.get("voice_refresh") and sp == units[i][1]:  # unchanged text gets the stored take back: send it with invisible differences so a new take is made
                    snd = sp.replace("'", "\u2019").replace(", ", ",\u200b ", 1).replace(". ", ".\u200b ", 1)
                lib.abhi_tts(snd + ("\n\n" if SETTAG else ""), vid, tmp)  # the service returns an earlier take for identical text, whatever the settings
            else:
                open(tmp, "wb").write(lib.tts(sp, vid, language=CH["lang_code"])[0])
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

TEMPO = float(a.get("voice_tempo", 1))  # below 1 = calmer, same voice and pitch
AF = f"aresample=44100,atempo={TEMPO},aformat=sample_fmts=s16:channel_layouts=mono"
if any("/eleven_" in x or "/abhi_" in x for x in files):  # new lines at the same loudness as the finished narration
    for k, x in enumerate(files):
        if "/old_" not in x:
            y = x + ".lev.wav"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", x, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "44100", "-ac", "1", y], check=True)
            files[k] = y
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
    timing.append({"chapter": si, "start": round(t, 3), "end": round(t + d, 3), "text": text, "spoken": spoken(text) + SETTAG})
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
json.dump({"tempo": TEMPO, "parts": timing}, open(f"{work}/timing.json", "w"), ensure_ascii=False, indent=1)
open(f"{work}/script.txt", "w").write("\n\n".join(f"[{n}]\n{x}" for n, x in secs))
clock = lambda s: f"{int(s // 3600)}:{int(s // 60) % 60:02d}:{int(s) % 60:02d}"
marks = "\n".join(f"{clock(starts[i] if i else 0)} {n}" for i, (n, _) in enumerate(secs))
open(f"{work}/upload.txt", "w").write(a.get("upload", "{TITLE}\n\n{CHAPTERS}").replace("{TITLE}", a["title"]).replace("{CHAPTERS}", marks))
print(marks)
for n, m in (("audio.mp3", "audio/mpeg"), ("captions.srt", "text/plain"), ("script.txt", "text/plain"),
             ("upload.txt", "text/plain"), ("timing.json", "application/json")):
    D.upload(f"{work}/{n}", folder, n, m)
print("DELIVERED:", name)

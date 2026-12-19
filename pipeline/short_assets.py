"""Assets for one Short: voice (one file per sentence, so timings are exact), real pictures from Wikimedia Commons,
optional Kling clips made from those pictures, and a music bed. Everything lands in ./out for a short-lived download."""
import json
import os
import re
import subprocess
import time
import urllib.parse

import cv2
import numpy as np

import lib
from lib import log

spec = json.loads(os.environ["SHORT_SPEC"])
os.makedirs("out", exist_ok=True)
UA = {"User-Agent": "VideoPipeline/1.0 (documentary research; hi@behindtalkies.com)"}


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout.strip())


# ---- voice
sents = [s.strip() for s in re.split(r"(?<=[.?!।])\s+", spec.get("text", "").strip()) if s.strip()]
t, align, parts = 0.0, [], []
for i, s in enumerate(sents):
    p = f"out/s{i:02d}.mp3"
    lib.abhi_tts(s, spec["voice"], p, model=spec.get("voice_model"))
    w = f"out/s{i:02d}.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af",
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse", "-ar", "44100", "-ac", "1", w], check=True)
    d = dur(w)
    align.append({"text": s, "start": round(t, 3), "end": round(t + d, 3)})
    t += d + float(spec.get("gap", 0.13))
    parts.append(w)
    os.remove(p)
if sents:
    lst = "".join(f"file '{os.path.basename(w)}'\nfile 'gap.wav'\n" for w in parts)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t",
                    str(spec.get("gap", 0.13)), "out/gap.wav"], check=True)
    open("out/list.txt", "w").write(lst)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "out/list.txt", "-c:a",
                    "libmp3lame", "-b:a", "192k", "out/voice.mp3"], check=True)
    for w in parts + ["out/gap.wav", "out/list.txt"]:
        os.remove(w)
    json.dump(align, open("out/align.json", "w"), ensure_ascii=False, indent=1)
    log(f"voice ok: {len(sents)} sentences, {t:.1f}s")


# ---- pictures
def commons(q):
    params = {"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|size|extmetadata",
              "iiurlwidth": 1920}
    if q.startswith("File:"):
        params["titles"] = q
    else:
        params.update(generator="search", gsrnamespace=6, gsrsearch=q + " filetype:bitmap", gsrlimit=6)
    for attempt in range(4):
        try:
            r = lib.http("GET", "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params), UA, timeout=60)
            pages = sorted((r.get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
            for p in pages:
                ii = (p.get("imageinfo") or [{}])[0]
                lic = (ii.get("extmetadata") or {}).get("LicenseShortName", {}).get("value", "")
                if ii.get("width", 0) >= 1000 and re.search(r"public domain|cc0|cc by|pd", lic, re.I):
                    return p["title"], lic, lib.http("GET", ii.get("thumburl") or ii["url"], UA, raw=True, timeout=120)
            if pages or attempt == 3:
                return None
            time.sleep(6)
        except Exception as e:  # noqa: BLE001
            log("commons retry:", str(e)[:100])
            time.sleep(8 * (attempt + 1))
    return None


credits = {}
for name, q in spec.get("images", {}).items():
    got = commons(q)
    if not got:
        log("no picture for", name, "|", q)
        continue
    title, lic, data = got
    open(f"out/{name}.src", "wb").write(data)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"out/{name}.src", "-q:v", "2", f"out/{name}.jpg"], check=True)
    os.remove(f"out/{name}.src")
    credits[name] = f"{title} ({lic})"
    log("picture", name, "<-", title[:70], "|", lic)
    time.sleep(2)
json.dump(credits, open("out/credits.json", "w"), ensure_ascii=False, indent=1)

# ---- Kling clips from those pictures (9:16)
jobs = []
for k in spec.get("kling", []):
    src = f"out/{k['image']}.jpg"
    if not os.path.exists(src):
        continue
    im = cv2.imread(src)
    h, w = im.shape[:2]
    cw = min(w, int(h * 9 / 16))
    ch = min(h, int(cw * 16 / 9))
    x0 = int(min(max(k.get("cx", 0.5) * w - cw / 2, 0), w - cw))
    y0 = int(min(max(k.get("cy", 0.5) * h - ch / 2, 0), h - ch))
    crop = cv2.resize(im[y0:y0 + ch, x0:x0 + cw], (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
    ok, buf = cv2.imencode(".jpg", crop, [cv2.IMWRITE_JPEG_QUALITY, 93])
    for model in ("kling-4.5-preview", "kling-4.0"):
        try:
            jobs.append((k["name"], lib.kling_start(buf.tobytes(), k["prompt"], model, duration="5")))
            log("kling started", k["name"], model)
            break
        except Exception as e:  # noqa: BLE001
            log("kling start failed", model, str(e)[:150])
for name, tid in jobs:
    try:
        lib.download(lib.kling_wait(tid), f"out/{name}.mp4")
        log("kling clip ok", name)
    except Exception as e:  # noqa: BLE001
        log("kling clip failed", name, str(e)[:150])

# ---- music
if spec.get("music"):
    for i in range(3):
        try:
            open("out/music.mp3", "wb").write(lib.lyria_music(spec["music"] + " Instrumental only, no vocals. About 70 seconds."))
            log("music ok")
            break
        except Exception as e:  # noqa: BLE001
            log("music try failed:", str(e)[:150])

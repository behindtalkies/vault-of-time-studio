"""One finished Short (1080x1920) from a spec: voice, drawn or photoreal pictures, optional Kling opening, big captions,
music, sound effects. Delivered to the channel's Drive folder as 'SHORT - date - title'."""
import concurrent.futures as cf
import datetime
import json
import os
import re
import subprocess
import time
import wave

import cv2
import numpy as np

import drive
import lib
from channels import CHANNELS
from lib import log
from render import text_rgba

spec = json.loads(os.environ["SHORT_SPEC"])
CH = CHANNELS[spec["channel"]]
W, H, FPS = 1080, 1920, 30
os.makedirs("sw", exist_ok=True)
os.environ.setdefault("USAGE_FILE", os.path.abspath("sw/usage.jsonl"))
HI = spec.get("lang", "hi") == "hi"
FONT = "Noto Sans Devanagari Bold" if HI else "Inter ExtraBold"
GOLD = "#FFCD32"
SENT = spec["sentences"]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout.strip())


def ease(x):
    return x * x * (3 - 2 * x)


# ------------------------------------------------------------ voice
t, parts, GAP = 0.0, [], float(spec.get("gap", 0.12))
for i, s in enumerate(SENT):
    p, w = f"sw/s{i:02d}.mp3", f"sw/s{i:02d}.wav"
    lib.abhi_tts(s["t"], spec["voice"], p, model=spec.get("voice_model"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af",
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse", "-ar", "44100", "-ac", "1", w], check=True)
    d = dur(w)
    s["start"], s["end"] = t, t + d
    t += d + GAP
    parts.append(w)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", str(GAP),
                "sw/gap.wav"], check=True)
open("sw/list.txt", "w").write("".join(f"file '{os.path.basename(w)}'\nfile 'gap.wav'\n" for w in parts))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "sw/list.txt", "sw/voice.wav"], check=True)
END = SENT[-1]["end"] + 0.3
log(f"voice: {len(SENT)} sentences, {END:.1f}s")

# ------------------------------------------------------------ pictures
STYLE = spec.get("style") or CH["image_style"]
sheet = None
if spec.get("cast"):
    try:
        raw = lib.gemini_image(f"Character reference sheet, one original fictional character on a plain light background, "
                               f"head-and-shoulders on the left and full body on the right. {spec['cast']}. {STYLE}", "16:9")
        open("sw/cast.src", "wb").write(raw)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "sw/cast.src", "-vf", "scale=1024:-2", "-q:v", "3", "sw/cast.jpg"], check=True)
        sheet = open("sw/cast.jpg", "rb").read()
    except Exception as e:  # noqa: BLE001
        log("character sheet failed:", str(e)[:150])
SHOTS = []
for si, s in enumerate(SENT):
    n = len(s["shots"])
    for k, sh in enumerate(s["shots"]):
        a = s["start"] + (s["end"] - s["start"]) * k / n
        b = s["start"] + (s["end"] - s["start"]) * (k + 1) / n if k < n - 1 else (SENT[si + 1]["start"] if si + 1 < len(SENT) else END)
        SHOTS.append({"a": a if (si or k) else 0.0, "b": b, "p": sh["p"], "big": sh.get("big"), "cast": sh.get("cast"),
                      "si": si, "title": bool(s.get("title"))})


def make(i):
    sh = SHOTS[i]
    prompt = (f"Vertical 9:16 picture. {sh['p']}. {STYLE}. One single full-frame scene, main subject in the upper two "
              "thirds, no words, letters, numbers or labels anywhere, no panel borders. Well lit.")
    for attempt in range(3):
        try:
            if sh.get("cast") and sheet:
                raw = lib.gemini_image(prompt + f" The reference image shows the recurring character ({spec['cast'][:200]}): "
                                       "draw him exactly the same, in a new pose for this scene. Not a reference sheet.",
                                       "9:16", ref_images=[sheet])
            else:
                raw = lib.gemini_image(prompt, "9:16")
            im = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)
            h, w = im.shape[:2]
            k = max(W / w, H / h)
            im = cv2.resize(im, (int(w * k + .5), int(h * k + .5)), interpolation=cv2.INTER_LANCZOS4)
            y0, x0 = (im.shape[0] - H) // 2, (im.shape[1] - W) // 2
            cv2.imwrite(f"sw/i{i:02d}.jpg", im[y0:y0 + H, x0:x0 + W], [cv2.IMWRITE_JPEG_QUALITY, 94])
            return True
        except Exception as e:  # noqa: BLE001
            log(f"picture {i} attempt {attempt + 1} failed:", str(e)[:120])
            time.sleep(4)
    return False


with cf.ThreadPoolExecutor(4) as ex:
    ok = list(ex.map(make, range(len(SHOTS))))
log(f"pictures: {sum(ok)} of {len(SHOTS)} made")
if sum(ok) < len(SHOTS) * 0.8:
    raise SystemExit("too many pictures failed")
IMG = {}
for i in range(len(SHOTS)):
    j = i
    while not os.path.exists(f"sw/i{j:02d}.jpg"):
        j = j - 1 if j > 0 else next(x for x in range(len(SHOTS)) if os.path.exists(f"sw/i{x:02d}.jpg"))
    IMG[i] = cv2.imread(f"sw/i{j:02d}.jpg")

# ------------------------------------------------------------ Kling opening
KFR = []
if spec.get("kling_first"):
    try:
        ok_, buf = cv2.imencode(".jpg", IMG[0], [cv2.IMWRITE_JPEG_QUALITY, 93])
        tid = None
        for model in ("kling-4.5-preview", "kling-4.0"):
            try:
                tid = lib.kling_start(buf.tobytes(), spec["kling_first"], model, duration="5")
                break
            except Exception as e:  # noqa: BLE001
                log("kling start failed", model, str(e)[:120])
        if tid:
            lib.download(lib.kling_wait(tid), "sw/k0.mp4")
            cap = cv2.VideoCapture("sw/k0.mp4")
            while True:
                r, f = cap.read()
                if not r:
                    break
                KFR.append(cv2.resize(f, (W, H)) if f.shape[:2] != (H, W) else f)
            log("kling opening ok,", len(KFR), "frames")
    except Exception as e:  # noqa: BLE001
        log("kling opening failed (still picture used):", str(e)[:150])


# ------------------------------------------------------------ words on screen
def esc(x):
    return x.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


KEYS = [k.lower() for k in spec.get("keywords", [])]


def gold(w):
    b = w.strip(".,?!:।—-").lower()
    return any(c.isdigit() for c in w) or "₹" in w or b in KEYS


def chunks():
    out = []
    for s in SENT:
        if s.get("title"):
            continue
        words, groups, cur = s["t"].split(), [], []
        for w in words:
            cur.append(w)
            if len(cur) == 3 or w[-1] in ",.:?!।" or sum(len(x) for x in cur) > 14:
                groups.append(cur)
                cur = []
        if cur:
            groups.append(cur)
        tot, tt = sum(len(w) + 1.5 for w in words), s["start"]
        for g in groups:
            d = sum(len(w) + 1.5 for w in g) / tot * (s["end"] - s["start"])
            out.append([tt, tt + d, g])
            tt += d
    for i in range(len(out) - 1):
        if out[i + 1][0] - out[i][1] < 0.3:
            out[i][1] = out[i + 1][0]
    return out


def shadowed(a):
    return a, cv2.GaussianBlur(a[:, :, 3], (0, 0), 9)


CHK = chunks()
CAP = {}


def cap_img(i):
    if i not in CAP:
        mk = " ".join(f'<span foreground="{GOLD}">{esc(w)}</span>' if gold(w) else esc(w) for w in CHK[i][2])
        mk = mk if HI else mk.upper().replace("FOREGROUND", "foreground").replace("SPAN", "span")
        size = 92 if HI else 100
        while True:  # a long word cannot wrap, so shrink until the caption fits inside the frame
            img = text_rgba(mk, FONT, size, max_w=960, outline=9, align="center", markup=True)
            if img.shape[1] <= 1000 or size <= 56:
                break
            size -= 6
        CAP[i] = shadowed(img)
    return CAP[i]


tl = spec.get("title_lines") or ["", ""]
TITLE = shadowed(text_rgba(f'{esc(tl[0])}\n<span foreground="{GOLD}">{esc(tl[1])}</span>', FONT, int(spec.get("title_size", 132)),
                           max_w=1030, outline=12, align="center", markup=True, spacing=-6))
BIG = {}


def big_img(x):
    if x not in BIG:
        BIG[x] = shadowed(text_rgba(f'<span foreground="{GOLD}">{esc(x)}</span>', FONT, 210 if len(x) <= 5 else 150,
                                    max_w=1040, outline=14, align="center", markup=True))
    return BIG[x]


def put(frame, pair, cx, cy, scale=1.0, alpha=1.0):
    a, sh = pair
    if scale != 1.0:
        a = cv2.resize(a, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)
        sh = cv2.resize(sh, None, fx=scale, fy=scale)
    h, w = a.shape[:2]
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    xs, ys, xe, ye = max(0, -x0), max(0, -y0), min(w, W - x0), min(h, H - y0)
    if xe <= xs or ye <= ys:
        return
    reg = frame[y0 + ys:y0 + ye, x0 + xs:x0 + xe].astype(np.float32)
    reg *= 1 - (sh[ys:ye, xs:xe].astype(np.float32) / 255 * 0.55 * alpha)[..., None]
    src = a[ys:ye, xs:xe].astype(np.float32)
    reg = src[:, :, :3] * alpha + reg * (1 - src[:, :, 3:4] / 255 * alpha)     # cairo text is premultiplied
    frame[y0 + ys:y0 + ye, x0 + xs:x0 + xe] = np.clip(reg, 0, 255).astype(np.uint8)


GRAD = (1 - 0.34 * np.sin(np.pi * np.linspace(0, 1, 600)))[:, None, None].astype(np.float32)
MOVES = [(1.02, 1.16, 0, -30), (1.18, 1.04, 0, 20), (1.06, 1.18, 25, -20), (1.16, 1.03, -25, 0)]


def frame_at(T):
    k = next((i for i, s in enumerate(SHOTS) if s["a"] <= T < s["b"]), len(SHOTS) - 1)
    sh = SHOTS[k]
    tt = T - sh["a"]
    u = min(1.0, max(0.0, tt / max(0.01, sh["b"] - sh["a"])))
    if k == 0 and KFR:
        f = KFR[min(len(KFR) - 1, int(tt * 1.4 * 24))].copy()
    elif k == len(SHOTS) - 1 and KFR and sh["title"]:
        f = KFR[min(len(KFR) - 1, int((1.6 + tt * 1.4) * 24))].copy()
    else:
        z0, z1, dx, dy = MOVES[k % len(MOVES)]
        z = z0 + (z1 - z0) * ease(u)
        M = np.float32([[z, 0, W / 2 * (1 - z) + dx * ease(u)], [0, z, H * 0.42 * (1 - z) + dy * ease(u)]])
        f = cv2.warpAffine(IMG[k], M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    p = max(0.0, 1 - tt / 0.12)
    if p > 0 and k > 0:
        f = cv2.warpAffine(f, cv2.getRotationMatrix2D((W / 2, H / 2), 0, 1 + 0.07 * p * p), (W, H), borderMode=cv2.BORDER_REFLECT)
    f[1040:1640] = (f[1040:1640].astype(np.float32) * GRAD).astype(np.uint8)
    if sh.get("big") and tt >= 0.25:
        q = min(1.0, (tt - 0.25) / 0.14)
        put(f, big_img(sh["big"]), W / 2, 620, scale=1.35 - 0.35 * ease(q), alpha=q)
    if sh["title"]:
        q = 1.0 if k == 0 else min(1.0, tt / 0.14)
        put(f, TITLE, W / 2, 1270, scale=1.0 if k == 0 else 1.18 - 0.18 * ease(q), alpha=q)
    else:
        for i, (cs, ce, g) in enumerate(CHK):
            if cs <= T < ce:
                q = min(1.0, (T - cs) / 0.09)
                put(f, cap_img(i), W / 2, 1340, scale=0.86 + 0.14 * ease(q), alpha=0.4 + 0.6 * q)
                break
    return f


n = int(END * FPS)
enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "sw/v.mp4"],
                       stdin=subprocess.PIPE)
for i in range(n):
    enc.stdin.write(frame_at(i / FPS).tobytes())
enc.stdin.close()
assert enc.wait() == 0
cv2.imwrite("sw/thumbnail.jpg", frame_at(0.3), [cv2.IMWRITE_JPEG_QUALITY, 93])
picks = [frame_at(x) for x in np.linspace(0.3, END - 0.4, 10)]
cv2.imwrite("sw/pictures.jpg", np.vstack([np.hstack([cv2.resize(p, (270, 480)) for p in picks[:5]]),
                                           np.hstack([cv2.resize(p, (270, 480)) for p in picks[5:]])]), [cv2.IMWRITE_JPEG_QUALITY, 85])

# ------------------------------------------------------------ sound
sr = 44100
buf = np.zeros(int((END + 1) * sr), np.float32)
rng = np.random.default_rng(3)
nn = int(0.32 * sr)
x = rng.standard_normal(nn).astype(np.float32)
kk = np.linspace(60, 8, nn)
y = np.zeros(nn, np.float32)
acc = 0.0
for i in range(nn):
    acc += (x[i] - acc) / kk[i]
    y[i] = acc
whoosh = y / np.abs(y).max() * np.sin(np.linspace(0, np.pi, nn)) ** 2
tt_ = np.arange(int(0.35 * sr)) / sr
thump = (np.sin(2 * np.pi * (70 - 40 * tt_ / 0.35) * tt_) * np.exp(-tt_ * 11)).astype(np.float32)
buf[:len(thump)] += thump * 0.45
for s in SHOTS[1:]:
    i = int(max(0, s["a"] - 0.16) * sr)
    buf[i:i + nn] += whoosh * 0.20
    if s.get("big"):
        j = int((s["a"] + 0.25) * sr)
        buf[j:j + len(thump)] += thump * 0.5
wf = wave.open("sw/sfx.wav", "wb")
wf.setnchannels(1)
wf.setsampwidth(2)
wf.setframerate(sr)
wf.writeframes((np.clip(buf, -1, 1) * 32767).astype(np.int16).tobytes())
wf.close()
music = False
for i in range(3):
    try:
        open("sw/music.mp3", "wb").write(lib.lyria_music(spec["music"] + " Instrumental only, no vocals. About 70 seconds."))
        music = True
        break
    except Exception as e:  # noqa: BLE001
        log("music try failed:", str(e)[:150])
if not music:
    raise SystemExit("no music")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "sw/v.mp4", "-i", "sw/voice.wav", "-ss", "3", "-i", "sw/music.mp3",
                "-i", "sw/sfx.wav", "-filter_complex",
                "[1:a]highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=120,volume=1.9[v];"
                "[2:a]volume=0.17,afade=t=in:d=0.3[m];[3:a]volume=0.8[s];"
                "[v][m][s]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.9,loudnorm=I=-14:TP=-1.2:LRA=9,apad[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{END:.2f}",
                "-movflags", "+faststart", "sw/video.mp4"], check=True)
log(f"short rendered: {END:.1f}s, {os.path.getsize('sw/video.mp4') // 1_000_000} MB")

# ------------------------------------------------------------ a second pair of eyes and ears
try:
    v = lib.gemini_vision("These are 10 frames of a vertical YouTube Short" + (" in Hindi" if HI else "") + ". Check: are the big "
                          "captions fully visible and readable (not cut off at the edges)? Does any picture contain garbled "
                          "or wrong written text, deformed people, or a real person's likeness? Is the look consistent? "
                          'Return JSON {"captions_ok": true/false, "problems": ["..."], "score": 1-10}',
                          [open("sw/pictures.jpg", "rb").read()])
    log("picture review:", json.dumps(v, ensure_ascii=False)[:400])
except Exception as e:  # noqa: BLE001
    log("picture review skipped:", str(e)[:120])
try:
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "sw/video.mp4", "-vn", "-ac", "1", "-ar", "24000", "-b:a", "48k",
                    "sw/chk.mp3"], check=True)
    m = lib.gemini_listen("A YouTube Short: narration with background music and sound effects. Judge the MIX. Return JSON "
                          '{"voice_clear": true/false, "music_audible": true/false, "music_too_loud": true/false, '
                          '"effects_too_loud": true/false, "balance": 1-10, "notes": "one short sentence"}',
                          open("sw/chk.mp3", "rb").read())
    log("mix review:", json.dumps(m, ensure_ascii=False)[:300])
except Exception as e:  # noqa: BLE001
    log("mix review skipped:", str(e)[:120])

# ------------------------------------------------------------ deliver
up = spec.get("upload", {})
open("sw/upload.txt", "w").write(
    f"SHORT for {CH['name']}\n\nTITLE\n{up.get('title', '')}\n\nDESCRIPTION\n{up.get('description', '')}\n\n"
    f"HASHTAGS\n{up.get('hashtags', '')}\n\nRELATED VIDEO (set in Studio)\n{up.get('related', '')}\n\n"
    "AI USE: Yes (pictures are AI-generated)\nTHUMBNAIL: pick the first frame in the YouTube app, or use thumbnail.jpg\n\n"
    "SCRIPT\n" + "\n".join(s["t"] for s in SENT) + "\n\nSOURCES\n" + "\n".join(spec.get("sources", [])) + "\n")
d = drive.Drive()
parent = d.ensure_tree()[CH["drive_folder"]]
day = datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)
folder = d.folder(f"SHORT - {day:%Y-%m-%d} - {spec['folder']}", parent)
for nme, mime in (("video.mp4", "video/mp4"), ("thumbnail.jpg", "image/jpeg"), ("upload.txt", "text/plain"), ("pictures.jpg", "image/jpeg")):
    d.upload("sw/" + nme, folder, nme, mime)
log(f"delivered to Drive: {CH['drive_folder']} / SHORT - {day:%Y-%m-%d} - {spec['folder']}  (Gemini spend about Rs {lib.gemini_spent_inr():.0f})")

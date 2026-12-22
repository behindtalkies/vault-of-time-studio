"""Thumbnail, upload text, quality gate and delivery to Google Drive.

usage: python3 finish.py <channel> <work_dir>
       python3 finish.py <channel> <work_dir> --failed "<reason>"
"""
import datetime
import json
import os
import re
import subprocess
import sys

import cv2
import numpy as np

import drive
import lib
from channels import CHANNELS
from lib import log
from render import text_rgba, overlay, cover

CH_KEY, WORK = sys.argv[1], os.path.abspath(sys.argv[2])
CH = CHANNELS[CH_KEY]
import channels as _channels  # noqa: E402
CH = _channels.with_trial(CH)
lib.GEMINI_BUDGET_INR = max(lib.GEMINI_BUDGET_INR, float(CH.get("gemini_budget", 0)))


def P(*a):
    return os.path.join(WORK, *a)


def load(n):
    return json.load(open(P(n)))


def probe(path, entry):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", entry, "-show_entries", "stream=duration",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    vals = [float(x) for x in r.stdout.split() if x.replace(".", "", 1).isdigit()]
    return vals[0] if vals else 0.0


def _pill(img, text, font, x, y, size=46):
    """White rounded label with dark text, like '5000 साल पुरानी खोज'."""
    t = text_rgba(text, font, size, color=(0.08, 0.08, 0.08), max_w=900, outline=0, align="left")
    h, w = t.shape[:2]
    pad_x, pad_y = 30, 12
    x2, y2 = x + w + 2 * pad_x, y + h + 2 * pad_y
    r = (y2 - y) // 2
    for col, grow in (((25, 25, 25), 4), ((245, 245, 245), 0)):
        cv2.rectangle(img, (x + r, y - grow), (x2 - r, y2 + grow), col, -1, cv2.LINE_AA)
        cv2.circle(img, (x + r, y + r), r + grow, col, -1, cv2.LINE_AA)
        cv2.circle(img, (x2 - r, y + r), r + grow, col, -1, cv2.LINE_AA)
    overlay(img, t, x + pad_x, y + pad_y)


def thumbnail_discovery():
    """Hindi 'discovery' thumbnails in the style that is winning in this niche: the found object huge in an
    excavation, archaeologists at work, and 2-3 huge stacked Hindi lines (yellow + white) plus a white age label."""
    b = load("brief.json")
    rules = load("visual_rules.json").get("rules", []) if os.path.exists(P("visual_rules.json")) else []
    script = load("script.json") if os.path.exists(P("script.json")) else {}
    hook = (script.get("hook") or "")[:1500]
    d = lib.gemini(f"""Design a YouTube thumbnail for a Hindi documentary.
Title: {b['title']}
Topic: {b['topic']}
Opening of the script: {hook}
Visual facts that must be right: {rules}

Winning style in this niche (Indian archaeology / ancient history, Hindi):
- An excavation trench at golden hour, 3-5 archaeologists in hats with brushes, trowels and tools working in the background.
- The single most surprising real object or structure FROM THIS STORY shown HUGE and sharp in the foreground,
  half-buried in earth, with dust and texture, slightly glowing/highlighted. It must be exactly what the script is about.
- Earthy brown/orange tones, high contrast, photoreal, no text in the image.
Decide if this story fits that style (a find, excavation, site, ruin, artifact, structure). If not, choose "default".
Text: 2-3 SHORT lines stacked like "महाभारत / से पहले? / मिले 2 राजमुकुट": line1 = the shock or mystery word (1-2 words,
yellow), line2 = 1-2 words (white), line3 = optional 1-3 words (white); the last line may end with "?" or "!",
label = a short age/number label like "5000 साल पुरानी खोज". All Hindi, every claim true to the script.
Return JSON {{"style": "discovery" or "default", "object": "what the hero object is", "scene": "detailed English image prompt",
"line1": "...", "line2": "...", "line3": "", "label": "..."}}""", model=lib.FAST_MODEL, json_out=True, temperature=0.6)
    if not isinstance(d, dict) or d.get("style") != "discovery":
        return None
    font = "Noto Sans Devanagari Bold"
    layouts = ["left", "left", "top"]
    opts = []
    for i, lay in enumerate(layouts):
        place = ("Put the hero object large on the RIGHT two thirds; keep the LEFT 40% darker and simpler for text."
                 if lay == "left" else "Hero object large in the lower two thirds; keep the top 30% simpler for text.")
        try:
            data = lib.gemini_image(f"YouTube thumbnail background, no text, no letters: {d['scene']}. {place} "
                                    "Photoreal, golden hour, earthy tones, high contrast, crisp detail, vivid.", "16:9")
        except Exception as e:  # noqa: BLE001
            log("thumb image failed:", e)
            continue
        img = cover(cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR), 1280, 720)
        img = cv2.convertScaleAbs(img, alpha=1.1, beta=6)
        from xml.sax.saxutils import escape
        l2 = escape(d.get("line2", ""))
        l2 = re.sub(r"([?!])$", r"<span foreground='#FF3B30'>\1</span>", l2)
        if lay == "left":
            shade = np.linspace(0.5, 1.0, 680)[None, :, None]
            img[:, :680] = (img[:, :680] * shade).astype(np.uint8)
            def fit(layer, w):
                if layer.shape[1] > w:
                    f = w / layer.shape[1]
                    layer = cv2.resize(layer, (w, int(layer.shape[0] * f)), interpolation=cv2.INTER_AREA)
                return layer
            # 2-3 short lines stacked, each as big as fits the left side (like the winning thumbnails)
            lines = [d.get("line1", ""), d.get("line2", ""), d.get("line3", "")]
            lines = [x for x in lines if x and x.strip()]
            layers = []
            for k, ln in enumerate(lines):
                ln_m = re.sub(r"([?!])$", r"<span foreground='#FF3B30'>\1</span>", escape(ln))
                lay_ = text_rgba(ln_m, font, 180, color=(1, 0.82, 0.1) if k == 0 else (1, 1, 1), max_w=4000,
                                 outline=11, align="left", markup=True)
                layers.append(fit(lay_, 610))
            avail = 720 - 130 - 30
            total = sum(x.shape[0] - 14 for x in layers)
            if total > avail:
                f = avail / total
                layers = [cv2.resize(x, (int(x.shape[1] * f), int(x.shape[0] * f)), interpolation=cv2.INTER_AREA)
                          for x in layers]
            yy = 30
            for x in layers:
                overlay(img, x, 30, yy)
                yy += x.shape[0] - 14
            bottom = yy
            if d.get("label"):
                _pill(img, d["label"], font, 34, max(bottom + 16, 720 - 118))
        else:
            rest = " ".join(x for x in (d.get("line2", ""), d.get("line3", "")) if x)
            rest = re.sub(r"([?!])$", r"<span foreground='#FF3B30'>\1</span>", escape(rest))
            mk = (f"{escape(d.get('line1', ''))} <span foreground='#FFD21A'>{rest}</span>")
            t = text_rgba(mk, font, 112, color=(1, 1, 1), max_w=1220, outline=9, align="center", markup=True)
            overlay(img, t, (1280 - t.shape[1]) // 2, 18)
        path = P(f"thumb_{i + 1}.jpg")
        cv2.imwrite(path, img, [cv2.IMWRITE_JPEG_QUALITY, 92])
        opts.append(path)
    log("discovery thumbnail:", d.get("object"), "|", d.get("line1"), "|", d.get("line2"), "|", d.get("label"))
    return opts or None


def thumbnail_brief():
    """The team designs thumbnails by hand: give them a ready brief and one clean background picture."""
    b = load("brief.json")
    rules = load("visual_rules.json").get("rules", []) if os.path.exists(P("visual_rules.json")) else []
    hook = ((load("script.json") if os.path.exists(P("script.json")) else {}).get("hook") or "")[:1500]
    style = ("Winning Hindi style in this niche: the find/subject HUGE in the foreground (e.g. in an excavation trench "
             "with archaeologists at work), 2-3 short stacked Hindi lines (first yellow, rest white, red ?/!), "
             "white pill label like '5000 साल पुरानी खोज'." if CH_KEY == "dimeline" else CH["thumb_rules"])
    d = lib.gemini(f"""Write a thumbnail design brief for a human designer.
Channel: {CH['name']} ({CH['language']}). Title: {b['title']}. Topic: {b['topic']}
Opening of the script: {hook}
Visual facts that must be right: {rules}
Style to follow: {style}
Everything shown or written must be true to the script.
Give 6 different text options: shock/mystery, number-led, question, and short 2-3 word punches; each 2-5 words.
Return JSON {{"text_options": ["6 options of the thumbnail words, in {CH.get('thumb_lang', CH['language'])}"], "hero": "the one subject to show big",
"composition": "where things go", "scene": "English image prompt for a clean background with no text",
"avoid": "what would be historically wrong",
"chatgpt_prompts": ["3 complete, ready-to-paste prompts for ChatGPT image generation, each a DIFFERENT concept (different symbolic object or scene and different text option). Each prompt must describe: 1280x720 16:9 YouTube thumbnail; the background, lighting and colours in the style above; where the person/subject sits and what they do; the exact thumbnail text in quotes, its language, size, colours (which word is yellow) and position, with thick black outline; that the text must not cover faces; 'no watermark, no extra text, readable on a small phone screen'. For real people ask for a realistic likeness of the real person, never an actor or film still. Never copy another channel's thumbnail text. Facts shown must be true to the script."]}}""", model=lib.FAST_MODEL, json_out=True, temperature=0.6)
    if not isinstance(d, dict):
        d = {}
    lines = [f"THUMBNAIL BRIEF - {b['title']}", "",
             "Text options:"] + [f"  {i + 1}. {t}" for i, t in enumerate(d.get("text_options", []))] + [
             "", f"Show big: {d.get('hero', '')}", f"Layout: {d.get('composition', '')}",
             f"Style: {style}", f"Avoid: {d.get('avoid', '')}", "",
             "thumbnail_background.jpg = a clean picture with no text you can build on (or replace)."]
    gp = [x for x in (d.get("chatgpt_prompts") or []) if isinstance(x, str)][:3]
    if gp:
        lines += ["", "=" * 60, "CHATGPT PROMPTS (paste one into ChatGPT to generate the thumbnail)", "=" * 60]
        for i, x in enumerate(gp, 1):
            lines += ["", f"--- OPTION {i} ---", x.strip()]
        lines += ["", "If ChatGPT misspells the text or the ₹ symbol, ask it to fix only that part."]
    open(P("thumbnail_brief.txt"), "w").write("\n".join(lines) + "\n")
    json.dump(d.get("text_options", []), open(P("thumb_text.json"), "w"), ensure_ascii=False)
    try:
        data = lib.gemini_image(f"YouTube thumbnail background, no text, no letters: {d.get('scene') or b['thumbnail_scene']}. "
                                f"{CH['image_style']}, high contrast, vivid, room for big text", "16:9")
        img = cover(cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR), 1280, 720)
        cv2.imwrite(P("thumbnail_background.jpg"), img, [cv2.IMWRITE_JPEG_QUALITY, 92])
    except Exception as e:  # noqa: BLE001
        log("thumbnail background failed:", e)
    log("thumbnail brief written for the design team")


def thumbnail():
    if os.environ.get("THUMBNAILS", "brief") == "brief":
        if not os.path.exists(P("thumbnail_brief.txt")):
            thumbnail_brief()
        return
    if os.path.exists(P("thumbnail.jpg")):
        return
    if CH_KEY == "dimeline":
        try:
            opts = thumbnail_discovery()
        except Exception as e:  # noqa: BLE001
            log("discovery thumbnail failed, using the standard style:", e)
            opts = None
        if opts:
            return _pick_thumb(opts)
    b = load("brief.json")
    words_ = b.get("thumbnail_words") or []
    main_words = words_[0] if words_ else b["title"]
    yellow = words_[1] if len(words_) > 1 else ""
    font = "Noto Sans Devanagari Bold" if CH_KEY == "dimeline" else "Inter ExtraBold"
    variants = [
        b["thumbnail_scene"],
        b["thumbnail_scene"] + ", even more dramatic lighting, closer on the person's face",
        b["thumbnail_scene"] + ", wide epic composition, strong contrast between light and shadow",
    ]
    opts = []
    for i, v in enumerate(variants):
        try:
            data = lib.gemini_image(f"YouTube thumbnail background, no text: {v}. Leave the top third simpler for text. "
                                    f"{CH['image_style']}, high contrast, vivid", "16:9")
        except Exception as e:  # noqa: BLE001
            log("thumb image failed:", e)
            continue
        img = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
        img = cover(img, 1280, 720)
        img = cv2.convertScaleAbs(img, alpha=1.08, beta=4)
        # text: main words white, the chosen word yellow
        size = 92 if CH_KEY == "dimeline" else 104
        from xml.sax.saxutils import escape
        txt = main_words.upper() if CH_KEY == "vault" else main_words
        yw = (yellow.upper() if CH_KEY == "vault" else yellow).strip()
        if yw and yw in txt:
            a, _, c = txt.partition(yw)
            mk = f"{escape(a)}<span foreground='#FFD21A'>{escape(yw)}</span>{escape(c)}"
            layer = text_rgba(mk, font, size, color=(1, 1, 1), max_w=1180, outline=7, align="center", markup=True)
        else:
            layer = text_rgba(txt, font, size, color=(1, 1, 1), max_w=1180, outline=7, align="center")
        overlay(img, layer, (1280 - layer.shape[1]) // 2, 22)
        if yellow and yw not in txt:
            y2 = text_rgba(yellow.upper() if CH_KEY == "vault" else yellow, font, size, color=(1, 0.85, 0.1),
                           max_w=1180, outline=7, align="center")
            overlay(img, y2, (1280 - y2.shape[1]) // 2, 22 + layer.shape[0] - 18)
        path = P(f"thumb_{i + 1}.jpg")
        cv2.imwrite(path, img, [cv2.IMWRITE_JPEG_QUALITY, 92])
        opts.append(path)
    if not opts:
        raise RuntimeError("no thumbnail could be made")
    _pick_thumb(opts)


def _pick_thumb(opts):
    b = load("brief.json")
    best = 0
    if len(opts) > 1:
        try:
            res = lib.gemini_vision(
                f"These are {len(opts)} YouTube thumbnail options for '{b['title']}' ({CH['language']} audience). "
                "Pick the one most likely to get the highest click-through on a phone: instantly readable text, "
                "strong emotion, clear subject, no AI artifacts. Return JSON {\"best\": <1-based index>, \"why\": \"...\"}.",
                [open(o, "rb").read() for o in opts])
            best = max(0, min(len(opts) - 1, int(res.get("best", 1)) - 1))
            log("thumbnail pick:", res)
        except Exception as e:  # noqa: BLE001
            log("thumbnail scoring failed, using first:", e)
    os.replace(opts[best], P("thumbnail.jpg"))


def upload_text():
    b, s, r = load("brief.json"), load("script.json"), load("research.json")
    plan, timing = load("plan.json"), load("timing.json")
    tmap = {(t["s"], t["b"]): t for t in timing["beats"]}
    chapters = ["0:00 " + ("शुरुआत" if CH_KEY == "dimeline" else "Cold Open" if CH_KEY == "fullarc" else "शुरुआत" if CH_KEY == "kundli" else "Intro")]
    for si, sec in enumerate(plan["sections"]):
        if si == 0:
            continue
        t = int(tmap[(si, 0)]["start"])
        clean = re.sub(r"^\s*(chapter|part|अध्याय)\s*\d+\s*[:.\-–]\s*", "", sec["title"], flags=re.I).strip()
        name = f"Chapter {si}: {clean}" if CH_KEY == "fullarc" else clean
        chapters.append(f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d} {name}" if t >= 3600
                        else f"{t // 60}:{t % 60:02d} {name}")
    meta = lib.gemini(f"""Write YouTube upload text for the {CH['language']} documentary "{b['title']}" (angle: {b['angle']}).
Opening of the script: {s['hook'][:1200]}
{('Description style: ' + CH['description_rules']) if CH.get('description_rules') else ''}
Return JSON {{"description_intro": "{'one paragraph in that style' if CH.get('description_rules') else '2-3 gripping lines'} in {CH['language']} that makes people click play, no spoilers",
"tags": ["15 search tags mixing {CH['language']} and English"],
"pinned_comment": "one question in {CH['language']} that invites comments"{', "icon": "ONLY the full name of the person or brand this film is about, exactly as Americans search it (e.g. Pablo Escobar) - never an object, place or symbol"' if CH_KEY == 'fullarc' else ''}}}""", model=lib.FAST_MODEL, json_out=True)
    srcs = "\n".join(f"- {x['title'] or x['url']}" for x in r["sources"][:15])
    thumb_opts = json.load(open(P("thumb_text.json"))) if os.path.exists(P("thumb_text.json")) else []
    mins = max(1, round(timing.get("duration", 0) / 60))
    fix = lambda t: re.sub(r"in \d+ [Mm]inutes", f"in {mins} Minutes", t)  # noqa: E731
    b["title"] = fix(b["title"])
    b["title_alternatives"] = [fix(t) for t in b.get("title_alternatives", [])]
    series_line = ""
    if CH_KEY == "fullarc":
        icon = (b.get("topic") or "").strip()
        if not icon or len(icon.split()) > 5:  # topic is a full sentence, not a name: fall back to the model's answer
            icon = meta.get("icon") or icon
        series_line = f"The ENTIRE History of {icon} in {mins} Minutes.\n\n"
        b["title_alternatives"].append(f"The ENTIRE History of {icon} in {mins} Minutes")
    text = f"""BEFORE YOU UPLOAD (every video)
1. Watch the first 2 minutes and 3 random points. Anything wrong = do not upload, tell Sathya.
2. Altered or synthetic content: tick YES.
3. Use the finished thumbnail from the design team and the title below.
4. Schedule for this channel's slot, then rename this folder from READY to POSTED.

TITLE
{b['title']}

THUMBNAIL TEXT OPTIONS (pick one; full brief + 3 ready ChatGPT prompts in thumbnail_brief.txt)
""" + "\n".join(f"{i + 1}. {t}" for i, t in enumerate(thumb_opts)) + f"""

ALTERNATIVE TITLES
""" + "\n".join(b.get("title_alternatives", [])) + f"""

DESCRIPTION
{series_line}{meta.get('description_intro', '')}

""" + "\n".join(chapters) + f"""

{'स्रोत' if CH_KEY == 'dimeline' else 'Sources'}:
{srcs}

{'PLAYLIST' + chr(10) + 'The ENTIRE History' + chr(10) + chr(10) if CH_KEY == 'fullarc' else ''}TAGS
{', '.join(meta.get('tags', []))}

PINNED COMMENT
{meta.get('pinned_comment', '')}

""" + (("PHOTO CREDITS (paste into description)\n" + "\n".join("- " + c for c in sorted(set(json.load(open(P("photo_credits.json"))).values()))) + "\n\n") if os.path.exists(P("photo_credits.json")) and json.load(open(P("photo_credits.json"))) else "") + f"""UPLOAD SETTINGS
- Altered or synthetic content: YES (realistic AI reconstructions of historical scenes)
- Captions: upload captions.srt ({CH['language']})
- Language: {CH['language']}
"""
    open(P("upload.txt"), "w").write(text)
    with open(P("script.txt"), "w") as f:
        f.write(b["title"] + "\n\n" + s["hook"] + "\n\n")
        for c in s["chapters"]:
            f.write(c["title"] + "\n\n" + c["text"] + "\n\n")
        f.write("\nFact-check changes:\n" + "\n".join("- " + x for x in s.get("factcheck_changes", [])))
        f.write("\n\nSources:\n" + "\n".join(f"- {x['title']} {x['url']}" for x in r["sources"]))


def quality_gate():
    v = P("video.mp4")
    problems = []
    test = bool(os.environ.get("TEST_MINUTES"))
    if not os.path.exists(v) or os.path.getsize(v) < (2_000_000 if test else 50_000_000):
        problems.append("video missing or too small")
        return problems
    if not os.path.exists(P("music.mp3")):
        problems.append("no background music (music is required)")
    else:
        try:  # a listener checks one minute of the finished mix: is the voice clear, is the music there
            clip = P("mixcheck.mp3")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "40", "-t", "60", "-i", v, "-vn", "-ac", "1",
                            "-ar", "24000", "-b:a", "48k", clip], check=True)
            m = lib.gemini_listen(
                "One minute from a narrated documentary: a voice with background music. Judge the MIX. Return JSON "
                '{"voice_clear": true/false (every word easy to follow), "music_audible": true/false (music can be '
                'heard under the voice), "music_too_loud": true/false, "balance": 1-10, "notes": "one short sentence"}',
                open(clip, "rb").read())
            log(f"mix review: balance {m.get('balance')}/10, voice clear {m.get('voice_clear')}, music audible "
                f"{m.get('music_audible')}, too loud {m.get('music_too_loud')} - {str(m.get('notes', ''))[:140]}")
            json.dump(m, open(P("mix_review.json"), "w"))
        except Exception as e:  # noqa: BLE001
            log("mix review skipped:", str(e)[:120])
    vd, ad = probe(v, "v:0"), probe(v, "a:0")
    narr = load("timing.json")["duration"]
    if abs(vd - ad) > 2.0:
        problems.append(f"audio {ad:.0f}s and video {vd:.0f}s lengths differ")
    if vd < narr - 2:
        problems.append("video shorter than narration")
    floor = 0.75 * CH.get("minutes", 40)
    try:  # an approved script sets its own length
        _b = load("brief.json")
        if _b.get("approved_script"):
            floor = 0.75 * float(_b["minutes"])
    except Exception:  # noqa: BLE001
        pass
    if narr < floor * 60 and not test:
        problems.append(f"only {narr / 60:.1f} minutes long (target about {CH.get('minutes', 40)})")
    # a few seconds of a dark night scene is fine; a real black gap (missing picture) lasts 4s or more
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", v, "-vf", "fps=2,blackdetect=d=4:pic_th=0.97", "-an",
                        "-f", "null", "-"], capture_output=True, text=True)
    blacks = re.findall(r"black_start:([\d.]+)", r.stderr)
    if blacks:
        problems.append(f"{len(blacks)} black section(s) at " + ", ".join(f"{float(x):.0f}s" for x in blacks[:5]))
    return problems


def preview():
    """Small review copies (thumbnail + 12 frames) that are pushed to a git branch for checking."""
    os.makedirs(P("preview"), exist_ok=True)
    if os.path.exists(P("thumbnail.jpg")):
        img = cv2.imread(P("thumbnail.jpg"))
        cv2.imwrite(P("preview", "thumbnail.jpg"), img, [cv2.IMWRITE_JPEG_QUALITY, 85])
    v = P("video.mp4")
    if os.path.exists(v):
        dur = probe(v, "v:0")
        tiles = []
        for k in range(12):
            t = dur * (k + 0.5) / 12
            out = P("preview", f"f{k:02d}.jpg")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", v, "-frames:v", "1",
                            "-vf", "scale=640:-2", out], check=False)
            if os.path.exists(out):
                tiles.append(cv2.imread(out))
                os.remove(out)
        if tiles:
            rows = [np.hstack(tiles[i:i + 4]) for i in range(0, len(tiles) - len(tiles) % 4, 4)]
            cv2.imwrite(P("preview", "frames.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])
        # a 20-second sample from the opening
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-t", "20", "-vf", "scale=960:-2",
                        "-c:v", "libx264", "-crf", "28", "-c:a", "aac", "-b:a", "96k", P("preview", "opening.mp4")],
                       check=False)
    for n in ("upload.txt", "script.txt"):
        if os.path.exists(P(n)):
            open(P("preview", n), "w").write(open(P(n)).read())


NOT_READY = "_Not ready - ignore"
USD_INR = lib.USD_INR


def cost_report():
    """Writes cost.txt from the per-call usage log; returns the total in rupees."""
    path = os.environ.get("USAGE_FILE") or P("usage.jsonl")
    if not os.path.exists(path):
        return None
    tot = {}
    for line in open(path):
        try:
            x = json.loads(line)
        except ValueError:
            continue
        tot[x["kind"]] = tot.get(x["kind"], 0) + x["usd"]
    google = sum(v for k, v in tot.items() if k.startswith("gemini"))
    lines = ["Approximate cost of this video (list prices, 1 USD = Rs 92.4)", ""]
    for k, v in sorted(tot.items(), key=lambda kv: -kv[1]):
        lines.append(f"{k:15s} Rs {v * USD_INR:8.1f}")
    lines += ["", f"Google AI Studio (Gemini) total: Rs {google * USD_INR:.0f}",
              f"Everything above:              Rs {sum(tot.values()) * USD_INR:.0f}",
              "ElevenLabs voice uses plan credits and is not counted here."]
    open(P("cost.txt"), "w").write("\n".join(lines) + "\n")
    log("cost:", " | ".join(lines[2:]).replace("  ", " "))
    return google * USD_INR


def _status(d, day, result, title, notes=""):
    """One line in the Drive 'Pipeline Status' sheet so anyone can see on a phone what happened."""
    try:
        t = json.load(open(P("timing.json"))) if os.path.exists(P("timing.json")) else {}
        eng = t.get("engine") or ""
        if not eng and os.path.exists(os.environ.get("USAGE_FILE") or P("usage.jsonl")):
            eng = "gemini" if "gemini-tts" in open(os.environ.get("USAGE_FILE") or P("usage.jsonl")).read() else ""
        voice = {"abhibots": "ElevenLabs (AbhiBots)", "elevenlabs": "ElevenLabs (own key)",
                 "gemini": "Google voice (fallback - lower quality)"}.get(eng, eng or "-")
        music = "yes" if os.path.exists(P("music.mp3")) else "NO - narration only"
        mins = ""
        if os.path.exists(P("video.mp4")):
            import subprocess
            mins = f"{float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', P('video.mp4')], capture_output=True, text=True).stdout or 0) / 60:.1f}"
        cost = ""
        try:
            cost = f"{cost_report() or 0:.0f}"
        except Exception:  # noqa: BLE001
            pass
        warn = []
        if eng == "gemini":
            warn.append("voice fell back to Google - check AbhiBots/ElevenLabs credits")
        if music.startswith("NO"):
            warn.append("no background music - check ElevenLabs credits")
        now = datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)
        drive.status_log(d, {"Video date": f"{day:%Y-%m-%d}", "Channel": CH["name"], "Result": result,
                             "Title": title, "Minutes": mins, "Voice": voice, "Music": music, "Cost Rs": cost,
                             "Notes": "; ".join([x for x in [notes] + warn if x]),
                             "Finished (IST)": f"{now:%d %b %H:%M}"})
    except Exception as e:  # noqa: BLE001
        log("status sheet not updated:", e)


def deliver(failed_reason=None):
    """Only finished, checked full-length videos land in the channel folder, named 'READY - date - title'.
    Tests and failures go to the '_Not ready - ignore' subfolder so the team never sees them."""
    d = drive.Drive()
    tree = d.ensure_tree()
    parent = tree[CH["drive_folder"]]
    parked = d.folder(NOT_READY, parent)
    title = "untitled"
    if os.path.exists(P("brief.json")):
        title = load("brief.json")["title"]
    import unicodedata
    safe = "".join(c for c in title if unicodedata.category(c)[0] in "LMN" or c in " ._-")
    safe = re.sub(r"\s+", " ", safe)[:90].strip()
    day = datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30) - datetime.timedelta(hours=6)
    if os.environ.get("EP_DAY"):
        day = datetime.datetime.strptime(os.environ["EP_DAY"], "%Y-%m-%d")
    is_backup = bool(os.environ.get("BACKUP"))
    is_extra = "-extra-" in os.environ.get("EP_SLUG", "")
    base = safe if is_backup else (f"{day:%Y-%m-%d} (extra) - {safe}" if is_extra else f"{day:%Y-%m-%d} - {safe}")
    final = ("BACKUP - " if is_backup else "READY - ") + base
    is_test = bool(os.environ.get("TEST_MINUTES"))
    if failed_reason or is_test:
        name = ("TEST - " if is_test and not failed_reason else "FAILED - ") + base
        folder = d.folder(name, parked)
        if failed_reason:
            os.makedirs(os.path.dirname(P("FAILED.txt")) or ".", exist_ok=True)
            p = P("FAILED.txt")
            open(p, "w").write(f"This video could not be finished.\n\nReason: {failed_reason}\n\n"
                               "The pipeline resumes from the last finished step on the next run.\n")
            d.upload(p, folder, "reason.txt", "text/plain")
            with open(P("drive_failed_folders.txt"), "a") as f:
                f.write(folder + "\n")
            _status(d, day, "FAILED", title, failed_reason[:300])
            return
    else:
        old = d.find(final, parent)
        to_trash = []
        if os.environ.get("REDO_VOICE"):
            # the title may come out slightly different, so replace that day's (or the backup's) earlier folder by prefix
            pre = "BACKUP - " if is_backup else f"READY - {day:%Y-%m-%d} - "
            to_trash = [f for f in d.list_folders(parent) if f["name"].startswith(pre)]
        elif os.environ.get("REDO_MUSIC") or os.environ.get("FIX_PICTURES"):
            # only this very video's earlier folder(s), matched by title: other videos of the same day are never touched
            to_trash = [f for f in d.list_folders(parent)
                        if re.fullmatch(r"(READY|BACKUP) - .*" + re.escape(" - " + safe), f["name"])
                        or f["name"] == "BACKUP - " + safe]
        elif old:
            log("already delivered today, skipping duplicate upload")
            return
        # upload under a temporary name; only rename to READY once every file is in
        folder = d.folder("UPLOADING - " + base, parked)
    cost_report()
    files = [("thumbnail_brief.txt", "text/plain"), ("thumbnail_background.jpg", "image/jpeg"),
             ("cost.txt", "text/plain"), ("video.mp4", "video/mp4"), ("thumbnail.jpg", "image/jpeg"), ("narration.mp3", "audio/mpeg"),
             ("upload.txt", "text/plain"), ("script.txt", "text/plain"), ("captions.srt", "text/plain")]
    for n, mime in files:
        if os.path.exists(P(n)):
            log("uploading", n)
            d.upload(P(n), folder, {"narration.mp3": "audio.mp3"}.get(n, n), mime)
    if CH.get("art") == "2d" and not is_test:
        try:  # everything needed to re-voice this video in another language later, without paying for pictures again
            import zipfile
            with zipfile.ZipFile(P("dub_kit.zip"), "w", zipfile.ZIP_STORED) as z:
                for sub in ("images", "clips", "cast"):
                    for root, _, fs in os.walk(P(sub)):
                        for fn in fs:
                            z.write(os.path.join(root, fn), os.path.join(sub, fn))
                for fn in os.listdir(P()):
                    if fn.endswith(".json") or fn == "music.mp3":
                        z.write(P(fn), fn)
            log("uploading dub_kit.zip", os.path.getsize(P("dub_kit.zip")) // 1_000_000, "MB")
            d.upload(P("dub_kit.zip"), folder, "dub_kit.zip", "application/zip")
        except Exception as e:  # noqa: BLE001
            log("dub kit not saved:", str(e)[:150])
    for i in (1, 2, 3):
        if os.path.exists(P(f"thumb_{i}.jpg")):
            d.upload(P(f"thumb_{i}.jpg"), folder, f"thumbnail_option_{i}.jpg", "image/jpeg")
    if os.path.exists(P("topic_pick.json")):
        d.upload(P("topic_pick.json"), folder, "why_this_topic.json", "application/json")
    if is_test:
        try:  # one sheet with every picture of the test, so the look can be judged at a glance
            import glob
            pics = sorted(glob.glob(P("cast", "*.jpg"))) + sorted(glob.glob(P("images", "*.jpg")))[:40]
            if pics:
                tiles = []
                for f in pics:
                    im = cv2.imread(f)
                    if im is not None:
                        tiles.append(cv2.resize(im, (384, 216), interpolation=cv2.INTER_AREA))
                cols = 5
                while len(tiles) % cols:
                    tiles.append(np.zeros((216, 384, 3), np.uint8))
                sheet = np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)])
                cv2.imwrite(P("pictures.jpg"), sheet, [cv2.IMWRITE_JPEG_QUALITY, 82])
                d.upload(P("pictures.jpg"), folder, "pictures.jpg", "image/jpeg")
        except Exception as e:  # noqa: BLE001
            log("picture sheet skipped:", str(e)[:120])
        log("test delivered to Drive:", NOT_READY, "/", "TEST - " + base)
        return
    d.rename(folder, final)
    for f in to_trash:
        if f["id"] != folder:
            d._req("PATCH", f"https://www.googleapis.com/drive/v3/files/{f['id']}", {"trashed": True})
            log("replaced the earlier version:", f["name"])
    d.move(folder, parent, parked)
    # earlier failure notes for this same video are no longer needed
    if os.path.exists(P("drive_failed_folders.txt")):
        for fid in set(open(P("drive_failed_folders.txt")).read().split()):
            try:
                d._req("PATCH", f"https://www.googleapis.com/drive/v3/files/{fid}", {"trashed": True})
            except Exception as e:  # noqa: BLE001
                log("could not clear old failure folder:", e)
    log("delivered to Drive:", final)
    _status(d, day, "BACKUP ready" if is_backup else ("READY (replaced older version)" if os.environ.get("REDO_VOICE") else "READY"), title)
    # remember the topic so it is never repeated
    try:
        st = d.read_json("pipeline_state.json") or {}
        tp = json.load(open(P("topic_pick.json"))) if os.path.exists(P("topic_pick.json")) else {}
        name = tp.get("request") or tp.get("topic") or title
        st.setdefault(CH_KEY, [])
        for x in {name, title}:
            if x not in st[CH_KEY]:
                st[CH_KEY].append(x)
        d.write_json("pipeline_state.json", st)
    except Exception as e:  # noqa: BLE001
        log("could not update topic history:", e)


def main():
    if "--failed" in sys.argv:
        deliver(sys.argv[sys.argv.index("--failed") + 1])
        return
    thumbnail()
    upload_text()
    preview()
    problems = quality_gate()
    if problems:
        log("QUALITY GATE FAILED:", problems)
        deliver("Quality check: " + "; ".join(problems))
        sys.exit(1)
    deliver()


if __name__ == "__main__":
    main()

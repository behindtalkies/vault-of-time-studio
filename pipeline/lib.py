"""Shared helpers: HTTP with retries, Gemini (text, search, image), Claude, ElevenLabs, Kling."""
import base64
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

GEMINI = "https://generativelanguage.googleapis.com/v1beta/models"
TEXT_MODEL = os.environ.get("TEXT_MODEL", "gemini-pro-latest")
FAST_MODEL = os.environ.get("FAST_MODEL", "gemini-flash-latest")
IMAGE_MODEL = os.environ.get("IMAGE_MODEL", "gemini-3.1-flash-image")
CLAUDE_MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5")


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


class HttpError(RuntimeError):
    def __init__(self, code, body):
        super().__init__(f"HTTP {code}: {str(body)[:400]}")
        self.code, self.body = code, body


def http(method, url, headers=None, body=None, timeout=300, tries=4, raw=False):
    data = None
    h = dict(headers or {})
    if body is not None:
        if isinstance(body, (bytes, bytearray)):
            data = bytes(body)
        else:
            data = json.dumps(body).encode()
            h.setdefault("Content-Type", "application/json")
    last = None
    for attempt in range(tries):
        req = urllib.request.Request(url, data=data, method=method, headers=h)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                content = r.read()
                if raw:
                    return content
                return json.loads(content) if content else {}
        except urllib.error.HTTPError as e:
            b = e.read()
            try:
                b = json.loads(b)
            except Exception:  # noqa: BLE001
                b = b[:400]
            last = HttpError(e.code, b)
            if e.code in (408, 429, 500, 502, 503, 504) and attempt < tries - 1:
                time.sleep(min(60, 8 * (attempt + 1) ** 2))
                continue
            raise last from None
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            last = e
            if attempt < tries - 1:
                time.sleep(10 * (attempt + 1))
                continue
            raise
    raise last


def _gkey():
    return {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}


# ---------- cost tracking (approximate list prices, USD) ----------
USD_INR = 92.4
IMAGE_USD = 0.067  # one 1K picture from gemini-3.1-flash-image; half of it in batch mode (checked 23 Dec 2026)
PRICES = {"pro": (2.0, 12.0), "flash": (1.5, 9.0), "flash-lite": (0.25, 1.5), "tts": (1.0, 20.0)}


GEMINI_BUDGET_INR = float(os.environ.get("GEMINI_BUDGET_INR", "180"))  # hard ceiling per video


def gemini_spent_inr():
    path = os.environ.get("USAGE_FILE")
    if not path or not os.path.exists(path):
        return 0.0
    tot = 0.0
    for line in open(path):
        try:
            x = json.loads(line)
        except ValueError:
            continue
        if x.get("kind", "").startswith("gemini"):
            tot += x.get("usd", 0)
    return tot * USD_INR


# The owner's rule (23 Dec 2026): no video may cost more than this until the channels are monetized (Kling included).
VIDEO_LIMIT_INR = float(os.environ.get("VIDEO_LIMIT_INR", "1000"))


def total_spent_inr():
    """Everything this video has cost so far, all services, over all its runs."""
    path = os.environ.get("USAGE_FILE")
    tot = 0.0
    if path and os.path.exists(path):
        for line in open(path):
            try:
                tot += json.loads(line).get("usd", 0)
            except ValueError:
                continue
    return tot * USD_INR


def money_left(reserve=0.0):
    return VIDEO_LIMIT_INR - total_spent_inr() - reserve


def over_budget():
    spent = gemini_spent_inr()
    if spent > GEMINI_BUDGET_INR:
        log(f"Gemini budget reached for this video (Rs {spent:.0f} > Rs {GEMINI_BUDGET_INR:.0f}): cheap mode")
        return True
    return False


def _track(kind, model="", r=None, usd=None, note=""):
    """Append one billable call to $USAGE_FILE so every video gets a cost report."""
    path = os.environ.get("USAGE_FILE")
    if not path:
        return
    try:
        if usd is None:
            u = (r or {}).get("usageMetadata") or {}
            tin = u.get("promptTokenCount", 0)
            tout = u.get("candidatesTokenCount", 0) + u.get("thoughtsTokenCount", 0)
            m = model.lower()
            tier = "tts" if "tts" in m else "flash-lite" if "lite" in m else "flash" if "flash" in m else "pro"
            pin, pout = PRICES[tier]
            if "image" in m:  # text and thinking tokens cost $0.50/$3; the picture itself has its own price
                pics = sum(1 for c in (r or {}).get("candidates") or [] for p in (c.get("content") or {}).get("parts") or []
                           if p.get("inlineData") or p.get("inline_data"))
                usd = tin / 1e6 * 0.5 + max(0, tout - 1120 * pics) / 1e6 * 3 + IMAGE_USD * pics
                if kind.endswith("batch"):
                    usd /= 2
            else:
                usd = tin / 1e6 * pin + tout / 1e6 * pout
            for c in (r or {}).get("candidates") or []:
                usd += 0.014 * len((c.get("groundingMetadata") or {}).get("webSearchQueries") or [])
        with open(path, "a") as f:
            f.write(json.dumps({"t": int(time.time()), "kind": kind, "model": model, "usd": round(usd, 5),
                                "note": note}) + "\n")
    except Exception:  # noqa: BLE001
        pass


def gemini(prompt, model=None, search=False, json_out=False, system=None, temperature=0.8, max_tokens=None):
    """Text generation. search=True grounds with Google Search and returns (text, sources)."""
    model = model or TEXT_MODEL
    if "pro" in model and over_budget():
        model = FAST_MODEL
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": temperature}}
    if max_tokens:
        body["generationConfig"]["maxOutputTokens"] = max_tokens
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    if search:
        body["tools"] = [{"google_search": {}}]
    elif json_out:
        body["generationConfig"]["responseMimeType"] = "application/json"
    for attempt in range(3):
        # Pro writes the script: keep its thinking moderate; everything else thinks little
        r = _post_gemini(model, body, timeout=600, think="low" if "pro" not in model else "medium")
        _track("gemini-text", model, r)
        cands = r.get("candidates") or []
        if not cands:
            log("gemini: no candidates", str(r)[:300])
            time.sleep(5)
            continue
        parts = cands[0].get("content", {}).get("parts", [])
        text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        if not text.strip():
            log("gemini: empty text, finish", cands[0].get("finishReason"))
            time.sleep(5)
            continue
        if json_out:
            try:
                return parse_json(text)
            except ValueError:
                log("gemini: bad JSON, retrying")
                continue
        if search:
            meta = cands[0].get("groundingMetadata", {})
            srcs = [{"title": c.get("web", {}).get("title", ""), "url": c.get("web", {}).get("uri", "")}
                    for c in meta.get("groundingChunks", [])]
            return text, srcs
        return text
    raise RuntimeError(f"gemini {model} failed after retries")


def parse_json(text):
    t = text.strip()
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", t)
    try:
        v = json.loads(t)
    except json.JSONDecodeError:
        m = re.search(r"(\{.*\}|\[.*\])", t, re.S)
        if not m:
            raise ValueError("no JSON found") from None
        v = json.loads(m.group(1))
    # models sometimes wrap a single object in a list
    if isinstance(v, list) and len(v) == 1 and isinstance(v[0], dict):
        v = v[0]
    return v


def gemini_image(prompt, aspect="16:9", model=None, ref_images=None, force=False):
    """Returns PNG/JPEG bytes. force=True never swaps to the cheap model (a drawn film must keep one look)."""
    if not force and over_budget() and os.environ.get("DEEPINFRA_API_KEY"):
        return flux_image(prompt)
    model = model or IMAGE_MODEL
    parts = [{"text": prompt}]
    for b in ref_images or []:
        parts.append({"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(b).decode()}})
    body = {"contents": [{"role": "user", "parts": parts}],
            "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": aspect}}}
    for attempt in range(3):
        r = http("POST", f"{GEMINI}/{model}:generateContent", _gkey(), body, timeout=300)
        _track("gemini-image", model, r)
        for c in r.get("candidates") or []:
            for p in c.get("content", {}).get("parts", []):
                d = p.get("inline_data") or p.get("inlineData")
                if d and d.get("data"):
                    return base64.b64decode(d["data"])
        log("image: none returned", str(r.get("candidates", r))[:200])
        time.sleep(4)
    raise RuntimeError("image generation failed")


def _image_part(r):
    for c in (r or {}).get("candidates") or []:
        for p in (c.get("content") or {}).get("parts") or []:
            d = p.get("inline_data") or p.get("inlineData")
            if d and d.get("data"):
                return base64.b64decode(d["data"])
    return None


def gemini_image_batch(jobs, state_path, on_image, aspect="16:9", wait_min=150):
    """Pictures at half price through Google's Batch API (same model, same quality, slower).
    jobs: [(key, prompt, [reference jpg bytes])]. on_image(key, bytes) is called for each picture.
    Batch names are kept in state_path, so a stopped run collects what it already paid for instead of ordering twice.
    Returns the keys that got no picture."""
    st = json.load(open(state_path)) if os.path.exists(state_path) else {"open": []}

    def keep():
        with open(state_path, "w") as f:
            json.dump(st, f)

    ordered = {k for b in st["open"] for k in b["keys"]}
    groups, cur, size = [], [], 0
    for key, prompt, refs in [j for j in jobs if j[0] not in ordered]:
        parts = [{"text": prompt}] + [{"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(x).decode()}}
                                      for x in refs or []]
        req = {"request": {"contents": [{"role": "user", "parts": parts}],
                           "generationConfig": {"responseModalities": ["TEXT", "IMAGE"],
                                                "imageConfig": {"aspectRatio": aspect}}},
               "metadata": {"key": key}}
        n = len(json.dumps(req))
        if cur and (len(cur) >= 20 or size + n > 15_000_000):
            groups.append(cur)
            cur, size = [], 0
        cur.append((key, req))
        size += n
    if cur:
        groups.append(cur)
    for g in groups:
        # tries=1: sending the same batch twice would be billed twice
        r = http("POST", f"{GEMINI}/{IMAGE_MODEL}:batchGenerateContent", _gkey(),
                 {"batch": {"display_name": "pictures", "input_config": {"requests": {"requests": [x[1] for x in g]}}}},
                 timeout=300, tries=1)
        st["open"].append({"name": r["name"], "keys": [x[0] for x in g]})
        keep()
    log(f"batch pictures: {sum(len(b['keys']) for b in st['open'])} in {len(st['open'])} batches, half price")
    missing, t0 = [], time.time()
    while st["open"]:
        for b in list(st["open"]):
            r = http("GET", f"{GEMINI.rsplit('/', 1)[0]}/{b['name']}", _gkey(), timeout=600)
            state = str((r.get("metadata") or {}).get("state") or r.get("state") or "")
            if not (r.get("done") or state.endswith(("SUCCEEDED", "FAILED", "CANCELLED", "EXPIRED"))):
                continue
            box = r.get("response") or r.get("dest") or (r.get("metadata") or {}).get("output") or {}
            rows = box.get("inlinedResponses") or []
            if isinstance(rows, dict):
                rows = rows.get("inlinedResponses") or []
            got = set()
            for i, x in enumerate(rows):
                key = (x.get("metadata") or {}).get("key") or (b["keys"][i] if i < len(b["keys"]) else None)
                data = _image_part(x.get("response"))
                if x.get("response"):
                    _track("gemini-image-batch", IMAGE_MODEL, x["response"])
                if key in b["keys"] and data:
                    on_image(key, data)
                    got.add(key)
            lost = [k for k in b["keys"] if k not in got]
            if lost:
                log(f"batch {b['name']} ({state}): {len(lost)} pictures missing", str(r.get("error") or "")[:200])
            missing += lost
            st["open"].remove(b)
            keep()
        if st["open"]:
            if time.time() - t0 > wait_min * 60:
                raise RuntimeError("the half-price pictures are not ready yet: run this video again later, it will "
                                   "collect them without paying twice")
            time.sleep(30)
    return missing


VEO_MODEL = os.environ.get("VEO_MODEL", "veo-3.1-lite-generate-preview")
VEO_USD_S = 0.05  # 720p


def veo_clip(image_bytes, prompt, path, seconds=4, timeout=900):
    """One moving shot from a finished picture (Veo 3.1 Lite, 720p)."""
    body = {"instances": [{"prompt": prompt[:1800], "image": {"bytesBase64Encoded": base64.b64encode(image_bytes).decode(),
                                                               "mimeType": "image/jpeg"}}],
            "parameters": {"aspectRatio": "16:9", "resolution": "720p", "durationSeconds": seconds}}
    op = http("POST", f"{GEMINI}/{VEO_MODEL}:predictLongRunning", _gkey(), body, timeout=180, tries=1)["name"]
    t0 = time.time()
    while time.time() - t0 < timeout:
        time.sleep(10)
        r = http("GET", f"{GEMINI.rsplit('/', 1)[0]}/{op}", _gkey(), timeout=60)
        if not r.get("done"):
            continue
        g = (r.get("response") or {}).get("generateVideoResponse") or {}
        v = (g.get("generatedSamples") or [{}])[0].get("video") or {}
        if not v.get("uri"):
            raise RuntimeError(f"veo made no clip: {str(r.get('error') or g)[:250]}")
        _track("gemini-veo", VEO_MODEL, usd=VEO_USD_S * seconds, note=f"{seconds}s")
        data = http("GET", v["uri"], _gkey(), timeout=600, raw=True)
        with open(path, "wb") as f:
            f.write(data)
        return path
    raise TimeoutError("veo timed out")


_THINK_OK = {}


def _post_gemini(model, body, timeout=600, think=None):
    """POST with a cheaper thinking setting when the model accepts it (falls back silently if not)."""
    if think and _THINK_OK.get(model) is not False:
        b = json.loads(json.dumps(body))
        b.setdefault("generationConfig", {})["thinkingConfig"] = (
            {"thinkingLevel": think} if _THINK_OK.get(model + ":style") != "budget" else
            {"thinkingBudget": {"minimal": 0, "low": 1024, "medium": 4096}.get(think, 1024)})
        try:
            r = http("POST", f"{GEMINI}/{model}:generateContent", _gkey(), b, timeout=timeout)
            _THINK_OK[model] = True
            return r
        except HttpError as e:
            if e.code != 400:
                raise
            if _THINK_OK.get(model + ":style") != "budget":
                _THINK_OK[model + ":style"] = "budget"
                return _post_gemini(model, body, timeout, think)
            _THINK_OK[model] = False
    return http("POST", f"{GEMINI}/{model}:generateContent", _gkey(), body, timeout=timeout)


def _small_jpeg(b, side=768):
    try:
        import cv2
        import numpy as np
        im = cv2.imdecode(np.frombuffer(b, np.uint8), cv2.IMREAD_COLOR)
        h, w = im.shape[:2]
        f = side / max(h, w)
        if f < 1:
            im = cv2.resize(im, (int(w * f), int(h * f)), interpolation=cv2.INTER_AREA)
        return cv2.imencode(".jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 85])[1].tobytes()
    except Exception:  # noqa: BLE001
        return b


def gemini_vision(prompt, images, model=None, json_out=True):
    if over_budget():
        raise RuntimeError("Gemini budget reached - picture check skipped")
    model = model or FAST_MODEL
    parts = [{"text": prompt}] + [{"inline_data": {"mime_type": "image/jpeg",
                                                   "data": base64.b64encode(_small_jpeg(b)).decode()}}
                                  for b in images]
    body = {"contents": [{"role": "user", "parts": parts}], "generationConfig": {"temperature": 0.2}}
    if json_out:
        body["generationConfig"]["responseMimeType"] = "application/json"
    r = _post_gemini(model, body, timeout=300, think="minimal")
    _track("gemini-vision", model, r)
    text = "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])
    return parse_json(text) if json_out else text


def claude(prompt, system=None, max_tokens=16000, model=None):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        return None
    body = {"model": model or CLAUDE_MODEL, "max_tokens": max_tokens,
            "messages": [{"role": "user", "content": prompt}]}
    if system:
        body["system"] = system
    r = http("POST", "https://api.anthropic.com/v1/messages",
             {"x-api-key": key, "anthropic-version": "2023-06-01"}, body, timeout=900)
    u = r.get("usage") or {}
    _track("claude", body["model"], usd=u.get("input_tokens", 0) / 1e6 * 3 + u.get("output_tokens", 0) / 1e6 * 15)
    return "".join(b.get("text", "") for b in r.get("content", []) if b.get("type") == "text")


# ---------- ElevenLabs ----------
XI = "https://api.elevenlabs.io/v1"


def _xi():
    return {"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}


def tts(text, voice_id, model="eleven_v4", settings=None, language=None):
    body = {"text": text, "model_id": model,
            "voice_settings": settings or {"stability": 0.45, "similarity_boost": 0.8, "style": 0.35,
                                           "use_speaker_boost": True}}
    if language:
        body["language_code"] = language
    r = http("POST", f"{XI}/text-to-speech/{voice_id}/with-timestamps?output_format=mp3_44100_128",
             _xi(), body, timeout=600)
    hist = None
    return base64.b64decode(r["audio_base64"]), r.get("alignment") or r.get("normalized_alignment"), hist


def xi_history_ids_since(t0):
    try:
        r = http("GET", f"{XI}/history?page_size=100", _xi())
        return [h["history_item_id"] for h in r.get("history", []) if h.get("date_unix", 0) >= t0]
    except Exception as e:  # noqa: BLE001
        log("history list failed:", e)
        return []


def xi_delete_history(ids):
    n = 0
    for i in ids:
        try:
            http("DELETE", f"{XI}/history/{i}", _xi(), tries=2)
            n += 1
        except Exception as e:  # noqa: BLE001
            log("history delete failed:", e)
    return n


# ---------- Kling ----------
def kling_headers():
    ak, sk = os.environ.get("KLING_ACCESS_KEY"), os.environ.get("KLING_SECRET_KEY")
    if ak and sk:
        import jwt
        now = int(time.time())
        tok = jwt.encode({"iss": ak, "exp": now + 1800, "nbf": now - 5}, sk, algorithm="HS256",
                         headers={"alg": "HS256", "typ": "JWT"})
    else:
        tok = os.environ["KLING_API_KEY"]
    return {"Authorization": f"Bearer {tok}"}


KLING = os.environ.get("KLING_BASE", "https://api-singapore.klingai.com")


def kling_budget_clips(videos_per_day=0.9, units_per_clip=6.25, lo=1, hi=6):  # two channels + Shorts since 19 Dec 2026
    """How many clips each video may use so every active pack is spent exactly by its expiry date."""
    now = time.time() * 1000
    q = urllib.parse.urlencode({"start_time": int(now - 120 * 86400000), "end_time": int(now)})
    body = http("GET", f"{KLING}/account/costs?{q}", kling_headers(), tries=2, timeout=60)
    packs = (body.get("data") or {}).get("resource_pack_subscribe_infos") or []
    total = 0.0
    for p in packs:
        if str(p.get("status", "")).lower() not in ("online", "active", "1", ""):
            continue
        rem = float(p.get("remaining_quantity") or 0)
        if rem <= 0:
            continue
        end = p.get("invalid_time") or p.get("expire_time") or p.get("end_time")
        if not end and p.get("effective_time"):
            end = float(p["effective_time"]) + 30 * 86400000
        days = max(1.0, (float(end) - now) / 86400000) if end else 30.0
        total += rem / (days * videos_per_day * units_per_clip)
        log(f"kling pack {p.get('resource_pack_name')}: {rem} units, {days:.1f} days left")
    if total <= 0:
        return 0
    return max(lo, min(hi, int(round(total))))


# Kling 4.x models use the newer API (paid from the "Flagship" pack); older models use /v1/videos/image2video.
KLING_V4 = {"kling-4.0": ("1080p", 1.5), "kling-4.0-flash": ("720p", 0.6), "kling-4.5-preview": ("1080p", 1.25)}


def kling_start(image_bytes, prompt, model, duration="5", mode="std"):
    if model in KLING_V4:
        res, per_s = KLING_V4[model]
        body = {"contents": [{"type": "prompt", "text": prompt[:2400]},
                             {"type": "first_frame", "url": base64.b64encode(image_bytes).decode()}],
                "settings": {"resolution": res, "duration": int(duration)},
                "options": {"watermark_info": {"enabled": False}}}
        r = http("POST", f"{KLING}/image-to-video/{model}", kling_headers(), body, timeout=120, tries=3)
        units = per_s * int(duration)
        _track("kling", model, usd=units * 0.098, note=f"{units} units, prepaid pack")
        if r.get("code", 0) != 0:
            raise RuntimeError(f"kling start: {r.get('code')} {r.get('message')}")
        return "v4:" + str(r["data"]["id"])
    body = {"model_name": model, "image": base64.b64encode(image_bytes).decode(), "prompt": prompt[:2400],
            "negative_prompt": "text, watermark, logo, modern clothing, distorted faces, extra limbs",
            "duration": duration, "mode": mode, "cfg_scale": 0.5}
    r = http("POST", f"{KLING}/v1/videos/image2video", kling_headers(), body, timeout=120, tries=3)
    _track("kling", model, usd=1.5 * 0.098, note="1.5 units, prepaid pack")
    if r.get("code", 0) != 0:
        raise RuntimeError(f"kling start: {r.get('code')} {r.get('message')}")
    return r["data"]["task_id"]


def kling_wait(task_id, timeout=1500):
    t0 = time.time()
    if str(task_id).startswith("v4:"):
        tid = task_id[3:]
        while time.time() - t0 < timeout:
            r = http("GET", f"{KLING}/tasks?task_ids={tid}", kling_headers(), timeout=60, tries=3)
            d = (r.get("data") or [{}])[0]
            st = d.get("status")
            if st == "succeeded":
                v = [o for o in d.get("outputs") or [] if o.get("type") == "video"][0]
                return v["url"]  # clean copy; watermark copy is only made on request and we don't ask for it
            if st == "failed":
                raise RuntimeError(f"kling failed: {d.get('message')}")
            time.sleep(15)
        raise TimeoutError("kling timed out")
    while time.time() - t0 < timeout:
        r = http("GET", f"{KLING}/v1/videos/image2video/{task_id}", kling_headers(), timeout=60, tries=3)
        d = r.get("data") or {}
        st = d.get("task_status")
        if st == "succeed":
            vids = (d.get("task_result") or {}).get("videos") or []
            v = vids[0]
            return v.get("url_without_watermark") or v.get("watermark_free_url") or v["url"]
        if st == "failed":
            raise RuntimeError(f"kling failed: {d.get('task_status_msg')}")
        time.sleep(15)
    raise TimeoutError("kling timed out")


def download(url, path):
    data = http("GET", url, timeout=600, raw=True)
    with open(path, "wb") as f:
        f.write(data)
    return path


# ---------- cheap images: FLUX (DeepInfra or fal.ai) ----------
def _cf_flux(prompt, w, h):
    """FLUX.1 schnell on Cloudflare Workers AI (Apache-2.0 model, about $0.0006 an image).
    Cloudflare returns a 1024x1024 image; we crop the middle to the video's shape and resize."""
    import cv2
    import numpy as np
    acc, tok = os.environ["CLOUDFLARE_ACCOUNT_ID"], os.environ["CLOUDFLARE_API_TOKEN"]
    r = http("POST", f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/@cf/black-forest-labs/flux-1-schnell",
             {"Authorization": f"Bearer {tok}"}, {"prompt": prompt[:2000], "steps": 4}, timeout=180, tries=1)
    img = cv2.imdecode(np.frombuffer(base64.b64decode((r.get("result") or r)["image"]), np.uint8), cv2.IMREAD_COLOR)
    H, W = img.shape[:2]
    ch = min(H, int(W * h / w))
    y = (H - ch) // 2
    img = cv2.resize(img[y:y + ch], (w, h), interpolation=cv2.INTER_LANCZOS4)
    _track("flux", "cloudflare", usd=0.00063)
    return cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 93])[1].tobytes()


_CF_OFF = [False]  # set once Cloudflare's free daily allowance is used up, so we stop asking for the rest of the run


def flux_image(prompt, w=1344, h=768):
    """Returns image bytes from FLUX schnell: DeepInfra (native 16:9, cheapest), then Cloudflare as backup, then fal.ai."""
    if os.environ.get("DEEPINFRA_API_KEY"):
        try:
            r = http("POST", "https://api.deepinfra.com/v1/openai/images/generations",
                     {"Authorization": f"Bearer {os.environ['DEEPINFRA_API_KEY']}"},
                     {"model": os.environ.get("FLUX_MODEL", "black-forest-labs/FLUX-1-schnell"), "prompt": prompt[:1900],
                      "size": f"{w}x{h}", "n": 1, "response_format": "b64_json"}, timeout=180)
            _track("flux", "deepinfra", usd=0.0005)
            return base64.b64decode(r["data"][0]["b64_json"])
        except Exception as e:  # noqa: BLE001
            log("DeepInfra FLUX failed, trying the backups:", str(e)[:160])
    if os.environ.get("CLOUDFLARE_ACCOUNT_ID") and os.environ.get("CLOUDFLARE_API_TOKEN") and not _CF_OFF[0]:
        try:
            return _cf_flux(prompt, w, h)
        except Exception as e:  # noqa: BLE001
            if "429" in str(e) or "allocation" in str(e):
                _CF_OFF[0] = True
            log("Cloudflare FLUX failed:", str(e)[:160])
    if os.environ.get("FAL_KEY"):
        r = http("POST", "https://fal.run/fal-ai/flux/schnell", {"Authorization": f"Key {os.environ['FAL_KEY']}"},
                 {"prompt": prompt[:1900], "image_size": {"width": w, "height": h}, "num_images": 1,
                  "enable_safety_checker": True}, timeout=180)
        return http("GET", r["images"][0]["url"], raw=True, timeout=120)
    return gemini_image(prompt, "16:9")


# ---------- real photos: Wikimedia Commons ----------
OK_LICENSES = ("cc0", "public domain", "pd", "cc by", "cc-by")


def commons_candidates(query, n=4, min_width=1200):
    """Freely licensed landscape photos on Wikimedia Commons for a query: [{"title", "data", "credit"}], best match first."""
    params = {"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
              "gsrsearch": f"{query} filetype:bitmap", "gsrlimit": 15, "prop": "imageinfo",
              "iiprop": "url|size|extmetadata", "iiurlwidth": 2400}
    h = {"User-Agent": "VideoPipeline/1.0 (documentary research; hi@behindtalkies.com)"}
    pages = []
    for attempt in range(3):  # Commons sometimes answers with an empty list when busy: ask again
        try:
            r = http("GET", "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params), h, timeout=60)
        except Exception as e:  # noqa: BLE001
            log("commons search failed:", str(e)[:120])
            r = {}
        pages = sorted((r.get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
        if pages:
            break
        time.sleep(2 + 3 * attempt)
    out = []
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        if max(ii.get("width", 0), ii.get("height", 0)) < min_width:
            continue
        if not p.get("title", "").lower().endswith((".jpg", ".jpeg", ".png")):
            continue
        meta = ii.get("extmetadata", {})
        lic = (meta.get("LicenseShortName", {}).get("value", "") or "").lower()
        if not any(lic.startswith(x) or x in lic for x in OK_LICENSES):
            continue
        artist = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "") or "Unknown").strip()
        try:
            data = http("GET", ii.get("thumburl") or ii.get("url"), h, raw=True, timeout=120, tries=2)
        except Exception:  # noqa: BLE001
            continue
        out.append({"title": p.get("title", ""), "data": data,
                    "credit": f"{p.get('title', '').replace('File:', '')} by {artist[:80]}, "
                              f"{meta.get('LicenseShortName', {}).get('value', '')} (Wikimedia Commons)"})
        if len(out) >= n:
            break
    return out


_UA = {"User-Agent": "VideoPipeline/1.0 (documentary research; hi@behindtalkies.com)",
       "AIC-User-Agent": "VideoPipeline/1.0 (hi@behindtalkies.com)"}


def _grab(url):
    try:
        return http("GET", url, _UA, raw=True, timeout=120, tries=2)
    except Exception:  # noqa: BLE001
        return None


def wiki_candidates(query, n=2):
    """Lead photographs of the Wikipedia articles that best match the query (free licences only)."""
    out = []
    try:
        r = http("GET", "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(
            {"action": "query", "format": "json", "generator": "search", "gsrsearch": query, "gsrlimit": 4,
             "prop": "pageimages", "piprop": "name"}), _UA, timeout=60)
        names = [p["pageimage"] for p in sorted((r.get("query") or {}).get("pages", {}).values(),
                                                key=lambda p: p.get("index", 99)) if p.get("pageimage")]
        if not names:
            return out
        r = http("GET", "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(
            {"action": "query", "format": "json", "titles": "|".join("File:" + x for x in names[:4]),
             "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 2400}), _UA, timeout=60)
        for p in (r.get("query") or {}).get("pages", {}).values():
            ii = (p.get("imageinfo") or [{}])[0]
            meta = ii.get("extmetadata", {})
            lic = (meta.get("LicenseShortName", {}).get("value", "") or "").lower()
            if ii.get("width", 0) < 1000 or not any(lic.startswith(x) or x in lic for x in OK_LICENSES):
                continue
            if not (p.get("title", "").lower().endswith((".jpg", ".jpeg", ".png"))):
                continue
            data = _grab(ii.get("thumburl") or ii.get("url"))
            if not data:
                continue
            artist = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "") or "Unknown").strip()
            out.append({"title": p.get("title", ""), "data": data,
                        "credit": f"{p.get('title', '').replace('File:', '')} by {artist[:80]}, "
                                  f"{meta.get('LicenseShortName', {}).get('value', '')} (Wikimedia Commons)"})
            if len(out) >= n:
                break
    except Exception as e:  # noqa: BLE001
        log("wikipedia photo search failed:", str(e)[:120])
    return out


def met_candidates(query, n=3):
    """Public-domain object photographs from The Metropolitan Museum of Art (Open Access, CC0)."""
    out = []
    try:
        r = http("GET", "https://collectionapi.metmuseum.org/public/collection/v1/search?" + urllib.parse.urlencode(
            {"hasImages": "true", "q": query}), _UA, timeout=60, tries=2)
        for oid in (r.get("objectIDs") or [])[:8]:
            try:
                o = http("GET", f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}", _UA,
                         timeout=60, tries=1)
            except Exception:  # noqa: BLE001
                continue
            if not o.get("isPublicDomain") or not o.get("primaryImage"):
                continue
            data = _grab(o.get("primaryImageSmall") or o["primaryImage"])
            if not data:
                continue
            out.append({"title": f"met:{oid}", "data": data, "full": o["primaryImage"],
                        "credit": f"{o.get('title', 'Object')[:90]}, {o.get('objectDate', '')}, "
                                  "The Metropolitan Museum of Art (public domain, CC0)"})
            if len(out) >= n:
                break
    except Exception as e:  # noqa: BLE001
        log("Met search failed:", str(e)[:120])
    return out


def cleveland_candidates(query, n=2):
    """CC0 object photographs from the Cleveland Museum of Art Open Access collection."""
    out = []
    try:
        r = http("GET", "https://openaccess-api.clevelandart.org/api/artworks/?" + urllib.parse.urlencode(
            {"q": query, "has_image": 1, "cc0": 1, "limit": 6}), _UA, timeout=60, tries=2)
        for a in r.get("data") or []:
            im = (a.get("images") or {})
            url = (im.get("print") or im.get("web") or {}).get("url")
            small = (im.get("web") or {}).get("url") or url
            if not url:
                continue
            data = _grab(small)
            if not data:
                continue
            out.append({"title": f"cma:{a.get('id')}", "data": data, "full": url,
                        "credit": f"{(a.get('title') or 'Object')[:90]}, {a.get('creation_date', '')}, "
                                  "Cleveland Museum of Art (CC0)"})
            if len(out) >= n:
                break
    except Exception as e:  # noqa: BLE001
        log("Cleveland search failed:", str(e)[:120])
    return out


def aic_candidates(query, n=2):
    """Public-domain object photographs from the Art Institute of Chicago."""
    out = []
    try:
        r = http("GET", "https://api.artic.edu/api/v1/artworks/search?" + urllib.parse.urlencode(
            {"q": query, "limit": 6, "fields": "id,title,image_id,date_display,is_public_domain",
             "query[term][is_public_domain]": "true"}), _UA, timeout=60, tries=2)
        for a in r.get("data") or []:
            if not a.get("image_id") or not a.get("is_public_domain"):
                continue
            data = _grab(f"https://www.artic.edu/iiif/2/{a['image_id']}/full/843,/0/default.jpg")
            if not data:
                continue
            out.append({"title": f"aic:{a['id']}", "data": data,
                        "full": f"https://www.artic.edu/iiif/2/{a['image_id']}/full/1686,/0/default.jpg",
                        "credit": f"{(a.get('title') or 'Object')[:90]}, {a.get('date_display', '')}, "
                                  "Art Institute of Chicago (public domain, CC0)"})
            if len(out) >= n:
                break
    except Exception as e:  # noqa: BLE001
        log("Art Institute search failed:", str(e)[:120])
    return out


def full_photo(c):
    """Full-resolution bytes of a chosen candidate (museum candidates are first fetched small)."""
    if c.get("full"):
        return _grab(c["full"]) or c["data"]
    return c["data"]


def commons_photo(query, min_width=1500):
    """First freely licensed photo for a query. Returns (bytes, credit) or (None, None)."""
    c = commons_candidates(query, n=1, min_width=min_width)
    return (c[0]["data"], c[0]["credit"]) if c else (None, None)


# ---------- backup voice: Gemini TTS ----------
TTS_MODEL = os.environ.get("TTS_MODEL", "gemini-2.5-pro-preview-tts")


def gemini_tts(text, voice="Charon", style="", path=None):
    """Write a WAV file of the narration; returns its path."""
    import struct
    body = {"contents": [{"role": "user", "parts": [{"text": (style + "\n\n" if style else "") + text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    for attempt in range(6):
        # a line the pro model refuses (finishReason OTHER) usually works on the flash model, without the style note
        model = TTS_MODEL if attempt < 2 else "gemini-2.5-flash-preview-tts"
        if attempt == 4:
            body["contents"][0]["parts"][0]["text"] = text
        r = http("POST", f"{GEMINI}/{model}:generateContent", _gkey(), body, timeout=300)
        _track("gemini-tts", model, r)
        try:
            part = r["candidates"][0]["content"]["parts"][0]
            d = part.get("inlineData") or part.get("inline_data")
            pcm = base64.b64decode(d["data"])
            break
        except (KeyError, IndexError, TypeError):
            log("tts: no audio, retrying", str(r)[:200])
            time.sleep(5)
    else:
        raise RuntimeError("Gemini TTS failed")
    rate = 24000
    hdr = b"RIFF" + struct.pack("<I", 36 + len(pcm)) + b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, 1, rate, rate * 2, 2, 16) \
        + b"data" + struct.pack("<I", len(pcm))
    with open(path, "wb") as f:
        f.write(hdr + pcm)
    return path


# ---------- AbhiBots (ElevenLabs voices through a reseller API) ----------
ABHI = os.environ.get("ABHIBOTS_BASE", "https://app.abhibots.com/api")


def abhi_tts(text, voice_id, path, model=None):
    """Writes an mp3 for one line of narration. Raises HttpError on 401/402/429."""
    model = model or os.environ.get("ABHI_MODEL", "eleven_multilingual_v2")
    body = {"text": text, "voiceId": voice_id, "provider": "eleven",
            "voice_settings": {"model_id": model, "stability": 0.5, "similarity": 0.8, "style": 0.15,
                               "speaker_boost": True}}
    data = json.dumps(body).encode()
    for attempt in range(5):
        req = urllib.request.Request(f"{ABHI}/tts/generate", data=data, method="POST",
                                     headers={"X-API-Key": os.environ["ABHIBOTS_API_KEY"],
                                              "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                raw, ctype = r.read(), r.headers.get("Content-Type", "")
        except urllib.error.HTTPError as e:
            msg = e.read()[:300].decode("utf-8", "replace")
            if e.code in (429, 500, 502, 503) and attempt < 4:
                time.sleep(10 * (attempt + 1))
                continue
            raise HttpError(e.code, msg)
        if "json" in ctype:
            j = json.loads(raw)
            url = (j.get("data") or {}).get("audio_url") or j.get("audio_url") or (j.get("data") or {}).get("audioUrl")
            if not url:
                raise RuntimeError(f"AbhiBots: no audio in response {str(j)[:200]}")
            download(url, path)
        else:
            with open(path, "wb") as f:
                f.write(raw)
        _track("abhibots", model, usd=0.0, note=f"{len(text)} chars")
        return path
    raise RuntimeError("AbhiBots TTS failed")


# ---------- music: Google Lyria 3 Pro through the Gemini API (about $0.08 a track) ----------
def lyria_music(prompt, model=None):
    """Instrumental track of up to ~3 minutes from a text prompt. Returns MP3 bytes."""
    model = model or os.environ.get("LYRIA_MODEL", "lyria-3-pro-preview")
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO", "TEXT"]}}
    r = http("POST", f"{GEMINI}/{model}:generateContent", _gkey(), body, timeout=600, tries=2)
    for c in r.get("candidates") or []:
        txt = " ".join(p.get("text", "") for p in (c.get("content") or {}).get("parts") or [])
        if txt.strip():
            log("lyria notes:", txt.strip()[:300].replace("\n", " / "))
        for p in (c.get("content") or {}).get("parts") or []:
            d = p.get("inlineData") or p.get("inline_data")
            if d and d.get("data"):
                _track("lyria", model, usd=0.08, note="music track")
                return base64.b64decode(d["data"])
    raise RuntimeError(f"Lyria returned no audio: {str(r)[:300]}")


def gemini_listen(prompt, audio_bytes, mime="audio/mp3", model=None):
    """Have Gemini listen to a piece of audio and answer in JSON."""
    body = {"contents": [{"role": "user", "parts": [{"text": prompt},
                                                    {"inline_data": {"mime_type": mime,
                                                                     "data": base64.b64encode(audio_bytes).decode()}}]}],
            "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"}}
    r = _post_gemini(model or FAST_MODEL, body, timeout=300, think="minimal")
    _track("gemini-listen", model or FAST_MODEL, r)
    return parse_json("".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"]))

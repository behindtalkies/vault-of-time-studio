"""Pre-flight check: tests every service key and balance, and creates the Drive folders.

Never prints secret values. Writes a readable report to stdout and to the
GitHub step summary, and exits non-zero only if a required service fails.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

import drive

REQUIRED = ["GEMINI_API_KEY", "ELEVENLABS_API_KEY", "YOUTUBE_API_KEY",
            "GDRIVE_CLIENT_ID", "GDRIVE_CLIENT_SECRET", "GDRIVE_REFRESH_TOKEN"]

rows = []
failed = False


def report(name, ok, detail):
    global failed
    rows.append((name, ok, detail))
    if ok is False:
        failed = True
    mark = {True: "OK", False: "FAIL", None: "SKIP"}[ok]
    print(f"[{mark}] {name}: {detail}", flush=True)


def http(method, url, headers=None, body=None, timeout=60):
    data = None
    if body is not None:
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            return r.status, (json.loads(raw) if raw[:1] in (b"{", b"[") else raw.decode(errors="replace"))
    except urllib.error.HTTPError as e:
        raw = e.read()
        try:
            return e.code, json.loads(raw)
        except Exception:
            return e.code, raw.decode(errors="replace")[:300]


def short_err(body):
    if isinstance(body, dict):
        e = body.get("error", body.get("detail", body))
        if isinstance(e, dict):
            return str(e.get("message", e))[:200]
        return str(e)[:200]
    return str(body)[:200]


def check_gemini():
    key = os.environ.get("GEMINI_API_KEY")
    st, body = http("GET", "https://generativelanguage.googleapis.com/v1beta/models?pageSize=200",
                    {"x-goog-api-key": key})
    if st != 200:
        return report("Gemini", False, f"HTTP {st}: {short_err(body)}")
    names = [m["name"].split("/")[-1] for m in body.get("models", [])]
    text = [n for n in names if "pro" in n or "flash" in n]
    img = [n for n in names if "image" in n or "imagen" in n]
    tts = [n for n in names if "tts" in n]
    report("Gemini", True, f"{len(names)} models; text e.g. {', '.join(text[:6])}; "
                           f"image: {', '.join(img[:6]) or 'none listed'}; tts: {', '.join(tts[:3]) or 'none'}")
    with open("gemini_models.json", "w") as f:
        json.dump(names, f, indent=1)


def check_gemini_billing():
    key = os.environ.get("GEMINI_API_KEY")
    st, body = http("POST", "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent",
                    {"x-goog-api-key": key, "Content-Type": "application/json"},
                    {"contents": [{"parts": [{"text": "Reply with OK"}]}]})
    report("Gemini balance", st == 200, "can generate" if st == 200 else f"HTTP {st}: {short_err(body)}")


def check_deepinfra():
    key = os.environ.get("DEEPINFRA_API_KEY")
    if not key:
        return report("DeepInfra (FLUX images)", False, "DEEPINFRA_API_KEY not added")
    st, body = http("POST", "https://api.deepinfra.com/v1/openai/images/generations",
                    {"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                    {"model": "black-forest-labs/FLUX-1-schnell", "prompt": "ancient stone temple at sunrise",
                     "size": "512x512", "n": 1, "response_format": "b64_json"})
    report("DeepInfra (FLUX images)", st == 200, "test image made" if st == 200 else f"HTTP {st}: {short_err(body)}")


def check_abhibots():
    if not os.environ.get("ABHIBOTS_API_KEY"):
        return report("AbhiBots voice", False, "ABHIBOTS_API_KEY not added")
    import lib
    try:
        lib.abhi_tts("This is a short voice test.", "nPczCjzI2devNBz1zQrb", "/tmp/abhi_test.mp3")
        ok = os.path.getsize("/tmp/abhi_test.mp3") > 5000
        report("AbhiBots voice", ok, "test line voiced" if ok else "empty audio")
    except Exception as e:  # noqa: BLE001
        report("AbhiBots voice", False, str(e)[:200])


def check_cloudflare():
    acc, tok = os.environ.get("CLOUDFLARE_ACCOUNT_ID"), os.environ.get("CLOUDFLARE_API_TOKEN")
    if not (acc and tok):
        return report("Cloudflare (FLUX images)", False, "CLOUDFLARE_ACCOUNT_ID / CLOUDFLARE_API_TOKEN not added")
    st, body = http("POST", f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/@cf/black-forest-labs/flux-1-schnell",
                    {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"},
                    {"prompt": "ancient stone temple at sunrise", "steps": 4})
    report("Cloudflare (FLUX images)", st == 200, "test image made" if st == 200 else f"HTTP {st}: {short_err(body)}")


def check_elevenlabs():
    key = os.environ.get("ELEVENLABS_API_KEY")
    h = {"xi-api-key": key}
    st, body = http("GET", "https://api.elevenlabs.io/v1/user/subscription", h)
    if st == 200:
        used, limit = body.get("character_count", 0), body.get("character_limit", 0)
        left = limit - used
        need_month = 2 * 30 * 33000
        report("ElevenLabs", True, f"tier {body.get('tier')}; {left:,} characters left of {limit:,} "
                                   f"(resets {time.strftime('%d %b', time.gmtime(body.get('next_character_count_reset_unix', 0)))}); "
                                   f"2 videos/day at 30-45 min needs about {need_month:,}/month")
    else:
        st2, body2 = http("GET", "https://api.elevenlabs.io/v1/voices?page_size=1", h)
        if st2 == 200:
            report("ElevenLabs", True, f"key works for voices; balance not readable (needs User:Read permission): {short_err(body)}")
        else:
            report("ElevenLabs", False, f"HTTP {st2}: {short_err(body2)}")


def check_youtube():
    key = os.environ.get("YOUTUBE_API_KEY")
    # a channel lookup, not a search: it does not use up the small daily search allowance
    q = urllib.parse.urlencode({"part": "statistics", "id": "UChkz-8eueaCNJQFssMwzxSQ", "key": key})
    st, body = http("GET", "https://www.googleapis.com/youtube/v3/channels?" + q)
    if st == 200:
        report("YouTube Data API", True, "key works (searches are used only by the weekly topic bank)")
    else:
        report("YouTube Data API", False, f"HTTP {st}: {short_err(body)}")


def check_drive():
    try:
        d = drive.Drive()
        ids = d.ensure_tree()
        report("Google Drive", True, "folders ready: YouTube Videos / Dimeline (Hindi), Vault of Time (English)")
        with open("drive_folders.json", "w") as f:
            json.dump(ids, f)
    except Exception as e:  # noqa: BLE001
        report("Google Drive", False, str(e)[:300])


def kling_token():
    import jwt  # PyJWT
    ak, sk = os.environ.get("KLING_ACCESS_KEY"), os.environ.get("KLING_SECRET_KEY")
    if ak and sk:
        now = int(time.time())
        return jwt.encode({"iss": ak, "exp": now + 1800, "nbf": now - 5}, sk, algorithm="HS256",
                          headers={"alg": "HS256", "typ": "JWT"})
    return os.environ.get("KLING_API_KEY")


def check_kling():
    if not (os.environ.get("KLING_API_KEY") or (os.environ.get("KLING_ACCESS_KEY") and os.environ.get("KLING_SECRET_KEY"))):
        return report("Kling API", False, "no key found: add KLING_ACCESS_KEY + KLING_SECRET_KEY (or KLING_API_KEY)")
    tok = kling_token()
    h = {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"}
    now_ms = int(time.time() * 1000)
    last = None
    for base in ("https://api-singapore.klingai.com", "https://api.klingai.com"):
        q = urllib.parse.urlencode({"start_time": now_ms - 90 * 86400000, "end_time": now_ms})
        st, body = http("GET", f"{base}/account/costs?{q}", h)
        if st == 200 and isinstance(body, dict) and body.get("code", 0) == 0:
            packs = (body.get("data") or {}).get("resource_pack_subscribe_infos") or []
            desc = "; ".join(f"{p.get('resource_pack_name')}: {p.get('remaining_quantity')} of {p.get('total_quantity')} left ({p.get('status')})"
                             for p in packs) or "no packs listed"
            with open("kling_base.txt", "w") as f:
                f.write(base)
            return report("Kling API", True, f"{base.split('//')[1]}: {desc}")
        last = f"{base.split('//')[1]} HTTP {st}: {short_err(body)}"
    report("Kling API", False, last)


def check_anthropic():
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        return report("Claude API (fact-check)", None, "not added; Gemini will do the fact-check pass")
    st, body = http("GET", "https://api.anthropic.com/v1/models",
                    {"x-api-key": key, "anthropic-version": "2023-06-01"})
    report("Claude API (fact-check)", st == 200, "works" if st == 200 else f"HTTP {st}: {short_err(body)}")


def main():
    missing = [k for k in REQUIRED if not os.environ.get(k)]
    for k in missing:
        report(k, False, "secret missing or empty")
    for fn in (check_gemini, check_gemini_billing, check_deepinfra, check_cloudflare, check_abhibots, check_elevenlabs, check_youtube, check_drive, check_kling, check_anthropic):
        try:
            fn()
        except Exception as e:  # noqa: BLE001
            report(fn.__name__.replace("check_", ""), False, f"{type(e).__name__}: {str(e)[:200]}")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as f:
            f.write("## Pre-flight check\n\n| Service | Status | Detail |\n|---|---|---|\n")
            for n, ok, d in rows:
                f.write(f"| {n} | {({True: 'OK', False: 'FAIL', None: 'SKIP'})[ok]} | {d.replace('|', '/')} |\n")
    with open("preflight.json", "w") as f:
        json.dump([{"service": n, "ok": ok, "detail": d} for n, ok, d in rows], f, indent=1)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

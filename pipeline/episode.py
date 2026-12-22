"""Make one documentary episode end to end. Each stage writes a file in the work folder and is
skipped when that file already exists, so a failed run resumes where it stopped.

usage: python3 episode.py <channel> <work_dir> [topic]
"""
import concurrent.futures as cf
import datetime
import json
import os
import re
import subprocess
import sys
import threading
import time
import urllib.parse

import lib
from channels import BANNED_PHRASES, CHANNELS, COMMON_RULES
from lib import log

CH_KEY = sys.argv[1]
WORK = os.path.abspath(sys.argv[2])
TOPIC_IN = sys.argv[3] if len(sys.argv) > 3 else ""
CH = CHANNELS[CH_KEY]
import channels as _channels  # noqa: E402
CH = _channels.with_trial(CH)
lib.GEMINI_BUDGET_INR = max(lib.GEMINI_BUDGET_INR, float(CH.get("gemini_budget", 0)))
ART2D = CH.get("art") == "2d"
# Every picture from the good model, ordered in half-price batches. The fast FLUX model spoiled the photoreal films
# (109 of 111 winter pictures were rejected on 22 Dec 2026), so no long film uses it any more.
HQ = ART2D or bool(CH.get("hq_images"))
VEO = CH.get("motion") == "opening"
os.makedirs(WORK, exist_ok=True)
for d in ("images", "clips", "audio"):
    os.makedirs(os.path.join(WORK, d), exist_ok=True)


def P(*a):
    return os.path.join(WORK, *a)


def approved_script():
    """A script the owner has already approved (repo path in SCRIPT_FILE): used word for word, never rewritten."""
    rel = os.environ.get("SCRIPT_FILE", "").strip()
    if not rel:
        return None
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", rel)
    with open(path, encoding="utf-8") as f:
        a = json.load(f)
    assert a.get("hook") and a.get("chapters"), "approved script needs hook and chapters"
    return a


def load(name):
    with open(P(name)) as f:
        return json.load(f)


def save(name, obj):
    tmp = P(name + ".tmp")
    with open(tmp, "w") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, P(name))


def stage(name):
    def deco(fn):
        def run():
            if os.path.exists(P(name)):
                log(f"skip {name} (done)")
                return load(name) if name.endswith(".json") else None
            log(f"=== {fn.__name__} ===")
            t0 = time.time()
            out = fn()
            log(f"=== {fn.__name__} done in {time.time() - t0:.0f}s ===")
            return out
        return run
    return deco


# ---------------------------------------------------------------- competitors
def yt_top(query, n=8, lang=None):
    key = os.environ["YOUTUBE_API_KEY"]
    params = {"part": "snippet", "q": query, "type": "video", "maxResults": 25, "order": "viewCount",
              "videoDuration": "long", "key": key}
    if lang == "hi":
        params.update({"regionCode": "IN", "relevanceLanguage": "hi"})
    else:
        params.update({"regionCode": "US", "relevanceLanguage": "en"})
    r = lib.http("GET", "https://www.googleapis.com/youtube/v3/search?" + urllib.parse.urlencode(params))
    ids = [i["id"]["videoId"] for i in r.get("items", [])]
    if not ids:
        return []
    v = lib.http("GET", "https://www.googleapis.com/youtube/v3/videos?" + urllib.parse.urlencode(
        {"part": "snippet,statistics,contentDetails", "id": ",".join(ids), "key": key}))
    subs = {}
    try:
        chs = list({it["snippet"]["channelId"] for it in v.get("items", [])})[:50]
        c = lib.http("GET", "https://www.googleapis.com/youtube/v3/channels?" + urllib.parse.urlencode(
            {"part": "statistics", "id": ",".join(chs), "key": key}))
        subs = {it["id"]: int(it.get("statistics", {}).get("subscriberCount", 0) or 0) for it in c.get("items", [])}
    except Exception as e:  # noqa: BLE001
        log("channel sizes unavailable:", e)
    out = []
    for it in v.get("items", []):
        out.append({"title": it["snippet"]["title"], "channel": it["snippet"]["channelTitle"],
                    "subs": subs.get(it["snippet"]["channelId"]),
                    "views": int(it["statistics"].get("viewCount", 0)),
                    "published": it["snippet"]["publishedAt"][:10],
                    "duration": it["contentDetails"]["duration"],
                    "thumb": it["snippet"]["thumbnails"].get("high", {}).get("url", "")})
    out.sort(key=lambda x: -x["views"])
    # always keep small-channel breakouts in the list: they show what YouTube pushes to new viewers right now
    top = out[:n]
    top += [x for x in out[n:] if x.get("subs") is not None and x["subs"] < 50_000 and x["views"] >= 5 * max(x["subs"], 1)][:4]
    return top


# ---------------------------------------------------------------- 1. brief
@stage("brief.json")
def make_brief():
    topic = TOPIC_IN
    try:
        comp = yt_top(topic, lang=CH["lang_code"])
    except Exception as e:  # noqa: BLE001  (YouTube quota out: write the brief without competitor list)
        log("competitor lookup skipped:", e)
        comp = []
    def _tag(c):
        sub = c.get("subs")
        if sub is not None and sub < 50_000 and c["views"] >= 5 * max(sub, 1):
            return f" | SMALL CHANNEL BREAKOUT ({sub:,} subscribers)"
        return f" | {sub:,} subscribers" if sub is not None else ""
    comp_txt = "\n".join(f"- {c['title']} | {c['channel']} | {c['views']:,} views | {c['published']} | {c['duration']}{_tag(c)}"
                         for c in comp)
    prompt = f"""You are the head of content for the YouTube channel "{CH['name']}" ({CH['language']}; audience: {CH['audience']}).
Winning lanes for this channel: {CH['lanes']}.
{('Required format (chapters follow it): ' + CH['format']) if CH.get('format') else ''}
Topic for this episode: {topic}

The most-viewed long videos on this topic right now:
{comp_txt or '(none found)'}

Plan the episode to beat them. Find an angle that is more specific, more surprising and more emotional than theirs while staying 100% factual.
The angle and title must NOT repeat the framing of any video listed above: viewers must see a clearly different promise.
Videos marked SMALL CHANNEL BREAKOUT got their views without an existing audience, so their packaging is what YouTube is
pushing to new viewers right now. Study WHY they worked (the kind of curiosity, the promise, word choice, how specific
they are, what the thumbnail would show) and apply that pattern to our own original angle, title and thumbnail.
Never copy their words, title or thumbnail idea.
Return JSON:
{{"topic": "...", "angle": "one sentence: the specific promise of this video",
 "title": "best title ({CH['title_rules']})", "title_alternatives": ["...", "..."],
 "thumbnail_scene": "English description of the thumbnail image (no text in it): {CH['thumb_rules']}",
 "thumbnail_words": ["2-4 huge words for the thumbnail in {CH['language']}", "the word to colour yellow"],
 "hook_idea": "the cinematic opening scene or broken belief for the first 30 seconds",
 "minutes": "whole number between {round(CH['minutes'] * 0.8)} and {round(CH['minutes'] * 1.15)}: how long this story deserves (rich stories longer, thin ones shorter)",
 "distinctive_facts": ["4-6 specific, surprising facts about this topic that typical videos leave out: each with a name, date, number, document or place; they will be verified in research"],
 "chapter_questions": ["{('exactly ' + str(CH['chapters'])) if os.environ.get('TEST_MINUTES') else ('between ' + str(max(4, CH['chapters'] - 2)) + ' and ' + str(CH['chapters'] + 1))} chapter titles (as many as the story naturally needs) {'(2-5 word titles in time order, e.g. The Oil Boy, The Octopus)' if CH_KEY == 'fullarc' else 'written as gripping questions'} in {CH['language']}"],
 "research_questions": ["12-18 specific factual questions the research must answer"]}}"""
    brief = lib.gemini(prompt, json_out=True, temperature=0.9)
    try:
        m = float(brief.get("minutes") or CH["minutes"])
    except (TypeError, ValueError):
        m = CH["minutes"]
    brief["minutes"] = max(CH["minutes"] * 0.8, min(CH["minutes"] * 1.15, m))
    brief["competitors"] = comp
    ap = approved_script()
    if ap:
        for k in ("title", "title_alternatives", "thumbnail_scene", "thumbnail_words"):
            if ap.get(k):
                brief[k] = ap[k]
        brief["chapter_questions"] = [c["title"] for c in ap["chapters"]]
        n = len(ap["hook"].split()) + sum(len(c["text"].split()) for c in ap["chapters"])
        brief["minutes"] = round(n / CH["wpm"], 1)
        brief["approved_script"] = True
        log(f"approved script: {n} words, about {brief['minutes']} minutes; title and chapters taken from it")
    save("brief.json", brief)
    return brief


# ---------------------------------------------------------------- 2. research
@stage("research.json")
def research():
    b = load("brief.json")
    qs = list(b["research_questions"]) + [f"Verify with a specific source (document, book, newspaper, court or company record): {f}"
                                          for f in b.get("distinctive_facts", [])]
    notes, sources = [], []
    groups = [qs[i:i + 4] for i in range(0, len(qs), 4)]
    for g in groups:
        q = "\n".join(f"- {x}" for x in g)
        text, src = lib.gemini(
            f"Research for a history documentary about: {b['topic']} (angle: {b['angle']}).\n"
            f"Answer each question with precise facts: names, dates, numbers, places, and what is debated. "
            f"Say clearly when something is uncertain, legendary or disputed. Be thorough.\n{q}",
            search=True, temperature=0.3)
        notes.append(text)
        sources.extend(src)
    seen, uniq = set(), []
    for s in sources:
        if s["url"] and s["url"] not in seen:
            seen.add(s["url"])
            uniq.append(s)
    r = {"notes": "\n\n".join(notes), "sources": uniq}
    save("research.json", r)
    return r


# ---------------------------------------------------------------- 3. script
def words(t):
    return len(re.findall(r"\S+", t))


@stage("script_draft.json")
def write_script():
    ap = approved_script()
    if ap:
        s = {"hook": ap["hook"].strip(), "chapters": [{"title": c["title"], "card": c.get("card", ""), "text": c["text"].strip()} for c in ap["chapters"]]}
        save("script_draft.json", s)
        log("script: using the approved script word for word")
        return s
    b, r = load("brief.json"), load("research.json")
    mins = CH["minutes"] if os.environ.get("TEST_MINUTES") else (b.get("minutes") or CH["minutes"])
    total = mins * CH["wpm"]
    facts = "\n".join(f"- {f}" for f in b.get("distinctive_facts", []))
    n = len(b["chapter_questions"])
    per = int((total - 180) / n)
    system = (f"You write scripts for the YouTube documentary channel {CH['name']}. Language and style: {CH['style']}\n"
              f"{('Format: ' + CH['format'] + chr(10)) if CH.get('format') else ''}"
              f"Rules:{COMMON_RULES}\nWrite only narration text: no headings, stage directions, sound cues, or brackets.")
    hook = lib.gemini(
        f"""Write the opening of the documentary "{b['title']}" ({CH['language']}).
Angle: {b['angle']}
Hook idea: {b['hook_idea']}
Research notes:
{r['notes'][:24000]}

The opening is about {120 if os.environ.get("TEST_MINUTES") else 185} words and must:
1. Start instantly inside a vivid scene or by breaking a common belief - a year, a place, one person, one physical detail. No greeting, no channel name.
2. Deliver a twist within 30 seconds that makes leaving impossible.
3. Promise what the viewer will understand by the end (a specific payoff).
4. Then one short line naturally inviting them to stay.
5. Open on people in a moment (a day or date, a place, someone doing something), not on a list of figures. For a
   business-model topic use one typical owner described by role and city (never an invented name presented as a real person).
6. At most two numbers in the first 30 seconds. Never stack costs or statistics in the opening.
7. Do NOT give away the answer in the opening (the final profit, the outcome, who won). Show the contradiction, then hold the answer back.
8. Ask the central question out loud once, in the viewer's words, before the opening ends. Never announce the video
   ("today we will...", "in this video...", "let us decode..."). Very short sentences.
{('CHANNEL RULES FOR THE OPENING (they win over the length and number rules above): ' + CH['opening_rules']) if CH.get('opening_rules') else ''}
Return only the narration.""", system=system, temperature=0.9)
    # hook gate
    for _ in range(2):
        g = lib.gemini(f"""Rate this YouTube documentary opening for a {CH['language']} audience ({CH['audience']}).
Score 1-10 for: instant intrigue in the first sentence, twist within 30 seconds, clear payoff promise, natural spoken language,
and holding the answer back (score 3 or less if the opening already reveals the final answer or outcome, lists more than two
numbers in its first 60 words, or announces what the video will do).
Return JSON {{"score": <lowest of the five>, "fix": "what to change"}}.
Opening:
{hook}""", model=lib.FAST_MODEL, json_out=True, temperature=0.2)
        if g.get("score", 0) >= 8:
            break
        hook = lib.gemini(f"Rewrite this opening to fix: {g.get('fix')}\nKeep the same facts and language.\n\n{hook}\n\n"
                          "Return only the narration.", system=system, temperature=0.8)
    chapters = []
    prev_tail = hook[-600:]
    for i, q in enumerate(b["chapter_questions"]):
        extra = ""
        if i == 0:
            extra = f"Near the end of this chapter include this subscribe line naturally: {CH['subscribe']}\n"
        if i == n - 1:
            extra = "This is the final chapter: answer the big question from the opening, end with a memorable closing thought.\n"
        text = lib.gemini(f"""Documentary: "{b['title']}" - angle: {b['angle']}
All chapter questions: {json.dumps(b['chapter_questions'], ensure_ascii=False)}
Now write chapter {i + 1}: "{q}" - about {per} words ({CH['language']}).
- Open with a question or a small scene, build tension, reveal facts step by step.
- End with an open loop that makes the viewer need the next chapter (except the final chapter).
- Use only facts from the research notes. Mark nothing as certain that the notes call uncertain.
- Weave in any of these distinctive facts that belong to this chapter AND that the research notes confirm (skip any the notes do not confirm):
{facts}
- Continue naturally from the previous text (do not repeat it): "...{prev_tail}"
{extra}
Research notes:
{r['notes'][:30000]}

Return only the narration for this chapter.""", system=system, temperature=0.85)
        chapters.append({"title": q, "text": text.strip()})
        prev_tail = text[-600:]
        log(f"chapter {i + 1}: {words(text)} words")
    s = {"hook": hook.strip(), "chapters": chapters}
    save("script_draft.json", s)
    return s


@stage("script.json")
def fact_check():
    if approved_script():
        s = load("script_draft.json")
        s["factcheck_changes"] = []
        s["total_words"] = words(s["hook"]) + sum(words(c["text"]) for c in s["chapters"])
        save("script.json", s)
        log(f"fact-check skipped: approved script kept as written; {s['total_words']} words")
        return s
    s, r = load("script_draft.json"), load("research.json")
    system = ("You are a strict history fact-checker for a documentary. You receive research notes (with the web sources "
              "they came from) and one section of narration. Correct every claim that the notes do not support or that is "
              "wrong: fix it if the notes give the right fact, otherwise soften it ('it is believed', 'historians debate') "
              "or remove it. Myths must be framed as myths. Keep the language, style, length and storytelling exactly; change "
              "only what is needed. Return JSON {\"text\": \"corrected narration\", \"changes\": [\"short list of what you fixed\"]}.")
    notes = r["notes"][:60000]
    srcs = "\n".join(f"- {x['title']} {x['url']}" for x in r["sources"][:60])

    def check(label, text):
        prompt = f"Research notes:\n{notes}\n\nSources:\n{srcs}\n\nSection ({label}):\n{text}"
        out = None
        try:
            raw = lib.claude(prompt, system=system)
            out = lib.parse_json(raw) if raw else None
        except Exception as e:  # noqa: BLE001
            log("claude fact-check failed, using gemini:", e)
        if not out:
            out = lib.gemini(prompt, system=system, json_out=True, temperature=0.1)
        return out

    log_changes = []
    h = check("opening", s["hook"])
    s["hook"] = h["text"].strip()
    log_changes += h.get("changes", [])
    for c in s["chapters"]:
        o = check(c["title"], c["text"])
        c["text"] = o["text"].strip()
        log_changes += o.get("changes", [])
    # remove generic AI phrasing so the narration sounds like this channel, not like every AI channel
    def clean(text):
        sents = SENT.split(text)
        out = []
        for x in sents:
            if any(bp in x.lower() for bp in BANNED_PHRASES):
                y = lib.gemini(f"Rewrite this one sentence in {CH['language']} so it says the same thing with concrete, plain "
                               f"words and none of these phrases: {', '.join(BANNED_PHRASES)}. Style: {CH['style']}\n\n{x}\n\n"
                               "Return only the sentence.", model=lib.FAST_MODEL, temperature=0.5).strip()
                log("rewrote generic phrase:", x[:70], "->", y[:70])
                x = y or x
            out.append(x)
        return " ".join(out)
    s["hook"] = clean(s["hook"])
    for c in s["chapters"]:
        c["text"] = clean(c["text"])
    s["factcheck_changes"] = log_changes
    s["total_words"] = words(s["hook"]) + sum(words(c["text"]) for c in s["chapters"])
    save("script.json", s)
    log(f"fact-check: {len(log_changes)} fixes; {s['total_words']} words")
    return s


# ---------------------------------------------------------------- 4. beats + visual plan
SENT = re.compile(r"(?<=[\.\?\!।॥])\s+")


def split_beats(text, max_words=30):
    sents = [x.strip() for x in SENT.split(text) if x.strip()]
    beats, cur = [], ""
    for s in sents:
        if cur and words(cur) + words(s) > max_words:
            beats.append(cur)
            cur = s
        else:
            cur = (cur + " " + s).strip()
        while words(cur) > max_words * 1.6:
            parts = cur.split(" ")
            beats.append(" ".join(parts[:max_words]))
            cur = " ".join(parts[max_words:])
    if cur:
        beats.append(cur)
    return beats


@stage("visual_rules.json")
def visual_rules():
    b, r = load("brief.json"), load("research.json")
    v = lib.gemini(f"""From these research notes about "{b['topic']}", list the visual facts an illustrator must get right
and the common mistakes to avoid (architecture style and how it was built, landscape and vegetation of the region,
clothing and tools of the period, what did NOT exist then). Be concrete.
Return JSON {{"rules": ["...", "..."]}} with 8-14 short rules in English.
Notes:
{r['notes'][:20000]}""", model=lib.FAST_MODEL, json_out=True, temperature=0.2)
    out = {"rules": v.get("rules", []) if isinstance(v, dict) else v}
    save("visual_rules.json", out)
    return out


@stage("plan.json")
def plan_visuals():
    s, b = load("script.json"), load("brief.json")
    rules = "\n".join("- " + x for x in load("visual_rules.json")["rules"])
    sections = [{"title": "", "text": s["hook"]}] + s["chapters"]
    plan = {"sections": [], "moving_opening": VEO}
    kc = "0" if VEO else os.environ.get("KLING_CLIPS", "auto")
    if VEO:
        os.environ["KLING_CLIPS"] = "0"
    if kc == "auto":
        try:
            kc = lib.kling_budget_clips()
        except Exception as e:  # noqa: BLE001
            log("could not read Kling balance, using 6 clips:", e)
            kc = 6
        os.environ["KLING_CLIPS"] = str(kc)
        log("kling clips for this video:", kc)
    kling_left = int(kc)
    # clips go where retention is decided: the hook and the first chapter
    kling_upto = int(os.environ.get("KLING_SECTIONS", str(max(1, kling_left // 3))))
    if kling_left > 0:
        kling_left -= 1  # reserved for the opening shot
    cast, cast_note = [], ""
    if ART2D:
        try:
            res = lib.gemini(
                f"This documentary is drawn as a 2D illustrated film: \"{b['title']}\" ({b['angle']}).\nScript:\n"
                + "\n".join(x["text"] for x in sections)[:9000] +
                "\n\nPick the 3 to 5 recurring characters the pictures need: the main person or people of the story, "
                "the rival or opposing figure if there is one, and one ordinary person of that place and time who stands in "
                "for the viewer. Each is an ORIGINAL drawn character who plays the role - never the likeness, face or "
                "recognisable features of any real person, living or dead; give the role, not a real name. Describe each "
                "so an artist draws the same person every time: age, build, face shape, hair, one or two signature "
                "clothes with exact colours, one distinguishing detail. "
                'Return JSON {"cast": [{"id": "short_lowercase_id", "role": "who they are in the story", '
                '"look": "40-60 word fixed description"}]}', model=lib.FAST_MODEL, json_out=True, temperature=0.6)
            for c in (res.get("cast") or [])[:5]:
                if c.get("id") and c.get("look"):
                    cast.append({"id": re.sub(r"[^a-z0-9_]", "", str(c["id"]).lower())[:20] or f"c{len(cast)}",
                                 "role": str(c.get("role", ""))[:120], "look": str(c["look"])[:500]})
        except Exception as e:  # noqa: BLE001
            log("cast planning failed, drawing without recurring characters:", str(e)[:150])
        save("cast.json", cast)
        log("2D cast:", ", ".join(f"{c['id']} ({c['role'][:40]})" for c in cast) or "none")
        if cast:
            cast_note = ("This film is DRAWN in 2D illustration with these recurring characters:\n"
                         + "\n".join(f"- {c['id']}: {c['role']}" for c in cast)
                         + '\nFor every beat add "cast": [ids of the characters visible in that picture] (empty list for '
                         "pictures of places, products, money, charts-without-text or crowds). Show a character in about "
                         "half of the beats; in the prompt call them by role, say what they are doing and their emotion. "
                         'Never use "photo" in this film. Never ask for maps with place names, labelled charts or documents with '
                         "readable writing: show the idea with people, objects and money instead.\n")
    for si, sec in enumerate(sections):
        beats = split_beats(sec["text"], CH.get("opening_beat_words", 30) if si == 0 else 30)
        numbered = "\n".join(f"{i + 1}. {t}" for i, t in enumerate(beats))
        res = lib.gemini(f"""{cast_note}You are the visual director of a premium history documentary: "{b['title']}" ({b['angle']}).
For each numbered narration beat below, write one image prompt (in English) that shows EXACTLY what that line is about,
historically accurate for the place and period. Follow these visual facts strictly:
{rules}
Vary shot types (wide establishing, medium, close-up detail, aerial, people at work,
artifacts, maps-like aerial views). Keep characters and places consistent across beats. No text in images. No real living people.
Mark "kling": true only for the 1-2 most dramatic beats in this section that truly need real motion (construction, crowds, fire,
water, storms, battles at a distance). Optionally add "stamp": a short place/year caption in {CH.get('screen_language', CH['language'])} when the place or era changes.
When a real photograph would show the line best, add "photo": a short English Wikimedia Commons search query. Use it for
(a) real monuments, sites, artifacts, inscriptions and landscapes that exist today (e.g. "Kailasa temple Ellora"), and
(b) for events after about 1850: genuine period photographs of the actual people, places, newspapers and documents
(e.g. "Al Capone 1930 photograph", "Chicago Tribune 1929 front page", "Henry Ford Model T factory 1913").
Real archival material makes the film feel authentic: use it for up to {CH.get('photo_share', 40)}% of the beats where it exists, never for
reconstructed scenes of people before photography. {CH.get('photo_note', '')}
Write "photo" as 2-4 words: the proper name plus what it is ("Petra Treasury facade", "Etruscan bronze mirror",
"Carthage Tophet stelae", "Hittite Lion Gate Hattusa"). Add "photo_kind": "site" for places, ruins, buildings and
landscapes, or "object" for artefacts, statues, pottery, jewellery, coins, tablets and inscriptions kept in museums.
Return JSON {{"beats": [{{"n": 1, "prompt": "...", "kling": false, "motion": "short camera move for Kling if kling", "stamp": "", "photo": "", "photo_kind": ""}}]}}
with exactly {len(beats)} items.

Beats:
{numbered}""", model=lib.FAST_MODEL, json_out=True, temperature=0.7)
        items = res.get("beats", []) if isinstance(res, dict) else res
        out = []
        for i, t in enumerate(beats):
            it = items[i] if i < len(items) else {}
            k = bool(it.get("kling")) and kling_left > 0 and si <= kling_upto and not (si == 0 and i == 0)
            if k:
                kling_left -= 1
            out.append({"text": t, "prompt": it.get("prompt") or b["thumbnail_scene"], "kling": k,
                        "motion": it.get("motion", ""), "stamp": it.get("stamp", ""),
                        "cast": [c for c in (it.get("cast") or []) if c in {x["id"] for x in cast}][:3],
                        "photo": "" if (k or ART2D) else (it.get("photo") or ""),
                        "photo_kind": (it.get("photo_kind") or "site") if not k else ""})
        # always give the opening a hero shot
        if si == 0 and out and int(os.environ.get("KLING_CLIPS", "4")) > 0:
            out[0]["kling"] = True
            out[0]["photo"] = ""
            out[0]["motion"] = out[0]["motion"] or "slow cinematic push in"
        plan["sections"].append({"title": sec["title"], "card": sec.get("card", ""), "beats": out})
    screen = CH.get("screen_language")
    if screen and screen != CH["language"]:
        need = [i for i, x in enumerate(plan["sections"]) if not x.get("card")]
        if need:
            res = lib.gemini(f"""Translate these {CH['language']} chapter titles of a business documentary into short, punchy
{screen} chapter cards for the screen (2-7 words each, title case, keep names and numbers). Return JSON {{"cards": [...]}}
with exactly {len(need)} items in the same order.
{json.dumps([plan["sections"][i]["title"] for i in need], ensure_ascii=False)}""", model=lib.FAST_MODEL, json_out=True, temperature=0.3)
            cards = res.get("cards", []) if isinstance(res, dict) else res
            for j, i in enumerate(need):
                if j < len(cards) and str(cards[j]).strip():
                    plan["sections"][i]["card"] = str(cards[j]).strip()
        log("screen cards:", " | ".join(x.get("card", "") for x in plan["sections"][1:]))
    save("plan.json", plan)
    return plan


# ---------------------------------------------------------------- 5. voice
def pick_hindi_voice():
    vid = os.environ.get("HINDI_VOICE_ID")
    if vid:
        return vid
    h = {"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}
    mine = lib.http("GET", f"{lib.XI}/voices", h).get("voices", [])
    for v in mine:
        lab = json.dumps(v.get("labels", {})).lower() + v.get("name", "").lower()
        if ("hindi" in lab or '"hi"' in lab) and "male" in lab and "female" not in lab:
            log("hindi voice (own):", v["name"])
            return v["voice_id"]
    q = urllib.parse.urlencode({"language": "hi", "gender": "male", "page_size": 30, "sort": "cloned_by_count",
                                "category": "professional"})
    shared = lib.http("GET", f"{lib.XI}/shared-voices?{q}", h).get("voices", [])
    good = [v for v in shared if any(k in (v.get("use_case") or "") for k in ("narrat", "informative", "documentary"))] or shared
    if not good:
        raise RuntimeError("no Hindi voice found in the ElevenLabs library")
    v = good[0]
    log("hindi voice (library):", v.get("name"), v.get("use_case"), v.get("cloned_by_count"))
    try:
        r = lib.http("POST", f"{lib.XI}/voices/add/{v['public_owner_id']}/{v['voice_id']}", h,
                     {"new_name": "Dimeline Hindi Narrator"})
        return r.get("voice_id", v["voice_id"])
    except lib.HttpError as e:
        log("could not add library voice, trying it directly:", e)
        return v["voice_id"]


def chunks_of(text, limit=1800):
    sents = [x for x in SENT.split(text) if x.strip()]
    out, cur = [], ""
    for s in sents:
        if cur and len(cur) + len(s) + 1 > limit:
            out.append(cur)
            cur = s
        else:
            cur = (cur + " " + s).strip()
    if cur:
        out.append(cur)
    return out


def mp3_seconds(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def said(beat):
    """The words sent to the voice. For Hindi this is the all-Devanagari reading; captions keep beat["text"]."""
    return beat.get("say") or beat["text"]


def spoken_text(plan):
    """Hindi voices stumble on lines that mix Latin letters into Devanagari: they repeat the English word or
    read it twice. So every such line gets a reading copy with English words spelled in Devanagari and
    figures written as Hindi words. Pictures, captions and timing still follow beat["text"]."""
    if CH.get("lang_code") != "hi":
        return
    need = [b for sec in plan["sections"] for b in sec["beats"]
            if not b.get("say") and re.search(r"[A-Za-z0-9₹%$]", b["text"])]
    if not need:
        return
    fixed = 0
    for i in range(0, len(need), 20):
        batch = need[i:i + 20]
        try:
            out = lib.gemini(
                "These are lines of Hindi narration for a text-to-speech voice. Rewrite each line so it is written "
                "ONLY in Devanagari, exactly as it should be spoken aloud:\n"
                "- every English word, brand or name in Latin letters is spelled in Devanagari the way Indians say it "
                "(IndiGo -> इंडिगो, market share -> मार्केट शेयर, CEO -> सीईओ, IPO -> आईपीओ);\n"
                "- every number, year, percentage and money amount is written out in Hindi words "
                "(₹24,000 crore -> चौबीस हज़ार करोड़ रुपये, 2019 -> दो हज़ार उन्नीस, 60% -> साठ प्रतिशत);\n"
                "- say each word once: never give a word in both scripts, no brackets, no explanations;\n"
                "- change nothing else: same words, same order, same meaning, same punctuation.\n"
                f"Return a JSON array of exactly {len(batch)} strings, in the same order.\n\n"
                + json.dumps([b["text"] for b in batch], ensure_ascii=False),
                model=lib.FAST_MODEL, json_out=True, temperature=0.1)
        except Exception as e:  # noqa: BLE001
            log("spoken-text pass failed for a batch, voicing those lines as written:", str(e)[:120])
            continue
        if not isinstance(out, list) or len(out) != len(batch):
            log("spoken-text pass returned the wrong number of lines; voicing that batch as written")
            continue
        for b, t in zip(batch, out):
            t = (t or "").strip() if isinstance(t, str) else ""
            # keep it only if it is clean and about the same length as the line it replaces
            if t and not re.search(r"[A-Za-z]", t) and 0.6 <= len(t) / max(1, len(b["text"])) <= 2.2:
                b["say"] = t
                fixed += 1
    save("plan.json", plan)
    log(f"spoken text: {fixed} of {len(need)} mixed-script lines rewritten in Devanagari for the voice")


@stage("timing.json")
def voice():
    plan = load("plan.json")
    spoken_text(plan)
    engine = "elevenlabs"
    voice_id = None
    try:
        voice_id = pick_hindi_voice() if CH_KEY == "dimeline" else (os.environ.get(CH["voice_env"]) or CH["voice_default"])
    except Exception as e:  # noqa: BLE001
        log("ElevenLabs voice lookup failed, using Gemini voice:", e)
        engine = "gemini"
    if os.environ.get("ABHIBOTS_API_KEY") and voice_id and os.environ.get("VOICE_ENGINE") != "elevenlabs":
        engine = "abhibots"
    if os.environ.get("VOICE_ENGINE") == "gemini":
        engine = "gemini"
    t_start = int(time.time()) - 5
    try:
        out = _voice_run(plan, engine, voice_id)
    except lib.HttpError as e:
        if engine in ("elevenlabs", "abhibots") and (e.code in (401, 402, 403, 429) or "quota" in str(e)):
            import shutil
            shutil.rmtree(P("audio"), ignore_errors=True)
            os.makedirs(P("audio"), exist_ok=True)
            nxt = "elevenlabs" if engine == "abhibots" else "gemini"
            log(f"{engine} failed ({e.code}); switching the whole video to {nxt}")
            try:
                out = _voice_run(plan, nxt, voice_id if nxt == "elevenlabs" else None)
            except lib.HttpError:
                shutil.rmtree(P("audio"), ignore_errors=True)
                os.makedirs(P("audio"), exist_ok=True)
                out = _voice_run(plan, "gemini", None)
        else:
            raise
    if out["engine"] == "elevenlabs":
        ids = lib.xi_history_ids_since(t_start)
        deleted = lib.xi_delete_history(ids)
        log(f"deleted {deleted}/{len(ids)} ElevenLabs history items")
    save("timing.json", out)
    return out


def _voice_run(plan, engine, voice_id):
    gap = {"elevenlabs": 0.35, "abhibots": 0.22}.get(engine, 0.12)
    parts, timing, cursor = [], [], 0.0
    gvoice = os.environ.get("GEMINI_VOICE", "Charon" if CH_KEY == "dimeline" else "Algenib")
    style = ("Read this as a gripping, warm Hindi documentary narrator - natural spoken Hindi, confident, with "
             "rising tension and natural pauses:" if CH_KEY == "dimeline" else
             "Read this as a confident, gripping American history-documentary narrator with natural pauses:")
    for si, sec in enumerate(plan["sections"]):
        if engine in ("gemini", "abhibots"):
            # one call per beat keeps the pictures exactly in sync
            def one(bi):
                if engine == "abhibots":
                    path = P("audio", f"a{si:02d}_{bi:03d}.mp3")
                    if not os.path.exists(path):
                        lib.abhi_tts(said(sec["beats"][bi]), voice_id, path)
                    tempo = float(CH.get("voice_tempo") or 1)
                    if tempo != 1:  # same voice and pitch, spoken a little faster
                        fast = P("audio", f"t{si:02d}_{bi:03d}.wav")
                        if not os.path.exists(fast):
                            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-af", f"atempo={tempo}",
                                            "-ar", "44100", "-ac", "1", fast], check=True)
                        return fast
                    return path
                path = P("audio", f"g{si:02d}_{bi:03d}.wav")
                if not os.path.exists(path):
                    lib.gemini_tts(said(sec["beats"][bi]), gvoice, style, path)
                return path
            with cf.ThreadPoolExecutor(4) as ex:
                paths = list(ex.map(one, range(len(sec["beats"]))))
            for bi, path in enumerate(paths):
                timing.append({"s": si, "b": bi, "start": cursor})
                parts.append(path)
                cursor += mp3_seconds(path) + gap
        else:
            groups, cur, curlen = [], [], 0
            for bi, beat in enumerate(sec["beats"]):
                if cur and curlen + len(said(beat)) > 1800:
                    groups.append(cur)
                    cur, curlen = [], 0
                cur.append(bi)
                curlen += len(said(beat)) + 1
            if cur:
                groups.append(cur)
            for gi, g in enumerate(groups):
                gtext = " ".join(said(sec["beats"][i]) for i in g)
                path = P("audio", f"s{si:02d}_{gi:02d}.mp3")
                align_path = path + ".json"
                if not os.path.exists(path):
                    audio, align, _ = lib.tts(gtext, voice_id, language=CH["lang_code"])
                    with open(path, "wb") as f:
                        f.write(audio)
                    with open(align_path, "w") as f:
                        json.dump(align, f)
                with open(align_path) as f:
                    align = json.load(f)
                dur = mp3_seconds(path)
                starts = align.get("character_start_times_seconds") or []
                pos = 0
                for i in g:
                    t = said(sec["beats"][i])
                    st = starts[min(pos, len(starts) - 1)] if starts else dur * pos / max(1, len(gtext))
                    timing.append({"s": si, "b": i, "start": cursor + st})
                    pos += len(t) + 1
                parts.append(path)
                cursor += dur + gap
        if si < len(plan["sections"]) - 1:
            cursor += 0.6
            parts.append("PAUSE")
    for k, t in enumerate(timing):
        t["end"] = timing[k + 1]["start"] if k + 1 < len(timing) else cursor
    lst = P("audio", "list.txt")
    silence = P("audio", "silence.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t",
                    str(gap), silence], check=True)
    long_sil = P("audio", "silence_long.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t",
                    "0.6", long_sil], check=True)
    # normalise every part to the same format so concat is clean
    norm = []
    for k, p_ in enumerate(parts):
        if p_ == "PAUSE":
            norm.append(long_sil)
            continue
        q = P("audio", f"n{k:04d}.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p_, "-ar", "44100", "-ac", "1", q], check=True)
        norm += [q, silence]
    with open(lst, "w") as f:
        for p_ in norm:
            f.write(f"file '{p_}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "44100", "-ac", "1", "-c:a", "libmp3lame",
                    "-b:a", "160k", P("narration.mp3")], check=True)
    real = mp3_seconds(P("narration.mp3"))
    scale = real / cursor if cursor else 1
    for t in timing:
        t["start"] *= scale
        t["end"] *= scale
    log(f"narration {real / 60:.1f} min with {engine}")
    return {"engine": engine, "voice_id": voice_id, "duration": real, "beats": timing}


# ---------------------------------------------------------------- 6. images
def beat_list():
    plan = load("plan.json")
    out = []
    for si, sec in enumerate(plan["sections"]):
        for bi, beat in enumerate(sec["beats"]):
            out.append((si, bi, beat))
    return out


_CAST = {"n": 0, "lock": threading.Lock()}


def styled(core, facts):
    """The full picture prompt. A drawn film leads with the style, because the fast model obeys the first words most."""
    if ART2D:
        return ("Flat 2D cartoon illustration, hand-drawn with bold black ink outlines and flat cel-shaded colours, "
                f"one single full-frame scene, of: {core}. {CH['image_style']}. Drawn, never photographic or 3D. No "
                "panel borders, no split screen. No words, letters, numbers or labels anywhere in the picture - "
                "signs, packets, papers, screens and maps are left blank. Well lit, never a black background")
    return f"{core}. {facts + '. ' if facts else ''}{CH['image_style']}. Well lit, never a black background"


def cast_sheets():
    """One reference drawing per recurring character, so the same person looks the same in every picture."""
    if not ART2D or not os.path.exists(P("cast.json")):
        return
    os.makedirs(P("cast"), exist_ok=True)
    for c in load("cast.json"):
        path = P("cast", c["id"] + ".jpg")
        if os.path.exists(path):
            continue
        try:
            data = lib.gemini_image(
                f"Character reference sheet, one original fictional character on a plain light background, shown twice: "
                f"head-and-shoulders portrait on the left and full body on the right. {c['look']}. {CH['image_style']}",
                "16:9")
            with open(path + ".src", "wb") as f:
                f.write(data)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path + ".src", "-vf", "scale=1024:-2",
                            "-q:v", "3", path], check=True)
            os.remove(path + ".src")
        except Exception as e:  # noqa: BLE001
            log(f"character sheet for {c['id']} failed:", str(e)[:150])


def draw(b, prompt, hero, total=0):
    """Make one generated picture. A 2D film is drawn entirely by the better model (the fast model cannot hold the
    drawn style, and mixing the two looks like two different films); recurring characters come with their sheets."""
    if not HQ:
        return lib.gemini_image(prompt, "16:9") if hero else lib.flux_image(prompt)
    prompt, refs = picture_request(b, prompt)
    return lib.gemini_image(prompt, "16:9", ref_images=refs, force=True)


def picture_request(b, prompt):
    """The final prompt and reference drawings for one picture."""
    who = []
    if b.get("cast") and os.path.exists(P("cast.json")):
        cast = {c["id"]: c for c in load("cast.json")}
        who = [cast[i] for i in b["cast"] if i in cast and os.path.exists(P("cast", i + ".jpg"))]
    if not who:
        return prompt, []
    refs = [open(P("cast", c["id"] + ".jpg"), "rb").read() for c in who]
    people = " ".join(f"Reference image {k + 1} is {c['role']} ({c['look'][:220]})." for k, c in enumerate(who))
    return (f"{prompt}. Draw the recurring characters exactly as in the reference images - same face, "
            f"hair and clothes - in a new pose for this scene. {people} One single scene, not a reference sheet."), refs


ONLY_THIS = ("Show only this one scene, at the exact place and in the exact year it describes, with clothes, tools and "
             "buildings of that year. Add no other events or activities.")


def batch_draw(jobs):
    """jobs: [(si, bi, beat, prompt)] -> the pictures in half-price batches. Returns the jobs that got no picture."""
    def put(key, data):
        path = P("images", key + ".jpg")
        with open(path + ".src", "wb") as f:
            f.write(data)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path + ".src", "-q:v", "2", path], check=True)
        os.remove(path + ".src")

    reqs = [(f"{si:02d}_{bi:03d}", *picture_request(b, pr)) for si, bi, b, pr in jobs]
    lost = set(lib.gemini_image_batch(reqs, P("batches.json"), put))
    return [j for j in jobs if f"{j[0]:02d}_{j[1]:03d}" in lost]


@stage("images.done")
def images():
    cast_sheets()
    todo = [(si, bi, b) for si, bi, b in beat_list() if not os.path.exists(P("images", f"{si:02d}_{bi:03d}.jpg"))]
    log(f"{len(todo)} images to make")

    rules = "; ".join(load("visual_rules.json")["rules"][:8])

    credits = {}
    if os.path.exists(P("photo_credits.json")):
        credits = load("photo_credits.json")

    used, lock, gate = set(), threading.Lock(), threading.Semaphore(3)
    tally = {"asked": 0, "found": 0, "picked": 0}

    def frame_169(data):
        """Any photo as a 1920x1080 frame: wide photos are cropped a little, tall or square ones (most museum objects)
        sit sharp in the middle of a soft, darkened copy of themselves instead of being cropped to pieces."""
        import cv2
        import numpy as np
        im = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
        if im is None:
            return None
        hh, ww = im.shape[:2]
        W, H = 1920, 1080
        if ww / hh >= 1.5:
            sc = max(W / ww, H / hh)
            im = cv2.resize(im, (int(ww * sc + 0.5), int(hh * sc + 0.5)), interpolation=cv2.INTER_AREA if sc < 1 else cv2.INTER_CUBIC)
            y0, x0 = (im.shape[0] - H) // 2, (im.shape[1] - W) // 2
            out = im[y0:y0 + H, x0:x0 + W]
        else:
            sc = max(W / ww, H / hh)
            bg = cv2.resize(im, (int(ww * sc + 0.5), int(hh * sc + 0.5)), interpolation=cv2.INTER_AREA)
            y0, x0 = (bg.shape[0] - H) // 2, (bg.shape[1] - W) // 2
            bg = bg[y0:y0 + H, x0:x0 + W]
            q = cv2.resize(bg, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
            q = cv2.GaussianBlur(q, (0, 0), 14)
            bg = cv2.convertScaleAbs(cv2.resize(q, (W, H), interpolation=cv2.INTER_LINEAR), alpha=0.42, beta=0)
            fs = min((H - 60) / hh, (W - 60) / ww)
            fg = cv2.resize(im, (int(ww * fs), int(hh * fs)), interpolation=cv2.INTER_AREA if fs < 1 else cv2.INTER_CUBIC)
            y0, x0 = (H - fg.shape[0]) // 2, (W - fg.shape[1]) // 2
            cv2.rectangle(bg, (x0 - 3, y0 - 3), (x0 + fg.shape[1] + 2, y0 + fg.shape[0] + 2), (18, 18, 18), -1)
            bg[y0:y0 + fg.shape[0], x0:x0 + fg.shape[1]] = fg
            out = bg
        return cv2.imencode(".jpg", out, [cv2.IMWRITE_JPEG_QUALITY, 93])[1].tobytes()

    cache = {}

    def search(kind, q):
        """Candidates for one search phrase, remembered so the same phrase is never fetched twice."""
        key = (kind, q.lower())
        with lock:
            if key in cache:
                return cache[key]
        with gate:
            if kind == "object":
                found = lib.cleveland_candidates(q, 3) + lib.aic_candidates(q, 2)
                found += lib.commons_candidates(q, n=4)
            else:
                found = lib.commons_candidates(q, n=7) + lib.wiki_candidates(q, 2)
        with lock:
            cache[key] = found
        return found

    def pick_photo(b):
        """Look at real photographs for this line (photo libraries and museum collections) and keep the one that truly
        shows it; never reuse a photo."""
        import cv2
        import numpy as np
        kind = "object" if b.get("photo_kind") == "object" else "site"
        words = re.sub(r"[^\w\s'-]", " ", b["photo"]).split()
        tries = [b["photo"]] + [" ".join(words[:k]) for k in (3, 2) if len(words) > k]
        found = []
        for q in tries:  # a long phrase often finds nothing: fall back to its first words (the place or object)
            found = search(kind, q)
            if found:
                break
        if not found and kind == "site":
            found = search("object", " ".join(words[:3]))
        with lock:
            tally["asked"] += 1
            tally["found"] += 1 if found else 0
            cands = [c for c in found if c["title"] not in used][:7]
        if not cands:
            return None, None
        small = []
        for c in cands:
            im = cv2.imdecode(np.frombuffer(c["data"], np.uint8), cv2.IMREAD_COLOR)
            if im is None:
                small.append(c["data"])
                continue
            hh, ww = im.shape[:2]
            sc = 640 / max(hh, ww)
            im = cv2.resize(im, (max(1, int(ww * sc)), max(1, int(hh * sc))), interpolation=cv2.INTER_AREA)
            small.append(cv2.imencode(".jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 80])[1].tobytes())
        try:
            res = lib.gemini_vision(
                f"A history documentary about: {load('brief.json')['title']}\nNarration line: \"{b['text'][:300]}\"\n"
                f"The picture should show: {b['prompt'][:200]}\n"
                f"Here are {len(small)} real photographs found for \"{b['photo']}\". Pick the ONE a documentary editor would "
                "cut to on this line: a genuine photograph of the place, ruin, landscape or object the line talks about, "
                "or of a real object or site of the SAME people and period that illustrates the line's point (a museum "
                "display is fine). Do not pick: something from a different civilization or a much later period, "
                "diagrams, drawings with markup, modern scale models or dioramas, book pages, logos, modern paintings, "
                "photos with a visible watermark or caption text, or tiny/blurred photos. "
                'Return JSON {"pick": <1-based number, or 0 if none fits>}', small)
            k = int(res.get("pick", 0) or 0)
        except Exception as e:  # noqa: BLE001
            log("photo pick failed, using a generated picture:", str(e)[:120])
            return None, None
        if not 1 <= k <= len(cands):
            return None, None
        c = cands[k - 1]
        with lock:
            if c["title"] in used:
                return None, None
            used.add(c["title"])
        framed = frame_169(lib.full_photo(c))
        if not framed:
            return None, None
        with lock:
            tally["picked"] += 1
            tally["museum"] = tally.get("museum", 0) + (1 if c["title"][:4] in ("met:", "cma:", "aic:") else 0)
        return framed, c["credit"]

    def make(item):
        si, bi, b = item
        # The planner already wrote every prompt with the visual facts in front of it. Pasting the facts into each picture
        # put building work into every scene of the Red Fort film, even 1857 and 1947 (50 bad pictures, 22 Dec 2026).
        prompt = styled(b['prompt'], ONLY_THIS)
        key = f"{si:02d}_{bi:03d}"
        if b.get("photo"):
            data, credit = pick_photo(b)
            if data:
                path = P("images", key + ".jpg")
                with open(path + ".src", "wb") as f:
                    f.write(data)
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path + ".src", "-q:v", "2", path], check=True)
                os.remove(path + ".src")
                credits[key] = credit
                return True
        if HQ:
            waiting.append((si, bi, b, prompt))
            return True
        hero = b.get("kling") or (si == 0 and bi == 0)
        for attempt in range(3):
            try:
                data = draw(b, prompt, hero, len(todo))
                path = P("images", f"{si:02d}_{bi:03d}.jpg")
                tmp = path + ".src"
                with open(tmp, "wb") as f:
                    f.write(data)
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-q:v", "2", path], check=True)
                os.remove(tmp)
                return True
            except Exception as e:  # noqa: BLE001
                log(f"image {si}/{bi} attempt {attempt + 1} failed: {e}")
                prompt = styled(b['prompt'][:300], "")
                time.sleep(5)
        return False

    waiting = []
    with cf.ThreadPoolExecutor(int(os.environ.get("IMG_THREADS", "6"))) as ex:
        results = list(ex.map(make, todo))
    if waiting or os.path.exists(P("batches.json")):
        waiting.sort(key=lambda j: j[:2])
        need = len(waiting) * lib.IMAGE_USD / 2 * lib.USD_INR
        if need > lib.money_left(60):
            raise RuntimeError(f"stopped before spending: {len(waiting)} pictures need about Rs {need:.0f} but only "
                               f"Rs {lib.money_left(60):.0f} is left of this video's Rs {lib.VIDEO_LIMIT_INR:.0f} limit")
        for si, bi, b, prompt in batch_draw(waiting):  # a refused prompt: once more, simpler, at the normal price
            if lib.money_left(60) < 10:
                break
            try:
                with open(P("images", f"{si:02d}_{bi:03d}.jpg"), "wb") as f:
                    f.write(draw(b, styled(b["prompt"][:300], ""), True))
            except Exception as e:  # noqa: BLE001
                log(f"image {si}/{bi} failed:", str(e)[:150])
        for f in os.listdir(P("images")):
            if f.endswith(".jpg") and os.path.getsize(P("images", f)) == 0:
                os.remove(P("images", f))
        results = [os.path.exists(P("images", f"{si:02d}_{bi:03d}.jpg")) for si, bi, _ in todo]
    save("photo_credits.json", credits)
    log(f"real photos: wanted for {tally['asked']} lines, Commons had candidates for {tally['found']}, "
        f"{tally['picked']} chosen as a true match ({tally.get('museum', 0)} from museum collections)")
    missing = [t for t, ok in zip(todo, results) if not ok]
    if len(missing) > max(3, len(todo) // 20):
        raise RuntimeError(f"{len(missing)} images failed")
    image_qa()
    kept = load("photo_credits.json") if os.path.exists(P("photo_credits.json")) else {}
    total = len(beat_list())
    log(f"visuals: {len(kept)} real photographs of {total} pictures ({100 * len(kept) // max(total, 1)}%), rest generated")
    with open(P("images.done"), "w") as f:
        f.write(str(len(todo)))


def fix_pictures():
    """FIX_PICTURES: 'recheck' = check every picture again and redraw the bad ones; or a json file {"08_006": "correction"}.
    Only those pictures are paid for. Runs on an already finished video, which is then rendered and delivered again."""
    want = os.environ.get("FIX_PICTURES")
    if not want or os.path.exists(P("fix.done")):
        return
    if want == "opening":  # add the moving opening to a finished film, inside its normal limit (music is already paid)
        moving_opening(reserve=5)
        open(P("fix.done"), "w").write("ok")
        return
    lib.VIDEO_LIMIT_INR = lib.total_spent_inr() + 260  # Rs 60 of it stays reserved, so at most Rs 200 is spent; a repair may add at most about Rs 150, whatever the video cost before
    log(f"=== fix_pictures ({want}) ===")
    if want == "recheck":
        image_qa()
        open(P("fix.done"), "w").write("ok")
        return
    notes = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), want)))
    beats = {f"{si:02d}_{bi:03d}": b for si, bi, b in beat_list()}

    def one(arg):
        key, note = arg
        b, path, extra = beats[key], P("images", key + ".jpg"), ""
        for attempt in range(3):
            if lib.money_left(60) < 10:
                break
            try:
                # "NEW: ..." replaces the old description, which otherwise keeps pulling the picture back to the mistake
                if note.startswith("NEW:"):
                    data = draw(dict(b, cast=[]), styled(f"{note[4:].strip()} {extra}", ""), True)
                else:
                    data = draw(b, styled(b["prompt"], f"MOST IMPORTANT, overrides everything above: {note} {extra}"), True)
                with open(path + ".src", "wb") as f:
                    f.write(data)
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path + ".src", "-q:v", "2", path + ".new.jpg"], check=True)
                os.remove(path + ".src")
                new = open(path + ".new.jpg", "rb").read()
                v = lib.gemini_vision(f"Does this picture fully obey this instruction: \"{note}\"? Also reject readable text and "
                                      'deformed or duplicated people. Return JSON {"ok": true/false, "problem": "..."}', [new])
                os.replace(path + ".new.jpg", path)
                log(f"  fixed {key} try {attempt + 1}: {'ok' if v.get('ok') else 'not yet - ' + str(v.get('problem'))[:140]}")
                if v.get("ok"):
                    return True
                extra = f"The last try failed because: {str(v.get('problem'))[:200]}"
            except Exception as e:  # noqa: BLE001
                log(f"  fix {key} failed:", str(e)[:160])
        return False

    with cf.ThreadPoolExecutor(3) as ex:
        res = list(ex.map(one, [(k, n) for k, n in notes.items() if k in beats]))
    log(f"fix_pictures: {sum(res)} of {len(res)} now right")
    open(P("fix.done"), "w").write("ok")


def image_qa():
    """A vision model checks every image against its line and the visual facts; bad ones are regenerated."""
    rules = "\n".join("- " + x for x in load("visual_rules.json")["rules"])
    items = [(si, bi, b) for si, bi, b in beat_list() if os.path.exists(P("images", f"{si:02d}_{bi:03d}.jpg"))]
    batches = [items[i:i + 6] for i in range(0, len(items), 6)]

    def check(batch):
        imgs = [open(P("images", f"{si:02d}_{bi:03d}.jpg"), "rb").read() for si, bi, _ in batch]
        real = load("photo_credits.json") if os.path.exists(P("photo_credits.json")) else {}
        lines = "\n".join(f"Image {k + 1}{' [REAL PHOTOGRAPH]' if f'{si:02d}_{bi:03d}' in real else ''}: "
                          f"narration = {b['text'][:300]} | intended = {b['prompt'][:200]}"
                          for k, (si, bi, b) in enumerate(batch))
        try:
            res = lib.gemini_vision(
                ("This film is deliberately DRAWN as 2D illustration: never reject a picture for being a drawing, "
                   + ("and modern Indian settings and objects are correct here. " if CH_KEY == "kundli" else "") + "Reject a picture that is photorealistic or "
                   "3D-rendered instead of drawn, or shows a real person's recognisable likeness. Signs, papers, boards and "
                   "screens are left blank on purpose (the pictures carry no writing): never reject for missing text.\n" if ART2D else "") +
                "You check images for a historical documentary. Reject an image if it contradicts these facts, shows the "
                "wrong architecture style, region, period, clothing or landscape, shows modern objects, has text or "
                "watermarks, has deformed people or hands, or does not match its narration line.\n"
                "Images marked [REAL PHOTOGRAPH] are genuine photos of the real site or object and are PREFERRED: for "
                "them, a museum room, display case, label, railings, tourists, scaffolding, modern lighting or today's "
                "landscape are all fine. Reject a real photograph only if it shows a clearly different subject from the "
                "narration line, or is a diagram/drawing with markup, a book page, a logo, or too poor to use.\n"
                f"Visual facts:\n{rules}\n\n{lines}\n\n"
                'Return JSON {"bad": [{"image": <number>, "problem": "...", "fixed_prompt": "a corrected prompt"}]}; '
                "empty list if all are fine.", imgs)
            return [(batch[x["image"] - 1], x) for x in res.get("bad", []) if 1 <= int(x.get("image", 0)) <= len(batch)]
        except Exception as e:  # noqa: BLE001
            log("image QA batch failed (keeping images):", e)
            return []

    for rnd in range(2):
        with cf.ThreadPoolExecutor(4) as ex:
            bad = [y for x in ex.map(check, batches) for y in x]
        log(f"image QA round {rnd + 1}: {len(bad)} of {len(items)} images rejected")
        if not bad:
            break
        if HQ and rnd == 0 and not os.environ.get("FIX_PICTURES") and len(items) > 40 and len(bad) > 0.35 * len(items):
            # that many misses means something is wrong with the prompts, not with single pictures: do not pay for more of it
            for (si, bi, b), info in bad[:12]:
                log(f"  bad {si}/{bi}: {info.get('problem', '')[:150]}")
            raise RuntimeError(f"stopped: {len(bad)} of {len(items)} pictures are wrong, the picture instructions need a fix first")
        for (si, bi, b), info in bad:
            log(f"  redo {si}/{bi}: {info.get('problem', '')[:150]}")

        def redo(arg):
            (si, bi, b), info = arg
            prompt = styled(info.get('fixed_prompt') or b['prompt'], ONLY_THIS)
            try:
                hero = b.get("kling") or (si == 0 and bi == 0)
                data = draw(b, prompt, hero, len(beat_list()))
                cr = load("photo_credits.json") if os.path.exists(P("photo_credits.json")) else {}
                if cr.pop(f"{si:02d}_{bi:03d}", None):
                    save("photo_credits.json", cr)
                path = P("images", f"{si:02d}_{bi:03d}.jpg")
                with open(path + ".src", "wb") as f:
                    f.write(data)
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path + ".src", "-q:v", "2", path], check=True)
                os.remove(path + ".src")
            except Exception as e:  # noqa: BLE001
                log("redo failed:", e)

        if HQ:
            room = int(max(0, lib.money_left(60)) / (lib.IMAGE_USD / 2 * lib.USD_INR))
            if room < len(bad):
                log(f"money for {room} of {len(bad)} redraws only (Rs {lib.VIDEO_LIMIT_INR:.0f} limit)")
            cr = load("photo_credits.json") if os.path.exists(P("photo_credits.json")) else {}
            for (si, bi, _), _i in bad[:room]:
                cr.pop(f"{si:02d}_{bi:03d}", None)
            save("photo_credits.json", cr)
            batch_draw([(si, bi, b, styled(b["prompt"] if os.environ.get("FIX_PICTURES") and rnd == 0 else i.get("fixed_prompt") or b["prompt"], ONLY_THIS))
                        for (si, bi, b), i in bad[:room]])
        else:
            with cf.ThreadPoolExecutor(6) as ex:
                list(ex.map(redo, bad))
        batches = [[x[0] for x in bad[i:i + 6]] for i in range(0, len(bad), 6)]
        items = [x[0] for x in bad]


# ---------------------------------------------------------------- 7. kling hero shots
MOVE_MODEL = "kling-4.0-flash"  # 720p, 3 units for 5 seconds from the prepaid pack; Google shut Veo down on 22 Oct 2026
MOVE_INR = 28


def moving_opening(reserve=60):
    """The opening moves like film: its shots, in order, for as long as the video's money limit allows."""
    os.makedirs(P("clips"), exist_ok=True)
    todo = [(si, bi, b) for si, bi, b in beat_list() if si == 0 and not os.path.exists(P("clips", f"{si:02d}_{bi:03d}.mp4"))
            and os.path.exists(P("images", f"{si:02d}_{bi:03d}.jpg"))]
    room = int(max(0, lib.money_left(reserve)) / MOVE_INR)
    log(f"moving opening: {len(todo)} shots, money for {room} (Rs {lib.total_spent_inr():.0f} spent so far)")

    def make(item):
        si, bi, b = item
        key = f"{si:02d}_{bi:03d}"
        prompt = (f"{b['prompt']}. Camera: {b['motion'] or 'slow push in'}. Old colourised archival film: people keep working "
                  "naturally, small real movements, nothing changes shape, no text.")
        try:
            with open(P("images", key + ".jpg"), "rb") as f:
                data = f.read()
            for wait in range(30):  # the pack allows 5 tasks at once
                try:
                    tid = lib.kling_start(data, prompt, MOVE_MODEL)
                    break
                except Exception as e:  # noqa: BLE001
                    if wait < 29 and any(w in str(e).lower() for w in ("parallel", "limit", "1303")):
                        time.sleep(30)
                        continue
                    raise
            lib.download(lib.kling_wait(tid), P("clips", key + ".mp4"))
            return True
        except Exception as e:  # noqa: BLE001
            log(f"moving shot {key} failed (a moving still is used):", str(e)[:200])
            return False

    if not todo[:room]:
        return
    if not make(todo[0]):  # one try first, so a broken service cannot fail (or bill) the whole row
        log("moving opening stopped after the first shot failed")
        return
    with cf.ThreadPoolExecutor(3) as ex:
        res = [True] + list(ex.map(make, todo[1:room]))
    log(f"moving opening: {sum(res)}/{len(res)} shots made")


def clips():
    if VEO:
        # only films planned with a moving opening; a repair or new music never buys clips
        if not load("plan.json").get("moving_opening") or os.environ.get("REDO_MUSIC") or os.environ.get("FIX_PICTURES"):
            return None
        return moving_opening()
    if not (os.environ.get("KLING_API_KEY") or os.environ.get("KLING_ACCESS_KEY")):
        open(P("clips.done"), "w").write("no kling key")
        return
    models = os.environ.get("KLING_MODELS", "kling-4.5-preview,kling-4.0,kling-4.0-flash,kling-v2-6,kling-v2-5-turbo,kling-v2-1-master,kling-v2-master,kling-v1-6").split(",")
    todo = [(si, bi, b) for si, bi, b in beat_list() if b["kling"] and not os.path.exists(P("clips", f"{si:02d}_{bi:03d}.mp4"))]
    todo = todo[:int(max(0, lib.money_left(60)) / 54)]  # about Rs 54 a clip, inside the video's money limit
    log(f"{len(todo)} Kling clips to make")
    if not todo:
        return
    state = {"model": None}

    def start(img_bytes, prompt):
        tried = [state["model"]] if state["model"] else models
        last = None
        for m in tried:
            try:
                tid = lib.kling_start(img_bytes, prompt, m)
                if not state["model"]:
                    state["model"] = m
                    log("kling model:", m)
                return tid
            except Exception as e:  # noqa: BLE001
                last = e
                if "1203" in str(e) or "model" in str(e).lower():
                    continue
                raise
        raise RuntimeError(f"no Kling model accepted: {last}")

    # find a working model on the first clip before starting the rest in parallel
    first = todo[0]

    def make(item):
        si, bi, b = item
        img = P("images", f"{si:02d}_{bi:03d}.jpg")
        if not os.path.exists(img):
            return False
        try:
            with open(img, "rb") as f:
                data = f.read()
            prompt = (f"{b['prompt']}. Camera: {b['motion'] or 'slow cinematic push in'}. "
                      "Realistic natural motion, cinematic.")
            # both channels share one Kling pack with a 5-task limit: wait for a free slot instead of failing
            for wait in range(30):
                try:
                    tid = start(data, prompt)
                    break
                except Exception as e:  # noqa: BLE001
                    if "parallel" in str(e).lower() or "limit" in str(e).lower() or "1303" in str(e):
                        time.sleep(30)
                        continue
                    raise
            else:
                raise RuntimeError("no free Kling slot after 15 minutes")
            url = lib.kling_wait(tid)
            lib.download(url, P("clips", f"{si:02d}_{bi:03d}.mp4"))
            return True
        except Exception as e:  # noqa: BLE001
            log(f"kling {si}/{bi} failed (will use a moving still): {e}")
            return False

    res = [make(first)]
    with cf.ThreadPoolExecutor(2) as ex:
        res += list(ex.map(make, todo[1:]))
    log(f"kling: {sum(res)}/{len(todo)} clips made")


# ---------------------------------------------------------------- 8. music
# The owner's rule (22 Dec 2026): the score is always a suspense-thriller bed, never devotional, folk or classical.
SUSPENSE_SAFE = [
    "Dark suspense thriller underscore: low synth drone, ticking clock pulse, muted staccato strings, slow build, minor key.",
    "Tense crime-investigation thriller underscore: driving low bass pulse, staccato cello ostinato, dark synth arpeggio, "
    "soft deep percussion, rising tension, minor key.",
    "Brooding thriller underscore: deep sub bass, sparse cold piano notes, tremolo strings, unresolved tension, minor key."]


def _one_track(prompt):
    """One instrumental track (about 3 minutes). Lyria first (three tries, simpler prompt on the last), then ElevenLabs."""
    pre = ("Instrumental only, no vocals, no lyrics, no singing. A 3-minute SUSPENSE THRILLER background score, dark, "
           "tense and modern, driven by a steady low pulse, that leaves room for a narrator, with no sudden loud hits. ")
    for attempt in range(3):
        try:
            p = prompt if attempt < 2 else SUSPENSE_SAFE[1]
            return lib.lyria_music(pre + p), "Lyria"
        except Exception as e:  # noqa: BLE001
            log(f"Lyria try {attempt + 1} failed:", str(e)[:200])
            time.sleep(15 * (attempt + 1))
    data = lib.http("POST", f"{lib.XI}/music?output_format=mp3_44100_128",
                    {"xi-api-key": os.environ["ELEVENLABS_API_KEY"]},
                    {"prompt": prompt, "music_length_ms": 180000, "force_instrumental": True},
                    timeout=600, raw=True, tries=2)
    return data, "ElevenLabs"


def music():
    """Music is REQUIRED: three different tracks (opening, middle, closing mood) joined into one long bed, so a long
    film never repeats one short loop. If no track at all can be made the run stops instead of shipping a silent video."""
    if os.path.exists(P("music.mp3")) and os.path.getsize(P("music.mp3")) > 200_000:
        log("skip music (done)")
        return
    b = load("brief.json")
    try:
        ps = lib.gemini(f"""Write three one-sentence prompts for the instrumental underscore of the documentary
"{b['title']}" (angle: {b['angle']}). STYLE, whatever the film's subject, country or era: a modern SUSPENSE THRILLER score, like
a crime-investigation series or a heist film. Palette: low synth drones, deep bass pulse, ticking or clock-like rhythm,
staccato cello and strings, dark synth arpeggios, sparse cold piano, soft deep percussion, minor key, about 90-110 bpm.
NEVER: sitar, tabla, flute, bansuri, santoor, harmonium, bells, choir, chanting, folk, classical, devotional, spiritual,
meditative, relaxing, uplifting or romantic music. Same instruments for all three so they feel like one score, in three
stages: 1) opening - mystery and unease that hooks the viewer; 2) middle - driving tension and momentum; 3) closing -
dark, high-stakes, unresolved. Name the instruments and tempo in every prompt. Each must leave room for a narrator: no
vocals, no lyrics, no sudden loud hits. Return JSON {{"prompts": ["...", "...", "..."]}}""", model=lib.FAST_MODEL, json_out=True, temperature=1.0)["prompts"][:3]
    except Exception as e:  # noqa: BLE001
        log("music prompts failed, using a safe default:", e)
        ps = list(SUSPENSE_SAFE)
    def listen(data, pr):
        """A second pair of ears: reject a track with singing, harsh or jarring moments, or the wrong feel."""
        small = P("listen.mp3")
        with open(small + ".src", "wb") as f:
            f.write(data)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", small + ".src", "-ac", "1", "-ar", "24000",
                        "-b:a", "48k", small], check=True)
        os.remove(small + ".src")
        v = lib.gemini_listen(
            f"This is background music for the narrated documentary \"{b['title']}\". It was asked to be: {pr}\n"
            "Listen to all of it as a strict music supervisor. Return JSON {\"vocals\": true/false (any singing, humming, "
            "choir or spoken words), \"jarring\": true/false (sudden loud hits, harsh or shrill sounds, abrupt stops "
            "that would distract from a narrator), \"suspense\": 1-10 (how strongly it feels like a dark, tense "
            "suspense-thriller score; 1-4 if it is calm, meditative, devotional, spiritual, folk, classical Indian or "
            "uplifting, or if sitar, tabla, flute or bells are heard), \"fits\": 1-10 (how well it works as a tense bed "
            "under a narrator), \"quality\": 1-10 (does it sound professionally produced, not cheap or "
            "synthetic), \"notes\": \"one short sentence\"}", open(small, "rb").read())
        return v if isinstance(v, dict) else {}

    parts = []
    for i, pr in enumerate(ps):
        try:
            data, src = _one_track(str(pr)[:450])
            for retry in range(3):
                try:
                    v = listen(data, pr)
                except Exception as e:  # noqa: BLE001
                    log("music review skipped:", str(e)[:120])
                    break
                ok = not v.get("vocals") and not v.get("jarring") and int(v.get("suspense", 7)) >= 7 and int(v.get("fits", 7)) >= 6 and int(v.get("quality", 7)) >= 6
                log(f"music review track {i + 1}: suspense {v.get('suspense')}/10, fits {v.get('fits')}/10, quality {v.get('quality')}/10, "
                    f"vocals {v.get('vocals')}, jarring {v.get('jarring')} - {str(v.get('notes', ''))[:140]}"
                    + ("" if ok else " -> REJECTED" + (", making another" if retry < 2 else ", keeping the last try")))
                if ok or retry == 2:
                    break
                data, src = _one_track(str(pr)[:450] + " Darker and more tense: a pure suspense-thriller score, no sitar, tabla, flute or bells. Strictly instrumental: no singing, no humming, no choir, no voice of any kind. No sudden accents.")
            fp = P(f"music_{i}.mp3")
            with open(fp, "wb") as f:
                f.write(data)
            parts.append(fp)
            log(f"music track {i + 1}/3 made with {src}: {str(pr)[:110]}")
        except Exception as e:  # noqa: BLE001
            log(f"music track {i + 1}/3 failed:", str(e)[:200])
    if not parts:
        raise RuntimeError("no background music could be made (Lyria and ElevenLabs both failed) - "
                           "music is required, so this video is not finished; re-run to try again")
    # every track brought to the same loudness, then joined with 4-second crossfades into one bed
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for fp in parts:
        cmd += ["-i", fp]
    norm = "".join(f"[{i}:a]loudnorm=I=-18:TP=-2:LRA=9,aresample=44100,aformat=channel_layouts=stereo[a{i}];"
                   for i in range(len(parts)))
    if len(parts) == 1:
        fc = norm.rstrip(";").replace("[a0]", "[out]")
    else:
        fc, cur = norm, "a0"
        for i in range(1, len(parts)):
            nxt = "out" if i == len(parts) - 1 else f"x{i}"
            fc += f"[{cur}][a{i}]acrossfade=d=4:c1=tri:c2=tri[{nxt}];"
            cur = nxt
        fc = fc.rstrip(";")
    subprocess.run(cmd + ["-filter_complex", fc, "-map", "[out]", "-c:a", "libmp3lame", "-b:a", "192k", P("music.mp3")],
                   check=True)
    log(f"music bed ready from {len(parts)} track(s)")
    open(P("music.done"), "w").write("ok")


# ---------------------------------------------------------------- run
def main():
    make_brief()
    research()
    write_script()
    fact_check()
    visual_rules()
    plan_visuals()
    voice()
    images()
    fix_pictures()
    clips()
    music()
    log("assets ready")


if __name__ == "__main__":
    main()

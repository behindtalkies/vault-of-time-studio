"""Pick today's topic for a channel.

Order: 1) the owner's Topic Requests sheet in Drive (first row for this channel not yet done),
2) otherwise research: candidate topics (proven lanes + fresh news) scored by YouTube demand vs competition.
Writes topic_pick.json in the work dir and prints the topic.

usage: python3 topic.py <channel> <work_dir>
"""
import datetime
import json
import math
import os
import sys
import urllib.parse

import drive
import lib
from channels import CHANNELS
from lib import log

CH_KEY, WORK = sys.argv[1], os.path.abspath(sys.argv[2])
CH = CHANNELS[CH_KEY]
os.makedirs(WORK, exist_ok=True)
TODAY = datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)


def yt_stats(query, topic, alt=None):
    """YouTube demand for this exact subject: only videos that are really about the topic are counted."""
    key = os.environ["YOUTUBE_API_KEY"]
    after = (datetime.datetime.utcnow() - datetime.timedelta(days=1095)).strftime("%Y-%m-%dT00:00:00Z")
    p = {"part": "snippet", "q": query, "type": "video", "maxResults": 20, "order": "viewCount",
         "videoDuration": "long", "publishedAfter": after, "key": key}
    p.update({"regionCode": "IN", "relevanceLanguage": "hi"} if CH["lang_code"] == "hi"
             else {"regionCode": "US", "relevanceLanguage": "en"})
    ids = []
    for q in [query] + ([alt] if alt and alt != query else []):
        p["q"] = q
        r = lib.http("GET", "https://www.googleapis.com/youtube/v3/search?" + urllib.parse.urlencode(p))
        ids += [i["id"]["videoId"] for i in r.get("items", []) if i["id"]["videoId"] not in ids]
    ids = ids[:50]
    empty = {"top": 0, "median": 0, "relevant": 0, "big": 0, "strong_recent": 0, "examples": [], "small_hits": 0,
             "small_examples": []}
    if not ids:
        return empty
    v = lib.http("GET", "https://www.googleapis.com/youtube/v3/videos?" + urllib.parse.urlencode(
        {"part": "snippet,statistics", "id": ",".join(ids), "key": key}))
    rows = []
    for it in v.get("items", []):
        pub = datetime.datetime.strptime(it["snippet"]["publishedAt"][:10], "%Y-%m-%d")
        rows.append({"title": it["snippet"]["title"], "views": int(it["statistics"].get("viewCount", 0)),
                     "days": max(1, (datetime.datetime.utcnow() - pub).days), "ch": it["snippet"]["channelId"]})
    # channel sizes: a hit on a small channel proves YouTube pushes this topic to NEW viewers, not just subscribers
    subs = {}
    try:
        chs = list({x["ch"] for x in rows})[:50]
        c = lib.http("GET", "https://www.googleapis.com/youtube/v3/channels?" + urllib.parse.urlencode(
            {"part": "statistics", "id": ",".join(chs), "key": key}))
        for it in c.get("items", []):
            st = it.get("statistics", {})
            subs[it["id"]] = (int(st.get("subscriberCount", 0) or 0), int(st.get("videoCount", 0) or 0))
    except Exception as e:  # noqa: BLE001
        log("channel sizes unavailable:", e)
    for x in rows:
        x["subs"], x["vids"] = subs.get(x["ch"], (None, None))
    # YouTube search returns loosely related hits; keep only videos truly about this subject
    listing = "\n".join(f"{i}. {x['title']}" for i, x in enumerate(rows))
    try:
        res = lib.gemini(f"""Topic: {topic}
Which of these YouTube videos are mainly about this same specific subject (same place/event/person/thing),
not just the same broad theme? Return JSON {{"same": [indexes]}}.
{listing}""", model=lib.FAST_MODEL, json_out=True, temperature=0)
        keep = set(int(i) for i in (res.get("same", []) if isinstance(res, dict) else res))
    except Exception as e:  # noqa: BLE001
        log("relevance check failed:", e)
        keep = set(range(len(rows)))
    rows = [x for i, x in enumerate(rows) if i in keep]
    if not rows:
        return empty
    views = sorted(x["views"] for x in rows)
    big = CH.get("big_views", 100_000)
    recent = [x["views"] / x["days"] for x in rows if x["days"] <= 365]
    small_mark = max(50_000, big // 5)
    small = [x for x in rows if x.get("subs") is not None and x["subs"] < 50_000 and x["days"] <= 365
             and x["views"] >= max(small_mark, 5 * max(x["subs"], 1))]
    return {"small_hits": len(small),
            "small_examples": [{"title": x["title"], "views": x["views"], "subs": x["subs"], "videos": x["vids"]}
                               for x in sorted(small, key=lambda x: -x["views"])[:3]],
            "top": views[-1], "median": views[len(views) // 2], "relevant": len(rows),
            "views_per_day": int(max(recent)) if recent else 0,
            "big": sum(1 for x in views if x >= big),
            "strong_recent": sum(1 for x in rows if x["days"] <= 120 and x["views"] >= 3 * big),
            "examples": sorted(rows, key=lambda x: -x["views"])[:3]}


def channel_of(name):
    """Sheet 'Channel' column -> channel key."""
    n = name.strip().lower()
    if "kundli" in n or "crore" in n or n.startswith("company"):
        return "kundli"
    if n.startswith(("dime", "hin", "हिं")):
        return "dimeline"
    if "full" in n or "arc" in n:
        return "fullarc"
    if n.startswith(("vault", "eng")):
        return "vault"
    return n


def channel_titles():
    """Titles already public on the channel, so a topic is never repeated."""
    if not CH.get("youtube_id"):
        return []
    key = os.environ["YOUTUBE_API_KEY"]
    uploads = "UU" + CH["youtube_id"][2:]
    out, tok = [], ""
    for _ in range(4):
        q = {"part": "snippet", "playlistId": uploads, "maxResults": 50, "key": key}
        if tok:
            q["pageToken"] = tok
        r = lib.http("GET", "https://www.googleapis.com/youtube/v3/playlistItems?" + urllib.parse.urlencode(q))
        out += [i["snippet"]["title"] for i in r.get("items", [])]
        tok = r.get("nextPageToken")
        if not tok:
            break
    return out


def score(st, fresh, first_mover_day):
    """Demand first. A topic must already pull views on YouTube, unless it is a first-mover day."""
    # proven demand means several videos with big views, not one or two lucky hits
    small = st.get("small_hits", 0)
    if st["big"] < 4 and small < 2 and not (fresh and first_mover_day):
        return -1.0  # not proven: neither several big videos nor small channels breaking out on it
    demand = (math.log10(max(st["top"], 1000)) + 0.5 * math.log10(max(st["median"], 1000)) + 0.4 * min(st["big"], 6)
              + 0.6 * math.log10(max(st.get("views_per_day", 0), 10)))  # demand that is alive right now
    saturation = 0.8 * max(0, st["strong_recent"] - 2)
    # small channels (under 50K subscribers) getting big views in the last year = YouTube is pushing this topic to
    # new viewers right now; that is the strongest signal for a new channel, so it outweighs raw saturation
    return round(demand - saturation + 0.7 * min(small, 3) + (1.0 if fresh and first_mover_day else 0), 2)


def strong_enough(notes):
    """Re-checks a bank row against today's bar: at least 4 videos over this channel's big-view mark."""
    import re
    m = re.search(r"top video ([\d,]+) views, (\d+) videos over ([\d,]+)", notes)
    if not m:
        return True  # hand-researched rows (seed list) were checked by hand
    top, n, mark = int(m.group(1).replace(",", "")), int(m.group(2)), int(m.group(3).replace(",", ""))
    sm = re.search(r"(\d+) small-channel breakouts", notes)
    if sm and int(sm.group(1)) >= 2:
        return True  # small channels broke out on it: YouTube is pushing this topic to new viewers
    # a row checked with a lower mark needs proportionally more big videos and a strong top video
    return n >= 4 and mark >= CH["big_views"] or (n >= 8 and top >= 3 * CH["big_views"])


_STOP = set("the a an of in on to and or for how why what who was were is are his her their its entire history life story full true real minutes minute documentary vs".split())


def _key(t):
    import re
    t = re.sub(r"\(.*?\)", " ", t.lower())
    return {w for w in re.findall(r"[a-z0-9\u0900-\u097f]+", t) if w not in _STOP and not w.isdigit()}


def already_made(t, done):
    """True if this topic's subject matches something already made, even when worded differently
    ("The ENTIRE History of Billy the Kid" vs "How a 21-Year-Old Took On a Corrupt Empire | Billy the Kid")."""
    k = _key(t)
    if not k:
        return t in done
    for x in done:
        kx = _key(x)
        if not kx:
            continue
        if k <= kx or kx <= k or len(k & kx) / len(k | kx) >= 0.6:
            return True
    return False


def main():
    d = drive.Drive()
    state = d.read_json("pipeline_state.json") or {}
    done = list(state.get(CH_KEY, [])) + list(CH.get("already_made", []))
    try:
        done += channel_titles()
    except Exception as e:  # noqa: BLE001
        log("could not read the channel's videos:", e)
    try:  # videos made but not posted yet (the buffer) also count as done
        tree = d.ensure_tree()
        for f in d.list_folders(tree[CH["drive_folder"]]):
            n = f["name"]
            for pre in ("READY - ", "BACKUP - ", "POSTED - ", "POSTED "):
                if n.startswith(pre):
                    n = n[len(pre):]
                    break
            done.append(n.split(" - ", 1)[-1] if n[:4].isdigit() else n)
    except Exception as e:  # noqa: BLE001
        log("could not read the Drive folder:", e)
    done_txt = "\n".join("- " + x for x in done[-60:]) or "(none yet)"

    # 1. owner's requests
    try:
        reqs = d.topic_requests()
    except Exception as e:  # noqa: BLE001
        log("could not read Topic Requests sheet:", e)
        reqs = []
    for row in reqs:
        ch = (row.get("Channel") or "").strip()
        t = (row.get("Topic") or "").strip()
        if t and channel_of(ch) == CH_KEY and not already_made(t, done):
            notes = row.get("Notes") or ""
            if notes.lower().startswith("verified") and not strong_enough(notes):
                log("skipping weak verified topic (below the current demand bar):", t, "|", notes[:90])
                continue
            if notes.lower().startswith("verified"):
                # already demand-checked by the weekly topic bank: no YouTube search needed
                pick = {"topic": t, "source": "topic bank", "request": t, "why": row.get("Notes")}
                json.dump(pick, open(os.path.join(WORK, "topic_pick.json"), "w"), ensure_ascii=False, indent=1)
                print(t)
                return
            # owner's ideas get the same demand check: only proven ones are made
            try:
                q = lib.gemini(f"How would a viewer search this on YouTube in {CH['language']}? Topic: {t}. "
                               'Return JSON {"q": "...", "alt": "a second way (Hinglish for Hindi)"}',
                               model=lib.FAST_MODEL, json_out=True, temperature=0)
                st = yt_stats(q.get("q", t), t, q.get("alt"))
                sc = score(st, False, False)
                print(f"request {sc:5.2f}  big {st['big']}  top {st['top']:,}  {t[:80]}", file=sys.stderr, flush=True)
                if sc < 0:
                    log("skipping your request for now (no proven demand yet):", t)
                    continue
            except Exception as e:  # noqa: BLE001
                log("could not check request demand, using it:", e)
            pick = {"topic": t + (f" ({row.get('Notes')})" if row.get("Notes") else ""), "source": "your request",
                    "request": t}
            json.dump(pick, open(os.path.join(WORK, "topic_pick.json"), "w"), ensure_ascii=False, indent=1)
            print(pick["topic"])
            return

    # 2. research
    first_mover_day = TODAY.weekday() in (1, 4)  # Tue and Fri: fresh topics
    scored = []
    extra = ""
    for rnd in range(2):  # YouTube search quota: 10,000 units/day, 100 per search
        cands = lib.gemini(f"""You pick topics for the YouTube documentary channel "{CH['name']}" ({CH['language']}; {CH['audience']}).
    Winning lanes: {CH['lanes']}.
{('Required format: ' + CH['format']) if CH.get('format') else ''}
    Already covered (never repeat or near-repeat):
    {done_txt}

    Give 8 PROVEN topics (subjects with big existing search demand where a better, more specific angle can win) and
    4 FRESH topics (based on history/archaeology news, discoveries or rising interest from the last 30 days - search the web).
    Avoid communal, caste or religious-dispute topics and anything about living politicians.
    {extra}
Return JSON {{"candidates": [{{"topic": "specific topic with its angle, in English", "search_query": "how a viewer would search it on YouTube in {CH['language']}", "search_query_alt": "a second common way to search it (for Hindi: in Hinglish/Roman letters)", "fresh": true/false, "why": "one line"}}]}}""",
                           search=False, json_out=True, temperature=0.9)
        cands = cands.get("candidates", []) if isinstance(cands, dict) else cands
        for c in cands[:12]:
            if already_made(c.get("topic", ""), done):
                log("skipping repeat of a video already made:", c.get("topic"))
                continue
            try:
                st = yt_stats(c["search_query"], c["topic"], c.get("search_query_alt"))
            except Exception as e:  # noqa: BLE001
                log("yt stats failed:", e)
                continue
            c["stats"] = st
            c["score"] = score(st, bool(c.get("fresh")), first_mover_day)
            scored.append(c)
            print(f"{c['score']:5.2f}  top {st['top']:>10,}  med {st['median']:>9,}  big {st['big']}  small {st.get('small_hits', 0)}  rel {st['relevant']}  "
                  f"{c['topic'][:80]}", file=sys.stderr, flush=True)
        if not scored:
            # YouTube quota exhausted: fall back to the strongest proven idea rather than failing the night
            proven = [c for c in cands if not c.get("fresh")] or cands
            if not proven:
                raise RuntimeError("no topic candidates")
            c = dict(proven[0], score=0.0, stats={})
            log("YouTube stats unavailable - using proven idea:", c["topic"])
            scored = [c]
            break
        if any(x["score"] >= 0 for x in scored):
            break
        extra = ("\nIMPORTANT: none of the last ideas had proven YouTube demand. Suggest only famous subjects that "
                 "already have several long videos with big views in this language, with a sharper angle.")
    scored.sort(key=lambda x: -x["score"])
    if scored[0]["score"] < 0:
        raise RuntimeError("no candidate has proven YouTube demand")
    best = scored[0]
    # final editor's check among the strongest few: the one this audience is most likely to click and watch
    top = [x for x in scored[:4] if x["score"] >= 0]
    if len(top) > 1:
        try:
            listing = "\n".join(f"{i}. {x['topic']} | proven views: top {x['stats'].get('top', 0):,}, "
                                 f"{x['stats'].get('big', 0)} big videos, {x['stats'].get('small_hits', 0)} small-channel breakouts, best recent {x['stats'].get('views_per_day', 0):,}/day | "
                                 f"examples: {[e['title'] for e in x['stats'].get('examples', [])]}" for i, x in enumerate(top))
            j = lib.gemini(f"""You are the head of content for the YouTube channel "{CH['name']}" ({CH['language']}; {CH['audience']}).
All of these topics have proven demand. Pick the ONE most likely to get the most views for a new video now:
strongest curiosity for this audience, a clear angle the existing videos missed, works as a 2-3 word thumbnail.
{listing}
Return JSON {{"pick": index, "why": "one line"}}""", model=lib.FAST_MODEL, json_out=True, temperature=0.2)
            k = int(j.get("pick", 0))
            if 0 <= k < len(top):
                best = top[k]
                best["why"] = (best.get("why") or "") + " | editor: " + str(j.get("why", ""))
        except Exception as e:  # noqa: BLE001
            log("editor check skipped:", e)
    pick = {"topic": best["topic"], "source": "first-mover" if best.get("fresh") else "proven demand",
            "why": best.get("why"), "score": best["score"], "stats": best["stats"],
            "runner_ups": [{"topic": x["topic"], "score": x["score"]} for x in scored[1:5]]}
    json.dump(pick, open(os.path.join(WORK, "topic_pick.json"), "w"), ensure_ascii=False, indent=1)
    print(pick["topic"])


if __name__ == "__main__":
    main()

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


def yt_stats(query):
    key = os.environ["YOUTUBE_API_KEY"]
    after = (datetime.datetime.utcnow() - datetime.timedelta(days=730)).strftime("%Y-%m-%dT00:00:00Z")
    p = {"part": "snippet", "q": query, "type": "video", "maxResults": 15, "order": "viewCount",
         "videoDuration": "long", "publishedAfter": after, "key": key}
    p.update({"regionCode": "IN", "relevanceLanguage": "hi"} if CH["lang_code"] == "hi"
             else {"regionCode": "US", "relevanceLanguage": "en"})
    r = lib.http("GET", "https://www.googleapis.com/youtube/v3/search?" + urllib.parse.urlencode(p))
    ids = [i["id"]["videoId"] for i in r.get("items", [])]
    if not ids:
        return {"top": 0, "median": 0, "strong_recent": 0, "examples": []}
    v = lib.http("GET", "https://www.googleapis.com/youtube/v3/videos?" + urllib.parse.urlencode(
        {"part": "snippet,statistics", "id": ",".join(ids), "key": key}))
    rows = []
    for it in v.get("items", []):
        pub = datetime.datetime.strptime(it["snippet"]["publishedAt"][:10], "%Y-%m-%d")
        rows.append({"title": it["snippet"]["title"], "views": int(it["statistics"].get("viewCount", 0)),
                     "days": max(1, (datetime.datetime.utcnow() - pub).days)})
    views = sorted(x["views"] for x in rows)
    strong_recent = sum(1 for x in rows if x["days"] <= 120 and x["views"] >= 300_000)
    return {"top": views[-1], "median": views[len(views) // 2], "strong_recent": strong_recent,
            "examples": sorted(rows, key=lambda x: -x["views"])[:3]}


def score(st, fresh):
    demand = math.log10(max(st["top"], 1000)) + 0.5 * math.log10(max(st["median"], 1000))
    saturation = 0.8 * max(0, st["strong_recent"] - 1)
    return round(demand - saturation + (1.5 if fresh else 0), 2)


def main():
    d = drive.Drive()
    state = d.read_json("pipeline_state.json") or {}
    done = state.get(CH_KEY, [])
    done_txt = "\n".join("- " + x for x in done[-60:]) or "(none yet)"

    # 1. owner's requests
    try:
        reqs = d.topic_requests()
    except Exception as e:  # noqa: BLE001
        log("could not read Topic Requests sheet:", e)
        reqs = []
    want = "hindi" if CH_KEY == "dimeline" else "english"
    for row in reqs:
        ch = (row.get("Channel") or "").strip().lower()
        t = (row.get("Topic") or "").strip()
        if t and (ch.startswith(want[:2]) or ch.startswith(CH_KEY[:3])) and t not in done:
            pick = {"topic": t + (f" ({row.get('Notes')})" if row.get("Notes") else ""), "source": "your request",
                    "request": t}
            json.dump(pick, open(os.path.join(WORK, "topic_pick.json"), "w"), ensure_ascii=False, indent=1)
            print(pick["topic"])
            return

    # 2. research
    first_mover_day = TODAY.weekday() in (1, 4)  # Tue and Fri: fresh topics
    cands = lib.gemini(f"""You pick topics for the YouTube documentary channel "{CH['name']}" ({CH['language']}; {CH['audience']}).
Winning lanes: {CH['lanes']}.
Already covered (never repeat or near-repeat):
{done_txt}

Give 8 PROVEN topics (subjects with big existing search demand where a better, more specific angle can win) and
4 FRESH topics (based on history/archaeology news, discoveries or rising interest from the last 30 days - search the web).
Avoid communal, caste or religious-dispute topics and anything about living politicians.
Return JSON {{"candidates": [{{"topic": "specific topic with its angle, in English", "search_query": "how a viewer would search it on YouTube in {CH['language']}", "fresh": true/false, "why": "one line"}}]}}""",
                       search=False, json_out=True, temperature=0.9)
    cands = cands.get("candidates", []) if isinstance(cands, dict) else cands
    scored = []
    for c in cands[:12]:
        try:
            st = yt_stats(c["search_query"])
        except Exception as e:  # noqa: BLE001
            log("yt stats failed:", e)
            continue
        c["stats"] = st
        c["score"] = score(st, bool(c.get("fresh")) and first_mover_day)
        scored.append(c)
        log(f"{c['score']:5.2f}  top {st['top']:>10,}  med {st['median']:>9,}  strong {st['strong_recent']}  {c['topic'][:80]}")
    if not scored:
        raise RuntimeError("no topic candidates")
    scored.sort(key=lambda x: -x["score"])
    best = scored[0]
    pick = {"topic": best["topic"], "source": "first-mover" if best.get("fresh") else "proven demand",
            "why": best.get("why"), "score": best["score"], "stats": best["stats"],
            "runner_ups": [{"topic": x["topic"], "score": x["score"]} for x in scored[1:5]]}
    json.dump(pick, open(os.path.join(WORK, "topic_pick.json"), "w"), ensure_ascii=False, indent=1)
    print(pick["topic"])


if __name__ == "__main__":
    main()

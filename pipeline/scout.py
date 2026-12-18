"""Niche scout: finds SMALL channels that win repeatedly in each of our niches, and the outlier videos
(views far above the channel's subscriber count) from the last 6 months. Prints compact lines to read
in the run log. Cost: about SEEDS YouTube searches per channel (100 quota units each).

usage: python3 scout.py [channel_key|all] [seeds_per_channel]
"""
import datetime
import os
import json
import re
import sys
import urllib.parse

_argv, sys.argv = sys.argv, ["topic.py", "dimeline", "/tmp/scout_work"]
import lib  # noqa: E402
from channels import CHANNELS  # noqa: E402
sys.argv = _argv


KEY = os.environ["YOUTUBE_API_KEY"]
YT = "https://www.googleapis.com/youtube/v3/"
WHICH = sys.argv[1] if len(sys.argv) > 1 else "all"
SEEDS = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 8
QUERIES = [q.strip() for q in os.environ.get("SCOUT_QUERIES", "").split("|") if q.strip()]
DAYS = int(os.environ.get("SCOUT_DAYS") or 180)
NOW = datetime.datetime.utcnow()


def get(path, **q):
    q["key"] = KEY
    return lib.http("GET", YT + path + "?" + urllib.parse.urlencode(q), tries=1 if path == "search" else 3)


def secs(d):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
    return sum(int(x or 0) * k for x, k in zip(m.groups(), (3600, 60, 1))) if m else 0


def videos(ids):
    out = []
    for i in range(0, len(ids), 50):
        r = get("videos", part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50]))
        for it in r.get("items", []):
            pub = datetime.datetime.strptime(it["snippet"]["publishedAt"][:10], "%Y-%m-%d")
            out.append({"id": it["id"], "t": it["snippet"]["title"], "ch": it["snippet"]["channelId"],
                        "chn": it["snippet"]["channelTitle"], "v": int(it["statistics"].get("viewCount", 0)),
                        "d": max(1, (NOW - pub).days), "len": secs(it["contentDetails"]["duration"]) // 60,
                        "lang": it["snippet"].get("defaultAudioLanguage") or it["snippet"].get("defaultLanguage") or ""})
    return out


def chans(ids):
    out = {}
    for i in range(0, len(ids), 50):
        r = get("channels", part="snippet,statistics", id=",".join(ids[i:i + 50]))
        for it in r.get("items", []):
            st = it.get("statistics", {})
            out[it["id"]] = {"subs": int(st.get("subscriberCount", 0) or 0), "n": int(st.get("videoCount", 0) or 0),
                             "born": it["snippet"]["publishedAt"][:10], "name": it["snippet"]["title"]}
    return out


def scout(key):
    ch = CHANNELS[key]
    hi = ch["lang_code"] == "hi"
    seeds = QUERIES or lib.gemini(f"""YouTube channel niche: "{ch['name']}" ({ch['language']}; {ch['audience']}). Lanes: {ch['lanes']}.
{('Format: ' + ch['format']) if ch.get('format') else ''}
Give {SEEDS} short YouTube search queries (2-4 words, as real viewers type them in {ch['language']}{' - mix Devanagari and Hinglish' if hi else ''})
that together cover the WHOLE niche broadly: different sub-themes, not specific single topics.
Return JSON {{"q": ["..."]}}""", model=lib.FAST_MODEL, json_out=True, temperature=0.4)["q"][:SEEDS]
    per_query = bool(QUERIES)
    print(f"SEEDS|{key}|{json.dumps(seeds, ensure_ascii=False)}", flush=True)
    after = (NOW - datetime.timedelta(days=DAYS)).strftime("%Y-%m-%dT00:00:00Z")
    ids = []
    for q in seeds:
        p = {"part": "snippet", "q": q, "type": "video", "maxResults": 50, "order": "viewCount",
             "publishedAfter": after}
        if os.environ.get("SCOUT_LENGTH", "long") != "any":
            p["videoDuration"] = os.environ.get("SCOUT_LENGTH") or "long"
        p.update({"regionCode": "IN", "relevanceLanguage": "hi"} if hi else {"regionCode": "US", "relevanceLanguage": "en"})
        if os.environ.get("SCOUT_REGION"):
            reg, lang = os.environ["SCOUT_REGION"].split(":")
            p.update({"regionCode": reg, "relevanceLanguage": lang})
        try:
            r = get("search", **p)
        except Exception as e:  # noqa: BLE001
            print(f"ERR|{key}|search {q}: {str(e)[:150]}", flush=True)
            continue
        got = [i["id"]["videoId"] for i in r.get("items", [])]
        if per_query:  # custom research: show the top results of each query as they are
            for v in sorted(videos(got[:25]), key=lambda v: -v["v"])[:12]:
                print(f"Q|{q}|{v['v']}|{v['d']}d|{v['len']}m|{v['chn'][:26]}|{v['t'][:105]}", flush=True)
        ids += [i for i in got if i not in ids]
    vs = videos(ids)
    cs = chans(list({v["ch"] for v in vs}))
    floor = 20000 if hi else 50000
    # 1. outlier videos: views far above the channel's subscriber count (YouTube pushed them to strangers)
    outl = []
    for v in vs:
        c = cs.get(v["ch"])
        if not c or v["v"] < floor:
            continue
        v["subs"], v["ratio"] = c["subs"], v["v"] / max(c["subs"], 1000)
        outl.append(v)
    outl.sort(key=lambda v: -v["ratio"])
    for v in outl[:45]:
        print(f"OUT|{key}|{v['ratio']:.1f}x|{v['v']}|subs {v['subs']}|{v['d']}d|{v['len']}m|{v['chn'][:28]}|{v['t'][:110]}", flush=True)
    # 2. small channels that keep winning: read their whole catalogue
    small = sorted({v["ch"] for v in vs if cs.get(v["ch"]) and cs[v["ch"]]["subs"] < 150000 and cs[v["ch"]]["n"] <= 80},
                   key=lambda c: -max(v["v"] for v in vs if v["ch"] == c))[:30]
    for c in small:
        try:
            pl = get("playlistItems", part="contentDetails", playlistId="UU" + c[2:], maxResults=50)
            cat = [x for x in videos([i["contentDetails"]["videoId"] for i in pl.get("items", [])]) if x["len"] >= 8]
        except Exception as e:  # noqa: BLE001
            print(f"ERR|{key}|catalogue {c}: {str(e)[:120]}", flush=True)
            continue
        if len(cat) < 3:
            continue
        views = sorted(x["v"] for x in cat)
        med = views[len(views) // 2]
        hit = sum(1 for x in cat if x["v"] >= floor) / len(cat)
        if med < floor // 4 and hit < 0.3:
            continue
        i = cs[c]
        print(f"CHAN|{key}|{i['name'][:34]}|subs {i['subs']}|videos {i['n']} ({len(cat)} long)|born {i['born']}|median {med}|hit-rate {hit:.0%}", flush=True)
        for x in sorted(cat, key=lambda x: -x["v"])[:14]:
            print(f"  VID|{x['v']}|{x['d']}d|{x['len']}m|{x['t'][:110]}", flush=True)


def catalogue(handle):
    r = get("channels", part="snippet,statistics,contentDetails", forHandle=handle.lstrip("@"))
    it = r["items"][0]
    st = it["statistics"]
    print(f"CHANNEL|{it['snippet']['title']}|subs {st.get('subscriberCount')}|videos {st.get('videoCount')}|"
          f"views {st.get('viewCount')}|born {it['snippet']['publishedAt'][:10]}", flush=True)
    pl, ids, tok = it["contentDetails"]["relatedPlaylists"]["uploads"], [], ""
    for _ in range(4):
        q = dict(part="contentDetails", playlistId=pl, maxResults=50)
        if tok:
            q["pageToken"] = tok
        x = get("playlistItems", **q)
        ids += [i["contentDetails"]["videoId"] for i in x.get("items", [])]
        tok = x.get("nextPageToken")
        if not tok:
            break
    for v in sorted(videos(ids), key=lambda v: v["d"]):
        print(f"  CV|{v['v']}|{v['d']}d|{v['len']}m|{v['t'][:120]}", flush=True)


if os.environ.get("SCOUT_HANDLE"):
    catalogue(os.environ["SCOUT_HANDLE"])
    sys.exit(0)
for k in (CHANNELS if WHICH == "all" else [WHICH]):
    try:
        scout(k)
    except Exception as e:  # noqa: BLE001
        print(f"ERR|{k}|{str(e)[:300]}", flush=True)

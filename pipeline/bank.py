"""Weekly topic bank: researches demand once a week and fills the Topic Requests sheet with verified topics.

Nightly runs then take the next verified topic from the sheet without any YouTube search, so the
YouTube 'Search Queries per day' limit is only used here (about 25 searches per channel per week).

usage: python3 bank.py [per_channel_candidates]
"""
import datetime
import json
import sys

PER = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 25
_argv, sys.argv = sys.argv, ["topic.py", "dimeline", "/tmp/bank_work"]
import drive  # noqa: E402
import lib  # noqa: E402
from channels import CHANNELS  # noqa: E402
import topic as T  # noqa: E402
sys.argv = _argv
KEEP = 14  # verified topics kept per channel (two weeks of daily videos)
NAMES = {"dimeline": "Dimeline", "vault": "Vault of Time", "fullarc": "The Full Arc", "kundli": "Crore Story"}


def log(*a):
    print(*a, file=sys.stderr, flush=True)


def candidates(key, done):
    ch = CHANNELS[key]
    done_txt = "\n".join("- " + x for x in done[-80:]) or "(none yet)"
    r = lib.gemini(f"""You pick topics for the YouTube channel "{ch['name']}" ({ch['language']}; {ch['audience']}).
Winning lanes: {ch['lanes']}.
{('Required format: ' + ch['format']) if ch.get('format') else ''}
Already made (never repeat or overlap):
{done_txt}
Give {PER} different topics with the strongest PROVEN demand on YouTube for this audience right now: famous subjects
that already have several long videos with big views. Order best first.
Return JSON {{"candidates": [{{"topic": "the topic as a clear working title in {ch['language']}",
"search_query": "how a viewer would search it on YouTube{' (Hinglish/Roman letters)' if key == 'dimeline' else ''}"}}]}}""",
                   model=lib.TEXT_MODEL, json_out=True, search=True, temperature=0.7)
    return (r.get("candidates") if isinstance(r, dict) else r) or []


def seed(path):
    """Put a hand-researched list of verified topics into the sheet (owner rows and unused bank rows kept)."""
    d = drive.Drive()
    rows = d.topic_requests()
    new = json.load(open(path))
    have = {(r.get("Channel"), r.get("Topic")) for r in rows}
    rows = [r for r in rows if r.get("Topic")]
    # seeded rows go first for their channel, then anything already in the sheet
    out = new + [r for r in rows if (r.get("Channel"), r.get("Topic")) not in {(n["Channel"], n["Topic"]) for n in new}]
    d.write_topic_sheet(out)
    log(f"seeded {len(new)} verified topics; sheet now has {len(out)} rows ({len(have)} before)")


def main():
    d = drive.Drive()
    state = d.read_json("pipeline_state.json") or {}
    rows = d.topic_requests()
    # keep the owner's own rows and any verified rows not yet used; rebuild the rest
    owner = [r for r in rows if not (r.get("Notes") or "").lower().startswith("verified")]
    today = datetime.date.today().isoformat()
    new_rows = []
    quota_out = False
    for key in CHANNELS:
        T.CH_KEY, T.CH = key, CHANNELS[key]
        done = list(state.get(key, [])) + list(CHANNELS[key].get("already_made", []))
        try:
            done += T.channel_titles()
        except Exception as e:  # noqa: BLE001
            log(key, "channel titles:", e)
        scored = []
        for c in candidates(key, done)[:PER]:
            if quota_out:
                break
            try:
                st = T.yt_stats(c["search_query"], c["topic"])
            except Exception as e:  # noqa: BLE001
                if "429" in str(e) or "quota" in str(e).lower():
                    log("YouTube search limit reached - stopping research for today")
                    quota_out = True
                    break
                log("stats failed:", c["topic"], e)
                continue
            sc = T.score(st, False, False)
            log(f"{key:8s} {sc:6.2f}  top {st['top']:>10,}  big {st['big']}  {c['topic'][:70]}")
            if sc >= 0:
                proof = (f"verified {today}: top video {st['top']:,} views, {st['big']} videos over "
                         f"{CHANNELS[key]['big_views']:,}, {st.get('small_hits', 0)} small-channel breakouts; e.g. {st['examples'][0]['title'][:70] if st['examples'] else ''}")
                scored.append((sc, {"Channel": NAMES[key], "Topic": c["topic"], "Notes": proof}))
        scored.sort(key=lambda x: -x[0])
        kept = [r for _, r in scored[:KEEP]]
        log(f"{key}: {len(kept)} verified topics")
        # verified rows from earlier weeks that were not used yet stay at the end
        old = [r for r in rows if (r.get("Notes") or "").lower().startswith("verified")
               and T.channel_of(r.get("Channel", "")) == key and r["Topic"] not in done
               and r["Topic"] not in {k["Topic"] for k in kept}]
        new_rows += kept + old
    d.write_topic_sheet(owner + new_rows)
    log(f"Topic Requests sheet updated: {len(owner)} of your rows kept, {len(new_rows)} verified rows")
    print(json.dumps({"verified": len(new_rows), "owner_rows": len(owner)}))


if __name__ == "__main__":
    if "--seed" in _argv:
        seed(_argv[_argv.index("--seed") + 1])
    else:
        main()

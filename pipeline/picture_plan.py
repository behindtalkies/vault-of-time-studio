"""Shot list for a voiced script: cuts the narration into shots, then Gemini writes one painting per shot.
usage: picture_plan.py script.json timing.json out_dir      (no pictures are made here)"""
import concurrent.futures as cf, json, os, re, sys, threading
import lib

script, timing, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
S = json.load(open(script)); T = json.load(open(timing))["parts"]
END = float(os.environ.get("TOTAL_SECONDS", "0")) or T[-1]["end"] + 1.5
MOVE_UNTIL = 300.0
lib.PRICES["pro"] = (4.0, 20.0)  # dearest current Gemini text model, so the cap is never passed
CAP = float(os.environ.get("PLAN_CAP_INR", "300"))


def target(t):  # wanted, shortest, longest shot in seconds
    return (4.2, 2.6, 6.0) if t < 90 else (5.8, 3.5, 8.0) if t < MOVE_UNTIL else (7.6, 4.6, 10.5)


def words():
    W = []
    for pi, p in enumerate(T):
        ws = p["text"].split(); tot = sum(len(w) + 1 for w in ws); t = p["start"]
        for i, w in enumerate(ws):
            d = (p["end"] - p["start"]) * (len(w) + 1) / tot
            end = 0 if re.search(r"[.?!]['\"]?$", w) else 2.5 if re.search(r"[,;:]$", w) else 14
            W.append(dict(w=w, s=t, c=p["chapter"], cost=-4 if i == len(ws) - 1 else end)); t += d
    return W


def cut(W):
    n = len(W); t = [w["s"] for w in W] + [END]
    best = [0.0] + [1e18] * n; prev = [0] * (n + 1)
    for j in range(1, n + 1):
        force = j == n or W[j]["c"] != W[j - 1]["c"]
        for i in range(j - 1, max(-1, j - 60), -1):
            d = t[j] - t[i]; g, lo, hi = target(t[i])
            if W[i]["c"] != W[j - 1]["c"]:
                break
            c = best[i] + (d - g) ** 2 + (0 if force else W[j - 1]["cost"])
            c += 40 * max(0, lo - d) ** 2 + 40 * max(0, d - hi) ** 2
            if c < best[j]:
                best[j], prev[j] = c, i
    L, j = [], n
    while j:
        i = prev[j]; L.append((i, j)); j = i
    L.reverse()
    return [dict(id=k, ch=W[i]["c"], s=round(t[i], 2) if k else 0.0, e=round(t[j], 2), text=" ".join(w["w"] for w in W[i:j]))
            for k, (i, j) in enumerate(L)]


SYSTEM = """You are the visual director of a serious English history documentary for American adults, told entirely with
hand-painted illustrations that a slow camera moves across. You choose what the viewer sees at each moment.
Quality bar: a viewer with the sound off should still feel the story; a historian should find nothing wrong.

HOW TO CHOOSE THE PICTURE
- Show the exact thing being said at that moment: the object, the act, the place. Not a vague mood picture.
- When the line is abstract, find one concrete scene or a strong visual metaphor in the real world (never glowing holograms).
- Vary the framing: extreme wide, wide, medium, close-up of hands or an object, over the shoulder, low angle, from above,
  through a doorway. Never the same framing twice in a row, never the same place, person or light three times in a row.
- Every painting in the film must be different. Do not return to an earlier image with other words.
- Human scale: small people against big places works well. Emotion on ordinary faces works well.

HISTORICAL TRUTH
- Clothes, tools, buildings, boats, plants, animals and landscape must fit the date and place being described. Say them concretely.
- Nothing invented: no aliens, no glowing ruins, no lost super-city shown as fact. If the narrator imagines something
  ("suppose", "if somebody"), paint it as an ordinary quiet scene and set "imagined": true.
- Early humans: dignified, capable people of the right region; for 300,000 years ago in Morocco heavy brows and a long low head,
  dark skin, simple hide clothing. Never apes, never grunting cavemen.
- Real named people (scientists, writers, engineers): NEVER paint a face or a likeness. Show hands, a back view, a desk, a silhouette.
- No logos, no brand names, no TV characters, no national emblems, no readable writing of any kind inside the painting.
- No gore, no bodies. Graves and bones only quietly.

WRITING THE PAINTING ("paint")
- 35 to 65 words, plain English, one clear moment: subject first, then what they do or how it lies, setting, foreground and background, light.
- Each person is described once. Say "one" when there is one. No crowds of identical faces: crowds from behind or far away.
- No style words (style is added later), no camera brand words, no names in capitals.
- Never ask for words, numbers, labels, charts or arrows inside the painting. Those go in "overlay" and are added cleanly later.

OTHER FIELDS
- "kind": "scene" normally; "map" when the line is about where something is or how far; "number" when one big figure is the point.
  For map: "paint" is a hand-painted textured land and sea map without any writing, and say exactly which coasts it shows.
  At most one map or number in any 8 shots.
- "overlay": "" for most shots. At most 5 words or one figure, English, exactly as the narrator says it, only where it truly helps.
- "move": for shots marked MOVES write one or two small natural actions of people, water, smoke, fire, cloth or animals, camera locked,
  objects and buildings never move. For all other shots "".
- "zoom": "in", "out", "left", "right", "up" or "down", whichever suits the picture; vary it.
- "sound": "" for most shots. Only where something in the picture clearly makes a sound: two to five words, like "distant surf on rocks".
- "hero": true for the few strongest moments (about one shot in twelve).

Answer with a JSON array only, one object for every shot id you were given, in order:
{"id":0,"kind":"scene","paint":"...","move":"","zoom":"in","overlay":"","sound":"","hero":false,"imagined":false}"""

lock = threading.Lock(); PLAN = {}


def chapter(ch, shots):
    title = "Opening" if ch == 0 else (S["chapters"][ch - 1].get("title") or "")
    done = []
    todo = [x for x in shots if x["id"] not in PLAN]
    for a in range(0, len(todo), 20):
        part = todo[a:a + 20]
        done = [x for x in shots if x["id"] in PLAN and x["id"] < part[0]["id"]]
        if lib.gemini_spent_inr() > CAP:
            print("CAP REACHED before chapter", ch, "shot", part[0]["id"], flush=True); return
        lines = "\n".join(f'{x["id"]}{" MOVES" if x["s"] < MOVE_UNTIL else ""} ({x["e"] - x["s"]:.1f}s): {x["text"]}' for x in part)
        before = "\n".join(f'{x["id"]}: {PLAN[x["id"]]["paint"]}' for x in done[-14:])
        p = (f"FILM: {S['title']}\nCHAPTER {ch}: {title}\n\nFULL TEXT OF THIS CHAPTER, for context:\n"
             + " ".join(x["text"] for x in shots)
             + (f"\n\nPICTURES ALREADY CHOSEN JUST BEFORE (do not repeat them):\n{before}" if before else "")
             + f"\n\nWRITE THE PICTURES FOR THESE {len(part)} SHOTS:\n{lines}")
        need = {x["id"] for x in part}
        for attempt in range(1):
            r = lib.gemini(p, system=SYSTEM, json_out=True, temperature=0.9)
            r = r if isinstance(r, list) else r.get("shots") or next((v for v in r.values() if isinstance(v, list)), [])
            got = {int(x["id"]): x for x in r if str(x.get("paint", "")).strip()}
            if need <= set(got):
                break
            print("chapter", ch, "missing", sorted(need - set(got)), flush=True)
        with lock:
            for x in part:
                if x["id"] in got:
                    PLAN[x["id"]] = {**x, **{k: got[x["id"]].get(k) for k in ("kind", "paint", "move", "zoom", "overlay", "sound", "hero", "imagined")}}
                    if x["s"] >= MOVE_UNTIL:
                        PLAN[x["id"]]["move"] = ""
                    done.append(x)
            json.dump([PLAN[k] for k in sorted(PLAN)], open(f"{out}/shots.json", "w"), ensure_ascii=False, indent=0)
        print(f"chapter {ch}: {len(done)}/{len(shots)}  spent Rs {lib.gemini_spent_inr():.0f}", flush=True)


shots = cut(words())
D = [x["e"] - x["s"] for x in shots]
print(len(shots), "shots; shortest %.1f longest %.1f; moving %d" % (min(D), max(D), sum(x["s"] < MOVE_UNTIL for x in shots)), flush=True)
json.dump(shots, open(f"{out}/cuts.json", "w"), ensure_ascii=False, indent=0)
if os.environ.get("CUT_ONLY"):
    sys.exit()
if os.path.exists(f"{out}/shots.json"):  # continue an earlier run
    PLAN.update({x["id"]: x for x in json.load(open(f"{out}/shots.json"))}); print("kept", len(PLAN), flush=True)
by = {}
for x in shots:
    by.setdefault(x["ch"], []).append(x)
with cf.ThreadPoolExecutor(4) as ex:
    for f in [ex.submit(chapter, c, v) for c, v in by.items()]:
        f.result()
for c in sorted({x["ch"] for x in shots if x["id"] not in PLAN}):  # single shots that were skipped
    chapter(c, by[c])
miss = [x["id"] for x in shots if x["id"] not in PLAN]
import base64, lzma
b = base64.b64encode(lzma.compress(json.dumps([PLAN[k] for k in sorted(PLAN)], ensure_ascii=False).encode())).decode()
for i in range(0, len(b), 4000):
    print("PLANDATA", i // 4000, b[i:i + 4000], flush=True)
print("DONE", len(PLAN), "of", len(shots), "missing", miss, "spent Rs %.0f" % lib.gemini_spent_inr(), flush=True)
sys.exit(1 if miss else 0)

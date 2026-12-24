"""A second pair of eyes on a finished script: facts, language, dull places. usage: script_review.py script.json"""
import datetime, json, sys
import lib
lib.PRICES["pro"] = (4.0, 20.0)
s = json.load(open(sys.argv[1]))
text = "OPENING\n" + s["hook"] + "".join(f"\n\n### {i + 1}. {c['title']}\n{c['text']}" for i, c in enumerate(s["chapters"]))
SYS = """You are a demanding reviewer: a fact-checker who knows Indian history and business, and also the head writer of a top Hindi YouTube documentary channel.
Today is {today}. Your own knowledge stops earlier, so events and figures up to today can be real even if you have never heard of them: never call a date before today 'future' or 'fictional', and mark such items unsure.
You did not write this script. Find what is WRONG or WEAK. Do not praise. Report only real problems, each with the exact phrase copied from the script.
Check: (1) factual errors, wrong dates, numbers, names, claims stated as fact that scholars dispute, legends told as history without saying so,
anything unfair to a religion, caste or region; (2) Hindi that sounds translated, wrong grammar or gender, words a North Indian viewer would not use in speech,
spellings a text-to-speech voice would read wrongly; (3) dull stretches where viewers leave, promises made in the opening and not kept, repeated phrases or devices;
(4) the most important things missing for the promise the title makes, at most three.""".replace("{today}", datetime.date.today().isoformat())
if "fullarc" in sys.argv[1] or "vault" in sys.argv[1]:
    SYS = SYS.replace("top Hindi YouTube documentary channel", "top American YouTube channel").replace("Hindi that sounds translated, wrong grammar or gender, words a North Indian viewer would not use in speech", "English that sounds stiff or unnatural to an American viewer")
FIXLANG = "English" if ("fullarc" in sys.argv[1] or "vault" in sys.argv[1]) else "Hindi"
p = f"""TITLE: {s['title']}

{text}

Return JSON: {{"score": 0-10, "facts": [{{"where": chapter number, "phrase": "exact words", "problem": "in English", "fix": "{FIXLANG} replacement", "sure": "certain|likely|unsure"}}],
"language": [{{"where": n, "phrase": "", "problem": "", "fix": ""}}], "weak": [{{"where": n, "problem": "", "fix": ""}}], "missing": ["..."], "opening": "what to change in the first 60 seconds"}}"""
r = lib.gemini(p, system=SYS, json_out=True, temperature=0.2)
print("SPENT Rs %.0f" % lib.gemini_spent_inr())
print("REVIEW", json.dumps({k: v for k, v in r.items() if not isinstance(v, list)}, ensure_ascii=False))
for k, v in r.items():
    for x in v if isinstance(v, list) else []:
        print("REVIEW", k, json.dumps(x, ensure_ascii=False), flush=True)

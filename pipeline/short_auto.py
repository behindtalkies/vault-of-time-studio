"""Writes the spec for one Short by itself (topic, sourced script, picture list) and hands it to short_make.py."""
import json
import os
import re
import subprocess
import sys

import drive
import lib
from channels import CHANNELS
from lib import log

key = sys.argv[1] if len(sys.argv) > 1 else "fullarc"
CH = CHANNELS[key]
d = drive.Drive()
done = [f["name"] for f in d.list_folders(d.ensure_tree()[CH["drive_folder"]]) if f["name"].startswith("SHORT - ")]
notes, sources = lib.gemini(
    f"You research a 45-second YouTube Short for the history channel {CH['name']} (US audience). Find ONE astonishing, "
    "well-documented fact about a world-famous historical figure who is dead (rulers, tycoons, outlaws, mob bosses, "
    "inventors, generals): a hard number or a myth that is false, the kind that makes people say 'wait, what?'. It must "
    "be confirmed by at least two reliable sources (books, museums, major newspapers, encyclopedias). Avoid anything "
    "already made: " + "; ".join(done)[:1500] + ". Give: the person, the fact, 6-8 supporting details with numbers and "
    "dates, what is disputed or only claimed by one source, and the sources.", search=True, temperature=0.9)
spec = lib.gemini(
    "Turn this research into the spec of a 45-second vertical Short. Use only facts in the research; attribute anything "
    "that rests on one source ('according to ...'). No living people.\n\nRESEARCH:\n" + notes[:7000] + """

Rules for the narration: American English, 12-13 sentences, 125-140 words in total. Sentence 1 is the hook: the fact
itself, stated flat in under 14 words, no 'did you know'. A new reveal every sentence or two. Around the middle one short
re-hook sentence ('But that's not the strangest part.'). The last sentence leads straight back into sentence 1 so the
Short loops. Numbers written as words.
Rules for the pictures: 1-3 per sentence (22-24 in total), each an English prompt for a photoreal period scene that shows
exactly what the sentence says. Never show a recognisable face of the real person: hands, backs, silhouettes, objects,
places, crowds. No written text in any picture: no signs, newspapers, documents, banners or labels with words.
Return JSON:
{"folder": "3-5 plain English words naming the Short",
 "title_lines": ["first line, capitals, max 15 characters", "second line, capitals, max 16 characters"],
 "keywords": ["5-8 single lowercase words from the narration to colour gold"],
 "kling_first": "how the first picture moves for 5 seconds",
 "music": "one sentence describing a fitting instrumental underscore",
 "sentences": [{"t": "sentence", "shots": [{"p": "picture prompt", "big": "optional: a number of at most 10 characters to slam on screen, on at most 3 shots in the whole Short"}]}],
 "upload": {"title": "under 50 characters", "description": "two lines, the second names the main source", "hashtags": "#x #history #shorts"},
 "sources": ["publication or book, year: what it confirms"]}""", json_out=True, temperature=0.6)
spec.update({"channel": key, "lang": "en", "voice": CH.get("voice_default", "nPczCjzI2devNBz1zQrb"), "title_size": 118,
             "style": CH["image_style"] + ", no real person's likeness, faces turned away or out of frame"})
spec["sentences"][0]["title"] = True
spec["folder"] = re.sub(r"[^A-Za-z0-9 ]", "", spec.get("folder", "History Short"))[:40].strip() or "History Short"
spec["folder"] = " ".join(w if w.isupper() else w.capitalize() for w in spec["folder"].split() if w.lower() != "short")
spec.setdefault("upload", {})["related"] = "The matching Full Arc documentary if there is one"
words = sum(len(s["t"].split()) for s in spec["sentences"])
log(f"short planned: {spec['folder']} | {len(spec['sentences'])} sentences, {words} words | hook: {spec['sentences'][0]['t']}")
if not 95 <= words <= 165 or len(spec["sentences"]) < 9:
    raise SystemExit("script out of range, not making it")
env = dict(os.environ, SHORT_SPEC=json.dumps(spec, ensure_ascii=False))
raise SystemExit(subprocess.run([sys.executable, "short_make.py"], env=env).returncode)

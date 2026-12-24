"""Gemini listens to a finished sound mix and lists problems with timestamps.
usage: sound_check.py AUDIO.mp3 [SCRIPT.json]   (audio under 18 MB: use 32-48 kbps mono mp3)"""
import base64, json, sys
import lib

audio = open(sys.argv[1], "rb").read()
if len(audio) > 18_000_000:
    sys.exit("audio over 18 MB: re-encode at a lower bitrate or split it")
script, say = "", {}
if len(sys.argv) > 2:
    s = json.load(open(sys.argv[2]))
    say = s.get("say", {})
    script = "OPENING\n" + s["hook"] + "".join(f"\n\n### {c['title']}\n{c['text']}" for c in s["chapters"])
p = f"""You are the sound supervisor of a top American history documentary channel. Listen to the whole recording. Do not praise. List only real problems, each with a timestamp mm:ss.
Check: (1) VOICE: words skipped, repeated, garbled or cut off; names said wrongly (expected pronunciations: {json.dumps(say, ensure_ascii=False)}); flat or rushed passages; odd breaths, clicks, robotic sound.
(2) MIX: any moment where music or effects make the voice hard to follow; sudden jumps in loudness; silence that sounds like a mistake; clipping or distortion.
(3) MUSIC: does it sound like suspense and tension (wanted) or spiritual, cheerful or cheap (not wanted); loops that get tiring; mood that does not match what is being said.
(4) EFFECTS: missing where the story clearly needs one (cannon, storm, crowd, horses), in the wrong place, too loud, or fake sounding.
Return JSON: {{"score": 0-10, "voice": [{{"at": "mm:ss", "problem": "", "fix": ""}}], "mix": [...], "music": [...], "effects": [...], "worst_three": ["..."], "music_mood": "one line"}}
{("SCRIPT THAT SHOULD BE SPOKEN:" + chr(10) + script) if script else ""}"""
body = {"contents": [{"role": "user", "parts": [{"text": p}, {"inline_data": {"mime_type": "audio/mp3", "data": base64.b64encode(audio).decode()}}]}],
        "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"}}
model = lib.TEXT_MODEL
r = lib._post_gemini(model, body, timeout=900, think="low")
lib._track("gemini-audio", model, r)
out = lib.parse_json("".join(x.get("text", "") for x in r["candidates"][0]["content"]["parts"] if not x.get("thought")))
print("SPENT Rs %.0f" % lib.gemini_spent_inr())
print("SOUND", json.dumps({k: v for k, v in out.items() if not isinstance(v, list)}, ensure_ascii=False))
for k, v in out.items():
    for x in v if isinstance(v, list) else []:
        print("SOUND", k, json.dumps(x, ensure_ascii=False), flush=True)

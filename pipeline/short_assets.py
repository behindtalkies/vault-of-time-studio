"""Voice (with word timings) and a music bed for one Short. Files go to ./out for a short-lived private download."""
import json
import os
import time

import lib
from lib import log

os.makedirs("out", exist_ok=True)
text = os.environ["SHORT_TEXT"].strip()
voice = os.environ.get("SHORT_VOICE") or "nPczCjzI2devNBz1zQrb"
lang = os.environ.get("SHORT_LANG") or None
t0 = int(time.time()) - 5
try:
    audio, align, _ = lib.tts(text, voice, settings={"stability": 0.4, "similarity_boost": 0.8, "style": 0.45,
                                                     "use_speaker_boost": True, "speed": 1.08}, language=lang)
finally:
    time.sleep(3)
    log("ElevenLabs history removed:", lib.xi_delete_history(lib.xi_history_ids_since(t0)))
open("out/voice.mp3", "wb").write(audio)
json.dump(align, open("out/align.json", "w"), ensure_ascii=False)
log("voice ok,", len(audio) // 1024, "KB")
mp = os.environ.get("SHORT_MUSIC", "").strip()
if mp:
    for i in range(3):
        try:
            open("out/music.mp3", "wb").write(lib.lyria_music(mp + " Instrumental only, no vocals. About 70 seconds."))
            log("music ok")
            break
        except Exception as e:  # noqa: BLE001
            log("music try failed:", str(e)[:150])

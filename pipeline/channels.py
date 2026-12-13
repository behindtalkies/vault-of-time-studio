"""Per-channel settings and rules. Everything editorial lives here."""

COMMON_RULES = """
- Every fact must come from the research notes. Never invent names, numbers, dates, quotes or sources.
- Myths are told as myths ("the legend says"); disputed ideas are labelled as disputed, and the script says what most historians think.
- No communal, caste or religious-dispute framing. No insults to any community or faith.
- No real living people. No graphic violence.
"""

CHANNELS = {
    "dimeline": {
        "name": "Dimeline",
        "drive_folder": "dimeline",
        "language": "Hindi",
        "lang_code": "hi",
        "audience": "North Indian Hindi-speaking viewers, mostly men 18-44, on mobile and TV",
        "minutes": 36,
        "wpm": 140,
        "big_views": 100_000,
        "youtube_id": "UCsKXITblm7rtajPlTOB3gnQ",
        "chapters": 8,
        "voice_env": "HINDI_VOICE_ID",
        "style": ("natural spoken Hindi (Hindustani) like a top Hindi YouTube documentary narrator: simple everyday "
                  "words, short sentences, warm and gripping, rising tension, no textbook or Sanskritised Hindi, "
                  "English words where Indians naturally use them. Write in Devanagari script. Numbers written as words."),
        "lanes": ("'X कैसे बना?' monuments and engineering of India; hidden history of India; everyday life in old India "
                  "('100 साल पहले...'); the wealth and fall of Indian kingdoms"),
        "image_style": ("photorealistic cinematic film still, historically accurate Indian setting and clothing of the period, "
                        "golden-hour light, atmospheric dust, rich colour, 35mm film grain, shallow depth of field, "
                        "no text, no watermark, no logo"),
        "title_rules": "Hindi question title, under 70 characters, ending with ' | पूरी कहानी' or ' | Full Documentary'.",
        "thumb_rules": ("photoreal dramatic scene with ONE person showing strong emotion in the foreground and the subject "
                        "large behind; 2-4 huge Hindi words; white with one word in yellow; thick black outline"),
        "subscribe": "अगर आपको ऐसी अनसुनी कहानियाँ पसंद हैं, तो Dimeline को सब्सक्राइब ज़रूर करें।",
    },
    "vault": {
        "name": "Vault of Time",
        "drive_folder": "vault",
        "language": "English",
        "lang_code": "en",
        "audience": "US viewers, mostly men 35-54, watching on TV from the home feed",
        "minutes": 45,
        "wpm": 150,
        "big_views": 200_000,
        "youtube_id": "UChkz-8eueaCNJQFssMwzxSQ",
        "chapters": 8,
        "voice_env": "ENGLISH_VOICE_ID",
        "voice_default": "nPczCjzI2devNBz1zQrb",
        "style": ("American English, calm and confident documentary storyteller: unhurried, warm, vivid scenes, plain "
                  "words, steady pace that holds attention for a long watch on TV; no shouting, no cliffhanger spam, "
                  "no academic jargon."),
        "format": ("SURVEY documentary: one big question answered through 6-10 places, civilizations or cases, one per "
                   "chapter (e.g. 'Six Great Civilizations Fell Before Ours: What Wiped Them Out?', 'Ancient Structures "
                   "We Still Can't Explain'). Broad subjects with many famous examples, never a single narrow event."),
        "lanes": ("civilizations before us; lost and collapsed civilizations; ancient structures and how they were built; "
                  "deep prehistory; ancient catastrophes; what ancient texts really say"),
        "image_style": ("photorealistic cinematic film still, epic scale, historically accurate setting, dramatic natural "
                        "light, volumetric haze, rich but natural colour, 35mm film grain, no text, no watermark, no logo"),
        "title_rules": ("Big-question or list title in Title Case, under 70 characters, with a number when it fits "
                        "('Six Great Civilizations Fell Before Ours: What Wiped Them Out?'), ending with "
                        "' | Documentary'. Never 'for Sleep', never clickbait the video cannot answer."),
        "thumb_rules": ("a grid or panorama of 3-6 of the places/civilizations covered, epic and atmospheric, warm light, "
                        "2-4 huge words max, white with one word in yellow, thick black outline"),
        "subscribe": "If you love uncovering the lost chapters of human history, subscribe to Vault of Time.",
    },
}

import os as _os

if _os.environ.get("TEST_MINUTES"):
    for _c in CHANNELS.values():
        _c["minutes"] = float(_os.environ["TEST_MINUTES"])
        _c["chapters"] = 2

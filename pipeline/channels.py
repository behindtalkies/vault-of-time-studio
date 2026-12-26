"""Per-channel settings and rules. Everything editorial lives here."""

COMMON_RULES = """
- Every fact must come from the research notes. Never invent names, numbers, dates, quotes or sources.
- Myths are told as myths ("the legend says"); disputed ideas are labelled as disputed, and the script says what most historians think.
- No communal, caste or religious-dispute framing. No insults to any community or faith.
- No real living people. No graphic violence.
- Sound like this channel's own narrator, never like generic AI writing. Never use these phrases or close variants:
  "little did they know", "in the annals of history", "a tale of", "tapestry", "delve", "testament to",
  "shrouded in mystery", "the rest is history", "buckle up", "stood the test of time", "it is worth noting",
  "in a world where", "but here's the thing", "let that sink in", "unravel", "embark on a journey",
  "a story of ambition and betrayal", "nothing would ever be the same", "changed the course of history forever".
- Prefer concrete detail over adjectives: a named person, a date, a number, an object, a document, a place.
- Vary sentence length and rhythm; never open two chapters the same way.
"""

# phrases scanned for after writing; any hit is rewritten
BANNED_PHRASES = ["little did they know", "in the annals", "a tale of", "tapestry", "delve", "testament to",
                  "shrouded in mystery", "the rest is history", "buckle up", "stood the test of time",
                  "it is worth noting", "in a world where", "here's the thing", "let that sink in", "unravel",
                  "embark on", "nothing would ever be the same", "changed the course of history forever"]

CHANNELS = {
    "dimeline": {
        "name": "Dimeline",
        "drive_folder": "dimeline",
        "language": "Hindi",
        "lang_code": "hi",
        "audience": "North Indian Hindi-speaking viewers, mostly men 18-44, on mobile and TV",
        "minutes": 22,
        "wpm": 165,
        "voice_tempo": 1.14,   # 23 Dec 2026: the leading Hindi history channel speaks at ~175 words a minute, ours was ~142
        "gemini_budget": 2400,
        # videos started before 23 Dec 2026 were drawn in 2D: their fixes must keep that look (OLD_LOOK=2d)
        "art2d_old": {"art": "2d", "motion": "", "photo_share": 0, "gemini_budget": 2400, "minutes": 26, "image_style": (
            "2D digital illustration in a rich Indian historical graphic-novel style, bold clean ink outlines, flat "
            "colours with soft cel shading, expressive faces, warm earthy palette with deep indigo shadows, "
            "historically accurate Indian clothing, architecture and objects of the period, cinematic composition, "
            "same art style in every picture, not a photograph, not 3D, no text, no speech bubbles, no watermark")},
        "hq_images": True,
        "motion": "opening",
        "opening_beat_words": 13,  # a new shot about every 4-5 seconds while the viewer decides to stay
        "photo_share": 10,
        "big_views": 100_000,
        "youtube_id": "UCsKXITblm7rtajPlTOB3gnQ",
        "chapters": 8,
        "voice_env": "HINDI_VOICE_ID",
        "style": ("natural spoken Hindi (Hindustani) like a top Hindi YouTube documentary narrator: simple everyday "
                  "words, short sentences, warm and gripping, rising tension, no textbook or Sanskritised Hindi, "
                  "English words where Indians naturally use them. Write in Devanagari script. Numbers written as words."),
        "lanes": ("EVERYDAY LIFE IN OLD INDIA told as time travel ('100 साल पहले...', '1926 का बॉम्बे', daily life under the "
                  "Mughals, Mauryas or in Harappa: food, travel, markets, winters, weddings, cities) - favour cities and eras "
                  "other channels have not done; full-arc histories of India ('... की पूरी कहानी'); famines, epidemics and "
                  "disasters of Indian history; 'X कैसे बना?' monuments and engineering. PRIORITY (evidence of 23 Dec 2026): ordinary "
                  "people's daily life 100-150 years ago and 'how was it built' get millions; biographies of kings, invaders "
                  "and court politics get far less, so avoid them unless told through daily life or building. Never caste, communal or "
                  "religious-dispute subjects."),
        "image_style": ("photorealistic frame of rare colourised archival film footage, real Indian faces and hands at work, "
                        "historically accurate North Indian setting, clothing, tools and animals of the period, faded "
                        "sepia-gold palette, dust and haze in low sunlight, 35mm film grain, natural documentary framing "
                        "with people in the middle of a physical task, not posed, not glossy, not an illustration, no text, "
                        "no watermark, no logo"),
        "opening_rules": (
            "Choose ONE of two openings. (A) FOR 'HOW WAS IT BUILT' AND FAMOUS EVENTS: say in one line the simple version "
            "everybody already knows, then break it, then stack five or six concrete mysteries, each one or two short "
            "sentences and each left unanswered (an impossible place, a missing machine, a strange material, a number that "
            "does not add up, a famous rumour with evidence against it), saving the most surprising for last. (B) FOR EVERYDAY "
            "LIFE: start with the year and the hour and follow ONE ordinary person doing one physical job, action by action, "
            "in the present tense, so the viewer sees it like film; compare once with how easy it is today; then ask three or "
            "four questions the viewer now needs answered. Both: about 230 words, spoken in about 80 seconds, a new picture in "
            "every sentence, no greeting, no channel name, no answer given away. End by naming in one line the kinds of real "
            "sources the film is based on (only ones truly used), then go straight into the first scene."),
        "title_rules": ("Simple Hindi, under 75 characters, one concrete question a grandparent would understand, about a thing "
                        "everybody knows ('X कैसे बना?') or a time distance and an everyday act ('100 साल पहले ... कैसे ...?'), "
                        "plus one surprising concrete detail; may end with ' | Full Documentary'. Specific and true, never a "
                        "copy of another channel's title."),
        "thumb_rules": ("one wide, bright, photoreal sepia-gold period scene showing the act itself (building, travelling, "
                        "cooking, sleeping) with many small details and working people, no single posing hero; 2-4 huge Hindi "
                        "words across the top in white and yellow with thick black outline, one short strip at the bottom"),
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
        "big_views": 500_000,
        "youtube_id": "UChkz-8eueaCNJQFssMwzxSQ",
        "chapters": 8,
        "voice_env": "ENGLISH_VOICE_ID",
        "voice_default": "nPczCjzI2devNBz1zQrb",
        "style": ("American English, calm and confident documentary storyteller: unhurried, warm, vivid scenes, plain "
                  "words, steady pace that holds attention for a long watch on TV; no shouting, no cliffhanger spam, "
                  "no academic jargon."),
        "format": ("PREFERRED SHAPE - ONE CIVILIZATION DEEP DIVE: one ancient people, city or place for the whole film, told "
                   "through its strangest TRUE facts (how they lived, ate, ruled, worshipped, traded, fought and vanished), "
                   "each chapter one surprising side of them, always saying what the evidence is. Otherwise one of three "
                   "other shapes, whichever fits the topic: (1) SURVEY - one big question answered through 6-10 "
                   "places, artifacts or cases, one per chapter; (2) ANCIENT TEXT TOLD IN FULL - one ancient text or body of "
                   "tablets walked through from beginning to end, saying plainly what it actually says and what scholars "
                   "know, never invented claims; (3) REGION - the ancient sites of one region, especially North America "
                   "(mound builders, Chaco, Cahokia, Appalachia), one site per chapter."),
        "lanes": ("ONE ANCIENT CIVILIZATION OR CITY PER FILM and what was truly strange about it (Hittites, Minoans, "
                  "Etruscans, Carthage, Nabataeans of Petra, Olmecs, Indus Valley, Gobekli Tepe, Scythians, Nubia/Kush); "
                  "ancient North America and its forgotten cities and mounds (US viewers, underserved); what ancient texts "
                  "and tablets actually say (Sumerian, Enoch, Gilgamesh, Dead Sea Scrolls) - factual, debunking myths; "
                  "artifacts and structures that challenge the textbook story; deep prehistory"),
        "photo_share": 65,
        "hq_images": True,
        "photo_note": ("This channel's viewers distrust AI pictures of the ancient world. Wherever the real thing can be "
                       "shown, use a real photograph: the actual ruins and sites, artefacts and statues in museums, "
                       "inscriptions and tablets, landscapes, excavation photos and maps. Keep generated images only for "
                       "reconstructions of living scenes that no photograph can show."),
        "image_style": ("photorealistic cinematic film still, epic scale, historically accurate setting, dramatic natural "
                        "light, volumetric haze, rich but natural colour, 35mm film grain, no text, no watermark, no logo"),
        "title_rules": ("For a single civilization: name it and promise something strange and true about it, in our own "
                        "words ('The Etruscans Should Not Have Existed', 'What Nobody Tells You About Carthage', "
                        "'The Hittites Had a Secret Rome Never Learned') - never the phrases 'Weirder Than You Think' or "
                        "'Stranger Than You Think', which belong to another channel. "
                        "Short, concrete title in Title Case, under 60 characters: a tight numbered list with a challenge "
                        "('8 Ancient Artifacts Historians Still Argue About'), or 'What X Actually Says' for texts, or a "
                        "named place with its surprise ('The American City Older Than the Pyramids'). No ' | Documentary' "
                        "suffix needed. Never 'for Sleep', never a claim the video cannot prove, never another channel's title."),
        "thumb_rules": ("for a single civilization or text: ONE striking real-looking object or place from it (a mask, a "
                        "statue's face, a gate, a tablet) large and sharp against a dark background, with one odd detail "
                        "circled or arrowed; for surveys: a grid or panorama of 3-6 of the places/civilizations covered, epic and atmospheric, warm light, "
                        "2-4 huge words max, white with one word in yellow, thick black outline"),
        "subscribe": "If you love uncovering the lost chapters of human history, subscribe to Vault of Time.",
    },
    "fullarc": {
        "name": "The Full Arc",
        "drive_folder": "fullarc",
        "language": "English",
        "lang_code": "en",
        "audience": "US viewers, mostly men 25-54, curious about famous people, money and power; watch on TV and phone",
        "minutes": 40,
        "wpm": 150,
        "big_views": 500_000,
        "youtube_id": "UCWMa7UQjihWECWm2am-4P-A",
        "chapters": 9,
        "voice_env": "FULLARC_VOICE_ID",
        "voice_default": "wyWA56cQNU2KqUW4eCsI",  # Clyde (British narrator), chosen by blind test 26 Dec 2026; was Brian nPczCjzI2devNBz1zQrb
        "style": ("American English, sharp and confident explainer-storyteller (like the best 'Entire History' channels): "
                  "open cold with one astonishing concrete fact or number, then tell the WHOLE life or story in order, "
                  "birth to legacy; short plain sentences, real numbers and dates, clear cause and effect, a mini "
                  "cliffhanger at the end of every chapter; no academic jargon, no sleep pacing."),
        "format": ("ENTIRE-HISTORY biography: one famous icon (person, family, dynasty or company) told start to finish. "
                   "Chapter 0 is a 'Cold Open' (a striking scene or number from the middle of the story), then chapters "
                   "in time order, each titled 'Chapter N: <short title>'. End with what they left behind today."),
        "lanes": ("famous people Americans search for: tycoons and fortunes (Rockefeller, Vanderbilt, Carnegie, Ford, Disney, "
                  "Hughes); FALLEN DICTATORS AND THEIR EXCESS (Gaddafi, Saddam, Idi Amin, the Marcoses, Ceausescu, the Shah of "
                  "Iran) - dead or deposed rulers only; LUXURY AND FASHION HOUSE FOUNDERS (Gucci, Chanel, Ferrari, Louis "
                  "Vuitton); gangsters and outlaws; conquerors and rulers (Napoleon, Genghis Khan, Caesar, Cleopatra, "
                  "Stalin); presidents and dynasties (Kennedys, Roosevelts); modern icons (Jobs, Musk); families and "
                  "companies with a rise-and-fall arc"),
        "image_style": ("photorealistic cinematic film still, period-accurate setting and costume, dramatic natural light, "
                        "rich colour, 35mm film grain, no text, no watermark, no logo"),
        "title_rules": ("a catchy curiosity hook in Title Case, under 60 characters, that names the icon exactly as "
                        "Americans search it and promises one shocking turn of the story, ideally with an age, number "
                        "or money figure (e.g. 'How a 26-Year-Old Gangster Bought an Entire City | Al Capone', "
                        "'The Man Who Owned Chicago', 'Why America Feared Rockefeller'). NEVER use the words "
                        "'ENTIRE History' or 'in N Minutes' in the title; that phrase lives in the description."),
        "description_rules": ("Ziro-History style: a cold-open paragraph that starts with a concrete astonishing fact "
                              "(place, year, number), then one question, then a 'From <first thing> ... to <last thing>' "
                              "rundown of the main stops in the story, ending with a short punchy line."),
        "thumb_rules": ("ONE dramatic symbolic image: the icon as a figure glowing in a single strong colour (red, gold "
                        "or orange rim light) against a dark teal or navy background, doing something that shows the "
                        "hook (looming over a city, pulling puppet strings, sitting on a mountain of cash, holding a "
                        "crown); 2-4 word punchy text in huge white capitals with black outline ('HE OWNED CHICAGO', "
                        "'$100M AT 26', 'AMERICA FEARED HIM'); text must add to the title, never repeat it; optional "
                        "hand-drawn white arrow; very high contrast, readable on a phone"),
        "subscribe": "If you like the whole story, start to finish, subscribe to The Full Arc.",
        "already_made": ["The ENTIRE History of Rockefeller", "The ENTIRE History of Warren Buffett",
                         "The ENTIRE History of the American Mafia", "The ENTIRE History of Money"],
    },
    "kundli": {
        "name": "Crore Story",
        "drive_folder": "kundli",
        "language": "Hindi",
        "lang_code": "hi",
        # Words drawn on screen (chapter cards, place/year labels) are in English; the voice stays Hindi.
        "screen_language": "English",
        "audience": "Hindi-speaking India (North India, 18-40), curious about Indian brands, money and business drama",
        "minutes": 22,
        "wpm": 140,
        "big_views": 100_000,
        "youtube_id": "UCjC8mSdfevAh8v4VlhKcUVw",
        "chapters": 6,
        "voice_env": "KUNDLI_VOICE_ID",
        "voice_default": "zgqefOY5FPQ3bB7OZTVR",
        "style": ("Conversational Hindi the way young Indians actually talk (the whole script in Devanagari: keep the common English "
                  "business words Indians use, but SPELL them in Devanagari - ब्रांड, मार्केट शेयर, लॉस, स्ट्रैटेजी, इंडिगो - "
                  "never in Latin letters, and never give a word in both scripts): a sharp business storyteller. "
                  "Open with one shocking number or moment (₹ crore, market share, a date), then tell it like a case "
                  "study: background, the big bet, the mistake or masterstroke, the result, and the lesson. Real "
                  "numbers in ₹ crore/lakh, clear cause and effect, no lecturing."),
        "format": ("BUSINESS CASE STUDY of one Indian (or India-relevant) company, brand, founder, fight, scam or everyday "
                   "business model: how it rose, how it fell or won, and why. For an everyday-business economics video, "
                   "walk through the money step by step with real, sourced rupee numbers (cost, margin, rent, commission, "
                   "what the owner finally keeps) and say clearly when a figure is an estimate or a range. Chapters in "
                   "story order."),
        "lanes": ("BUSINESS FIGHTS HAPPENING NOW with a giant on one side (Reliance/Ambani, Tata, Adani, a foreign MNC) and an "
                  "underdog or rival on the other (Parle-G vs Reliance's Rs 5 biscuit, Campa vs Coke, Jio vs Airtel, Balaji vs "
                  "Lay's); THE REAL ECONOMICS OF EVERYDAY BUSINESSES the viewer deals with (jewellery shop, petrol pump, toll "
                  "plaza, supermarket, medical store, builder vs contractor, EV vs petrol running cost) with real rupee "
                  "numbers; a poor or ordinary founder who beat a giant; Indian brand rise-and-fall and 'X is in trouble - "
                  "what went wrong'; family business splits; court-proven scams"),
        "image_style": ("photorealistic cinematic documentary still set in India, accurate products, places and era, "
                        "natural light, rich colour, no text, no watermark, no real company logos"),
        # The channel is drawn in 2D (like the business channels that are winning this niche): every video.
        "art2d": {"art": "2d", "photo_share": 0, "gemini_budget": 1900, "image_style": (
            "2D digital illustration in a modern Indian editorial comic style, bold clean ink outlines, flat "
            "colours with soft cel shading, expressive faces with clear emotion, warm saturated palette with "
            "deep teal shadows, detailed Indian setting, cinematic composition, same art style in every "
            "picture, not a photograph, not 3D, no text, no speech bubbles, no watermark, no real company logos")},
        "title_rules": ("LEGAL: for any living person or existing company never state crime as fact - no 'scam', 'fraud', "
                        "'scammed', 'chor', 'loot' unless a court has convicted them; use 'downfall', 'crash', 'default', "
                        "'collapse', 'accused of', 'how ... lost everything'. "
                        "Frame it as a PERSON or a FIGHT, not just a company name: a small player against a giant "
                        "('How a Farmer's Son Beat LAY'S'), a rivalry ('PARLE-G vs Ambani's Rs 5 Biscuit'), or a money "
                        "question the viewer has ('How Much Does a Jewellery Shop Really Earn?'). Only claims the video "
                        "proves. "
                        "an English hook (words people search, brand or person name exactly as typed in "
                        "English, brand in CAPITALS when it helps) + ' | ' + a short Hindi phrase in Devanagari, "
                        "under 70 characters, e.g. 'How Harshad Mehta Fooled India's Banks | 1992 Scam की असली "
                        "कहानी', 'Why BIG BAZAAR Died | किशोर बियानी की पूरी कहानी'. No other suffix."),
        "description_rules": ("first 2-3 lines in Hindi (Devanagari) with the hook and the key ₹ number and what the "
                              "video answers; then one line of English search keywords (names, brand, 'business case "
                              "study', 'explained in Hindi')."),
        "thumb_lang": "English (2-4 words, capitals, ideally a big ₹ number, e.g. '₹4,000 CRORE SCAM', 'HE FOOLED RBI')",
        "thumb_rules": ("never words like SCAM/FRAUD/CRIME about a living person or existing company unless convicted; dark cinematic look, cold blue vs hot red: dark teal/navy night background with fog; the founder or "
                        "key person in high-contrast black-and-white with an electric-blue rim glow; the product, brand "
                        "building or money as ONE glowing neon-red symbolic object doing the hook (a car cracking in half, "
                        "a receipt stamped FAKE, a crashing chart); company building/logo dark with a soft glow; crowd as "
                        "blue silhouettes; text in huge bold capitals with black outline: either a full-width top line "
                        "question ('WHY NANO FAILED?', key word in yellow) or 2-3 stacked words with a big ₹ number "
                        "('₹4,000 CR TRICK'); real archival likeness for real people, never actors or film stills"),
        "subscribe": "ऐसी ही Indian brands की पूरी कहानी के लिए Crore Story को subscribe करें।",
    },
}

import os as _os

if _os.environ.get("TEST_MINUTES"):
    for _c in CHANNELS.values():
        _c["minutes"] = float(_os.environ["TEST_MINUTES"])
        _c["chapters"] = 2


for _k in ("dimeline", "kundli"):
    CHANNELS[_k]["lanes"] += (" FRESHNESS (each video is expensive, so it must earn its place): use a format that is "
                              "already proven by small channels, but pick a SUBJECT that no channel has covered well "
                              "yet in this language. Never clone the exact topic of a recent hit; a subject with "
                              "three or more big recent videos is taken. Seasonal subjects go 2-3 weeks ahead of the date.")


def with_trial(ch):
    """Apply a channel's 2D look (every video of that channel)."""
    import os
    t = ch.get("art2d") or (ch.get("art2d_old") if os.environ.get("OLD_LOOK") == "2d" else None)
    if not t:
        return ch
    ch = dict(ch)
    ch.update(t)
    if "thumb_rules" in ch:
        ch["thumb_rules"] = ch["thumb_rules"].replace("photoreal", "2D illustrated comic-style (same look as the video)")
    import os
    if os.environ.get("TEST_MINUTES"):
        ch["minutes"] = float(os.environ["TEST_MINUTES"])
    return ch

# Hindi map Shorts (Dimeline)
Kit: skill hindi-map-shorts. Copy the h0N files into kit/scenes. No media in this repo.
- Short 01 First Sunrise (31 Dec 2026): Gemini Neon 8.5, then 9 GO after fixes. ChatGPT script 8 before fixes.
- Border check, 31 Dec 2026: india.json laid on Survey of India 1:25 million outline map (25m_india_N.pdf). Median gap 1.5 km, 99 percent within 14 km, print line is about 7 km wide. J&K, Ladakh, Arunachal and the islands agree.
- Voice: voice_name "Rudra - Intense Documentary Narrator" in the script JSON (id vIdhHAZdn1bGjKe1dFw8). tight.py shortens the pauses and gives line times. Speed 1.06.
- h01.py has the real sun: sun(day, IST hour), lit() for the flat map, Ball for the tilted Earth, tl_ for the sunrise line.
- part.sh re-renders only from a chosen frame.
- Next topics: 02 Shimla one ridge two seas, 03 Alang and its 10 m tide, 04 straight south from Kanyakumari, 05 dig down from Rajasthan (Easter Island).

## Short 02 Shimla two seas (done, Gemini 9/10 GO)
h02.py scenes, h02_sound.py, h02_thumb.py, land3d.py (3D land, needs terrw.c built as engine/terrw.so), h02_flow.py + h02_geo.py (drainage tracing, divide line checked against every river), h02_lines.json (all routes).

## Short 03 Rameswaram (Gemini 8.3 GO, notes fixed) and Short 04 India island (Gemini 8.8 GO, notes fixed)
searoad.py = drone road between two seas; island.py = old Earth with a movable India; voice.sh = one-step voice; patch.sh = redo only some frames.
Topic choice by YouTube view counts (31 Dec 2026): Dhanushkodi 68M, India island 35M, longest train 13M, Lonar 12M, Kutch 10M; Alang only 35K (dropped).

## Short 05 Lonar (Gemini 7.5 GO), 06 Longest train (7.5, viral 8, GO), 07 Rann of Kutch (7.5 GO); notes fixed after each review
h05.py = 3D crater, meteor, boom(), drawn Moon. h06.py = train that bends along a real railway line (h06_route.py makes s7route.json), side-view train through four landscapes. h07.py = flood by land height, standing-on-salt ground() with reflections, Dholavira as 3D blocks.
Script lines: end sentences with the danda sign; tight.py now also accepts a full stop. Listen for garbled words: "waqt" broke once.
Indic.Studios (31 Dec 2026): 4.94K subs, "Varanasi Ghats in One Shot" 2.3M views in 3 days, Hawa Mahal 1.1M. Format: one continuous 3D journey, place name tags, time limit in the title, Hindi voice.

## Short 08 Kashmir snow train (Gemini 8.5 GO), 09 Ganga in 60 seconds (8, viral 8.5, GO)
h08.py + snowtrain.py = 3D snowy valley with a lofted train. h09.py = one camera path that never cuts (KM = path without overshoot), s10rivers.json = river lines.
Never let two patch jobs write the same file; always run a full decode test before delivery.

## Short 10 Tehri Dam (Gemini 6 NO GO, then 7 GO after real 3D parts), 11 General coaches (7.5, then 8, viral 7, GO)
tehri.py = real valley from before the lake was filled; state(dam, cof, dry, lake) changes heights and colours. h10.py: model() + section() = cut-open dam at any camera angle, truck3() and bx() = 3D boxes, tunnel_in() = ray-cast tunnel, turbine() = 3D turbine, shine() = moving water with sun glitter.
station.py + h11.py = platform, movable coaches, crowds of 300 people. h11 keeps an old clock and maps it to the new voice (_N, _O).
Review lesson: flat drawings mixed into 3D cost the most points. Make trucks, machines and cutaways in real 3D from the start.
Facts: top width 25.5 m is from the THDC/IIT Roorkee lecture (Wikipedia says 20 m). "General coaches in the middle can derail a train" has no named source, left out.
Source reels: how dams are built (2M likes), general coach (220K likes).

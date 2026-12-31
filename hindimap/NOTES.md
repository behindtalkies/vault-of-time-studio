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

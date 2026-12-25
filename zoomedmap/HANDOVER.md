# The Zoomed Map: how the map Shorts are made (handover for a new chat)

Channel: "The Zoomed Map" (new, US audience). Competitor to beat: GeoGlobeTales. Short 01 = Louisiana Purchase (v11, 42 s; Gemini scored v9 at 8.8, tied with the competitor).
Owner's rules: 60-90 seconds; quality first; plan approved before making; full production script reviewed by Gemini before video; endings must sound complete when played once.

## Files in this folder
- `render_louisiana.py`: the whole renderer for Short 01 (camera spline, map-space labels, props, cut-away, subtitles with the spoken word in yellow, camera tilt, time-warp table that fits the picture to the voice).
- `sound_louisiana.py`: sound mix (music bed made by code, real Adobe effects, voice ducking, low-pass and dead-stop on the twist).
- `short02-...` to `short11-...-script.md`: final production scripts for the next 10 Shorts (Gemini Neon: all GO, 7.5 to 9.0). Record order: 05, 08, 04, then the rest.
- Voice JSONs: `scripts/zoomedmap-NN-*.json`.

## What is NOT in the repo (public repo: no media) and how to get it again
- Sharp map: NASA Blue Marble 21600x10800 (August, topography + bathymetry) from science.nasa.gov, downloaded through the owner's Chrome to H:\Downloads\bluemarble-21600-zoomedmap.jpg, staged from there; cropped to lon -140..40, lat 85..-15 and brightened into map_hi.jpg.
- Borders: npm packages us-atlas, world-atlas (topojson).
- Adobe Audition sound effects: on the owner's PC in H:\Downloads (foley.zip, multimedia.zip, liquid_water, production_elements, impacts). Stage what is needed; never publish them.
- Props and cut-aways: painted on the GPU server with Qwen-Image (magenta background, cut out with GrabCut, sent to the chat as 768 px previews of a backgrounded run, at most 4 per run).
- Voice: `voice-only.yml` (script JSON in scripts/) then `voice-fetch.yml` puts a small copy on a tmp/voice-* branch (owner approved). These branches cannot be deleted from the chat: the owner deletes them.

## Sounds Gemini approved by ear (from the 61-sound reel)
Camera: Flash Whoosh 02 (soft airy), Whoosh 32 (crisp), Whoosh Short 39 (dry swipe), Whoosh Short 01 (whip). Text pops: Whoosh Short 20 (wooden pop), Click Mechanical 33 (bloop), Bell Hit 04 (ping). Ticks: Pop Up Short 01, Click Mechanical 24 and 43. Paper/quill: Pop Up Short 07 (brush swish), Coins Sliding On Wood Table (scratch), Wood Box Closing 02 (scribble), Paper Unroll 01, Unfold Fast 01. Coins: Flash Ding 35, Coins Jingle In Hand 14, Coins Counting 39. Impact: Telephone Book Set Down 01, Blast Short Hit 02, Bell Chime 01. Water: Water Wave Splash Single 04 and the other wave files.
Avoid: every Production Element "Ascend", "Blast Impact", "Burst", "Blurp", most "Pop Up Short", "River Flowing Water" (sounds like applause).

## Gemini's 10/10 guide (short form)
Hook visual + spoken contradiction inside 2 s. Camera never still for more than 0.5 s; tilt on long crossings. Bright NASA basemap, matte fills, thin borders, tapered rivers. No label collisions. Subtitles: one short line, spoken word in yellow. 3-4 drawn props, one scale metaphor, one painted cut-away. Sounds: dry UI textures or real foley only. Music shaped like a film: bright setup, low-pass + drone in the conflict, 0.5 s silence on the twist, full beat + shaker in the payoff. Voice pauses 0.15-0.25 s, longer only on the twist. Check: no blank props, no ghosting, no slurred words, loop test.

## Next 10 topics (ranked)
1 No bridge US-Russia. 2 The state capital you cannot drive to (Juneau). 3 Reno is west of Los Angeles. 4 The bridge that disappears underwater twice (Chesapeake Bay Bridge-Tunnel). 5 The creek that feeds two oceans (Wyoming). 6 The US-Canada border is not straight. 7 Yellowstone's 50 square miles with no possible jury. 8 Why the government owns 80% of Nevada. 9 Point Nemo: astronauts are the nearest people. 10 Grand Canyon: 10 miles apart, 5 hours by car.

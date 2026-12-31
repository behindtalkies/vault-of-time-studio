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

## How Short 05 was made (25 Dec 2026): use this method for the rest
- Files: `render_chesapeake.py` (picture), `live.py` (makes painted stills move), `sound_chesapeake.py` (music + effects), `prep_chesapeake_tunnel.py` (cuts the tunnel painting into layers). Pictures, voice and Adobe sounds are not in the repo.
- Map: NASA HLS satellite snapshots through the owner's Chrome, stitched. Paintings: ChatGPT in Chrome (the GPU painting setup was not found and the workspace cannot reach Kling).
- Opening: one tall cinematic cutaway painting (1024x1536), full frame first, then a push to the subject. The same picture returns at the end, pulling back.
- Every painted shot must move: `live.py` flows water, streams the tunnel past the car, drifts the ship.
- Mechanism scene: one wide painting, camera follows the subject along it, parts light up as the voice names them. No flat vector tubes or cars.
- Never label an AI picture with a real year. For history, turn the real map sepia, draw the route, then bring the colour back.
- Render in short pieces and join; after a change render only the pieces it touches.
- Review: Gemini Neon scores out of 10 for one video swing by about 1 point between chats (it looks at about one frame a second and calls slow motion "frozen"). Trust a head-to-head instead: upload the old and new copies as video-A and video-B and ask for a winner per beat. Short 05: new version won 5 of 7 beats with 1 tie, 8.2 against 6.8.

## Kling motion (added 25 Dec 2026, used in Short 05)
- Finished clips download fine (`*.klingai.com` is allowed). Uploading to `kling.ai` from the workspace is blocked: put pictures in through kling.ai in the owner's Chrome (Generate page, hidden file input), then read the picture address from the grid and pass it to the connector.
- Model `kling-video-v4_0`, 1080p, about 15 credits a second. Always take the file without the watermark. 2:3 pictures come back 1176x1764, 24 fps.
- Two moving subjects need a START and an END picture (make the end picture as a ChatGPT edit of the start picture, then check that the still parts line up). One picture alone gave a car that stalled and then lunged (Gemini 4/10); start plus end gave 8.5/10 and "use it".
- With a locked camera, do not ask the walls or lights to stream past. Leave the ship or car room to move into.
- Never angle a vehicle in the picture: Kling drives it the way it points. US traffic keeps right, so a car coming toward us is on the LEFT of the picture, with a double yellow line in two-way tunnels.
- Play a 5 second clip about 1.4 times faster, trim the soft start and stop, and do the camera push in the renderer. For slow shots, first smooth the clip to 60 fps with ffmpeg minterpolate.
- Thumbnail: two huge words tied to two things in the picture (WARSHIP / YOUR CAR), no arrow, clear space at the top.

## Caption rule for every Short (owner's rule, 26 Dec 2026): copy Short 01 exactly
`caption_style.py` holds it; every renderer must use it. Measured from Short 01 on YouTube: Inter SemiBold 58 px, centre line y=1375, word gap 17 px, 97% opacity, spoken word x1.06 in golden yellow (255,217,40), others white, soft shadow only, no outline. Titles Inter ExtraBold, same yellow. Compare colours in the same browser on the same screen, never from a screenshot against a decoded file.

## Faster build order (used for Short 08)
1. Make all pictures first in one style. 2. Storyboard contact sheet to Gemini Neon (it caught a wrong district shape before any render). 3. One full build. 4. One review, one fix round. 5. Head-to-head, old = video-A, new = video-B, in one fresh chat, both files under 1.9 MB (two 3.6 MB files made Gemini fail).
`scenes_yellowstone.py` holds the scenes; `build_yellowstone.py` joins them to the Short 05 engine and the caption style. `aim()` and `block()` there draw the 3D standing strip.

## Notes from Short 04 (26 Dec 2026)
- US-wide map that matches Short 01: NASA Worldview snapshot, layer BlueMarble_ShadedRelief_Bathymetry, opened in the owner's Chrome (3072x3840 for 14 x 17.5 degrees), captured in 10 tiles of 1536x768. `prep_reno_map.py` stitches it, brightens it and turns it into Mercator. At most 4 tiles per browser call (16 MB limit).
- Shape morphs: match polygons corner by corner (`seg`, `poly`, `hinge` in `scenes_reno.py`), then blend. Used for the straight California that leans into the real one.
- Drawing hand: ChatGPT hand on flat green, keyed in code, pencil tip follows the line.
- Kling: check where an arm will end up before asking for a pointing gesture. Use the empty side of the picture and tell the second person never to look at the camera.
- Gemini Neon fails on videos over about 2 MB. Send 450x800 at about 200 kbit/s.
- Show Gemini the thumbnail and title in their FINAL form and ask for APPROVED or NOT APPROVED.

## Notes from Short 02 (26 Dec 2026)
- Real islands: NASA Worldview layer HLS_L30_Nadir_BRDF_Adjusted_Reflectance, 2017-06-06 (clear day). `prep_bering_islands.py` cuts the islands out and puts them in the map's own sea colour, so the zoom from photo to map shows no seam.
- One idea = one picture. Gemini marked the storyboard down to 4/10 on visuals for repeating the bridge shot six times. Plan about 9 paintings per Short and never use one twice.
- Reveal trick: start on the upper part of a painting, then tilt down to the point (tundra, then the broken road).
- Kling: two clips (ice on the pier, car at the shore), 135 credits, both right first time. Locked camera, say what must stay still.
- ChatGPT: Enter sometimes does not send in an old chat. Check, then click the arrow (1216,731).

## Notes from Short 03 (26 Dec 2026)
- Pictures without ChatGPT: the Kling connector's `text_to_image` (`kling-image-v4_0`, 2k, 2:3) costs 2 credits a picture and downloads directly. For real places ask for "documentary drone photograph, overcast natural light, muted colors, not glossy"; the first glossy cliff picture was called fake by Gemini, the muted one passed.
- Browser captures stopped saving to the workspace on 26 Dec about 02:00; use the route above if that happens again.
- Comparing areas when a shape does not fit inside another: slide the shape in, then pour its area into the outline (Rhode Island fills 70% of the Juneau Icefield outline).
- Number counters must finish before the voice says the number, or a still frame shows a wrong figure.
- A route that includes a ferry: dashed blue for the water, solid yellow only where the road starts.
- Result: Gemini Neon 7 on the first cut, 8.2 and GO after one fix round; thumbnail 8.5 and title 9, both approved.

## Notes from Short 06 (26 Dec 2026)
- Clear satellite day: let the page in the owner's Chrome fetch a tiny NASA snapshot for every summer day and rank them by black and white pixels (300 days in a minute). Best for Yellowstone: HLS_S30, 2022-07-21. Layers and method in `prep_yellowstone_map.py`.
- Long rivers come from Natural Earth (`ne_10m_rivers_lake_centerlines`, on GitHub). Join the Missouri and Mississippi pieces in a fixed order; joining by nearest end goes up the wrong river (`geo_two_oceans.py`).
- When a river line is seen close up, trace it on the satellite picture, or it runs beside the real river.
- Kling clips are 1176 px wide, the stills 1024: scale by 1176/1024 before drawing on a clip.
- A trout pasted flat on a map was called cheap by Gemini; the same trout in a round badge with a white ring passed.
- Move an object ourselves (the leaf) over a clip of water only, so it stops exactly on the voice. Remove it from the still first with `image_to_image` (2 credits).
- Counters start near the target (1,000 to 1,353), never at 0.
- Result: Gemini Neon 7 on the first cut, 7.5 and GO after the fix round; thumbnail 8, title 7.5 (8.5 in the first review), both approved.

## Notes from Short 07 (26 Dec 2026)
- True border shape: US Census 500k state outlines (GitHub loganpowell/census-geojson), latitude minus 49.000 turned into feet (`prep_border_map.py`). Good for the shape, not for exact feet. Label every enlarged map "BENDS ENLARGED".
- Hook that works: bend a real picture with `cv2.remap`, with a springy overshoot, on the exact word. The straight dashed line stays as the "before".
- Real border markers are about 5 feet tall. AI draws them as giant obelisks: put a person beside one, and shrink the far one.
- Drawing a line on the ground of a locked-camera clip: median of all frames = empty ground; the difference to it = the walker; draw the line, then put the walker back on top. Trigger the crossing on the voice.
- `big()` now shrinks any headline to fit 985 px. Use it from here on.
- Scale reference for US viewers: a football field drawn at the true scale (360 ft with end zones).
- Gemini said the 49th line crossed Vancouver Island; a zoom on the frame showed it stops at the coast. Check its map claims before changing anything.
- Result: Gemini Neon 8 on the first cut, 7.8 for the new cut, which it picked over the first; thumbnail 8, title 8.5, both approved. After that review only the arrow timing, "2+ FIELDS" and a 0.3 s shorter ending changed.

## Notes from Short 09 (26 Dec 2026)
- Federal land comes from the BLM Surface Management map tiles, turned into masks (`prep_vegas_map.py`). Check the printed share against the official figure (0.861 against 88% for Clark County, 0.838 against 80% for Nevada). Never close holes in the state mask, it inflates the share.
- `Fed.draw(..., rad=(x,y,r,inside))` pours a color in from the edges or out from a point. Best map moment of this Short.
- Write real words on blank AI paper: warp the text onto the page (`prep_vegas_page.py`, font Pinyon Script from npm @fontsource), then highlight the key words with a multiply layer. Only quote text that is public domain and checked.
- Picture sizes: `view()` works in the picture's own pixels, so points measured at 1024 wide need scaling when the file is larger.
- No unfinished headlines ("TO THE", "SURROUNDED BY"): Gemini marks them down every time.
- Night-light layer covers only the county: keep the camera width under about 1.45 degrees or its edge shows.
- Thumbnail: the real map (glowing city, yellow land, red fence) beat the AI city picture, which was called a mobile game ad.
- Kling was slow today: the 3 second clip took about 24 minutes. Order the clip first and review with the still. Its 73 frames play one to one at 30 fps for a 2.3 second shot. Cost: 14 pictures (2 credits each) and one clip (45).
- Gemini said the 70,000 acre square was too big; measured, it is 1.35% of the county and correct.
- Result: Gemini Neon 7.5 on the first cut, 8.5 and GO after the fix round; thumbnail and title approved. After that review: the drone clip replaced the opening still, the padlock closes on "keep", the night map starts closer, darker red on the thumbnail.

## Notes from Short 10 (26 Dec 2026)
- When a story is about equal distances, do not use Mercator. `prep_nemo_map.py` draws the NASA picture centered on any point with true distances from it (azimuthal equidistant), so a circle is a circle. The USA cut out in the same way, centered on New York, can be laid on it at true scale.
- Real NASA photos: open images-api.nasa.gov in the owner's Chrome, search with fetch, show `~orig.jpg` at 2508 px wide and capture six tiles (one tile = 1254x627 screen px, the capture is not scaled up). Used s134e011548 (whole station on black, easy to cut out) and s134e010590 (station with Earth, turned upside down).
- The station cut-out works for true scale scenes: 357 feet on a 360 foot field with end zones.
- Bright Antarctica behind the captions: dim the ice in the map picture.
- Put rulers and gauges on the left, the Shorts buttons cover the right.
- Never end a scene on half a headline. Second line within 0.6 s of the first.
- Keep a thing dark (a silhouette) until the voice names it.
- The sky picture had a glow like city lights at the horizon, which would mean land. Removed in `prep_nemo_station_usa.py`.
- Check on upload day: Congress voted on 18 Dec 2026 to extend the space station to 2032. The voice gives no date.
- Kling: 10 pictures (2 credits each) and one 3 second clip (45). The clip opens and closes the Short. It took about 3 minutes this time.
- Result: Gemini Neon 8 on the first cut, 8.2 and GO after the fix round; thumbnail and title (A) approved. After that review: headline "MAYBE IN SPACE", fireball fade, station silhouette before the reveal.

## Notes from Short 11 (26 Dec 2026)
- Real photos beat AI pictures for history. Replacing four AI pictures with archive photos moved Gemini from 6.5 to 8.2 (side by side). Search Wikimedia Commons in the owner's Chrome (API, namespace 6), take only public domain files, HAER sets are excellent. Ask the API for `iiurlwidth=1920`. Show them as a white-bordered print (`photo()`) with the label "REAL PHOTO: <date>", and label drawn scenes "ILLUSTRATION".
- Real 3D terrain: heights from the USGS 3DEP server (elevation.nationalmap.gov, exportImage, F32 tiff, decoded in the page and written as colors into a canvas, then captured), aerial pictures from basemap.nationalmap.gov (USGSImageryOnly). `terrain_flight.c` renders it: gcc -O3 -march=native -ffast-math -shared -fPIC. About 2 to 3 seconds a frame per core. Render 3D ranges in the background, they pass the 10 minute limit.
- Elevation picture code: R and G = (meters-700)*20, B = rough check. The first request can fail, retry.
- The browser sometimes refuses to return large results: three captures per batch at most.
- USGS imagery has a blank military area in Nevada: filled from the NASA picture, and every photo block color-matched by itself (`fuse`).
- Road routes: router.project-osrm.org. The canyon route came out at 212.8 miles and 4.96 hours, the same as the park's figure. Credit OpenStreetMap contributors in the description.
- For a year in the past, take today's things out of the aerial (bridge removed, asphalt turned to dirt).
- The road to the North Rim closes in winter: said in the description, not in the voice.
- Kling: 10 pictures (2 credits each) and one clip (45).
- Result: Gemini Neon 7.4 on the first cut, 8.2 and GO after the fix round; thumbnail and title approved. After that review: depth arrow earlier, "ILLUSTRATION" labels.

## State on 26 Dec 2026
All 10 Shorts (02 to 11) are finished. 02 to 08 are scheduled until 1 January (owner's word). 09, 10 and 11 are for 2, 3 and 4 January.

## Next topics (owner agreed 26 Dec 2026), about half the titles start with "Why"
12 Why Michigan Is in Two Pieces (done). 13 The Eastern US Is Technically an Island. 14 Why Chicago's River Flows Backwards. 15 Why This Piece of Kentucky Is Cut Off. 16 The Perfect City Spot That Failed (Cairo, Illinois; racial violence is part of the story, handle with care). 17 This Iowa Town Is Stuck in Nebraska. 18 The US State Closest to Africa Isn't Florida. 19 Why This Lake Is Two Colors. 20 Why the Mississippi Is Trying to Leave New Orleans. 21 The Highest and Lowest Points Are Neighbors.
Posting: one a day until 14 finished Shorts are in stock and about 10 days of numbers are in.

## Notes from Short 12 (26 Dec 2026)
- Voice: start the workflows with the REST API (`gh api -X POST .../actions/workflows/voice-only.yml/dispatches -f ref=main -f 'inputs[channel]=fullarc' ...`); `gh workflow run` is blocked. The voice repeated "and stabbed with" after a line. The word check against the script caught it; cut out between two silences.
- `slab()` in `scenes_michigan.py`: any land outline stands up out of the tilted map in 3D. Best look so far for "who owns what".
- Area comparisons: do not pack odd shapes. Slice the big area into pieces of exactly the small area (`geo_michigan.py`).
- Old maps: Commons file "Map exhibiting the relative position of (Michigan and Ohio) (NBY 1755)" shows the wrong 1755 lake and the right lake on one sheet. Tint the lakes blue, darken the paper, or a phone viewer sees nothing.
- NASA HLS for a city near a satellite path edge: take two dates, one from each pass, match colors on the overlap.
- Gemini suggested the title "Why Michigan Owns a Piece of Wisconsin". Not used: that land was never Wisconsin's. Check its titles for truth too.
- Kling: 4 pictures (2 credits each), no clip.
- Result: Gemini Neon storyboard 8, first cut 8, final 8.5 and GO; thumbnail 9, title 8.5, both approved. After that review only the "ALREADY MICHIGAN'S" label was enlarged.

## Notes from Short 13 (26 Dec 2026)
- `isle()` in `scenes_island.py`: turns everything outside a shape into moving ocean and lifts the shape with its real satellite picture on top. Strongest map moment so far. About 0.9 s a frame, so render those ranges in the background.
- Lines on raised land: a route drawn at sea level crosses the land in the north. `scl()` lifts it to the edge there.
- `geo_island.py`: joins river pieces from both Natural Earth files (centerlines and north_america) and finds the shortest way along named rivers. The Erie Canal is only in the second file.
- Script: Gemini said viewers leave after the payoff. Put numbers and records BEFORE the twist and end on the twist.
- Hook: show the thumbnail's claim in the first second ("THIS IS AN ISLAND?"), not at the midpoint. End on the first picture for a clean loop.
- Real photos: public domain, CC0 and CC BY (credit in the description) are fine. Do not use CC BY-SA.
- Do not label a photo "today" when its date is unknown.
- Gemini suggested the title "Half of America Is an Island". Not used: the island is about 697,000 square miles, far from half.
- Never check a video file before rend.log ends with the "audio" line, or the old file gets checked.
- Kling: 9 pictures (2 credits each), no clip. About 9 credits left: top up before Short 14.
- Result: Gemini Neon script 9, storyboard 7 (NO-GO, fixed), first cut 8, final 8.5 and GO; thumbnail 9, title 8.5, both approved. After that review: island placed lower so the boat clears the headline, canal photo label.

## Notes from Short 14 (26 Dec 2026)
- City-scale maps: USGS The National Map aerial photos (public domain), basemap.nationalmap.gov `USGSImageryOnly/MapServer/export` with bbox in 3857. Blocked from the workspace, so open the MapServer page in the owner's Chrome and capture 1536x768 tiles. 3 m a pixel for downtown, 28 m a pixel for a whole region. Lake tiles have white holes and seams: `prep_chicago_river.py` repaints them.
- `flow()` in `scenes_chicago_river.py`: moving belt of arrows along a river, with `rev=True` to turn it. `plume()`: dirty water spreading only on water. `cutaway()`: side view of the ground with a trench that is dug and then fills. Gemini called the cutaway and the tower counter the best moments.
- River points were traced on the aerial tiles (`geo14.json` is made by the prep script).
- City grids are bright: darken the city picture to 80% and use the soft dark band (`capd`) behind the captions. Caption style itself stays as Short 01.
- A headline is needed in every beat. Do not hold one still picture longer than about 2.5 seconds: a night map was put in front of the men at the dam.
- Fact trap: January 2, 1900 only broke the dam at the river end. The Lockport gates opened January 17. Do not use the 1885 epidemic story.
- Kling: 3 pictures. About 2.6 credits left, one more picture.
- Result: Gemini Neon script 8.5, storyboard 8.5 GO, first cut 8.8 and GO, thumbnail 9, title 9. After that review only small labels and one headline time changed.

## Notes from Short 15 (26 Dec 2026)
- `lift()` in `scenes_kentucky_bend.py`: a piece of land stands up out of the map with its own real picture on top. `car()`, `mail()`, `man()`: small moving signs for a route, the post and people. 300 people vanishing until 9 are left worked well.
- State colours on a close, tilted map: cut the state shape to a box around the view first (`boxclip`), or far points fold over and the colour covers the wrong land.
- `photo()` is now full width with soft top and bottom. Gemini said white-bordered photos look like slides. Use this version from now on.
- Red headlines use a lighter red (255,112,98). A counter must reach its number on the spoken word.
- The last shot must show what the line says: the car leaves the Bend and ends where the first frame starts, so the loop is clean.
- Fact traps: do not say the 1812 earthquakes made the loop, and do not put the 300 people in the years of the border fight. Gemini's title "Why You Can't Drive to This Part of Kentucky" was not used: you can, through Tennessee.
- Browser window size differs between days: check `innerWidth` first and capture tiles at the size of the picture (1254x627 this time).
- Kling: 1 picture. About 0.6 credits left: no more pictures until the owner tops up.
- Result: Gemini Neon script 8.5, storyboard 8.5 GO, first cut 9 and GO, thumbnail 9, title 9.5. After that review: last car direction and a light tint on the state outlines.

## Notes from Short 16 (26 Dec 2026)
- No Kling at all: only aerial maps, real photos and drawings. Best score so far, so AI pictures are not needed.
- `ghost()` in `scenes_cairo_illinois.py`: an imagined glass city standing on the real map, rising in the first second and sinking at the end. Gemini: "scroll-stopper", hook 9. Also there: `wall()` (levee ring), `rail()`, `wagon()`, `ferry()`, `pool_()`, `stores()` (shops going dark one by one), `folk()` (1 figure = 100 people).
- Voice speed is not constant: this one came out at 64 s for 179 words. Fix: `atempo=1.15` on the tight file, then new word times. Aim for 55 s.
- Place names: spell the local sound in the voice JSON (Care-oh), then listen to EVERY time it is said. One of three was wrong. Fix without a new voice: copy the good word from the same recording over the bad one (same length, 12 ms fades). Gemini heard no cut.
- Hard history (segregation, violence): say plainly who did what, no pictures of violence, darker map, no jokes, no "ghost town" words. Say that stores refused to hire Black workers before saying that people stopped shopping there.
- Sources differ on the pool year (1962 or 1963), so the voice says "in the sixties".
- Gemini's title "Why 9 Out of 10 People Left This City" not used: the number is a population drop, not people who left.
- Result: Gemini Neon script 8 (fixed), storyboard 8.5 (NO-GO on a text overlap, fixed), first cut 9 (one wrong name), final 9.5 and GO; thumbnail 9, title 9. Nothing changed after that review.

## Notes from Short 17 (26 Dec 2026)
- No Kling. USGS aerial close map (5 m a pixel, 2x4 tiles) and region map (25 m, 2x3 tiles), plus two `USGSTopo` captures to trace the exact state line, lake and Abbott Drive.
- New in `scenes_carter_lake.py`: `ice()` (ice drifting in and piling up in a river), `jam()` (river breaks through a shortcut), `court()` (drawn gavel, two hits), `rule()` (simple diagram: river moves slowly or jumps, border as a dashed line; Gemini's favourite), `coin()` flow, `drive()` (route changes colour by state).
- "Before" look: the aerial map blurred and faded to old paper (`L_o.png`), so no modern city shows in 1877.
- Dark blue labels on yellow land, not brown: white on brown was hard to read. End a car beside a label, never under it.
- Fact trap: Gemini doubted the 1877 ice jam and the 1920s break-away. The city's own site confirms both (left Council Bluffs 1927, own city 1930). The jam was in March, the cut was complete by July, so no "overnight".
- Voice came out at 60 s after tightening: `atempo=1.10` gives 54.8 s. Aim for 165 words next time.
- An example photo from another place or year: write "EXAMPLE:" in the label.
- Result: script 7.5 (fixed), storyboard 8.5 (3 fixes made), first cut 8.9: these were done by Gemini HELIUM by mistake. Finished video checked again by NEON: 9/10 and GO, thumbnail 8, title 9.

## Gemini model check (26 Dec 2026, important)
- New chats now open in "Helium" (lighter). The owner wants Neon only. The model is set per chat: open the mode picker, choose "Deeper analysis / Neon", and read the button's aria-label ("Open mode picker, currently Neon") before EVERY message.

## Notes from Short 18 (26 Dec 2026)
- New globe engine in `scenes_closest_to_africa.py`: class `GV(lon, lat, R, u)`: u=0 flat map, u=1 globe, anything between bends one into the other. `GC()` = camera path, `earth()` = NASA Blue Marble picture, `area()`, `states()`, `africa()`, `up()` (a state stands up), `ln()` (glowing line), `cross()`, `bars()`. No map capture needed, so no computer needed for the map. About 0.2 s a frame.
- `prep_closest_to_africa.py` makes the brightened map at five sizes (E0-E4.npy, 900 MB, not in the repo) from the Blue Marble file.
- Always measure distances yourself (`facts_*.py`): news sites had Florida 130 miles wrong. Use land-only Census outlines: other files include lake water and shift Michigan and Ohio.
- Leave out shapes near 180 degrees (Guam, Samoa): they draw a line across the ocean. Drop points that do not settle while the map bends.
- Never show half a headline ("NOT", "LINES UP WITH") for more than a moment: Gemini called it a glitch.
- Last line must be complete when played once: "point to Maine", not "someone asks you,".
- Result: Gemini Neon script 9 GO, storyboard 8.8 (NO-GO, 3 fixes made), first cut 9.2 and GO, thumbnail 9.2, title 9. Nothing changed after that review.

## Notes from Short 19 (26 Dec 2026)
- No Kling. Hook, ending and thumbnail are one real NASA astronaut photo (ISS059-E-99095, public domain, from Commons), turned 146.8 degrees so north is up and matches the map. Best source for real lake colors. NASA HLS satellite snapshots distort water colors: do not use them for water.
- USGS lake pictures have flight stripes. `prep_two_color_lake.py` finds the water, evens it out and repaints it in the photo's colors, and makes a second map with all blue water, so the color can change on screen.
- New drawings in `scenes_two_color_lake.py`: `sect()` side view of a lake, `trestle()`, `rocks()` (stones fall and build a wall), `train()` and `mtrain()` (side and map trains), `warr()` water arrows, `crystal()` salt, `microbes()`, `birds()`, `gap()` (barrier rises and holds the salt), `nasa()` (slow turn on a photo).
- Browser captures: `cursor:none` is not enough. Move the mouse to a corner outside the captured part first.
- The upper water in the gap still flows north; only the salty bottom water is held back. Keep that in the drawing.
- Voice: 69 s raw for 193 words, tight 59.3 s, `atempo=1.08` gives 54.9 s.
- Result: Gemini Neon script 8.5 GO (its line 9 and ending used), storyboard 8.5 GO (fixes made), final 9 and GO, thumbnail 8.5, title 9 ("Why Half of This Lake Turned Pink", better than the planned "Two Colors", 8.5). Nothing changed after that review.

## Notes from Short 20 (26 Dec 2026)
- USGS map pictures: the `export` address was down. The ready tiles work: `/MapServer/tile/{z}/{row}/{col}` drawn as 256 px images in the page (z8 wide, z11 region, z14 close). Holes in the sea are filled from the z8 map.
- River lines: USGS NHD service (`hydro.nationalmap.gov/arcgis/rest/services/nhd/MapServer`, layer 4, query by `gnis_name`), drawn in colors on a black canvas, captured, then traced by `prep_mississippi_switch.py`. Exact, public domain. Do not trace rivers from photo colors or Natural Earth.
- Local names: test several spellings in one clip and let Neon score them. "Atchafalaya" in plain spelling was best (9/10); phonetic spellings were worse (2 to 5).
- New drawings in `scenes_mississippi_switch.py`: `riv()`, `gate()`, `slope()` (two slopes racing), `cut()` (cutaway with a growing hole, repair and a second gate), `brk()` (gates burst), `salt()` (salt water creeping up), `drop()`.
- Script: Neon's "becomes a saltwater bay" was not used, the sources only say salt water estuary.
- Result: Gemini Neon script 8.5 GO, storyboard 9 GO (3 fixes made), first cut 9.2 and GO, thumbnail 9, title 9.5. After that review: backup gates shown earlier with a label, and a small zoom.

## Notes from Short 21 (26 Dec 2026): real 3D terrain
- `terrain3d.c` + `terr()`, `cam()`, `beam()` in `scenes_highest_lowest.py`: a real 3D flight over any US place, about 0.06 s a frame. Build it with `gcc -O3 -march=native -ffast-math -shared -fPIC terrain3d.c -o terr.so -lm`. Use it whenever height matters.
- Heights: AWS terrarium tiles (elevation z10) drawn in the owner's Chrome; meters = R*256 + G + B/256 - 32768. Capture 1254x627 px 1:1 pieces. The capture shifts red by one at many points, so heights jump by exactly 256 m. `solve()` in `prep_highest_lowest.py` joins the patches and repairs it exactly. Do not blur or median it away.
- Aerial: USGS ImageryOnly tiles z11. Nevada has holes at z11: filled with height colors.
- New drawings: `gauge()` and `deep()` (height rulers), `blk()` (land blocks stretch, rise and drop), `prof()` (true height profile), `storm()` with a lake that fills the real valley floor, `run()` (route on 3D land).
- Title trap: Neon preferred "Why America's Highest and Lowest Points Are So Close". Not used: Denali in Alaska is higher.
- Result: Gemini Neon script 8.5 GO, storyboard 9 GO (3 fixes made), first cut 9.2 GO, hook 9, thumbnail 9, title 8.5. After that review: beam fades earlier, lake water smoother, counter reaches 135 sooner, slow zoom on the blocks. Neon has not seen those changes.

## Next 10 topics (proposed 26 Dec 2026, waiting for the owner)
22 Why This Lake Vanished Down a Hole (Lake Peigneur). 23 Why This Whole Town Lives in One Building (Whittier; say "almost"). 24 Why These Kids Cross the Border Four Times a Day (Point Roberts). 25 California's Biggest Lake Was an Accident (Salton Sea; ancient lakes filled the basin before). 26 Why This Town Has Been Burning for 60 Years (Centralia). 27 There Are Roads Under Detroit (salt mine). 28 Colorado Isn't a Rectangle. 29 Why the Colorado River Never Reaches the Sea. 30 Alaska Is Also the Easternmost State. 31 Why This Line Splits America in Two (100th meridian).
Facts looked up for 22, 23, 24, 25, 27, 28. Still to check: 26, 29, 30, 31.

## Notes from Short 22 (26 Dec 2026): a real lake that drains
- `lake3d.c` + `lake()` in `scenes_vanished_lake.py`: takes the real aerial photo and a lake mask, and builds water level, whirlpool, hole, mud, collapsing shore and incoming stream for every frame, then `terrain3d.c` draws it in 3D (about 0.15 s a frame). Build with `gcc -O3 -march=native -ffast-math -shared -fPIC lake3d.c -o lake.so -lm`. Reuse it for any lake, flood or sinkhole story (Salton Sea is next in line).
- Maps: USGS tiles z16 for the lake (3x4 pieces), z13 for the region (2x4 pieces). The lake mask comes from the water color; separate the canal from the lake with a small box, not a straight cut across the whole picture (that cut off the lake's south end).
- Camera: the hole must sit above the captions. Put the horizon high (`hor` near 0 to 150) so the subject lands at y 900 to 1200.
- New drawings: `cuta()` (cutaway of lake, ground, salt and mine, with rig, drill, growing hole, flooding, elevator), `ten()` (depth against a basketball hoop), `fall()` (side view waterfall), `box3()`/`boat()` (simple 3D boats), `deep()` (depth ruler).
- Fact traps: the federal MSHA report could not settle the cause, so never say "the drill hit the mine" as proven. Neon said only one rig sank; the report says two. The popular 11 barges and 164-foot waterfall are not in the report, so they are not used.
- Few free photos exist of the event. The tunnel photo is from a salt site in New Mexico and is labelled so.
- Result: Gemini Neon script 8 NO-GO then 9 GO, storyboard 9 GO (3 fixes made), final 9 GO, hook 9, thumbnail 9, title 9. Nothing changed after that review.
- The owner said "next" on 26 Dec 2026 after seeing the 10 topics, so the list stands. Next: 23 Whittier, Alaska.

## Notes from Short 23 (26 Dec 2026): town inside one building
- Owner's rule from now on: "just keep going, dont wait for my command". Work down the topic list without asking, full Neon review each time, deliver each Short when done.
- Terrain: `terrain_unwrap.py` (`solve()`) repairs the 256 m steps. The height source itself is wrong over sea and lakes: trace the shoreline by hand from the aerial photo, set the water flat, and ramp the land up from the shore.
- Two 3D models: wide (z12 heights, z13 photo) and town (4 times finer, z16 photo blended in). `tower()` builds the real building as a 3D box with windows, `doll()` opens it like a doll house.
- Bug fixed: a label that starts at size zero on an exact frame crashed the drawing library. `pill()` now skips sizes under 0.01. `go.sh` joins whatever pieces exist, so always check for 1650 frames.
- Browser: several big captures in one batch can pass 16 MB and fail. Take 2 or 3 at a time.
- Result: Gemini Neon script 8.5 GO, storyboard 8.5 GO (3 fixes made), first cut 9 GO, hook 9, thumbnail 9, title 8.5 (its choice "Why Almost Everyone Here Lives in One Building"). After that review: cars and train no longer in the tunnel together, "1 FEET" fixed.

## Notes from Short 24 (27 Dec 2026): school bus across the border
- Maps outside the US: USGS stops at the border. Use Sentinel-2 cloudless 2016, `tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{row}/{col}.jpg` (z13), licence CC BY 4.0 with the credit line in the upload text. The 2018 to 2025 layers are non-commercial: never use them.
- Flat map in 3D: `cg()` and `cv_()` place the camera by the point it looks at, distance, side step, height and screen height. Look-point at screen y 780 to 860. Much easier than raw camera numbers.
- New drawings: `bus()` (3D school bus), `wall()` (border wall on the 49th parallel), `busat()` / `shuttle()` (drives a real route there and back, numbers each crossing), `shop()` with check or cross.
- Voice: 194 words came out too fast (1.165x). Keep scripts at about 160 to 180 words. Cutting one sentence in the raw voice works if the cut is between two silences.
- Headlines over a new shot must start about 0.2 s before the cut, or the first frames look grey or empty.
- Result: Gemini Neon script 8.5 GO, storyboard 8.5 GO (3 fixes made), first cut 9 GO, hook 9, thumbnail 8.5, title 9. After that review: the bus stops at Blaine so the 2 can be read, badges further apart, USA and CANADA on the thumbnail.

## Notes from Short 25 (27 Dec 2026): a desert bowl that fills with water
- One 3D model covers the whole story, from the Colorado River to the lake (Sentinel-2 2016 tiles z11, heights z10). `land(v,T,lev)` draws it with any water level, so the same model shows dry desert, filling, full lake and shrinking lake. Heights below sea level are stretched 9 times more than the mountains so the bowl can be seen.
- `TD` = desert texture (farms and lake painted out), `TN` = today. The traced lake area was 332 square miles, which matches the official range.
- `pl()` draws a line on the land, `fl()` a flowing river, `lb()` a label that stays on its place.
- Headlines: when a phrase is split in two, both halves must be on screen at least 0.5 s before the cut. Neon marked three half-finished headlines as the main fault.
- Voice: the first take was 1.137x too fast, so the Sinatra and Beach Boys lines were cut from the voice.
- Fact traps: old natural lakes (Lake Cahuilla) filled this bowl before; the yacht club was restored; people still live there. All in the description.
- Result: Gemini Neon script 9 GO, storyboard 8 NO-GO (three unfinished headlines, fixed), final 9 GO, hook 9, thumbnail 9, title 9. After that review: the year counter now reaches 1904 before the lake is dry.

## NEW LOOK, owner's rule from 27 Dec 2026 (replaces the old caption and headline rules)
Studied frame by frame from GeoGlobeTales "Why the USA Is So Huge" (yNKTjkGzEZA), captions ignored as the owner asked.
- **No subtitles. No headline at the top. No text boxes.** Text is not a caption and never follows the voice. Many scenes have no text.
- **Place names lie on the land**, tilted, slightly see-through (`land`).
- **Years**: a thin line with a dot slides in, the year above it, over empty space (`year`).
- **One key number or name glows**, once or twice in a Short (`glow`).
- Rivers, borders and trails carry their own name along the line. Extra facts sit on an object (a scroll, a price tag, a letter).
- Photos fill the whole screen, with one small plain note ("Real photo: ..."). Drawn houses are marked "Houses are drawn".
- No thud sound where there is no visual event.
- Code: `look2.py` (`apply(source, keep, say)`), set per Short at the end of the scene builder. Shorts 01 to 25 keep the old look unless the owner asks.
- Result Short 26: Gemini Neon script 9 GO, storyboard 8.5 GO, old look 8.5 GO, **new look 9 GO** ("more cinematic, more premium"). After that review: "5 PEOPLE" label and the fifth figure colored.

## Old Shorts in the new look (27 Dec 2026)
- Public already, left alone: 01, 05, 09. All others (02-04, 06-08, 10-25) are redone: `new_look.py N` writes `vN/nN.py` from `vN/rN.py`, `rn.py N` renders it, keeps the old sound and checks it. Output "Short NN - name - new.mp4".
- `K` in `new_look.py` lists the few numbers and names that stay. Labels on the map stay, without boxes. Photos fill the screen.
- If saved browser captures stop reaching the disk, the tool-results folder is full (about 1.1 GB): move the old captures out.
- Wikimedia: more than a few original files in a row gives "too many requests" for 10 minutes. Space them out.

## Thumbnail style from 27 Dec 2026 (GeoGlobeTales style, Neon 8.5)
No big title on top. Clean map frame (`cf.py N t`, no labels), one bright subject in the middle, 1-2 glowing words on it, tilted, at most two white place names, white curved arrow only if it points at something small. Tool: `mkth.py` + `thspec.py`. Zoom in until the subject fills a third of the picture, darken the rest (4th item = spotlight). Keep words out of the bottom quarter. 01, 05, 09 keep their old ones (public).

## Schedule plan
One Short a day at 10:30 PM IST: 02 Dec 27, 03 Dec 28, 04 Dec 29 (set by the user), then 06 Dec 30, 07 Dec 31, 08 Jan 1, 10 Jan 2 ... in number order to 26 Jan 18. The user drags the video files into Studio (browser tool limit 3.8 MB); then fill title, description, thumbnail, playlist, settings, date. Files: `H:\Downloads\Zoomed Map ready`.

## Short 27, roads under Detroit (27 Dec 2026): final Neon 9 GO, all five parts 9
- `short27/cut.c` + `eng27.py`: two new picture engines, 0.2 to 0.9 s a frame. `city()` = real aerial ground with a pit cut into it at true scale, or see-through ground with the mine roads glowing below, or a side view of the rock layers (`sec=1`). `mine()` = room-and-pillar mine or daylight yard/snowy road with solid objects (truck that comes apart, people, cage).
- `r27.py` is one self-contained file (no mk.py/build.py): `glow()` key words, `lay()` place names, `year()` timeline, `note()` small notes.
- Maps: USGS aerial 12, 3 and 1 m a pixel (4 captures of 1254x627 each). Michigan = USGS 500 m pictures with NASA Blue Marble in the lakes and outside the state.
- Mine outline (1,500 acres) is approximate, start point is the real salt pile at 12841 Sanders St. No Kling.
- Old look fixes: "REAL LAKE" and "NO ..." were caught by the label rules in new_look.py; fixed.

## Short 09 remade in the new look (27 Dec 2026), Neon 8.5 GO
The first upload got about 9 feed views in 13 hours (hardly tested by YouTube). Remake: `new_look.py 9` then `fix9.py`: opens on the satellite map (tight on the city, pull out, fence snaps shut, "No land left?") in place of the slow night picture, richer desert colors, new opening sounds. The owner re-uploads it later as a new video.

## Notes from Shorts 28 to 31 (27 Dec 2026): new map kit, much faster
- Folder `short28_31/`. A Short is now one file of scenes: `head.py` + `bodyNN.py` + `tail.py` = `rNN.py`. `python3 rNN.py sheet out.jpg t1 t2 ...` for a storyboard, `run f0 f1 seg/0000.mp4` to render, `fin.sh NN` = sound, join, checks, review copy. One Short renders in about 4 minutes on 2 cores.
- `mapkit.py`: `Lay()` satellite picture in Mercator, `Cam()/zc()` one tilting camera, `dive()` zoom that keeps the target in view, `paint()` blends layers by zoom, `slab()` lifts a state, `flow()` running water, `Globe()` real planet, `man()`, `box()`. Give every deep zoom pictures at each step (about 4x apart), or the middle of the zoom looks blurred.
- `t3d.py` + `terr.c`: real 3D land (Grand Canyon, two Aleutian islands). Heights: terrarium tiles opened in the owner's Chrome, coloured by the page code so the capture cannot damage them, read back by `hdec.py`. No more 256 m jumps.
- Longitudes across the 180 line: use 0 to 360 on flat maps. In a camera path never jump from -172 to 180; write -181.
- USGS and Sentinel photos of the Aleutians are only cloud: islands are real heights with painted colours (say so in the description).
- `sndkit.py`: set P (length, tense parts, music level), exec, add effects, exec `sndmix.py`. The limiter in fin.sh keeps the peak under -1.8.
- `cf2.py N t` = clean frame for a thumbnail, then `mkth.py N`.
- Keep labels above y 1420 (Shorts buttons and title cover the bottom). Check that animals pull from the front.
- Results, Gemini Neon final: 28 9 GO, 29 8.5 GO, 30 8.5 GO, 31 8.5 GO. Its fixes were made after that review; checked by frame sheets, not scored again. Scripts were reviewed by ChatGPT (Gemini was down): 9.3, 9.4, 9.4, 9.5.
- Titles changed: 31 is "Why America Suddenly Goes Dark at This Line" (tens of millions live west of it). Dates: 20 to 23 Jan 2027, unless the Las Vegas remake takes 20 Jan.

## Notes from Shorts 32 to 35 (27 Dec 2026)
- Folder `short32_35/`. Build order: `mk.sh NN seconds`, `ren.sh NN frames`, `fin.sh NN`, then `cf2.py N t` + `mkth.py N`, then `ut.py`.
- **Water in 3D scenes: use `t3dw.py` + `terrw.c`** (compile: `gcc -O3 -march=native -ffast-math -shared -fPIC terrw.c -o terrw.so -lm`). The old water showed a repeating tile pattern and Neon called it cheap. The new one is deep blue with a turquoise edge. For islands with no sea-floor data, make the sea floor drop with distance from the shore (`dz()` in body34).
- Short 35: real Pacific sea floor (terrain tiles, z6 for the whole Hawaiian-Emperor chain, z8 for Hawaii), "drain the ocean" by lowering the water level. The cutaway of hot spot, plate and island is `sec()` in body35.
- When the voice compares two lines, light up the line it talks about, dim the other, and put the number next to that line (Neon gave Short 33 NO GO for this until fixed).
- 1890: Oklahoma Territory was only the western half; the eastern half was Indian Territory. Boundary in Short 32 is simplified.
- Do not crop a state outline at the frame edge. Keep wide labels left of x 840 (Shorts buttons).
- Overlapping see-through circles look like bubbles: draw clouds in a group (`push_group`) and fade the group.
- Neon final reviews: 32 9 GO; 33 8 NO GO, then 8.3 GO; 34 7.5 NO GO twice, then 8.7 GO (longer ending, camera rides with the light, second Kerguelen angle); 35 8.5 GO. Small fixes were made after the last review of all four and were not scored again. The last word needs about 2 seconds of ring-out.
- Dates: 24 to 27 Jan 2027. In YouTube Studio the owner wants only title, description and a thumbnail check, left as draft. He does all other settings.

## Notes from Shorts 36 to 39 (28 Dec 2026)
- Folder `short36_39/`. `lib36.py` = shared drawings (mountains, clouds, rain, farm, dust, pins, splash, states, measuring line). Exec it at the top of a body file.
- Topics come from GeoGlobeTales' Popular tab, each with a new angle. Still open from that list: time zones, Wallace line, Florida panhandle, Wyoming so empty, two Washingtons, Lake Superior wrecks, Washington DC not a state, Hawaii's forbidden island (Niihau).
- **Short 36**: real aerial photo of Greer County, Oklahoma (USGS z15, centre -99.4617, 35.040). `prep36.py` finds the dark tree rows and stands them up in 3D; `land()` can grow them, cut them, or turn the ground into grass, wheat or dust.
- **Short 37**: every Interstate and US highway line is in Natural Earth `ne_10m_roads` (NA supplement). `road()` draws them, `shield()` draws the signs. When zoomed in far, cut line points far outside the frame, or cairo draws a stray line across the picture (its numbers stop at about 32,000).
- **Short 38**: real mountain heights (terrain tiles z5) with `sc=` to raise or flatten them. If the voice says "a little farther north", zoom in and show the gap; on the world map it looks like the same line.
- **Short 39**: `flyb()` fly, `fac()` factory, `red()` area south of a moving line, `front()` the line. News facts (Texas case June 2026) were looked up on 27 Dec 2026.
- USGS pictures have holes at z8 to z10 near coasts. Use Sentinel-2 2016 there.
- World maps need a layer that covers the whole tall frame (`wor.png`, `wide.png`), or grey bands show at top and bottom.
- `fin.sh` now checks the length ("frames ok" or "WRONG LENGTH"). A drawing scaled to exactly 0 stops the renderer: use max(.01, ...).
- Neon results: scripts 9, 7 (fixed), 8.5, 9. Videos: 36 9 GO, 37 8.5 GO, 38 8.5 GO, 39 8.5 GO. Fixes were made after these reviews and not scored again.
- Dates: 28 to 31 Jan 2027.

## Notes from Shorts 40 to 43 (28 Dec 2026)
- Folder `short40_43/`. Same build order as before. End each Short about 1.6 to 1.8 seconds after the last word starts, with the camera still moving. Neon called 2.5 seconds of still picture a dead tail in 40, 41 and 42.
- **Borders and roads of the US** come from Census TIGERweb (`tigerweb.geo.census.gov`, layers AIANNHA = tribal land, Transportation, Hydro, State_County). Open the page in Chrome, query as geojson, draw on a canvas or print the points. Good for any US border story.
- **River water**: USGS aerial water is brown and patchy. `wat.py` paints it with a water mask drawn from the TIGERweb Hydro layer.
- **Short 40**: `geo40.py` has the Navajo, Hopi, Jeddito and Moenkopi outlines and State Route 264. The six changes were computed from the real road and borders: miles 0, 9.5, 17.7, 81.1, 87.1, 92.5. Jeddito is the only Navajo piece used inside the Hopi land.
- **Short 41**: old maps need old borders. In 1790 Virginia still included West Virginia (`VW` in body41). `dome()`, `manor()`, `stone()`, `ballot()` are reusable.
- **Short 42**: `funnel()` tornado, `storm()`, `big()` cloud, `monitor()` puts a scene inside a computer screen, `meter()` danger dial. Show "fewer" as a count, not as a smaller one.
- **Short 43**: real 3D Niihau (USGS imagery z13, terrain tiles z13), made by `prep43.py`: clouds painted out, sea drawn around the coast. `person()`, `hut()`, `palm()`, `hotel()`, `radio()`, `heli()`, `lock()` are reusable. Voice file spells the island "Nee-ee-how".
- Never use `rm` inside a command string passed to another shell: it is refused. Render into the same file names instead.
- Neon results: scripts 8.5, 9, 8.5 GO; 43 was 7 NO GO, rewritten, then 8.5 GO.
- Videos: 40 8.5 GO, 41 8.5 GO, 42 8.2 GO, 43 8.2 GO. All listed mistakes were fixed after these reviews (not scored again).
- The voice says Niihau best when written "Nee ihow" (two words). One bad word can be replaced: make a tiny test script, then lay the new word over the old one in voice.wav.
- Dates: 1 to 4 Feb 2027.

## Notes from Shorts 44 to 47 (28 Dec 2026)
- Folder `short44_47/`. `lib44.py` = shared start file: exec it at the top of a body. `take(n, names)` reuses drawings from older Shorts; `gent()` = 1800s man with a face; `flood()` and `match()` make close maps fit the wide map.
- **Reviews now go through ChatGPT** when Gemini stalls (it often waits for a key press). New chat for each Short: contact sheet (`sheet.sh NN seconds`) and script into "Attach files", `rev/shortNN.mp4` into "Attach photos or videos", wait about 2 minutes, read the answer from the page.
- ChatGPT first scores: 44 7.6, 45 7.7, 46 8.0, 47 7.8, all "GO after fixes". The main mistakes it listed were fixed (not scored again).
- **Short 45**: British Columbia of 1858 was the mainland only; Washington Territory of 1853 reached into Idaho and Montana.
- **Short 46**: the ship at the end is the Tom Boy (sank 1880 near Marquette, both masts standing), announced December 2026.
- **Short 47**: federal land comes from the BLM surface management map (`BLM_Natl_SMA_Cached_without_PriUnk`), read as a 36 by 24 grid of shares. Read numbers with JavaScript on the page; saving zoomed pictures to disk stopped working.
- Dates: 5 to 8 Feb 2027. Next: 48 hurricanes and California, 49 Louisiana Purchase, 50 Appalachians and Scotland, 51 Delaware circle (scripts reviewed, voices made).

## Notes from Shorts 48 to 51 (28 Dec 2026)
- Folder `short48_51/`. Dates: 9 to 12 Feb 2027. Topics: hurricanes and California, Louisiana Purchase, Appalachians and Scotland, Delaware circle.
- **Getting close-up maps now**: `get_maps.js` builds all pictures in the browser and saves ONE file to H:\Downloads, then stage it and run `unpack.py`. Put everything a batch needs into one file: Chrome blocks a second automatic download from the same site until the user allows it.
- **Short 48**: `hur()` = hurricane from above (EYE[0]=0 for a tropical storm), `trk()` = storm on a track, `sst()` = sea coloured by heat.
- **Short 49**: `LP` = Louisiana Purchase outline, `USA` = the country in 1803, `napo()`, `room()`, `soldier()`, `mosq()`, `raft()`, `sail()`.
- **Short 50**: `world()` moves real continents (pieces N G S E A M, places in `PAN`); `sh_` fills the seas between joined pieces with land. `pk()` = mountain sign.
- **Short 51**: `geo51.py` = exact Delaware outline from the Census and the 12 mile circle, `water.py`/`lay51.py` = river traced from the picture. `match()` evens out patchy USGS colours. Colour only the land of a state, keep its water blue.
- ChatGPT first scores: 48 7.4, 49 8.1, 50 7.8, 51 7.8, all "GO after fixes". The main mistakes were fixed (not scored again).
- Next dates start on 13 Feb 2027.

## The Full Arc: wide map sequence (Corsica, 28 Dec 2026)
- Folder `fullarc_corsica/`. 1920x1080, 30 fps, 44.0 s, effects only (`snd.py`, no music or voice). `states.py` = borders of the 1760s, `prep.py` = map layers, `body.py` = scenes, `sb.sh` = check sheet, `rall.sh` = render.
- `morph()` bends the globe into the flat map so coasts never double. Use it in every new dive.
- Paoli's real route is drawn: ship to Livorno, overland by Vienna to Holland, ship to England.

## Notes from Shorts 56 to 59 (31 Dec 2026)
Real 3D cutaways, topics from viral proof, and how to change late script lines: see short56_59/NOTES.md. Finished files always go to the owner's folder Downloads\Zoomed Map ready.

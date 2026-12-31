# Shorts 56 to 59 (31 Dec 2026): topics from viral proof, real 3D cutaways
- Topics: picked by TOPIC_SCORE.md version 4 (breakout videos by others first, our own angle second).
- `gl3.py` is a small 3D engine (moderngl, software EGL, about 0.3 s a frame): earth cutaways with holes, water, glow, see-through roofs, people, night lights. `libNN.py` holds the world of each Short, `bodyNN.py` the scenes, `sndNN.py` the sounds.
- `rep.sh NN frames start start ...` renders only the 280-frame pieces that changed, then sound, joining, checks and sheet.
- First scores from ChatGPT: 56 7.6, 57 8.1, 58 7.8, 59 7.6. What it asked for every time: show the best 3D picture in the first frame, state the stakes there, fewer whistles, labels clear of busy ground, whole subject inside the frame, and no science lesson in the middle of a story.
- Late script change without a new full voice: make only the new lines, join them in a silence, and map new time to old scene time with a small list of pairs (`an59.json`, `TT_` in body59.py, `M_` in snd59.py). `frame(t)` in r59.py must start with `t=TT_(t)` (add after mkr.py).
- True-story rule: no name, no place, drawings only; say "remains were found" so nobody thinks he was found alive.
- Final scores after fixes (ChatGPT 6.3): 56 8.7, 57 8.6, 58 8.7, 59 8.6. Late fact fixes: Matisse was a sketch, not flowers; two banks in one weekend is a question; downtown means the business district.
- `fin.sh` no longer uses -shortest (it cut 2 to 4 last frames).
- 1 Jan 2027: 52 to 59 filled in Studio as drafts (title, description, thumbnail, playlist, tags, AI use Yes). Thumbnail words must stay out of the bottom quarter (56 was fixed).

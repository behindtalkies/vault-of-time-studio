# Vault of Time studio

Render engine and episode files for the Vault of Time YouTube channel: 90-minute calm history documentaries with code-drawn, layered, slowly moving scenes matched to the narration.

The repository is public so GitHub Actions rendering is free. It holds small files only. Narration audio and finished videos live as files attached to a GitHub release per episode, never in the repository itself.

## Layout

```
engine/                     shared renderer (do not copy per episode)
  engine.py                 layers, camera moves, parallax, ambient motion, colour grade, narration timing
  prims.py                  drawing library: skies, ridges, ground, buildings, figures, animals, trees, ice, maps, charts, text, chapter maps
  video.py                  timeline and command line (list, still, sheet, range, chunk)
  contact.py                contact sheet builder
  stitch.sh                 joins rendered pieces and adds the narration untouched
  data/, fonts/             world map outlines, Lora fonts
episodes/<name>/
  chapters.json             chapter list with start_seconds, total_seconds, audio file name
  timestamps/chNN.json      ElevenLabs character timings per chapter (text + alignment)
  script.txt, sources.txt
  video/scenes_*.py         the episode's scenes: one @scene(chapter, anchor phrase) function per visual beat
  upload-text.txt, thumbnail.jpg
.github/workflows/render.yml
```

Release `ep-<name>` holds `<name>-full-64k-mono.mp3` (input) and the finished `<title>.mp4` (output).

## Making a new episode

1. Put the small files in `episodes/<name>/` (chapters.json, timestamps, script, sources).
2. Create release `ep-<name>` and attach `<name>-full-64k-mono.mp3`.
3. Write `episodes/<name>/video/scenes_*.py`, reusing `engine/prims.py`. Add new drawing helpers to `engine/prims.py` so later episodes get them too.
4. Check locally: `python3 engine/video.py episodes/<name> list` and `... sheet /tmp/sheet` for a contact sheet.
5. Push, then run the "Render episode" workflow with the episode name and video title. About 10 to 15 minutes for 90 minutes of video on 20 machines.
6. Download the MP4 from the release page.

Scene files see three names injected by `video.py`: `scene` (decorator), `P` (prims) and `E` (engine). See `episodes/ancient-structures/video/` for 128 worked examples.

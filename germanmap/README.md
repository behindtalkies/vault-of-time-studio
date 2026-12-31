# German map Shorts 1 to 5 (January 2027)
Scene code for the German map Shorts. No videos, pictures or sounds here.

- scenes/g01..g05.py : Danube sinkhole, Vienna New Danube, Rhine straightening, Elbe tunnel, Nördlingen crater. gNN_sound.py mixes the sound.
- engine/ : files added to the kit of the german-map-shorts skill (word timing `at()`, 3D helpers, automatic sound to -14 LUFS).
- tools/thumb.py : clean thumbnail from a scene, big glowing words. CAM="ex,ey,ez,ax,ay,az,fov" sets another camera.
- words.json : word times of the five recordings. geo.json : river, tunnel, wall and island lines (OpenStreetMap, ODbL).
- texts/ : upload texts with English meaning.
- Voice: ElevenLabs voice bAFkvitDGeDMmqo9gJzO, made with the workflow on scripts/germanmap-01..05.json.
- The satellite cuts (maps/*.jpg, EOX Sentinel-2 cloudless 2016) and tt_rie.npz (terrain tiles) are not in the repo and must be fetched again.
- Short 1: the salt sentence was cut from the recording. Knop's 1878 paper says 200 Centner (about 10 tonnes), poured in before the dye. The often repeated "20 tonnes" is wrong. words.json fits the cut recording.

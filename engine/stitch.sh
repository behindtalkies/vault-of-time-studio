#!/bin/bash
# stitch.sh <episode folder> <chunks dir> <output.mp4> <expected chunk count>
set -euo pipefail
EP="$1"; CH="$2"; OUT="$3"; N="$4"
: > list.txt
for i in $(seq 0 $((N - 1))); do
  f=$(printf "%s/chunk_%03d.mp4" "$CH" "$i")
  [ -s "$f" ] || { echo "missing $f"; exit 1; }
  echo "file '$f'" >> list.txt
done
AUDIO=$(ls "$EP"/*-full-64k-mono.mp3 | head -1)
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy video_only.mp4
ffmpeg -v error -y -i video_only.mp4 -i "$AUDIO" -map 0:v -map 1:a -c:v copy -c:a copy -movflags +faststart "$OUT"
# small check report + frames at each chapter mark (committed so the result can be inspected)
mkdir -p "$EP/render-check"
ffprobe -v error -show_entries format=duration,size,bit_rate:stream=codec_name,width,height,r_frame_rate,nb_frames,duration,channels,bit_rate -of json "$OUT" > "$EP/render-check/ffprobe.json"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$AUDIO" > "$EP/render-check/audio_duration.txt"
( ffmpeg -v error -i "$AUDIO" -f md5 - ; ffmpeg -v error -i "$OUT" -map 0:a -c copy -f md5 - ) > "$EP/render-check/audio_md5.txt" 2>&1 || true
python3 - "$EP" "$OUT" <<'PY'
import json, subprocess, sys
ep, out = sys.argv[1], sys.argv[2]
ch = json.load(open(ep + '/chapters.json'))['chapters']
for m in ch:
    for k, off in enumerate((6, 60)):
        t = m['start_seconds'] + off
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', out, '-frames:v', '1', '-vf', 'scale=960:-1', '-q:v', '4',
                        '%s/render-check/ch%02d_%d.jpg' % (ep, m['chapter'], k)])
PY
ls -la "$OUT" "$EP/render-check" | head -40

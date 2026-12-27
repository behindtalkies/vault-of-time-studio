# fin.sh NN "Title for file": sound, join, checks, small review copy
N=$1; cd /home/claude/v$N; F="Short $N.mp4"
python3 snd$N.py | head -1 && ffmpeg -nostdin -y -v error -i mix_raw.wav -af loudnorm=I=-14:TP=-2:LRA=9,alimiter=limit=0.79:level=false -ar 48000 mix.wav
rm -f l.txt; for s in seg/*.mp4; do echo "file '$PWD/$s'" >> l.txt; done
ffmpeg -nostdin -y -v error -f concat -safe 0 -i l.txt -c copy v.mp4 && ffmpeg -nostdin -y -v error -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$F"
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,duration -of csv=p=0 "$F"; ls -lh "$F"
ffmpeg -nostdin -i "$F" -vf "freezedetect=n=0.0006:d=0.5,blackdetect=d=0.1" -af ebur128=peak=true -f null - 2>&1 | grep -E "freeze_|black_start|I:  |Peak: " | tail -8
ffmpeg -nostdin -y -v error -i "$F" -vf scale=360:-2 -r 24 -b:v 400k -maxrate 600k -bufsize 1M -c:a aac -b:a 80k rev/short$N.mp4; ls -lh rev/short$N.mp4

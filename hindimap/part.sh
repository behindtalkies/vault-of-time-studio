# part.sh scene old.mp4 firstframe total out : keeps old frames before firstframe (a multiple of 110), renders the rest, new sound
S=$1;O=$2;A=$3;N=$4;T=$5.p;rm -r "$T" 2>/dev/null;mkdir -p $T
ffmpeg -nostdin -y -v error -i "$O" -an -c copy -frames:v $A $T/000000.mp4
for a in $(seq $A 110 $((N-1)));do b=$((a+110));[ $b -gt $N ]&&b=$N;echo $a $b;done | xargs -P2 -L1 sh -c 'python3 -W ignore render.py --piece '$S' $0 $1 '$T'/$(printf %06d $0).mp4 2>/dev/null'
(cd $T;for f in 0*.mp4;do echo "file '$f'";done>l.txt)
PYTHONPATH=engine python3 -W ignore ${S%.py}_sound.py $T/s.wav
ffmpeg -nostdin -y -v error -f concat -safe 0 -i $T/l.txt -i $T/s.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -t $(python3 -c "print($N/30)") -movflags +faststart $5
ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets,duration -of csv=p=0 $5

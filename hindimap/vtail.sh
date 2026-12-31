# vtail.sh fetchRunId workdir outwav [tempo]
set -e; G=/home/claude/vault-of-time-studio; ID=$1; W=$2; O=$3; A=${4:-1.06}
git -C $G fetch -q origin tmp/voice-$ID; cd $W; for f in audio.mp3 timing.json; do git -C $G show FETCH_HEAD:tmpvoice/$f > $f; done
cp /home/claude/w/s1/tight.py .; python3 tight.py | tail -1; ffmpeg -nostdin -y -v error -i tight.wav -af "atempo=$A,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -ac 1 voice.wav; cp voice.wav /home/claude/w/kit/data/$O; ffprobe -v error -show_entries format=duration -of csv=p=0 voice.wav
python3 -c "
import json
d=json.load(open('timing.json'));L=json.load(open('lines.json'));assert d['parts'][0]['text'][:12]==L[0][:12],'WRONG VOICE '+d['parts'][0]['text'][:60]
T=json.load(open('T.json'));O=[[round(a/$A,2),round(b/$A,2),i,s] for a,b,i,s in T];json.dump(O,open('TT.json','w'),ensure_ascii=False)
for q in O:print(*q)"

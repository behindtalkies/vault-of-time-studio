# voice.sh workdir jsonname "TITLE" outwav
set -e; W=$1; N=$2; T=$3; O=$4; R=behindtalkies/vault-of-time-studio; G=/home/claude/vault-of-time-studio
python3 - "$W" "$N" "$T" <<'P'
import json,sys
W,N,T=sys.argv[1:];L=json.load(open(W+'/lines.json'));n=len(L)
g=[[]];ln=0
for l in L:
    if g[-1] and ln+len(l)+1>405:g.append([]);ln=0
    g[-1].append(l);ln+=len(l)+1
j=['\n'.join(x) for x in g];d={"title":T,"channel":"dimeline","series":"HINDI MAP SHORTS","voice_tempo":1.0,"hook":j[0],"chapters":[{"title":"abc"[i],"text":t} for i,t in enumerate(j[1:])],"note":T,"voice_name":"Rudra - Intense Documentary Narrator","voice_id":"ypnkIsDASPgHZuanrF0q"}
print([len(x) for x in j]);json.dump(d,open(f'/home/claude/vault-of-time-studio/scripts/{N}.json','w'),ensure_ascii=False,indent=1)
P
cd $G; git add scripts/$N.json; git commit -qm "$T: script"; git push -q origin hindi-map/short01
gh api -X POST repos/$R/actions/workflows/voice-only.yml/dispatches -f ref=hindi-map/short01 -f 'inputs[channel]=dimeline' -f "inputs[script]=scripts/$N.json"; sleep 10
ID=$(gh run list -R $R -w voice-only.yml -b hindi-map/short01 -L1 --json databaseId -q '.[0].databaseId'); for i in $(seq 40); do S=$(gh run view $ID -R $R --json status,conclusion -q '.status+" "+.conclusion'); [[ $S == completed* ]] && break; sleep 6; done; echo voice $ID $S; [[ $S == *success ]]
gh api -X POST repos/$R/actions/workflows/voice-fetch.yml/dispatches -f ref=main -f 'inputs[channel]=dimeline' -f "inputs[name]=VOICE READY - $T"; sleep 10
ID=$(gh run list -R $R -w voice-fetch.yml -b main -L1 --json databaseId -q '.[0].databaseId'); for i in $(seq 40); do S=$(gh run view $ID -R $R --json status,conclusion -q '.status+" "+.conclusion'); [[ $S == completed* ]] && break; sleep 6; done; echo fetch $ID $S
git fetch -q origin tmp/voice-$ID; cd $W; for f in audio.mp3 timing.json; do git -C $G show FETCH_HEAD:tmpvoice/$f > $f; done
cp /home/claude/w/s1/tight.py .; python3 tight.py | tail -1; ffmpeg -nostdin -y -v error -i tight.wav -af "atempo=1.06,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -ac 1 voice.wav; cp voice.wav /home/claude/w/kit/data/$O; ffprobe -v error -show_entries format=duration -of csv=p=0 voice.wav
python3 -c "
import json
T=json.load(open('T.json'));O=[[round(a/1.06,2),round(b/1.06,2),i,s] for a,b,i,s in T];json.dump(O,open('TT.json','w'),ensure_ascii=False)
for q in O:print(*q)"

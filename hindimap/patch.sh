# patch.sh scene in.mp4 out.mp4 a-b a-b ...
cd /home/claude/w/kit; S=$1;I=$2;O=$3;shift 3;T=/tmp/pt_$S;mkdir -p $T;rm -f $T/*
printf '%s\n' "$@" | xargs -P2 -I{} sh -c 'A=$(echo {}|cut -d- -f1);B=$(echo {}|cut -d- -f2);python3 -W ignore render.py --piece scenes/'$S'.py $A $B '$T'/$A.mp4 2>/dev/null'
python3 - $I $O $T "$@" <<'P'
import sys,subprocess
I,O,T,*R=sys.argv[1:];R=sorted(tuple(map(int,r.split('-'))) for r in R);inp=['-i',I];F=[];n=0;p=0;L=[]
def seg(a,b):
    global n
    if b is None or b>a:F.append(f"[0:v]trim=start_frame={a}"+(f":end_frame={b}" if b else "")+f",setpts=PTS-STARTPTS[s{n}]");L.append(f"[s{n}]");n+=1
for k,(a,b) in enumerate(R):
    seg(p,a);inp+=['-i',f'{T}/{a}.mp4'];F.append(f"[{k+1}:v]setpts=PTS-STARTPTS[s{n}]");L.append(f"[s{n}]");n+=1;p=b
seg(p,None);subprocess.run(['ffmpeg','-nostdin','-y','-v','error',*inp,'-filter_complex',';'.join(F)+';'+''.join(L)+f'concat=n={n}:v=1[v]','-map','[v]','-map','0:a','-c:a','copy','-r','30','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',O],check=True)
P
ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets,duration -of csv=p=0 $O

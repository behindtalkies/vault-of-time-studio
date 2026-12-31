# rep.sh NN frames start start ...: render only the pieces that changed
N=$1; T=$2; shift 2; cd /home/claude/v$N; for a in $*; do b=$((a+280)); [ $b -gt $T ] && b=$T; echo "$a $b"; done | N=$N xargs -P2 -L1 sh -c 'python3 -W ignore r$N.py run $0 $1 seg/$(printf %04d $0).mp4'; cd /home/claude; bash fin.sh $N > v$N/fin.log 2>&1; bash cs.sh $N; touch v$N/DONE2

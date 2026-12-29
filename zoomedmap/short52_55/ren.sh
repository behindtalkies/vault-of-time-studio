# ren.sh NN frames [first]: render in pieces on two cores
cd /home/claude/v$1; rm -f seg/*.mp4; seq 0 280 $(($2-1)) | while read a; do b=$((a+280)); [ $b -gt $2 ] && b=$2; echo "$a $b"; done | N=$1 xargs -P2 -L1 sh -c 'python3 -W ignore r$N.py run $0 $1 seg/$(printf %04d $0).mp4'

rm -f seg/*.mp4 seg/done
one(){ python3 -W ignore r.py run $1 $2 seg/$(printf %04d $1).mp4 || echo FAIL $1; }
export -f one
for a in 0 220 440 660 880 1100;do echo $a $((a+220));done | xargs -P2 -L1 bash -c 'one $0 $1'
touch seg/done

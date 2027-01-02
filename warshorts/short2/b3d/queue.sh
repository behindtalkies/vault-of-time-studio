cd /home/claude/war/b3d
for w in demo jam ok bench tanker drop cliff boom hit; do w=${w#pin_}; python3 anim2.py $w 0 99 2>&1 | grep -E " s$|rror|line" >> queue.log; done; echo ALLDONE >> queue.log

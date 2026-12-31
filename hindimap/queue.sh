# renders finished scenes one after another; add lines to /tmp/queue.txt: scene outfile
cd /home/claude/w/kit; touch /tmp/queue.txt /tmp/queue.done
while true; do
 L=$(grep -vxFf /tmp/queue.done /tmp/queue.txt | head -1); [ -z "$L" ] && { sleep 3; continue; }
 set -- $L; OMP_NUM_THREADS=1 python3 -W ignore render.py scenes/$1.py $2 > /tmp/render_$1.log 2>&1; echo "$L" >> /tmp/queue.done
done

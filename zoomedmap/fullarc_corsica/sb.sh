cd /home/claude/fa; cat hw.py body.py tailw.py > r.py; python3 -W ignore r.py sheet "$@" 2>&1 | tail -5

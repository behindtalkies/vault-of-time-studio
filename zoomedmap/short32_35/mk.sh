# mk.sh NN duration: join head + scenes + tail
sed "s#/home/claude/v29#/home/claude/v$1#;s#1080,1920,30,54.8#1080,1920,30,$2#" /home/claude/head.py > /tmp/h$1.py; cat /tmp/h$1.py /home/claude/v$1/body$1.py /home/claude/tail.py > /home/claude/v$1/r$1.py

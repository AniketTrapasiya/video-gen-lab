#!/bin/bash
# Dwarka episodes 2 and 3: voices now, pictures after episode 1's pictures (queue2.sh) finish. Safe to rerun.
H=$HOME/video-gen-lab/shots/heritage; R=$HOME/video-gen-lab
for e in d2 d3; do (cd $R && PYTHONPATH=voicegen/deps:.pydeps nice -n 5 python3 shots/heritage/dwarka/voice_d.py $e >> $H/dwarka/voice.log 2>&1); (cd $H/dwarka && python3 tl_d.py $e >> voice.log 2>&1 && nice -n 5 python3 music_d.py $e >> voice.log 2>&1); done
echo "DWARKA d2 d3 VOICES DONE $(date)" >> $H/queue.log
while pgrep -f 'queue2\.sh' >/dev/null || pgrep -f 'draw_d\.py d1' >/dev/null; do sleep 60; done
cd $H/dwarka && python3 draw_d.py d2 >> draw.log 2>&1 && python3 draw_d.py d3 >> draw.log 2>&1
echo "DWARKA d2 d3 PICTURES DONE $(date)" >> $H/queue.log

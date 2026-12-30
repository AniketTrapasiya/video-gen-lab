#!/bin/bash
# Lost City (d3) first for 24 Dec 11:05: finish the d1 picture in progress, then draw d3, then the rest of d1, then d2. Safe to rerun.
H=$HOME/video-gen-lab/shots/heritage; R=$HOME/video-gen-lab
( for e in d3 d2; do (cd $R && PYTHONPATH=voicegen/deps:.pydeps nice -n 5 python3 shots/heritage/dwarka/voice_d.py $e >> $H/dwarka/voice.log 2>&1); (cd $H/dwarka && python3 tl_d.py $e >> voice.log 2>&1 && nice -n 5 python3 music_d.py $e >> voice.log 2>&1); done; echo "DWARKA d3 d2 VOICES DONE $(date)" >> $H/queue.log ) &
N=$(grep -c ' ok$' $H/dwarka/draw.log)
while [ "$(grep -c ' ok$' $H/dwarka/draw.log)" = "$N" ] && pgrep -f 'draw_d\.py d1' >/dev/null; do sleep 5; done
pkill -f 'queue2\.sh'; P=$(pgrep -f 'draw_d\.py d1'); [ -n "$P" ] && { K=$(pgrep -P $P); kill $P $K 2>/dev/null; }
sleep 3; echo "D3 FIRST $(date)" >> $H/queue.log
cd $H/dwarka && python3 draw_d.py d3 >> draw.log 2>&1; python3 draw_d.py d1 >> draw.log 2>&1; python3 draw_d.py d2 >> draw.log 2>&1
echo "DWARKA d3 d1 d2 PICTURES DONE $(date)" >> $H/queue.log; wait

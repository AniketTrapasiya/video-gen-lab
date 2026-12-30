#!/bin/bash
# after my Pavan Khind queue finishes: draw Dwarka episode 1 (finished pictures are skipped, safe to rerun)
H=$HOME/video-gen-lab/shots/heritage
while pgrep -f 'draw_p\.py' >/dev/null || pgrep -f 'bash \./queue\.sh$' >/dev/null; do sleep 60; done
cd $H/dwarka && python3 draw_d.py d1 >> draw.log 2>&1
echo "DWARKA d1 PICTURES DONE $(date)" >> $H/queue.log

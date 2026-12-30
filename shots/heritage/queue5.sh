#!/bin/bash
# redraw two Lost City pictures first, then the rest of Dwarka d1 and d2. Safe to rerun, finished pictures are skipped.
cd $HOME/video-gen-lab/shots/heritage/dwarka
for a in "d3 anchor hunter" d1 d2; do python3 draw_d.py $a >> draw.log 2>&1; done
echo "QUEUE5 DONE $(date)" >> ../queue.log

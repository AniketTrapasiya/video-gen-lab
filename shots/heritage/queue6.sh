#!/bin/bash
# order of work (user, 24 Dec): Rani Abbakka first, then the rest of the golden city (d1). Safe to rerun.
cd $HOME/video-gen-lab/shots/heritage/dwarka
for a in abbakka d1; do python3 draw_d.py $a >> draw.log 2>&1; done
echo "QUEUE6 DONE $(date)" >> ../queue.log

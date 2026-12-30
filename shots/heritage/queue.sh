#!/bin/bash
# guarded GPU (safe_draw.py): Kuyili then Pavan Khind pictures. Safe to rerun, finished pictures are skipped
H=$HOME/video-gen-lab/shots/heritage
cd $H/kuyili && python3 draw_q.py q1 >> draw.log 2>&1 && python3 draw_q.py q2 >> draw.log 2>&1
cd $H/pavankhind && python3 draw_p.py p1 >> draw.log 2>&1 && python3 draw_p.py p2 >> draw.log 2>&1
echo QUEUE DONE $(date) >> $H/queue.log

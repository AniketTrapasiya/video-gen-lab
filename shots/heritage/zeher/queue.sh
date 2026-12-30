#!/bin/bash
# draws gidh then mijli (sharing the drawing lock with Pavan Khind), builds each video. Safe to rerun
cd $HOME/video-gen-lab/shots/heritage/zeher
exec 9>queue.lock; flock -n 9 || exit 0
for n in gidh mijli; do python3 draw_z.py $n; python3 draw_z.py $n; python3 build_z.py $n && echo "BUILT $n $(date)"; done
echo ZEHER DONE $(date)

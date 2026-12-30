#!/bin/bash
# Midgley only: draws missing pictures, builds Hindi + English, then posters. Safe to rerun
cd $HOME/video-gen-lab/shots/heritage/zeher
exec 9>queue.lock; flock -n 9 || exit 0
python3 draw_z.py mijli; python3 draw_z.py mijli
python3 build_z.py mijli && echo "BUILT mijli $(date)"
python3 build_z.py mijli_en && echo "BUILT mijli_en $(date)"
python3 poster_z.py mijli mijli_en && echo "POSTERS $(date)"
echo MIJLI DONE $(date)

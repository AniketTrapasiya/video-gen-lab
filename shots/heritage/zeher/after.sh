#!/bin/bash
# waits for queue.sh to build mijli, then builds the English version and both posters
cd $HOME/video-gen-lab/shots/heritage/zeher
until grep -q 'BUILT mijli' queue.log; do pgrep -f 'zeher/queue.sh' >/dev/null || exit 1; sleep 60; done
python3 build_z.py mijli_en && echo "BUILT mijli_en $(date)"
python3 poster_z.py mijli mijli_en && echo "POSTERS $(date)"

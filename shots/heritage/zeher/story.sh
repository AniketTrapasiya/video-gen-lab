#!/bin/bash
# bash story.sh <name>: pictures on the Windows GPU (shared lock) while voice + music run here, then build + poster. Safe to rerun.
N=$1; R=$HOME/video-gen-lab; cd $R/shots/heritage/zeher
python3 win_z.py $N > work/$N-win.log 2>&1 &
W=$!
(cd $R && PYTHONPATH=$R/voicegen/deps:$R/.pydeps nice -n 5 python3 shots/heritage/zeher/voice_z.py $N) && python3 music_z.py $N && echo "VOICE+MUSIC $(date +%T)"
wait $W; python3 win_z.py $N >> work/$N-win.log 2>&1
ls pics/$N/up/*.png | wc -l
python3 build_z.py $N && echo "BUILT $N $(date +%T)" && python3 poster_z.py $N && echo "POSTER $(date +%T)"
echo STORY DONE $N

#!/bin/bash
# onestory.sh <ep> (30 Dec 2026): one dwarka-format story, Hindi + English: voices + music now, pictures on Windows (draw_win.py waits for the hotspot
# and its GPU lock), build both once all pictures exist, then both covers. Safe to rerun. Never uploads. Log: onestory-<ep>.log
e=$1; R=$HOME/video-gen-lab; cd $R/shots/heritage/dwarka; L=../onestory-$e.log
( python3 draw_win.py $e >> draw_win.log 2>&1 ) &
for v in $e ${e}_en; do [ -f $v.json ] && [ -f music/$v.wav ] && continue
  (cd $R; PYTHONPATH=voicegen/deps:.pydeps nice python3 shots/heritage/dwarka/voice_d.py $v) >> voice-$e.log 2>&1 && python3 tl_d.py $v | head -1 >> $L && python3 music_d.py $v >> voice-$e.log 2>&1
done; echo "VOICES DONE $(date)" >> $L
N=$(python3 -c "import $e;print(len($e.P))")
until [ "$(ls pics/$e/up/*.png 2>/dev/null | wc -l)" -ge "$N" ]; do sleep 30; done; sleep 5
for v in $e ${e}_en; do grep -q "^BUILT $v " $L 2>/dev/null && continue
  nice python3 build_d.py $v > build-$v.log 2>&1 && echo "BUILT $v $(date)" >> $L || echo "FAILED $v $(date)" >> $L; done
(cd ..; python3 cover_v2.py hi-$e $e) >> $L 2>&1; echo "STORY DONE $e $(date)" >> $L

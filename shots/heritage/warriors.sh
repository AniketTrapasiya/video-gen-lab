#!/bin/bash
# warriors.sh (28 Dec 2026): 8 new unsung-warrior stories, Hindi (KP) + English (KV), 130 s. Draws on Windows (draw_win.py waits for the hotspot),
# voices + music here, builds each once all its pictures exist, then makes both covers. Safe to rerun (skips what is done). Never uploads.
R=$HOME/video-gen-lab; cd $R/shots/heritage/dwarka; exec 9>../warriors.lock; flock -n 9 || { echo "already running"; exit 0; }
L=../warriors.log; EPS="chennamma kanaklata tilka noor pilecki asantewaa alluri onoda"
( python3 draw_win.py $EPS >> draw_win.log 2>&1 ) 9>&- &
( for e in $EPS; do for v in $e ${e}_en; do
    [ -f $v.json ] && [ -f music/$v.wav ] && continue
    (cd $R; PYTHONPATH=voicegen/deps:.pydeps nice python3 shots/heritage/dwarka/voice_d.py $v) && python3 tl_d.py $v | head -1 && python3 music_d.py $v
  done; done >> voicew.log 2>&1; echo "VOICES DONE $(date)" >> $L ) 9>&- &
for e in $EPS; do N=$(python3 -c "import $e;print(len($e.P))")
  until [ "$(ls pics/$e/up/*.png 2>/dev/null | wc -l)" -ge "$N" ]; do sleep 30; done; sleep 5
  for v in $e ${e}_en; do
    grep -q "^BUILT $v " $L 2>/dev/null && continue
    until [ -f $v.json ] && [ music/$v.wav -nt $v.json ]; do sleep 20; done
    nice python3 build_d.py $v > build-$v.log 2>&1 && echo "BUILT $v $(date)" >> $L || echo "FAILED $v $(date)" >> $L
  done
  (cd ..; python3 cover_v2.py hi-$e $e) >> $L 2>&1
done
echo "WARRIORS DONE $(date)" >> $L

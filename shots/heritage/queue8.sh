#!/bin/bash
# tonight's run (24 Dec): builds each story once its pictures (draw_win.py on Windows) and voice are ready; voices are made one after another. Safe to rerun.
cd $HOME/video-gen-lab/shots/heritage/dwarka; exec 9>../queue8.lock; flock -n 9 || exit 0
EPS="d1 lepakshi1 lachit d4 lepakshi2 adalaj"
( while pgrep -f '^python3 draw_win.py' >/dev/null; do sleep 10; done; exec python3 draw_win.py $EPS >> draw_win.log 2>&1 ) 9>&- &
( for e in lachit d4 lepakshi2 adalaj; do (cd ../../..; PYTHONPATH=voicegen/deps:.pydeps nice python3 shots/heritage/dwarka/voice_d.py $e) && python3 tl_d.py $e | head -1 && python3 music_d.py $e; done >> voice8.log 2>&1 ) 9>&- &
for e in $EPS; do
  grep -q "^BUILT $e " ../queue8.log 2>/dev/null && continue
  N=$(python3 -c "import $e;print(len($e.P))")
  until [ "$(ls pics/$e/up/*.png 2>/dev/null | wc -l)" -ge "$N" ] && [ -f $e.json ] && [ music/$e.wav -nt $e.json ]; do sleep 20; done; sleep 5
  nice python3 build_d.py $e > build-$e.log 2>&1 && echo "BUILT $e $(date)" >> ../queue8.log || echo "FAILED $e $(date)" >> ../queue8.log
done
echo "QUEUE8 DONE $(date)" >> ../queue8.log

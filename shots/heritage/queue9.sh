#!/bin/bash
# the 11 further Hindi stories (24 Dec): each is drawn on Windows, voiced and built once its script is reviewed (marker file ready/<ep>). Safe to rerun.
cd $HOME/video-gen-lab/shots/heritage/dwarka; exec 9>../queue9.lock; flock -n 9 || exit 0
mkdir -p ready; L=../queue9.log
EPS="d2 jhalkari kailasa d5 matangini hampi d6 tirot d7 gaidinliu d8"
rdy() { until [ -f ready/$1 ]; do sleep 20; done; }
( while pgrep -f '^python3 draw_win.py d1 ' >/dev/null; do sleep 20; done
  for e in $EPS; do rdy $e; python3 draw_win.py $e >> draw_win.log 2>&1; done ) 9>&- &
( for e in $EPS; do rdy $e; (cd ../../..; PYTHONPATH=voicegen/deps:.pydeps nice python3 shots/heritage/dwarka/voice_d.py $e) && python3 tl_d.py $e | head -1 && python3 music_d.py $e; done >> voice9.log 2>&1 ) 9>&- &
for e in $EPS; do
  grep -q "^BUILT $e " $L 2>/dev/null && continue
  rdy $e; N=$(python3 -c "import $e;print(len($e.P))")
  until [ "$(ls pics/$e/up/*.png 2>/dev/null | wc -l)" -ge "$N" ] && [ -f $e.json ] && [ music/$e.wav -nt $e.json ]; do sleep 20; done; sleep 5
  nice python3 build_d.py $e > build-$e.log 2>&1 && echo "BUILT $e $(date)" >> $L || echo "FAILED $e $(date)" >> $L
done
echo "QUEUE9 DONE $(date)" >> $L

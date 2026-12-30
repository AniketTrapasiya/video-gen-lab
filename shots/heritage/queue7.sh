#!/bin/bash
# waits for queue6 (abbakka, then d1), then draws Lepakshi 1. Add later episodes to EPS. Safe to rerun.
cd $HOME/video-gen-lab/shots/heritage/dwarka
exec 9>../queue7.lock; flock -n 9 || exit 0
while pgrep -f '/bin/bash ./queue6.sh' >/dev/null; do sleep 30; done
for a in d1; do
  python3 draw_d.py $a >> draw.log 2>&1; python3 draw_d.py $a >> draw.log 2>&1   # second pass picks up any bad picture
  N=$(python3 -c "import $a;print(len($a.P))")
  if [ "$(ls pics/$a/up/*.png | wc -l)" -ge "$N" ] && [ -f $a.json ] && [ -f music/$a.wav ]; then python3 build_d.py $a > build-$a.log 2>&1; echo "BUILT $a rc=$? $(date)" >> ../queue.log; else echo "NOT BUILT $a $(date)" >> ../queue.log; fi
done
echo "QUEUE7 DONE $(date)" >> ../queue.log

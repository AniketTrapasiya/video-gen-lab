#!/bin/bash
# bash hrebuild.sh ep1 ep2 ...: heritage rebuild after a script change (25 Dec): voice (only new lines are recorded) + music + every clip + video + poster. Old exports copied to work/old-exports first.
R=$HOME/video-gen-lab; cd $R/shots/heritage/dwarka; mkdir -p work/old-exports
for N in "$@"; do
  O=$(python3 -c "import sys;sys.path.insert(0,'.');import build_d;print(build_d.OUT.get('$N',''))" 2>/dev/null)
  [ -n "$O" ] && [ -f $R/exports/$O ] && [ ! -f work/old-exports/${O%.mp4}-v1.mp4 ] && cp $R/exports/$O work/old-exports/${O%.mp4}-v1.mp4
  (cd $R && PYTHONPATH=$R/voicegen/deps:$R/.pydeps nice -n 5 python3 shots/heritage/dwarka/voice_d.py $N 2>&1 | tail -2) && python3 music_d.py $N 2>&1 | tail -1
  rm -f work/$N/[0-9]*.mp4
  python3 build_d.py $N 2>&1 | grep -v GLib | tail -1; python3 poster_d.py $N >/dev/null 2>&1; echo "REBUILT $N $(date +%T)"
done; echo HREBUILD DONE

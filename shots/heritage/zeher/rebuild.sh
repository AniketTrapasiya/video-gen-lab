#!/bin/bash
# bash rebuild.sh n1 n2 ...: redo voice + music + every clip + video + poster after a script/timing change (25 Dec retention fixes). Old exports kept in work/old-exports.
R=$HOME/video-gen-lab; cd $R/shots/heritage/zeher; mkdir -p work/old-exports
for N in "$@"; do
  O=$(python3 -c "import sys;sys.path.insert(0,'.');import build_z;print(build_z.OUT['$N'])")
  [ -f $R/exports/$O ] && cp -n $R/exports/$O work/old-exports/${O%.mp4}-v1.mp4
  (cd $R && PYTHONPATH=$R/voicegen/deps:$R/.pydeps nice -n 5 python3 shots/heritage/zeher/voice_z.py $N) | tail -2 && python3 music_z.py $N 2>/dev/null | tail -1
  rm -f work/$N/[0-9]*.mp4
  python3 build_z.py $N 2>&1 | tail -1 && python3 poster_z.py $N >/dev/null 2>&1; echo "REBUILT $N $(date +%T)"
done
echo REBUILD DONE

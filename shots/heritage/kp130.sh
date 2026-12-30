#!/bin/bash
# bash kp130.sh: 26 Dec user: Kahani Pitara Hindi heritage at ~130 s (natural voice, never slower than 1.0), KP first; then the English queue continues.
R=$HOME/video-gen-lab; export TARGET=130 ZSUF=-130; cd $R/shots/heritage/dwarka
while pgrep -f "build_d.py b1_en" >/dev/null; do sleep 15; done
for N in lepakshi1 lachit d4 lepakshi2 adalaj d2 d5 d6 d7 d8 jhalkari kailasa matangini hampi tirot gaidinliu; do
  (cd $R && PYTHONPATH=$R/voicegen/deps:$R/.pydeps nice -n 5 python3 shots/heritage/dwarka/voice_d.py $N 2>&1 | grep -E "tempo|lines")
  python3 music_d.py $N >/dev/null 2>&1; python3 build_d.py $N 2>&1 | grep -v GLib | tail -1; echo "DONE130 $N $(date +%T)"
done; echo KP130 DONE

#!/bin/bash
# bash loop_queue.sh <pid to wait for> ep[:z] ... : story-loop rebuilds (30 Dec), one after another -> exports/<name>-loop.mp4. Scheduled files and old exports are not touched.
R=$HOME/video-gen-lab; H=$R/shots/heritage; W=$1; shift; while kill -0 $W 2>/dev/null; do sleep 3; done
for x in "$@"; do n=${x%:z}; case $x in *:z) d=zeher; s=z;; *) d=dwarka; s=d;; esac; echo "== $n $(date +%T)"
  [ $(df --output=avail -m "$R" | tail -1) -gt 1000 ] || { echo "STOPPED before $n: less than 1 GB free"; exit 1; }
  (cd $R && PYTHONPATH=$R/voicegen/deps:$R/.pydeps TARGET=130 nice -n 5 python3 shots/heritage/$d/voice_$s.py $n 2>&1 | tail -1 | cut -c1-200) && cd $H/$d && python3 music_$s.py $n 2>&1 | tail -1 | cut -c1-120
  rm -f work/$n-loop/[0-9]*.mp4; o=$(ZSUF=-loop nice -n 5 python3 build_$s.py $n 2>&1 | tail -1); echo "$o"; v=${o%%.mp4*}.mp4
  if [ -s "$v" ] && ffprobe -v error -show_entries format=duration -of csv=p=0 "$v" >/dev/null 2>&1; then rm -f work/$n-loop/[0-9]*.mp4; else echo "BUILD FAILED $n"; fi
done; echo LOOP QUEUE DONE $(date +%T)

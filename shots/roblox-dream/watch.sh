#!/bin/bash
# Copies finished shots every 5 minutes; stops when <count> clips are here, a scene needs its third try, a queue ends, or nothing moved for 40 minutes: ./watch.sh 8
cd "$(dirname "$0")"; last=; same=0
while :; do
  timeout 280 ./fetch.sh > clips/now.txt 2>&1; n=$(ls clips/*.mp4 | wc -l); s=$(grep FRAME clips/now.txt)
  [ $n -ge $1 ] && { echo "READY $n"; break; }; { grep -qE 'try 3|BADCLIP' clips/now.txt || grep -B1 FRAME clips/now.txt | grep -q 'QUEUE END'; } && { echo PROBLEM; break; }
  [ "$s" = "$last" ] && same=$((same+1)) || same=0; last=$s; [ $same -ge 8 ] && { echo "STUCK: $s"; break; }; sleep 300
done; cat clips/now.txt; df -h /home | tail -1

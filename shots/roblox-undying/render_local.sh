#!/bin/bash
# Two renderers side by side; skips finished clips, safe to run again. The last shot is the 2D end card (endcard.py).
cd "$(dirname "$0")"; export B=$HOME/apps/blender-4.5.5-linux-x64/blender; mkdir -p clips frames
python3 -c "import json;[print(s['id'],s['n']) for s in json.load(open('timeline.json'))[:-1]]" > shots.txt
work() { awk -v w=$1 'NR%2==w' shots.txt | while read -r id n; do
  [ -f clips/$id.mp4 ] && continue
  BW=1080 BSAMPLES=8 nice $B -b --factory-startup -P undying.py -- --shots $id --out frames < /dev/null > frames/$id.log 2>&1
  [ "$(ls frames/$id/*.png 2>/dev/null | wc -l)" = "$n" ] || { echo "FAILED $id"; continue; }
  ffmpeg -nostdin -v error -y -framerate 30 -i frames/$id/%04d.png -c:v libx264 -crf 14 -profile:v high -pix_fmt yuv420p -video_track_timescale 15360 clips/$id.tmp.mp4 && mv clips/$id.tmp.mp4 clips/$id.mp4 && rm -rf frames/$id
  echo "$(date +%H:%M) done $id"
done; }
work 0 & work 1 & wait; echo "RENDER PASS DONE $(date +%H:%M)"

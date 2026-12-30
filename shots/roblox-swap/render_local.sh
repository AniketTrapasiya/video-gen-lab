#!/bin/bash
# One Blender renderer (shares the laptop with other renders); skips finished clips, safe to run again.
# The last shot is the 2D end card (roblox-short/endcard.py). When all clips exist it joins the film.
cd "$(dirname "$0")"; export B=$HOME/apps/blender-4.5.5-linux-x64/blender; mkdir -p clips frames
python3 -c "import json;[print(s['id'],s['n']) for s in json.load(open('timeline.json'))[:-1]]" > shots.txt
while read -r id n; do
  [ -f clips/$id.mp4 ] && continue
  BW=1080 BSAMPLES=8 nice -n 8 $B -b --factory-startup -P swap.py -- --shots $id --out frames < /dev/null > frames/$id.log 2>&1
  [ "$(ls frames/$id/*.png 2>/dev/null | wc -l)" = "$n" ] || { echo "FAILED $id"; continue; }
  ffmpeg -nostdin -v error -y -framerate 30 -i frames/$id/%04d.png -c:v libx264 -crf 14 -profile:v high -pix_fmt yuv420p -video_track_timescale 15360 clips/$id.tmp.mp4 && mv clips/$id.tmp.mp4 clips/$id.mp4 && rm -rf frames/$id
  echo "$(date +%H:%M) done $id"
done < shots.txt
cd ../..; [ -f exports/i-wished-for-his-life-vertical.mp4 ] || python3 shots/roblox-short/finish.py roblox-swap i-wished-for-his-life-vertical.mp4
echo "RENDER PASS DONE $(date +%H:%M)"

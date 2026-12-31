#!/bin/bash
# 16:9 YouTube render of v2: 2 workers claim shots (mkdir lock), skip finished clips, safe to run again; joins when all exist.
cd "$(dirname "$0")"; export B=$HOME/apps/blender-4.5.5-linux-x64/blender; mkdir -p clips frames locks
python3 -c "import json;[print(s['id'],s['n']) for s in json.load(open('timeline.json'))[:-1]]" > shots.txt
work() {
  while read -r id n; do
    [ -f clips/$id.mp4 ] && continue; mkdir locks/$id 2>/dev/null || continue
    BWIDE=1 BW=1080 BSAMPLES=12 nice -n 8 $B -b --factory-startup -t 4 -P swap.py -- --shots $id --out frames < /dev/null > frames/$id.log 2>&1
    if [ "$(ls frames/$id/*.png 2>/dev/null | wc -l)" = "$n" ]; then
      ffmpeg -nostdin -v error -y -framerate 30 -i frames/$id/%04d.png -c:v libx264 -crf 14 -profile:v high -pix_fmt yuv420p -video_track_timescale 15360 clips/$id.tmp.mp4 && mv clips/$id.tmp.mp4 clips/$id.mp4 && rm -rf frames/$id
      echo "$(date +%H:%M) w$1 done $id"
    else echo "FAILED $id"; fi
    rmdir locks/$id
  done < shots.txt
}
work 1 & sleep 20; work 2 & wait
cd ../..; [ -f exports/i-wished-for-his-life-youtube.mp4 ] || python3 shots/roblox-short/finish.py roblox-swap i-wished-for-his-life-youtube.mp4 --wide
echo "RENDER PASS DONE $(date +%H:%M)"

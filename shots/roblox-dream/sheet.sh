#!/bin/bash
# Contact sheet from finished clips, 4 stills each: ./sheet.sh out.jpg 4A 4B ...
cd "$(dirname "$0")"; o=$1; shift; t=$(mktemp -d); n=0
for s in "$@"; do [ -f clips/$s.mp4 ] || continue; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 clips/$s.mp4); for k in 0.03 0.35 0.65 0.95; do ffmpeg -v error -y -ss $(python3 -c "print($d*$k)") -i clips/$s.mp4 -frames:v 1 -vf "scale=240:-2,drawtext=text=$s:fontcolor=yellow:fontsize=22:x=5:y=5:box=1:boxcolor=black" $t/$(printf %03d $n).png; n=$((n+1)); done; done
ffmpeg -v error -y -i $t/%03d.png -vf "tile=8x$(( (n+7)/8 ))" -frames:v 1 "$o"; echo "$n stills"

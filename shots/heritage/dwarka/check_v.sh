#!/bin/bash
# check_v.sh <video> <out.jpg>: length, loudness, black, silence + contact sheet (frames 0,.5,1,2 s, then evenly spaced, last second)
V=$1; O=$2; T=$(mktemp -d); D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V); echo "length $D"
( ffmpeg -hide_banner -nostats -i $V -vn -af "ebur128,silencedetect=n=-45dB:d=0.7" -f null - 2>&1 | grep -E "silence_start|^ +I:" ) &
( ffmpeg -hide_banner -nostats -i $V -an -vf "scale=180:-2,blackdetect=d=0.2:pix_th=0.06" -f null - 2>&1 | grep -E "black_start" ) &
i=0; for t in 0 0.5 1 2 $(python3 -c "
d=$D
print(*[round(3+(d-6)*k/34,2) for k in range(35)], round(d-.6,2))"); do n=$(printf %02d $i); ffmpeg -v error -ss $t -i $V -frames:v 1 -vf scale=200:-2 $T/$n.png & i=$((i+1)); [ $((i%6)) = 0 ] && wait -n; done; wait
ffmpeg -v error -y -i $T/%02d.png -vf tile=10x4:padding=3 -frames:v 1 -q:v 3 $O; echo "sheet $O"

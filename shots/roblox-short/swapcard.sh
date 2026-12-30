#!/bin/bash
# Puts a new end card on a finished film; only the last seconds are encoded again: swapcard.sh <export.mp4> <card.mp4> <crf> <maxrate> <bufsize> <work dir> -> <work dir>/out.mp4
set -e; F=$1; C=$2; W=$6; N(){ ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $1 | tr -d ,; }
n=$(N $F); k=$((n-$(N $C)))
q=$(ffprobe -v error -select_streams v -show_entries packet=pts_time,flags -of csv=p=0 $F | grep K | python3 -c "import sys; print(max(f for f in (round(float(l.split(',')[0])*30) for l in sys.stdin) if f<=$k))"); echo "card from frame $k, new video from frame $q"
ffmpeg -v error -y -i $F -map 0:v -c copy -frames:v $q $W/a.mp4
FX="[1:v]vignette=PI/10,noise=alls=2:allf=t,setsar=1"; [ $k -gt $q ] && FX="[0:v]trim=end_frame=$((k-q)),setpts=PTS-STARTPTS,setsar=1[a];$FX[b];[a][b]concat=n=2:v=1:a=0"
ffmpeg -v error -y -ss $(python3 -c "print(max(0,$q/30-.01))") -i $F -i $C -filter_complex "$FX[v]" -map '[v]' -r 30 -c:v libx264 -crf $3 -preset medium -maxrate $4 -bufsize $5 -threads 6 -pix_fmt yuv420p -video_track_timescale 15360 $W/b.mp4
X(){ ffprobe -v error -select_streams v -show_data -show_entries stream=extradata -of default=nw=1 $1 | md5sum; }; [ "$(X $W/a.mp4)" = "$(X $W/b.mp4)" ] && echo "same settings" || echo "settings differ: kept inside the stream"
for i in a b; do ffmpeg -v error -y -i $W/$i.mp4 -c copy -bsf:v h264_mp4toannexb -f nut $W/$i.nut; rm $W/$i.mp4; done
printf "file '$W/a.nut'\nduration $(python3 -c "print(f'{$q/30:.6f}')")\nfile '$W/b.nut'\n" > $W/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $W/l.txt -i $F -map 0:v -map 1:a -c copy -video_track_timescale 15360 -movflags +faststart $W/out.mp4; rm $W/a.nut $W/b.nut
echo "frames $(N $W/out.mp4) want $n"

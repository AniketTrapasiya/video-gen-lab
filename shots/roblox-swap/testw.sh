#!/bin/bash
# testw.sh "1A,1B" at name : wide (16:9) test stills joined into one sheet
cd "$(dirname "$0")"; B=$HOME/apps/blender-4.5.5-linux-x64/blender; S=/tmp/claude-1000/s/169915493561/scratchpad; rm -rf $S/wt; mkdir -p $S/wt
BWIDE=1 BW=270 BSAMPLES=8 nice $B -b --factory-startup -P swap.py -- --shots $1 --at $2 --out $S/wt > $S/wt.log 2>&1
grep -A8 "Error\|Traceback" $S/wt.log | head -30; n=0; for i in ${1//,/ }; do for f in $S/wt/$i/*.png; do ffmpeg -nostdin -v error -y -i $f -vf "scale=320:180,drawtext=text=$i:fontcolor=yellow:borderw=2:fontsize=20:x=6:y=6" $S/wt/c$(printf %03d $n).png; n=$((n+1)); done; done
r=$(( (n+5)/6 )); ffmpeg -nostdin -v error -y -i $S/wt/c%03d.png -vf tile=6x$r -frames:v 1 $S/$3.jpg; grep -o "avg [0-9.]*s" $S/wt.log | tail -1

#!/bin/bash
# test.sh "1A,1B" at name : small test stills joined into one sheet
cd "$(dirname "$0")"; B=$HOME/apps/blender-4.5.5-linux-x64/blender; S=/tmp/claude-1000/s/169915493561/scratchpad; rm -rf $S/ut; mkdir -p $S/ut
BW=360 BSAMPLES=8 nice $B -b --factory-startup -P swap.py -- --shots $1 --at $2 --out $S/ut > $S/ut.log 2>&1
grep -A8 "Error\|Traceback" $S/ut.log | head -30; n=0; for i in ${1//,/ }; do for f in $S/ut/$i/*.png; do ffmpeg -v error -y -i $f -vf "scale=216:384,drawtext=text=$i:fontcolor=black:fontsize=22:x=6:y=6" $S/ut/c$(printf %03d $n).png; n=$((n+1)); done; done
r=$(( (n+7)/8 )); ffmpeg -v error -y -i $S/ut/c%03d.png -vf tile=8x$r -frames:v 1 $S/$3.jpg; grep -o "avg [0-9.]*s" $S/ut.log | tail -1

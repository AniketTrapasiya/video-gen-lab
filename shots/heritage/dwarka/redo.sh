#!/bin/bash
# redo.sh <ep> <pic,pic> <out.jpg>: redraws pictures on Windows, rebuilds the video, checks it, makes sheets (<out>-p.jpg pictures)
cd "$(dirname "$0")"; python3 draw_win.py $1:$2 >> draw_win.log 2>&1
V=$(python3 -c "
import re;t=open('build_d.py').read();i=t.index('OUT =');exec(t[i:t.index(chr(10),i)]);print(OUT['$1'])")
rm -f work/$1/$(ls work/$1 | grep -E '^[0-9]+\.mp4' | sort -n | tail -1)   # the end card is not refreshed by file time
nice python3 build_d.py $1 > build-$1.log 2>&1; tail -1 build-$1.log; python3 poster_d.py $1; python3 sheet.py $1 ${3%.jpg}-p.jpg; ./check_v.sh ../../../exports/$V $3

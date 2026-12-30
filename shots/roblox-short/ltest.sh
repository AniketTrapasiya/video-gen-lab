#!/bin/bash
# Test pictures on this laptop (two Blenders side by side): ./ltest.sh <folder> <main.py> "shots,half" "other,half" 0.1/0.6 <name>
cd "$(dirname "$0")"; O=/tmp/claude-1000/s/527014596105/scratchpad/$6; rm -rf $O; mkdir -p $O; export BW=${BW:-360} BSAMPLES=${SM:-8}
for s in "$3" "$4"; do [ -n "$s" ] && nice ~/apps/blender-4.5.5-linux-x64/blender -b --factory-startup -P ../$1/$2 -- --shots $s --at $5 --out $O 2>&1 | grep -E 'ALL DONE|rror|line ' | sort | uniq -c & done; wait; python3 sheet.py $O $O.jpg ${COL:-8}

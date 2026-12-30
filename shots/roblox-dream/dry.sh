#!/bin/bash
# Runs shots without rendering, to catch mistakes: ./dry.sh 3A,3B
cd "$(dirname "$0")"; timeout 170 ~/apps/blender-4.5.5-linux-x64/blender -b --factory-startup -P film.py -- --shots $1 --test 4 --dry --out /tmp/claude-1000/s/527014596105/scratchpad/dry 2>&1 | grep -E 'FAIL|Error|error|ALL DONE|line ' | sort | uniq -c | head -40

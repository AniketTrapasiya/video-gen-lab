#!/bin/bash
# Renders Scene 1 on this laptop from the last frame backward in blocks of 20, until told to stop (touch STOP).
cd "$(dirname "$0")"; rm -f STOP
for ((b=400; b>=0; b-=20)); do [ -e STOP ] && break
  BW=1920 BSAMPLES=32 nice -n 12 ~/apps/blender-4.5.5-linux-x64/blender -b --factory-startup -P film_scene01.py -- --frames $b-$((b+19)) 2>&1 | grep -E 'FRAME|DONE|rror:'
done; echo STOPPED

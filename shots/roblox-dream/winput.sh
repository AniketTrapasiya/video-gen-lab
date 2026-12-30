#!/bin/bash
# Copies files from this folder to the Windows laptop: ./winput.sh film_scene01.py scene01.anim.json
cd "$(dirname "$0")"; scp -q -i ~/.ssh/gpu1650_ed25519 -o BatchMode=yes -o LogLevel=ERROR "$@" 18002@192.168.137.1:C:/videolab/project/shots/roblox-dream/

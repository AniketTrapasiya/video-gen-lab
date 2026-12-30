#!/bin/bash
# Test pictures on the Windows GPU: ./wintest.sh film_scene01.py 15,75,120 OUTDIR
cd "$(dirname "$0")"; mkdir -p "$3"; rm -f "$3"/*.png
timeout 110 ../../tools/studio-ps.sh <<PS
Set-Location C:\\videolab\\project\\shots\\roblox-dream
Remove-Item test-v -Recurse -Force -ErrorAction SilentlyContinue
\$env:BW='1080'; \$env:BSAMPLES='32'
& C:\\videolab\\blender\\blender.exe -b --factory-startup -P $1 -- --frames $2 --out test-v 2>&1 | Select-String 'FRAME|DONE|Error|line' | Group-Object { \$_.Line -replace '\\(.*','' } | % { "\$(\$_.Count) \$(\$_.Name)" }
PS
scp -q -i ~/.ssh/gpu1650_ed25519 "18002@192.168.137.1:C:/videolab/project/shots/roblox-dream/test-v/*.png" "$3"/

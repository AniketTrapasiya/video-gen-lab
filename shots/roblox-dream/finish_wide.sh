#!/bin/bash
# Joins the 1920x1080 film on Windows (its clips stay there) and copies only the finished film here: ./finish_wide.sh [seconds, for a short check]
cd "$(dirname "$0")"; K="-i $HOME/.ssh/gpu1650_ed25519 -o BatchMode=yes -o LogLevel=ERROR"; D=C:/videolab/project/shots/roblox-dream; OUT=../../exports/last-human-full-horizontal.mp4; [ -z "$1" ] && [ -e $OUT ] && { echo "export exists"; exit 1; }
sed -E 's/^PlayResX.*/PlayResX: 1920/; s/^PlayResY.*/PlayResY: 1080/; s/^Style: C,Lato Black,104,/Style: C,Lato Black,70,/; s/,1,7,3,2,100,140,500$/,1,5,2,2,200,200,64/; s/pos\(540,[0-9]+\)/pos(960,60)/' cap_full.ass > cap_wide.ass
python3 - <<'E'
import json; T = [('S01', 420), ('S02', 585)] + [(e['id'], e['n']) for e in json.load(open('timeline.json'))]; open('list_wide.txt', 'w').write(''.join(f"file 'clips-w/{i}.mp4'\n" for i, _ in T)); open('need_wide.txt', 'w').write(''.join(f'{i}:{n}\n' for i, n in T))
E
../../tools/studio-ps.sh <<'PS'
New-Item -ItemType Directory -Force C:\videolab\project\shots\roblox-dream\fonts-w | Out-Null
PS
scp -q $K cap_wide.ass list_wide.txt need_wide.txt snd/full.wav 18002@192.168.137.1:$D/; scp -q $K ../bstory/fonts/*.ttf 18002@192.168.137.1:$D/fonts-w/
../../tools/studio-ps.sh <<PS
Set-Location C:\\videolab\\project\\shots\\roblox-dream; \$ff = 'C:\\Users\\18002\\AppData\\Local\\Microsoft\\WinGet\\Links\\ffmpeg.exe'; \$fp = \$ff -replace 'ffmpeg.exe', 'ffprobe.exe'; \$bad = @(); \$tot = 0
foreach (\$r in Get-Content need_wide.txt) { \$i, \$n = \$r -split ':'; \$tot += [int]\$n; \$c = if (Test-Path "clips-w\\\$i.mp4") { (& \$fp -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "clips-w\\\$i.mp4").Trim(',') } else { 0 }; if ([int]\$c -ne [int]\$n) { \$bad += "\$i \$c/\$n" } }
if (\$bad -and '$1' -eq '') { "NOT READY: \$(\$bad.Count) shots: \$(\$bad | select -First 8)"; exit }
\$t = if ('$1') { '$1' } else { (\$tot / 30).ToString('0.0000', [cultureinfo]::InvariantCulture) }
& \$ff -v error -y -f concat -safe 0 -i list_wide.txt -i full.wav -vf "vignette=PI/10,noise=alls=2:allf=t,ass=cap_wide.ass:fontsdir=fonts-w,fade=t=in:st=14:d=0.15:color=white:enable='between(t,14,14.2)'" -c:v libx264 -crf 18 -preset medium -maxrate 14M -bufsize 28M -threads 6 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -t \$t wide.mp4; "\$t s"; (Get-Item wide.mp4).Length / 1MB
PS
[ -n "$1" ] && OUT=/tmp/claude-1000/s/527014596105/scratchpad/wide_check.mp4; scp -q $K 18002@192.168.137.1:$D/wide.mp4 $OUT.part && mv $OUT.part $OUT && ls -la $OUT

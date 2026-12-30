#!/bin/bash
# Test pictures of one of the short films on the Windows GPU: ./test.sh <film folder> <main.py> <shots> 0.1/0.5/0.9 <name>
# Pauses the widescreen queue first (KEEP=1 leaves it paused).
cd "$(dirname "$0")"; F=$1; S=/tmp/claude-1000/s/527014596105/scratchpad; K="-i $HOME/.ssh/gpu1650_ed25519 -o BatchMode=yes -o LogLevel=ERROR"; R=C:/videolab/project/shots; N=$5
../roblox-dream/hold.sh on; rm -rf "$S/$N"; mkdir -p "$S/$N"; ssh $K 18002@192.168.137.1 "if not exist C:\\videolab\\project\\shots\\$F mkdir C:\\videolab\\project\\shots\\$F"
scp -q $K ../$F/*.py ../$F/timeline.json 18002@192.168.137.1:$R/$F/; scp -q $K ../roblox-dream/{cast,rb,part_1,part_2,film}.py 18002@192.168.137.1:$R/roblox-dream/
../../tools/studio-ps.sh <<PS
Set-Location C:\\videolab\\project\\shots\\$F
\$env:BW='${BW:-432}'; \$env:BSAMPLES='${SM:-10}'
& C:\\videolab\\blender\\blender.exe -b --factory-startup -P $2 -- --shots '$3' --at '$4' --out t_$N 2>&1 | Select-String 'ALL DONE|Error|FAIL|line ' | Group-Object { \$_.Line -replace '\\(avg.*','' } | % { "\$(\$_.Count) \$(\$_.Name)" }
tar -cf t_$N.tar t_$N; Remove-Item t_$N -Recurse -Force
PS
scp -q $K 18002@192.168.137.1:$R/$F/t_$N.tar "$S/"; tar -xf "$S/t_$N.tar" -C "$S/$N" --strip-components=1; rm "$S/t_$N.tar"; [ -n "$KEEP" ] || ../roblox-dream/hold.sh off
python3 - "$S/$N" "$S/$N.jpg" ${COL:-8} <<'P'
import sys,glob
from PIL import Image,ImageDraw
d,o,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); key=lambda f:(int(''.join(c for c in f.split('/')[-2] if c.isdigit())),f)
fs=sorted(glob.glob(d+'/*/*.png'),key=key); w=1900//n-4; h=w*16//9; S=Image.new('RGB',(n*(w+4),((len(fs)+n-1)//n)*(h+4)))
for i,f in enumerate(fs):
    m=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(m).text((4,4),f.split('/')[-2]+' '+f[-8:-4],fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0)); S.paste(m,((i%n)*(w+4),(i//n)*(h+4)))
S.save(o,quality=90); print(len(fs))
P

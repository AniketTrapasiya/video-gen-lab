#!/bin/bash
# Test pictures on the Windows GPU: ./wtest.sh 3A,3B 0.3/0.8 name  -> scratchpad/name/<shot>/*.png and name.jpg
cd "$(dirname "$0")"; S=/tmp/claude-1000/s/527014596105/scratchpad; K="-i $HOME/.ssh/gpu1650_ed25519 -o BatchMode=yes -o LogLevel=ERROR"; D=C:/videolab/project/shots/roblox-dream; N=$3
rm -rf "$S/$N"; mkdir -p "$S/$N"
scp -q $K cast.py film.py rb.py part_*.py timeline.json 18002@192.168.137.1:$D/
../../tools/studio-ps.sh <<PS
Set-Location C:\\videolab\\project\\shots\\roblox-dream
Remove-Item t_$N -Recurse -Force -ErrorAction SilentlyContinue
\$env:BW='${BW:-432}'; \$env:BSAMPLES='${SM:-10}'
& C:\\videolab\\blender\\blender.exe -b --factory-startup -P film.py -- --shots '$1' --at '$2' --out t_$N 2>&1 | Select-String 'ALL DONE|Error|FAIL|line ' | Group-Object { \$_.Line -replace '\\(.*','' } | % { "\$(\$_.Count) \$(\$_.Name)" }
tar -cf t_$N.tar t_$N; Remove-Item t_$N -Recurse -Force
PS
scp -q $K 18002@192.168.137.1:$D/t_$N.tar "$S/"; tar -xf "$S/t_$N.tar" -C "$S/$N" --strip-components=1; rm "$S/t_$N.tar"
python3 - "$S/$N" "$S/$N.jpg" ${COL:-8} <<'P'
import sys,glob,os
from PIL import Image,ImageDraw
d,o,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); key=lambda f:(int(''.join(c for c in f.split('/')[-2] if c.isdigit())),f)
fs=sorted(glob.glob(d+'/*/*.png'),key=key); w=1900//n-4; h=w*16//9; S=Image.new('RGB',(n*(w+4),((len(fs)+n-1)//n)*(h+4)))
for i,f in enumerate(fs):
    m=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(m).text((4,4),f.split('/')[-2]+' '+f[-8:-4],fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0)); S.paste(m,((i%n)*(w+4),(i//n)*(h+4)))
S.save(o,quality=90); print(len(fs))
P

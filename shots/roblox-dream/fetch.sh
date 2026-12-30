#!/bin/bash
# Shows render progress and copies finished shots here: ./fetch.sh
cd "$(dirname "$0")"; K="-i $HOME/.ssh/gpu1650_ed25519 -o BatchMode=yes -o LogLevel=ERROR"; D=C:/videolab/project/shots/roblox-dream; mkdir -p clips
../../tools/studio-ps.sh <<'PS' > clips/state.txt
cd C:\videolab\project\shots\roblox-dream; Get-Content queue.log -Tail 4; Get-Content film.log -Tail 1; (Get-ChildItem clips -Filter *.mp4 | ? { $_.Name -match '^[0-9]' }).Name
PS
for f in $(grep -E '^[0-9]+[A-G]\.mp4$' clips/state.txt); do [ -f clips/$f ] || { scp -q $K 18002@192.168.137.1:$D/clips/$f clips/part_$f && mv clips/part_$f clips/$f; }; done
grep -vE '^[0-9]+[A-G]\.mp4$' clips/state.txt; echo "$(ls clips/*.mp4 2>/dev/null | wc -l) of 91 shots here"

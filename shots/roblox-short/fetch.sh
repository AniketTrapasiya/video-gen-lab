#!/bin/bash
# Copies finished shots of a short film here: ./fetch.sh <folder>
cd "$(dirname "$0")/../$1"; K="-i $HOME/.ssh/gpu1650_ed25519 -o BatchMode=yes -o LogLevel=ERROR"; D=C:/videolab/project/shots/$1; mkdir -p clips
../../tools/studio-ps.sh > clips/state.txt <<PS
Set-Location C:\\videolab\\project\\shots\\$1; Get-Content queue.log -Tail 3; Get-Content film.log -Tail 1; (Get-ChildItem clips -Filter *.mp4 | ? { \$_.Name -match '^[0-9]' }).Name
PS
for f in $(grep -E '^[0-9]+[A-Z]\.mp4$' clips/state.txt); do [ -f clips/$f ] || { scp -q $K 18002@192.168.137.1:$D/clips/$f clips/part_$f && mv clips/part_$f clips/$f; }; done
grep -vE '^[0-9]+[A-Z]\.mp4$' clips/state.txt; echo "$(ls clips/[0-9]*.mp4 2>/dev/null | wc -l) shots here"

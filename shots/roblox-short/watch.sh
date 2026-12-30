#!/bin/bash
# Waits until all shots of a short film are here (or something is wrong): ./watch.sh <folder> <count>.  Waiting for another program's GPU job is normal, not a fault.
cd "$(dirname "$0")"; last=; same=0
while :; do o=$(timeout 250 ./fetch.sh $1 2>&1); n=$(ls ../$1/clips/[0-9]*.mp4 2>/dev/null | wc -l); [ $n -ge $2 ] && { echo "READY $n"; break; }
echo "$o" | grep -qE 'try ([6-9]|[1-9][0-9])|BADCLIP' && { echo PROBLEM; break; }; s=$(echo "$o" | grep FRAME)
if [ "$s" = "$last" ]; then b=$(timeout 60 ../../tools/studio-ps.sh <<<'if (Get-Process sd-cli -ErrorAction SilentlyContinue) { "OTHERJOB" }' 2>&1); [[ $b == *OTHERJOB* ]] && same=0 || same=$((same+1)); else same=0; fi; last=$s
[ $same -ge 12 ] && { echo STUCK; break; }; [ $(df --output=avail /home | tail -1) -lt 600000 ] && { echo "DISK LOW"; break; }; sleep 120; done; echo "$o"; df -h /home | tail -1

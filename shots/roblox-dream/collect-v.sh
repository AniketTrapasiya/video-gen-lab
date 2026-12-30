#!/bin/bash
# Fetches frames made by the Windows GPU until a scene is whole, then builds the film: ./collect-v.sh scene01 420 frames-v finish.py
cd "$(dirname "$0")"; SC=$1; N=$2; F=$3; KEY=(-i "$HOME/.ssh/gpu1650_ed25519" -o BatchMode=yes -o LogLevel=ERROR -o ConnectTimeout=10); HOST=18002@192.168.137.1; W=C:/videolab/project/shots/roblox-dream
mkdir -p $F; bad=0
while :; do
  log=$(timeout 30 ssh "${KEY[@]}" $HOST "type ${W//\//\\}\\render-$SC.log" 2>/dev/null | tr -d '\r')
  if grep -aq '^END' <<<"$log"; then
    timeout 900 scp -q "${KEY[@]}" "$HOST:$W/$F/*.png" $F/; n=$(ls $F/*.png | wc -l)
    [ "$n" -ge "$N" ] && break; echo "render ended with $n of $N frames"; tail -8 <<<"$log"; exit 1
  fi
  sleep 40
done
cd ../..; PYTHONPATH=voicegen/deps:.pydeps python3 shots/roblox-dream/$4 2>&1 | tail -3

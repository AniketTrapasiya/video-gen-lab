#!/bin/bash
# Waits for all 420 frames (fetching any that the Windows GPU makes), then stops both renders and assembles the film.
cd "$(dirname "$0")/../.."; D=shots/roblox-dream; KEY=(-i "$HOME/.ssh/gpu1650_ed25519" -o BatchMode=yes -o LogLevel=ERROR -o ConnectTimeout=10); HOST=18002@192.168.137.1
W=C:/videolab/project/shots/roblox-dream
while [ "$(ls $D/frames/*.png | wc -l)" -lt 420 ]; do
  if timeout 20 ssh "${KEY[@]}" $HOST "type ${W//\//\\}\\render.log" 2>/dev/null | grep -aq START; then
    mkdir -p $D/win; timeout 300 scp -q "${KEY[@]}" "$HOST:$W/frames/*.png" $D/win/ 2>/dev/null
    for f in $D/win/*.png; do b=$(basename "$f"); [ -e "$D/frames/$b" ] || { python3 -c "from PIL import Image;Image.open('$f').load()" 2>/dev/null && cp "$f" "$D/frames/$b"; }; done
  fi
  pgrep -f roblox-dream/render_local.sh >/dev/null || pgrep -f render_local.sh >/dev/null || { [ "$(ls $D/frames/*.png | wc -l)" -ge 420 ] || { echo "local render stopped early"; tail -5 $D/render_local.log; exit 1; }; }
  sleep 45
done
touch $D/STOP; sleep 12
echo "powershell job on Windows: stop only ours"; tools/studio-ps.sh <<'PS'
Get-CimInstance Win32_Process | ? { ($_.Name -eq 'powershell.exe' -and $_.CommandLine -match 'roblox-dream\\waitgpu') -or ($_.Name -eq 'blender.exe' -and $_.CommandLine -match 'film_scene01') } | % { "stop $($_.ProcessId)"; Stop-Process -Id $_.ProcessId -Force }
PS
PYTHONPATH=voicegen/deps:.pydeps python3 $D/finish.py 2>&1 | tail -1

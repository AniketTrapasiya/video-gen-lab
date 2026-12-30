#!/bin/bash
# Pauses or resumes the widescreen queue: ./hold.sh on | off     (stops only the blender that this queue started; its finished frames are kept)
cd "$(dirname "$0")"
if [ "$1" = on ]; then ../../tools/studio-ps.sh <<'PS'
Set-Location C:\videolab\project\shots\roblox-dream; New-Item HOLD -ItemType File -Force | Out-Null
Get-CimInstance Win32_Process -Filter "Name='blender.exe'" | ? { $_.CommandLine -match 'film-w' } | % { Stop-Process -Id $_.ProcessId -Force; "paused $($_.ProcessId)" }
PS
else ../../tools/studio-ps.sh <<'PS'
Remove-Item C:\videolab\project\shots\roblox-dream\HOLD -ErrorAction SilentlyContinue; Get-Content C:\videolab\project\shots\roblox-dream\queue-w.log -Tail 2
PS
fi

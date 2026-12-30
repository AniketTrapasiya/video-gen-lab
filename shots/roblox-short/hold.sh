#!/bin/bash
# Pauses or resumes the short-film queue: ./hold.sh on | off   (stops only the blender this queue started; finished frames are kept)
cd "$(dirname "$0")"
if [ "$1" = on ]; then ../../tools/studio-ps.sh <<'PS'
Set-Location C:\videolab\project\shots\roblox-dream; New-Item HOLDS -ItemType File -Force | Out-Null
Get-CimInstance Win32_Process -Filter "Name='blender.exe'" | ? { $_.CommandLine -match '--out film$|--out film ' -and $_.CommandLine -notmatch 'film-w' } | % { Stop-Process -Id $_.ProcessId -Force; "paused $($_.ProcessId)" }
PS
else ../../tools/studio-ps.sh <<'PS'
Remove-Item C:\videolab\project\shots\roblox-dream\HOLDS -ErrorAction SilentlyContinue
PS
fi

#!/bin/bash
# Adds a short film to the Windows render chain (and starts the chain if it is not running): ./start.sh <folder> <main.py>
cd "$(dirname "$0")"; K="-i $HOME/.ssh/gpu1650_ed25519 -o BatchMode=yes -o LogLevel=ERROR"; R=C:/videolab/project/shots
../../tools/studio-ps.sh <<PS
New-Item -ItemType Directory -Force C:\\videolab\\project\\shots\\$1, C:\\videolab\\project\\shots\\roblox-short | Out-Null
PS
scp -q $K ../$1/*.py ../$1/timeline.json 18002@192.168.137.1:$R/$1/ && scp -q $K winqueue-s.ps1 winchain.ps1 18002@192.168.137.1:$R/roblox-short/
../../tools/studio-ps.sh <<PS
Set-Location C:\\videolab\\project\\shots\\roblox-short; if (-not (Test-Path films.txt)) { New-Item films.txt -ItemType File | Out-Null }; if (-not (Select-String -Path films.txt -Pattern '^$1 ' -Quiet -ErrorAction SilentlyContinue)) { '$1 $2' | Out-File films.txt -Append -Encoding ascii }
Get-Content films.txt
if (-not (Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | ? { \$_.CommandLine -match 'winchain.ps1' })) { \$r = Invoke-CimMethod Win32_Process Create -Arguments @{ CommandLine = 'powershell -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File C:\\videolab\\project\\shots\\roblox-short\\winchain.ps1' }; "chain pid \$(\$r.ProcessId)" }
PS

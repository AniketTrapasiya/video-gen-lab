# Wide (1920x1080) GPU render of roblox-swap shots given on the command line, one Blender run per shot; waits while another GPU job runs.
param([string]$ids)
$d = 'C:\videolab\project\shots\roblox-swap'; Set-Location $d; $L = "$d\queue.log"; $ff = 'C:\Users\18002\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe'
function Say($m) { "$(Get-Date -Format 'MM-dd HH:mm:ss') $m" | Out-File $L -Append -Encoding ascii }
New-Item -ItemType Directory -Force clips, film | Out-Null; $env:BWIDE = '1'; $env:BW = '1080'; $env:BSAMPLES = '16'; Say "QUEUE pid $PID $ids"
$N = @{}; (Get-Content timeline.json -Raw | ConvertFrom-Json) | % { $N[$_.id] = [int]$_.n }
foreach ($id in ($ids -split ',')) {
  if (Test-Path "clips\$id.mp4") { continue }
  for ($try = 1; $try -le 3; $try++) {
    while (Get-Process blender, sd-cli -ErrorAction SilentlyContinue) { Start-Sleep 5 }
    Say "RENDER $id try $try"
    & C:\videolab\blender\blender.exe -b --factory-startup -P swap.py -- --shots $id --out film 2>&1 | Select-String 'avg|Error|line ' | % { $_.Line | Out-File "$d\film.log" -Append -Encoding ascii }
    $have = @(Get-ChildItem "film\$id" -Filter *.png -ErrorAction SilentlyContinue).Count
    if ($have -ne $N[$id]) { Say "SHORT $id $have of $($N[$id])"; continue }
    & $ff -v error -y -framerate 30 -i "film\$id\%04d.png" -c:v libx264 -crf 14 -profile:v high -pix_fmt yuv420p -video_track_timescale 15360 "clips\tmp_$id.mp4" 2>&1 | Out-Null
    Move-Item "clips\tmp_$id.mp4" "clips\$id.mp4" -Force; Remove-Item "film\$id" -Recurse -Force; Say "CLIP $id"; break
  }
}
Say 'QUEUE END'

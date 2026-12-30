# Renders one short film shot by shot, packs each finished shot into clips\<shot>.mp4, then removes only that shot's own frames. A file HOLDS in roblox-dream pauses it.
param([string]$film = 'roblox-stars', [string]$main = 'stars.py')
$dream = 'C:\videolab\project\shots\roblox-dream'; $d = "C:\videolab\project\shots\$film"; Set-Location $d; $L = "$d\queue.log"; $ff = 'C:\Users\18002\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe'
function Say($m) { "$(Get-Date -Format 'MM-dd HH:mm:ss') $m" | Out-File $L -Append -Encoding ascii }
New-Item -ItemType Directory -Force clips, film | Out-Null; $env:BW = '1080'; $env:BSAMPLES = '32'; Say "QUEUE pid $PID"
foreach ($row in ((Get-Content timeline.json -Raw | ConvertFrom-Json) | % { "$($_.id):$($_.n)" })) {
  $todo = @($row.Trim() -split ',' | Where-Object { $_ } | Where-Object { -not (Test-Path "clips\$(($_ -split ':')[0]).mp4") }); if (-not $todo) { continue }
  $free = 0
  while ($free -lt 12) {
    $busy = Get-CimInstance Win32_Process | Where-Object { $_.Name -match '^(sd-cli|blender|realesrgan|rife)' -or ($_.Name -match '^(python|powershell)' -and $_.CommandLine -match 'draw_pics|run_wan|gauri|waitrun') }
    if ($busy) { $free = 0 } else { $free++ }; Start-Sleep 5 }
  $ids = ($todo | ForEach-Object { ($_ -split ':')[0] }) -join ','
  for ($try = 1; $try -le 60 -and $todo; $try++) {
    while ((Test-Path "$dream\HOLDS") -or (Get-Process blender, sd-cli -ErrorAction SilentlyContinue)) { Start-Sleep 4 }     # HOLD pauses the queue; finished frames are kept
    Say "RENDER $ids try $try"
    $ar = @('--shots', $ids, '--out', 'film')
    & C:\videolab\blender\blender.exe -b --factory-startup -P $main -- @ar 2>&1 | Select-String 'FRAME|DONE|Error|line ' | ForEach-Object { $_.Line | Out-File "$d\film.log" -Append -Encoding ascii }
    $left = @()
    foreach ($s in $todo) {
      $id, $n = $s -split ':'; $have = @(Get-ChildItem "film\$id" -Filter *.png -ErrorAction SilentlyContinue).Count
      if ($have -ne [int]$n) { Say "SHORT $id $have of $n"; $left += $s; continue }
      & $ff -v error -y -framerate 30 -i "film\$id\%04d.png" -c:v libx264 -crf 13 -preset medium -pix_fmt yuv420p -threads 4 "clips\tmp_$id.mp4" 2>&1 | Out-Null
      $c = & ($ff -replace 'ffmpeg.exe', 'ffprobe.exe') -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "clips\tmp_$id.mp4"
      if ([int]"$c".Trim(',') -eq [int]$n) { Move-Item "clips\tmp_$id.mp4" "clips\$id.mp4" -Force; Remove-Item "film\$id" -Recurse -Force; Say "CLIP $id $n" } else { Say "BADCLIP $id $c"; $left += $s }
    }
    $todo = $left; $ids = ($todo | ForEach-Object { ($_ -split ':')[0] }) -join ','
  }
}
Say 'QUEUE END'

# Waits until the GPU has been free of picture, video and Blender jobs for a full minute, then renders Scene 1 (finished frames are skipped).
$d = 'C:\videolab\project\shots\roblox-dream'; $L = "$d\render.log"; "WAIT $(Get-Date)" | Out-File $L -Encoding ascii
$free = 0
while ($free -lt 6) {
  $busy = Get-CimInstance Win32_Process | Where-Object { $_.Name -match '^(sd-cli|blender|realesrgan|rife)' -or ($_.Name -match '^(python|powershell)' -and $_.CommandLine -match 'draw_pics|run_wan|gauri|waitrun') }
  if ($busy) { $free = 0 } else { $free++ }; Start-Sleep 10 }
"START $(Get-Date)" | Out-File $L -Append -Encoding ascii
$env:BW = '1920'; $env:BSAMPLES = '32'; Set-Location $d
& C:\videolab\blender\blender.exe -b --factory-startup -P film_scene01.py -- --frames 0-419 *>> $L
"END $(Get-Date)" | Out-File $L -Append -Encoding ascii

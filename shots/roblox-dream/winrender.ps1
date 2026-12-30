# Renders one scene once the GPU has been free of other jobs for a full minute (finished frames are skipped).
param([string]$scene = 'scene01', [string]$frames = '0-419', [string]$out = 'frames-v', [string]$after = '')
$d = 'C:\videolab\project\shots\roblox-dream'; $L = "$d\render-$scene.log"; "WAIT $(Get-Date)" | Out-File $L -Encoding ascii
while ($after -and -not (Select-String -Path "$d\render-$after.log" -Pattern '^END' -Quiet)) { Start-Sleep 20 }     # the scene before this one goes first
$free = 0
while ($free -lt 6) {
  $busy = Get-CimInstance Win32_Process | Where-Object { $_.Name -match '^(sd-cli|blender|realesrgan|rife)' -or ($_.Name -match '^(python|powershell)' -and $_.CommandLine -match 'draw_pics|run_wan|gauri|waitrun') }
  if ($busy) { $free = 0 } else { $free++ }; Start-Sleep 10 }
"START $(Get-Date)" | Out-File $L -Append -Encoding ascii
$env:BW = '1080'; $env:BSAMPLES = '32'; Set-Location $d
& C:\videolab\blender\blender.exe -b --factory-startup -P "film_$scene.py" -- --frames $frames --out $out 2>&1 | Select-String 'FRAME|DONE|Error|line' | ForEach-Object { $_.Line | Out-File $L -Append -Encoding ascii }
"END $(Get-Date)" | Out-File $L -Append -Encoding ascii

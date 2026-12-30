# Renders the films listed in films.txt ("folder main.py" per line) one after another; lines can be added while it runs.
Set-Location $PSScriptRoot; $done = @()
while ($true) {
  $next = Get-Content films.txt | % { $_.Trim() } | ? { $_ -and $done -notcontains $_ } | select -First 1
  if (-not $next) { Start-Sleep 20; continue }
  $f, $m = $next -split ' '; "$(Get-Date -Format 'MM-dd HH:mm:ss') START $f" | Out-File chain.log -Append -Encoding ascii
  & powershell -NoProfile -ExecutionPolicy Bypass -File "$PSScriptRoot\winqueue-s.ps1" -film $f -main $m; $done += $next
  "$(Get-Date -Format 'MM-dd HH:mm:ss') END $f" | Out-File chain.log -Append -Encoding ascii
}

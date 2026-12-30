#!/bin/bash
# Runs a PowerShell script (read from stdin) on the Windows studio laptop: tools/studio-ps.sh <<'PS' ... PS
set -euo pipefail
KEY=(-i "$HOME/.ssh/gpu1650_ed25519" -o BatchMode=yes -o LogLevel=ERROR -o ConnectTimeout=10)
HOST=18002@192.168.137.1
tmp=$(mktemp --suffix=.ps1); cat > "$tmp"
name="run-$$.ps1"
scp -q "${KEY[@]}" "$tmp" "$HOST:C:/videolab/$name"; rm -f "$tmp"
ssh "${KEY[@]}" "$HOST" "powershell -NoProfile -ExecutionPolicy Bypass -File C:\\videolab\\$name & del C:\\videolab\\$name" | tr -d '\r'

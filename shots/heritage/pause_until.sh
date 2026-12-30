#!/bin/bash
# pause_until.sh HH:MM : freeze my Pavan Khind drawing (nothing is lost) and continue it at that time today
cd "$(dirname "$0")"; P=$(pgrep -f '^python3 draw_p.py'); K="$P $(pgrep -P $P) "; for k in $(pgrep -P $P); do K="$K $(pgrep -P $k)"; done
kill -STOP $K; echo "PAUSED $K until $1, $(date)" >> queue.log
S=$(( $(date -d "today $1" +%s) - $(date +%s) )); [ $S -gt 0 ] && sleep $S
kill -CONT $K; echo "RESUMED $(date)" >> queue.log

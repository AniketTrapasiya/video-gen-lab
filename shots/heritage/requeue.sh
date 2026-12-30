#!/bin/bash
# requeue.sh <my queue pid> <my draw_p pid>: after the picture being drawn now, restart my queue so it uses the new safe_draw.py settings
cd "$(dirname "$0")"; N=$(grep -c ' ok$' pavankhind/draw.log)
while [ "$(grep -c ' ok$' pavankhind/draw.log)" = "$N" ] && kill -0 $2 2>/dev/null; do sleep 2; done
setsid nohup ./queue.sh >/dev/null 2>&1 &
sleep 1; K=$(pgrep -P $2); kill $1 $2 $K $(for k in $K; do pgrep -P $k; done) 2>/dev/null
echo "REQUEUED $(date)" >> queue.log

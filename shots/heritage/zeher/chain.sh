#!/bin/bash
cd $HOME/video-gen-lab/shots/heritage/zeher
while pgrep -f "bash story.sh tobacco" >/dev/null; do sleep 30; done

for n in oxy formula sugar; do bash story.sh $n; done
echo CHAIN DONE

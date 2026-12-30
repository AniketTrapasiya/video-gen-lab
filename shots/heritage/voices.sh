#!/bin/bash
cd $HOME/video-gen-lab; export PYTHONPATH=voicegen/deps:.pydeps
H=shots/heritage
python3 $H/kuyili/voice_q.py q2 >> $H/kuyili/voice.log 2>&1
python3 $H/pavankhind/voice_p.py p1 >> $H/pavankhind/voice.log 2>&1
python3 $H/pavankhind/voice_p.py p2 >> $H/pavankhind/voice.log 2>&1
echo VOICES DONE $(date) >> $H/queue.log

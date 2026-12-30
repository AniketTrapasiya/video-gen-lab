#!/bin/bash
# bash slow130.sh: 26 Dec user: every upcoming English video at ~130 s (was ~90 s, too fast). New exports get -130 suffix; 90 s exports untouched.
R=$HOME/video-gen-lab; export TARGET=130 ZSUF=-130
while pgrep -f "bash kp130.sh" >/dev/null; do sleep 30; done   # Hindi KP first (26 Dec)
Z="formula sugar bulbs scroll centralia recycling lovecanal rabbits tobacco"
H="b1_en b2_en k1_en k2_en d3_en d1_en abbakka_en lepakshi1_en lachit_en d4_en lepakshi2_en adalaj_en d2_en d5_en d6_en d7_en d8_en jhalkari_en kailasa_en matangini_en hampi_en tirot_en gaidinliu_en q1_en q2_en p1_en p2_en"
# interleave roughly in publish order: poison then heritage by date
ORDER="z:tobacco z:formula h:b1_en z:sugar h:b2_en z:bulbs h:k1_en z:scroll z:centralia h:k2_en z:recycling h:d3_en z:lovecanal z:rabbits h:d1_en"
for x in $H; do case " $ORDER " in *" h:$x "*) ;; *) ORDER="$ORDER h:$x";; esac; done
for it in $ORDER; do t=${it%%:*}; N=${it#*:}
  grep -q "DONE130 $N " slow130.log.done 2>/dev/null && continue
  if [ $t = z ]; then cd $R && PYTHONPATH=$R/voicegen/deps:$R/.pydeps nice -n 5 python3 shots/heritage/zeher/voice_z.py $N 2>&1 | grep -E "tempo|lines"; cd $R/shots/heritage/zeher && python3 music_z.py $N >/dev/null 2>&1; python3 build_z.py $N 2>&1 | grep -v GLib | tail -1
  else cd $R && PYTHONPATH=$R/voicegen/deps:$R/.pydeps nice -n 5 python3 shots/heritage/dwarka/voice_d.py $N 2>&1 | grep -E "tempo|lines"; cd $R/shots/heritage/dwarka && python3 music_d.py $N >/dev/null 2>&1; python3 build_d.py $N 2>&1 | grep -v GLib | tail -1; fi
  echo "DONE130 $N $(date +%T)"
done; echo SLOW130 ALL DONE

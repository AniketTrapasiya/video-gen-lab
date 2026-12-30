#!/bin/bash
# after_hindi.sh (25 Dec): waits for the Hindi heritage queue, fixes Lepakshi 1's score, then pulls the English voices from Windows and builds all 27 English versions in release order.
R=$HOME/video-gen-lab; D=$R/shots/heritage/dwarka; cd $D
K=(-i $HOME/.ssh/gpu1650_ed25519 -o BatchMode=yes -o LogLevel=ERROR); H=18002@192.168.137.1
while pgrep -f "hrebuild.sh lepakshi1 lachit" >/dev/null; do sleep 30; done
python3 music_d.py lepakshi1 | tail -1 && python3 build_d.py lepakshi1 2>&1 | grep -v GLib | tail -1; echo "LEPAKSHI1 SCORE FIXED $(date +%T)"
until ssh "${K[@]}" $H "type C:\\videolab\\entts\\log.txt" 2>/dev/null | grep -q "EN TTS DONE"; do sleep 120; done
mkdir -p /tmp/claude-1000/s/237392179091/scratchpad/entts/pull; scp -q -r "${K[@]}" "$H:C:/videolab/entts/out/*" /tmp/claude-1000/s/237392179091/scratchpad/entts/pull/
for d in /tmp/claude-1000/s/237392179091/scratchpad/entts/pull/*/; do n=$(basename $d); mkdir -p voice/$n; cp -n $d*.wav voice/$n/; done; echo "VOICES PULLED $(ls /tmp/claude-1000/s/237392179091/scratchpad/entts/pull/*/*.wav | wc -l) $(date +%T)"
bash hrebuild.sh b1_en b2_en k1_en k2_en d3_en d1_en abbakka_en lepakshi1_en lachit_en d4_en lepakshi2_en adalaj_en d2_en d5_en d6_en d7_en d8_en jhalkari_en kailasa_en matangini_en hampi_en tirot_en gaidinliu_en q1_en q2_en p1_en p2_en 2>&1 | grep -E "REBUILT|exports|tempo|Error|DONE"

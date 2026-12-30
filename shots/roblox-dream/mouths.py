"""Mouth shapes for each frame of a voice line, from its loudness: python3 mouths.py voice2 g1:1.14 f1 -> voice2/mouth.json"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
d = Path(__file__).resolve().parent / sys.argv[1]; out = {}
for a in sys.argv[2:]:
    n, _, p = a.partition(':'); p = float(p or 1); sr = 24000
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(d / f'{n}.wav'), '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    k = sr // 30; e = np.sqrt(np.square(x[:len(x) // k * k].reshape(-1, k)).mean(1)); e = e / np.percentile(e, 95); lv = np.digitize(e, (.12, .42, .8)); lv = [int(v) for v in lv]
    for i in range(1, len(lv) - 1, 2): lv[i] = lv[i - 1] if lv[i] and lv[i - 1] and abs(lv[i] - lv[i - 1]) == 2 else lv[i]     # hold shapes for two frames, no flicker
    out[n] = lv
(d / 'mouth.json').write_text(json.dumps(out)); print({k: len(v) for k, v in out.items()})

"""कोणार्क: both parts joined for YouTube (about 3 min). Voices are k1 + k2 (kall.json is written by joining k1.json and k2.json)."""
import json
from pathlib import Path
import k1, k2
EP, TITLE, NEXT, HOOK, CARDS, CTA = 'पूरी कहानी', k1.TITLE, k2.NEXT, k1.HOOK, {}, k2.CTA
P = {}
LINES = [(t, [(f'{n}/{p}', fx) for p, fx in pics], mood, hit) for n, m in (('k1', k1), ('k2', k2)) for t, pics, mood, hit in m.LINES]
def join():
    H = Path(__file__).resolve().parent; (H / 'kall.json').write_text(json.dumps(json.loads((H / 'k1.json').read_text()) + json.loads((H / 'k2.json').read_text()), ensure_ascii=False, indent=1))
if __name__ == '__main__': join()

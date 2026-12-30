"""पावनखिंड: both parts joined for YouTube (about 3 min). Voices are p1 + p2 (pall.json is written by joining p1.json and p2.json)."""
import json
from pathlib import Path
import p1, p2
EP, TITLE, NEXT, HOOK, CARDS, CTA = 'पूरी कहानी', p1.TITLE, p2.NEXT, p1.HOOK, {}, p2.CTA
P = {}
LINES = [(t, [(f'{n}/{p}', fx) for p, fx in pics], mood, hit) for n, m in (('p1', p1), ('p2', p2)) for t, pics, mood, hit in m.LINES]
def join():
    H = Path(__file__).resolve().parent; (H / 'pall.json').write_text(json.dumps(json.loads((H / 'p1.json').read_text()) + json.loads((H / 'p2.json').read_text()), ensure_ascii=False, indent=1))
if __name__ == '__main__': join()

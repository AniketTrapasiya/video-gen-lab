"""कुयिली: both parts joined for YouTube (about 3 min). Voices are q1 + q2 (qall.json is written by joining q1.json and q2.json)."""
import json
from pathlib import Path
import q1, q2
EP, TITLE, NEXT, HOOK, CARDS, CTA = 'पूरी कहानी', q1.TITLE, q2.NEXT, q1.HOOK, {}, q2.CTA
P = {}
LINES = [(t, [(f'{n}/{p}', fx) for p, fx in pics], mood, hit) for n, m in (('q1', q1), ('q2', q2)) for t, pics, mood, hit in m.LINES]
def join():
    H = Path(__file__).resolve().parent; (H / 'qall.json').write_text(json.dumps(json.loads((H / 'q1.json').read_text()) + json.loads((H / 'q2.json').read_text()), ensure_ascii=False, indent=1))
if __name__ == '__main__': join()

"""भानगढ़: both parts joined for YouTube (about 3 min). Voices are b1 + b2 (ball.json is written by joining b1.json and b2.json)."""
import json
from pathlib import Path
import b1, b2
EP, TITLE, NEXT, HOOK, CARDS, CTA = 'पूरी कहानी', b1.TITLE, b2.NEXT, b1.HOOK, {}, b2.CTA
P = {}
LINES = [(t, [(f'{n}/{p}', fx) for p, fx in pics], mood, hit) for n, m in (('b1', b1), ('b2', b2)) for t, pics, mood, hit in m.LINES]
def join():
    H = Path(__file__).resolve().parent; (H / 'ball.json').write_text(json.dumps(json.loads((H / 'b1.json').read_text()) + json.loads((H / 'b2.json').read_text()), ensure_ascii=False, indent=1))
if __name__ == '__main__': join()

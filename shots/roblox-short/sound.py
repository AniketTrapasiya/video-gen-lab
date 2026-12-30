"""Sound for the short block films, using the instruments and effects of ../roblox-dream/sound.py.
From the repo root: PYTHONPATH=voicegen/deps:.pydeps python3 shots/roblox-short/sound.py <film folder> words|voice|fx|music|mix
<film>/score.py holds CAST (pitch), WET (room per scene), LOUD, FX and MUSIC (code that places the effects and the score)."""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parent; D = R.parent / 'roblox-dream'; H_ = R.parent / sys.argv[1]; sys.argv = [sys.argv[0], sys.argv[2]]
s = (D / 'sound.py').read_text(); C = {}; exec((H_ / 'score.py').read_text(), C)
def sub(a, b, n=1): global s; assert s.count(a) >= 1, a; s = s.replace(a, b)
sub("H = Path(__file__).resolve().parent; ROOT = H.parents[1]", f"H = Path({str(H_)!r}); ROOT = H.parents[1]"); s = re.sub(r"(?m)^CAST = dict.*$", 'CAST = CFG["CAST"]', s); sub("w == 'HOLLOW'", "w == 'DEEP'"); sub("mix3.wav", "mix.wav"); sub("np.zeros(int(4 * SR))", "np.zeros(int(7 * SR))"); sub("g = tt(4)", "g = tt(7)"); sub("(.8, .62, .9, .7, 1.0, .75)", "(.85, .62, .92, .7, 1.0, .75)")
s = re.sub(r"(?s)            elif w == 'N': x = a\n.*?            else: x = wet\(a, \.5, \.08\)\n", "            elif w == 'N': x = a\n            else: x = wet(a, *CFG['WET'].get(s, (.5, .08)))\n", s); sub("1.35 if s in (8, 12) else 1", "CFG['LOUD'].get(e['id'], 1)")
i, j = s.index("    # beds\n"), s.index("    def seq(sh, items):"); s = s[:i] + s[j:]
i, j = s.index("    for k in range(70): b.add(at('3A'"), s.index("    b.save('fx.npy')"); s = s[:i] + "    hb = lambda: np.concatenate([thud(.22), np.zeros(int(.06 * SR)), thud(.3) * .7]); growl = lambda d, f=38: np.sin(2 * np.pi * f * tt(d) + 4 * np.sin(2 * np.pi * f * .63 * tt(d))) * np.sin(np.pi * tt(d) / d) ** .7 * .8 + band(ns(d), 30, 300) * np.sin(np.pi * tt(d) / d)\n    exec(ALARM + CFG['FX'], {**globals(), **locals()})\n" + s[j:]
i, j = s.index("    wonder(0, Z('3B', 2.2), .62)"), s.index("    m = b.render(LEN + 1)"); s = s[:i] + "    exec(CFG['MUSIC'], {**globals(), **locals()})\n" + s[j:]
exec(compile(s, 'sound', 'exec'), {'ALARM': 'alarm = lambda f=300, d=.5: np.sign(np.sin(2 * np.pi * f * tt(d))) * np.minimum(1, (d - tt(d)) * 20) * .4\n', '__name__': 'sound', '__file__': str(D / 'sound.py'), 'CFG': C})

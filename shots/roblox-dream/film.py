"""Renders shots: blender -b --factory-startup -P film.py -- --shots 3A,3B --out f   (add --test 3 for three frames of each shot)"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cast import *
import glob
for m in sorted(glob.glob(os.path.join(H, 'part_*.py'))): exec(compile(open(m).read(), m, 'exec'), globals())
if WIDE:      # 16:9: longer back walls where a set was only as wide as a phone, and a closer view for a few far shots
    def widen(n, X, z, col):
        f = BUILD[n]
        def g(): f(); box((130, 70, .6), 'metal', col, 0, T(X, 0, z))
        BUILD[n] = g
    widen('panel', 800, -3.6, (.12, .125, .18)); widen('tunnel', 700, -4.5, (.12, .125, .18)); widen('card', 900, -7.6, (.03, .03, .07))
    CLOSER = {'19G': .8, '14A': .85, '3B': .85, '6A': .8, '18A': .85, '19B': .9, '19C': .9, '6B': .92}; _ss = show_shot; _st = star_
    def star_(p, s=1.0, *a, **k): return _st((900, 11.6, 0), s * .62, *a, **k) if NOW['id'] == '19G' else _st(p, s, *a, **k)
    def show_shot(i, f): rb.FK = CLOSER.get(i, 1.0); _ss(i, f)
    import cast; cast.show_shot = show_shot
ids = arg('--shots', '').split(','); n = int(arg('--test', 0)); at = arg('--at', '')
film(ids, (lambda N: [min(N - 1, int(N * float(x))) for x in at.split('/')]) if at else (lambda N: [int(N * (k + .5) / n) for k in range(n)]) if n else None)

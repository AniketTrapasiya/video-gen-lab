"""Faces for the whole cast, eyes and mouth as separate layers: python3 faces3.py -> faces/x_<char>_<emotion>_<look>.png, faces/x_<char>_m_<mouth>.png"""
from faces import K, INK, new, save, el, ln
W = (255, 255, 255, 255); RED = (120, 30, 42, 255); TONGUE = (226, 110, 116, 255)
C = dict(kael=dict(iris=None, brow=INK, bw=20), lyra=dict(iris=(24, 140, 140, 255), brow=(176, 84, 24, 255), bw=17, lash=1, blush=(255, 110, 100, 80)), wren=dict(iris=(80, 110, 120, 255), brow=(214, 214, 220, 255), bw=16, glasses=(70, 52, 60, 255), old=1),
         wreny=dict(iris=(80, 110, 120, 255), brow=(60, 44, 40, 255), bw=15, glasses=(70, 52, 60, 255), lash=1), brock=dict(iris=(60, 110, 190, 255), brow=(190, 140, 40, 255), bw=26), girl=dict(iris=(122, 74, 40, 255), brow=(92, 52, 28, 255), bw=14, lash=1, blush=(255, 120, 120, 90)),
         father=dict(iris=(64, 104, 150, 255), brow=(62, 38, 26, 255), bw=22, beard=(62, 38, 26, 255)), extra=dict(iris=(90, 70, 50, 255), brow=INK, bw=16))
#          brow inner lift, brow height, eye height, pupil size
EMO = dict(n=(0, 0, 1, 1), w=(1.2, 4, 1.04, .92), s=(1.5, -6, .84, 1), a=(-1.3, -16, .82, 1), W=(.6, 20, 1.18, .72))
def eyes(c, e, look):
    p = C[c]; im, d = new(); q = {'l': -1, 'r': 1}.get(look, 0)
    for s in (-1, 1):
        x = 256 + s * 98
        if e == 'sleep': ln(d, [(x - 46, 232), (x - 20, 252), (x + 20, 252), (x + 46, 232)], 15)
        elif e == 'blink': ln(d, [(x - 48, 232), (x, 246), (x + 48, 232)], 14)
        elif e == 'j': ln(d, [(x - 48, 250), (x - 24, 214), (x, 204), (x + 24, 214), (x + 48, 250)], 17)
        else:
            li, up, eh, ps = EMO[e]; h = 72 * eh; el(d, x, 226, 59, h + 1, INK); el(d, x, 228, 50, h - 10, W); a = x + q * 19; y = 236
            el(d, a, y, 31 * ps, 40 * ps, INK)
            if p['iris']: el(d, a, y + 4, 25 * ps, 32 * ps, p['iris']); el(d, a, y + 4, 14 * ps, 19 * ps, INK)
            el(d, a - 10, y - 15 * ps, 10 * ps, 12 * ps, W); el(d, a + 11 * ps, y + 18 * ps, 5, 6, W)
        if p.get('lash') and e not in ('sleep', 'j'): [ln(d, [(x + s * m, 226 - b), (x + s * (m + 20), 226 - b - 12)], 11) for m, b in ((44, 48), (54, 26))]
        li, up = EMO.get(e, (0, 0))[:2] if e in EMO else ((.6, 8) if e == 'j' else (0, 0))
        ln(d, [(x + s * 50, 130 - up + 14 * li), (x, 116 - up), (x - s * 44, 124 - up - 16 * li)], p['bw'], p['brow'])
        if p.get('glasses'):
            for w in range(0, 13): d.rounded_rectangle([(x - 78 + w) * K, (146 + w) * K, (x + 78 - w) * K, (312 - w) * K], 18 * K, outline=p['glasses'], width=2 * K)
            ln(d, [(x + s * 78, 210), (x + s * 160, 200)], 12, p['glasses'])
        if p.get('old'): ln(d, [(x + s * 40, 330), (x + s * 66, 352)], 6, (170, 130, 110, 255))
    if p.get('glasses'): ln(d, [(236, 214), (276, 214)], 12, p['glasses'])
    save(im, f'x_{c}_{e}_{look}')
def mouth(c, m):
    p = C[c]; im, d = new(); b = p.get('beard')
    if p.get('blush'): [el(d, 256 + s * 158, 322, 34, 20, p['blush']) for s in (-1, 1)]
    if b:
        d.rounded_rectangle([34 * K, 420 * K, 478 * K, 512 * K], 30 * K, fill=b); [d.rectangle([a * K, 250 * K, (a + 40) * K, 470 * K], fill=b) for a in (0, 472)]; d.rounded_rectangle([170 * K, 322 * K, 342 * K, 346 * K], 12 * K, fill=b)
    if m == 'smile': ln(d, [(200, 370), (228, 392), (284, 392), (312, 370)], 15)
    elif m == 'flat': ln(d, [(212, 384), (300, 384)], 15)
    elif m == 'sleep': ln(d, [(226, 376), (246, 386), (266, 386), (286, 376)], 13)
    elif m == 'sad': ln(d, [(204, 402), (232, 380), (280, 380), (308, 402)], 16)
    elif m == 'o': el(d, 256, 384, 34, 40, INK); el(d, 256, 384, 25, 31, RED)
    elif m == 'grit':
        d.rounded_rectangle([190 * K, 356 * K, 322 * K, 408 * K], 14 * K, fill=INK); d.rounded_rectangle([199 * K, 365 * K, 313 * K, 399 * K], 8 * K, fill=W); [ln(d, [(x, 366), (x, 398)], 5) for x in (228, 256, 284)]; ln(d, [(200, 382), (312, 382)], 5)
    elif m == 'grin':
        d.pieslice([180 * K, 300 * K, 332 * K, 452 * K], 0, 180, fill=INK); d.pieslice([192 * K, 312 * K, 320 * K, 440 * K], 0, 180, fill=RED); d.rectangle([194 * K, 376 * K, 318 * K, 390 * K], fill=W); d.rectangle([180 * K, 368 * K, 332 * K, 377 * K], fill=INK); el(d, 256, 428, 30, 9, TONGUE)
    else:
        w, h = dict(m1=(42, 16), m2=(52, 30), m3=(60, 44))[m]; bx = lambda a, q: [(256 - a) * K, (384 - q) * K, (256 + a) * K, (384 + q) * K]
        d.rounded_rectangle(bx(w + 9, h + 9), min(w, h + 9) * K, fill=INK); d.rounded_rectangle(bx(w, h), min(w, h) * K, fill=RED)
        if m != 'm1': d.rounded_rectangle([(256 - w + 12) * K, (384 - h) * K, (256 + w - 12) * K, (384 - h + 11) * K], 5 * K, fill=W); el(d, 256, 384 + h - 12, w * .5, 9, TONGUE)
    save(im, f'x_{c}_m_{m}')
for c in C:
    for e in EMO: [eyes(c, e, l) for l in 'clr']
    for e in ('sleep', 'blink', 'j'): eyes(c, e, 'c')
    for m in ('smile', 'flat', 'sleep', 'sad', 'o', 'grit', 'grin', 'm1', 'm2', 'm3'): mouth(c, m)
im, d = new()
for s in (-1, 1): x = 256 + s * 112; d.rounded_rectangle([(x - 13) * K, 292 * K, (x + 13) * K, 452 * K], 13 * K, fill=(120, 205, 255, 215)); el(d, x, 456, 20, 24, (150, 220, 255, 235)); el(d, x - 6, 448, 6, 8, W)
save(im, 'x_tears')

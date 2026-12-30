"""Draws eyes and mouths for speaking characters as separate layers: python3 faces2.py   -> faces/<name>_e_*.png, faces/<name>_m_*.png"""
from faces import K, INK, new, save, el, ln
WHITE = (255, 255, 255, 255); RED = (120, 30, 42, 255); TONGUE = (226, 110, 116, 255)
def eyes(name, kind, iris, brow, lash=False, bw=18, worry=0, glasses=False):
    im, d = new(); look = {'l': -1, 'r': 1}.get(kind, 0)
    for s in (-1, 1):
        x = 256 + s * 98
        if kind == 'sleep': ln(d, [(x - 46, 232), (x - 20, 252), (x + 20, 252), (x + 46, 232)], 15)
        elif kind == 'blink': ln(d, [(x - 48, 232), (x, 246), (x + 48, 232)], 14)
        else:
            el(d, x, 226, 58, 72, INK); el(d, x, 228, 49, 62, WHITE); q = x + look * 19
            el(d, q, 234, 32, 41, INK); el(d, q, 238, 25, 32, iris); el(d, q, 238, 14, 19, INK); el(d, q - 10, 219, 10, 12, WHITE); el(d, q + 11, 254, 5, 6, WHITE)
        if lash and kind != 'sleep': [ln(d, [(x + s * a, 226 - b), (x + s * (a + 20), 226 - b - 12)], 11) for a, b in ((44, 48), (54, 26))]
        if lash and kind == 'sleep': [ln(d, [(x + s * a, 240), (x + s * (a + 14), 256)], 10) for a in (24, 42)]
        ln(d, [(x + s * 50, 134 + 14 * worry), (x, 118), (x - s * 44, 124 - 16 * worry)], bw, brow)
    save(im, f'{name}_e_{kind}')
def mouths(name, beard=None, blush=None):
    for m in ('smile', 'm1', 'm2', 'm3', 'sad', 'sleep'):
        im, d = new()
        if blush: [el(d, 256 + s * 158, 322, 34, 20, blush) for s in (-1, 1)]
        if beard:
            d.rounded_rectangle([34 * K, 420 * K, 478 * K, 512 * K], 30 * K, fill=beard); [d.rectangle([a * K, 250 * K, (a + 40) * K, 470 * K], fill=beard) for a in (0, 472)]
            d.rounded_rectangle([170 * K, 322 * K, 342 * K, 346 * K], 12 * K, fill=beard)
        if m == 'smile': ln(d, [(200, 370), (228, 392), (284, 392), (312, 370)], 15)
        elif m == 'sleep': ln(d, [(226, 376), (246, 386), (266, 386), (286, 376)], 13)
        elif m == 'sad': ln(d, [(208, 396), (234, 378), (278, 378), (304, 396)], 15)
        else:
            w, h = dict(m1=(42, 16), m2=(52, 30), m3=(60, 44))[m]; box = lambda a, b: [(256 - a) * K, (384 - b) * K, (256 + a) * K, (384 + b) * K]
            d.rounded_rectangle(box(w + 9, h + 9), min(w, h + 9) * K, fill=INK); d.rounded_rectangle(box(w, h), min(w, h) * K, fill=RED)
            if m != 'm1': d.rounded_rectangle([(256 - w + 12) * K, (384 - h) * K, (256 + w - 12) * K, (384 - h + 11) * K], 5 * K, fill=WHITE); el(d, 256, 384 + h - 12, w * .5, 9, TONGUE)
        save(im, f'{name}_m_{m}')
if __name__ == '__main__':
    for k in ('c', 'l', 'r', 'blink', 'sleep'):
        eyes('girl', k, (122, 74, 40, 255), (92, 52, 28, 255), lash=True, bw=14); eyes('father', k, (64, 104, 150, 255), (62, 38, 26, 255), bw=22); eyes('extra', k, (90, 70, 50, 255), INK)
    mouths('girl', blush=(255, 120, 120, 90)); mouths('father', beard=(62, 38, 26, 255)); mouths('extra')

"""Draws the avatar faces (transparent PNG, 512x512): python3 shots/roblox-dream/faces.py"""
from pathlib import Path
from PIL import Image, ImageDraw
O = Path(__file__).resolve().parent / 'faces'; O.mkdir(exist_ok=True); K = 2; INK = (22, 16, 20, 255)
def new(): im = Image.new('RGBA', (512 * K, 512 * K), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)
def save(im, n): im.resize((512, 512), Image.LANCZOS).save(O / f'{n}.png')
def el(d, x, y, w, h, c): d.ellipse([(x - w) * K, (y - h) * K, (x + w) * K, (y + h) * K], fill=c)
def ln(d, p, w, c=INK):
    d.line([(x * K, y * K) for x, y in p], fill=c, width=w * K, joint='curve')
    for x, y in (p[0], p[-1]): el(d, x, y, w / 2, w / 2, c)
def kael(name, look=0, blink=False):
    im, d = new()
    for s in (-1, 1):
        x = 256 + s * 98
        if blink: ln(d, [(x - 48, 232), (x, 246), (x + 48, 232)], 14)
        else:
            el(d, x, 226, 60, 74, INK); el(d, x, 228, 51, 64, (255, 255, 255, 255))
            el(d, x + look * 20, 234, 27, 35, INK); el(d, x + look * 20 - 9, 219, 9, 11, (255, 255, 255, 255))
        ln(d, [(x + s * 56, 138), (x, 112), (x - s * 46, 98)], 20)
    d.rounded_rectangle([190 * K, 358 * K, 322 * K, 432 * K], 34 * K, fill=INK); d.rounded_rectangle([200 * K, 368 * K, 312 * K, 422 * K], 25 * K, fill=(110, 26, 38, 255))
    d.rounded_rectangle([206 * K, 368 * K, 306 * K, 384 * K], 7 * K, fill=(255, 255, 255, 255))
    save(im, name)
for n, l in (('kael_l', -1), ('kael_c', 0), ('kael_r', 1)): kael(n, l)
kael('kael_blink', blink=True)
for i in range(3):
    im, d = new()
    for s in (-1, 1): x = 256 + s * 98; ln(d, [(x - 44, 236), (x - 20, 254), (x + 20, 254), (x + 44, 236)], 15)
    if i == 0: ln(d, [(216, 368), (240, 380), (272, 380), (296, 368)], 13)
    elif i == 1: el(d, 256, 376, 26, 22, INK)
    else: ln(d, [(222, 376), (290, 376)], 13)
    save(im, f'sleep{i}')

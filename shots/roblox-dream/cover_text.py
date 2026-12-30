"""Puts the title on the cover art: python3 cover_text.py  -> exports/last-human-cover-*.jpg"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
H = Path(__file__).resolve().parent; X = H.parents[1] / 'exports'; F = str(H.parents[1] / 'shots/bstory/fonts/Lato-Black.ttf'); Y = (255, 206, 46)
def shade(im, fn):
    a = np.asarray(im).astype(np.float32); h, w = a.shape[:2]; y, x = np.mgrid[0:h, 0:w]; k = fn(x / w, y / h)[..., None]; return Image.fromarray((a * (1 - k) + np.array([10, 7, 30]) * k).clip(0, 255).astype(np.uint8))
def fit(d, s, w): z = 20; f = lambda q: ImageFont.truetype(F, q); 
def size_for(d, s, w):
    z = 400
    while d.textlength(s, font=ImageFont.truetype(F, z)) > w: z -= 2
    return z
def lines(im, L, x, y, w, anchor='ma', gap=.98):
    d = ImageDraw.Draw(im)
    for s, c, k in L:
        z = int(size_for(d, s, w * k)); f = ImageFont.truetype(F, z); d.text((x + 5, y + 8), s, font=f, fill=(6, 4, 18), anchor=anchor, stroke_width=z // 14, stroke_fill=(6, 4, 18)); d.text((x, y), s, font=f, fill=c, anchor=anchor, stroke_width=z // 18, stroke_fill=(14, 9, 34)); y += z * gap
    return y
T = [('THE LAST HUMAN', 'white', 1), ("WHO COULDN'T", 'white', .86), ('DREAM', Y, .98)]
def tall(part=None):
    im = ImageEnhance.Contrast(ImageEnhance.Color(Image.open(H / 'cover-art/tall.png').convert('RGB')).enhance(1.12)).enhance(1.08); im = shade(im, lambda x, y: .62 * np.clip(1 - y / .46, 0, 1) ** .8 * (y < .46)); lines(im, T, 540, 150, 930)
    if part: d = ImageDraw.Draw(im); d.rounded_rectangle((330, 1490, 750, 1640), 34, fill=Y, outline=(14, 9, 34), width=10); d.text((540, 1565), f'PART {part}', font=ImageFont.truetype(F, 96), fill=(16, 12, 34), anchor='mm')
    return im
def wide():
    im = ImageEnhance.Contrast(ImageEnhance.Color(Image.open(H / 'cover-art/wide.png').convert('RGB')).enhance(1.12)).enhance(1.08); im = shade(im, lambda x, y: .74 * np.clip(1 - (x - .30) / .26, 0, 1)); lines(im, [('THE LAST', 'white', .72), ('HUMAN WHO', 'white', .96), ("COULDN'T", 'white', .84), ('DREAM', Y, 1)], 90, 130, 780, 'la'); return im
tall().save(X / 'last-human-cover-vertical.jpg', quality=95); wide().save(X / 'last-human-cover-horizontal.jpg', quality=95)
for k in range(1, 6): tall(k).save(X / f'last-human-cover-part{k}.jpg', quality=93)

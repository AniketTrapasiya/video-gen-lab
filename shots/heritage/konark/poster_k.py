"""python3 poster_k.py: click covers (1080x1920) for both parts -> posters/k1.jpg, k2.jpg"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
HERE = Path(__file__).resolve().parent; W, H = 1080, 1920
F = '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf'
def pic(p, w, h, focus=.35):
    im = Image.open(HERE / 'pics' / p.split('/')[0] / 'up' / f"{p.split('/')[1]}.png").convert('RGB'); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); y = int((im.height - h) * focus); x = (im.width - w) // 2
    return im.crop((x, y, x + w, y + h))
def text(d, xy, t, size, fill, stroke=14, anchor='mm', sc='black'):
    f = ImageFont.truetype(F, size, layout_engine=ImageFont.Layout.RAQM)
    d.text(xy, t, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc, anchor=anchor)
def poster(name, top, bottom, badge, line1, line2, t1, t2, s2=210, focus=.2):
    a = pic(top, W, 1250, focus); b = pic(bottom, W, 1100, .4)
    c = Image.new('RGB', (W, H)); c.paste(b, (0, H - 1100))
    m = np.zeros((1250, W), np.float32); m[:] = 1; m[900:] = np.linspace(1, 0, 350)[:, None]
    c.paste(a, (0, 0), Image.fromarray((m * 255).astype(np.uint8)))
    c = ImageEnhance.Contrast(c).enhance(1.15)
    sh = Image.new('L', (W, H), 0); dd = ImageDraw.Draw(sh); dd.rectangle((0, 920, W, 1420), fill=170); sh = sh.filter(ImageFilter.GaussianBlur(60))
    c = Image.composite(Image.new('RGB', (W, H)), c, sh)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((50, 70, 330, 190), 28, fill=(210, 20, 20)); text(d, (190, 125), badge, 74, 'white', 0)
    text(d, (W // 2, 1015), t1, 120, (255, 214, 60), 16)
    text(d, (W // 2, 1250), t2, s2, (255, 60, 40), 18)
    text(d, (W // 2, 1440), line1, 78, 'white', 10)
    d.rounded_rectangle((90, 1530, W - 90, 1660), 30, fill=(0, 0, 0)); text(d, (W // 2, 1592), line2, 66, (255, 214, 60), 0)
    (HERE / 'posters').mkdir(exist_ok=True); c.save(HERE / 'posters' / f'{name}.jpg', quality=92)
import sys
P = dict(k1=lambda: poster('k1', 'k1/brave', 'k1/temple', 'भाग 1', 'जो 1200 कारीगर न कर सके', 'वो 12 साल का लड़का करेगा?', 'कोणार्क मंदिर का', 'रहस्य', focus=.05),
         k2=lambda: poster('k2', 'k2/eyes', 'k2/top', 'भाग 2', '1200 जानें बचाने के लिए', '12 साल के लड़के का बलिदान', 'कोणार्क मंदिर का', 'सच', focus=.25))
for k in sys.argv[1:] or P: P[k]()

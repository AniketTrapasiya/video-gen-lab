"""python3 poster_q.py: click covers (1080x1920) for both parts -> posters/q1.jpg, q2.jpg"""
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
    w = 280 if len(badge) < 7 else 420; d.rounded_rectangle((50, 70, 50 + w, 190), 28, fill=(210, 20, 20)); text(d, (50 + w // 2, 125), badge, 74 if w == 280 else 70, 'white', 0)
    text(d, (W // 2, 1015), t1, 120, (255, 214, 60), 16)
    text(d, (W // 2, 1250), t2, s2, (255, 60, 40), 18)
    text(d, (W // 2, 1440), line1, 78, 'white', 10)
    d.rounded_rectangle((90, 1530, W - 90, 1660), 30, fill=(0, 0, 0)); text(d, (W // 2, 1592), line2, 66, (255, 214, 60), 0)
    (HERE / 'posters').mkdir(exist_ok=True); c.save(HERE / 'posters' / f'{name}.jpg', quality=92)
import sys
P = dict(q1=lambda: poster('q1', 'q1/oath', 'q1/cavalry', 'भाग 1', 'रानी की सबसे निडर योद्धा', 'जो इतिहास में खो गई', 'अनसुनी योद्धा', 'कुयिली', focus=0),
         q2=lambda: poster('q2', 'q1/brave', 'q1/hook', 'भाग 2', 'एक दीया, एक धमाका', 'अंग्रेज़ों का बारूद राख!', 'अनसुनी योद्धा', 'कुयिली', focus=0))
P['qall'] = lambda: poster('qall', 'q1/oath', 'q2/boom', 'पूरी कहानी', 'रानी की सबसे निडर योद्धा', 'जो ख़ुद मशाल बन गई', 'अनसुनी योद्धा', 'कुयिली', focus=0)
for k in sys.argv[1:] or P: P[k]()

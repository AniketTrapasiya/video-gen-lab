"""python3 poster_z.py: click covers (1080x1920) for both stories (-> posters/gidh.jpg, mijli.jpg"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
HERE = Path(__file__).resolve().parent; W, H = 1080, 1920
F = '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf'
def pic(p, w, h, focus=.35):
    im = Image.open(HERE / 'pics' / p.split('/')[0] / 'up' / f"{p.split('/')[1]}.png").convert('RGB'); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); y = int((im.height - h) * focus); x = (im.width - w) // 2
    return im.crop((x, y, x + w, y + h))
FONT = [F]
def text(d, xy, t, size, fill, stroke=14, anchor='mm', sc='black'):
    f = ImageFont.truetype(FONT[0], size, layout_engine=ImageFont.Layout.RAQM)
    while size > 30 and d.textlength(t, font=f) + 2 * stroke > W - 140:     # shrink a line that would run off the poster
        size -= 4; f = ImageFont.truetype(FONT[0], size, layout_engine=ImageFont.Layout.RAQM)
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
P = dict(gidh=lambda: poster('gidh', 'gidh/eye', 'gidh/hospital', 'सच्ची कहानी', 'गिद्ध मरे… फिर इंसान', '1 सस्ती दवा ने सब बदल दिया', 'गिद्धों का सच', '5 लाख मौतें', s2=170),
         mijli=lambda: poster('mijli', 'mijli/face', 'mijli/ozone', 'सच्ची कहानी', 'पेट्रोल भी, हवा भी', 'और अंत में उसका अपना आविष्कार', '1 आदमी ने दुनिया को', '2 बार ज़हर', s2=200))
def english(*a, **k):
    FONT[0] = '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
    try: poster(*a, **k)
    finally: FONT[0] = F
P['gidh_en'] = lambda: english('gidh_en', 'gidh/eye', 'gidh/hospital', 'TRUE STORY', 'Vultures died... then people', 'One cheap drug changed everything', "The Vultures' Secret", '500,000 DEATHS', s2=150)
P['mijli_en'] = lambda: english('mijli_en', 'mijli/face', 'mijli/ozone', 'TRUE STORY', 'Petrol, then the sky', 'And in the end, his own invention', 'One man poisoned', 'THE WORLD TWICE', s2=150)
P['tobacco'] = lambda: english('tobacco', 'tobacco/hook', 'tobacco/graves', 'TRUE STORY', 'Doctors said it was healthy', 'They knew for 50 years', 'They knew', 'AND SOLD IT ANYWAY', s2=150)
P['oxy'] = lambda: english('oxy', 'oxy/hook', 'oxy/candles', 'TRUE STORY', 'Sold as safe', 'Less than 1% addictive?', 'One pill', 'STARTED AN EPIDEMIC', s2=150)
P['formula'] = lambda: english('formula', 'formula/hook', 'formula/nurse', 'TRUE STORY', 'Free samples, then the bill', 'Milk nurses who were not nurses', 'Baby milk', 'THAT KILLED BABIES', s2=150)
P['sugar'] = lambda: english('sugar', 'sugar/hook', 'sugar/meeting', 'TRUE STORY', 'They blamed fat', 'Harvard was paid in secret', 'The sugar', 'COVER-UP', s2=150)
P['rabbits'] = lambda: english('rabbits', 'rabbits/hook', 'rabbits/waves', 'TRUE STORY', 'Released for hunting', 'Then they ate a continent', '24 rabbits', 'VS A CONTINENT', s2=150)
P['lovecanal'] = lambda: english('lovecanal', 'lovecanal/hook', 'lovecanal/basement', 'TRUE STORY', 'Sold for one dollar', 'Then the children got sick', 'A school on', 'A TOXIC DUMP', s2=150)
P['recycling'] = lambda: english('recycling', 'recycling/hook', 'recycling/landfill', 'TRUE STORY', 'Only 9% ever recycled', 'What insiders said', 'The recycling', 'MYTH', s2=150)
P['bulbs'] = lambda: english('bulbs', 'bulbs/hook', 'bulbs/lab', 'TRUE STORY', 'A secret deal in 1924', '1,000 hours, on purpose', 'Your bulbs die', 'ON PURPOSE?', s2=150)
P['centralia'] = lambda: english('centralia', 'centralia/hook', 'centralia/road', 'TRUE STORY', 'One small trash fire', 'Still burning today', 'Burning since', '1962', s2=150)
P['scroll'] = lambda: english('scroll', 'scroll/hook', 'scroll/night', 'TRUE STORY', 'No bottom, no stop', 'He regrets it', 'Infinite scroll', 'ITS INVENTOR REGRETS IT', s2=150)
for k in sys.argv[1:] or P: P[k]()

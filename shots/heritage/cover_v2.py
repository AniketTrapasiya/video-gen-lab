"""python3 cover_v2.py [key ...]: click covers v2 (1080x1920) for the English KathaVerse story Shorts.
One big emotional picture, tight crop, 2-5 huge hook words (white + yellow/red highlight), small series tag.
Text stays inside the safe area (250 px clear at the top, 400 px at the bottom for the YT/IG buttons).
Writes scheduled/<folder>/cover.jpg (old cover kept once as cover-v1.jpg) and posters/v2/<key>.jpg.
  --dry : only write posters/v2/<key>.jpg      --sheet : also build covers_v2_sheet.jpg
Hook syntax: lines split by '|', a word wrapped in *stars* is yellow, in _underscores_ red."""
import shutil, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import numpy as np
HERE = Path(__file__).resolve().parent; W, H = 1080, 1920
SCHED = Path.home() / '.local/share/video-gen-lab/scheduled'; OUT = HERE / 'posters' / 'v2'
FONT = '/usr/share/fonts/truetype/ubuntu/UbuntuSans[wdth,wght].ttf'
TOP, BOTTOM = 250, H - 400          # safe area for text
YEL, RED, WHITE = (255, 222, 40), (255, 62, 48), (255, 255, 255)
HFONT = '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf'   # Hindi (Devanagari) covers
HI = False                                                             # set per cover in make()
def font(size, style=b'Condensed ExtraBold'):
    if HI: return ImageFont.truetype(HFONT, size)
    f = ImageFont.truetype(FONT, size); f.set_variation_by_name(style); return f
def bak_name(folder):
    """older English/poison round kept its backup as *-v1; the Hindi round uses *-v2"""
    return 'v1' if folder.startswith(('en-', 'poison-')) else 'v2'
Z = HERE / 'zeher' / 'pics'; D = HERE / 'dwarka' / 'pics'
PS, LL, SD, UH = 'POISON STORIES', 'LOST LEGENDS', 'SECRETS OF DWARKA', 'UNSUNG HEROES'
# key: (folder, picture, hook, tag, options)   options: z zoom, cx/cy crop centre (0-1), pos top|bottom|mid, y nudge
C = {
 'oxy':       ('poison-oxy-kv', Z / 'oxy/hook', "LESS THAN|*1%*|ADDICTIVE?", PS, dict(pos='top', cy=.6)),
 'formula':   ('poison-babymilk-kv', Z / 'formula/dry', 'THE BABY MILK|_SCANDAL_', PS, dict(pos='bottom')),
 'sugar':     ('poison-sugar-kv', Z / 'sugar/hook', 'PAID TO|*BLAME FAT*', PS, dict(pos='bottom')),
 'bulbs':     ('poison-bulbs-kv', Z / 'bulbs/hook', 'YOUR BULBS DIE|*ON PURPOSE*', PS, dict(pos='bottom')),
 'scroll':    ('poison-scroll-kv', Z / 'scroll/hook', 'ITS INVENTOR|_REGRETS_ IT', PS, dict(pos='bottom')),
 'centralia': ('poison-centralia-kv', Z / 'centralia/hook', 'BURNING|SINCE *1962*', PS, dict(pos='top')),
 'recycling': ('poison-recycling-kv', Z / 'recycling/hook', 'ONLY *9%*|EVER RECYCLED', PS, dict(pos='bottom')),
 'lovecanal': ('poison-lovecanal-kv', Z / 'lovecanal/hook', 'A SCHOOL ON A|_TOXIC DUMP_', PS, dict(pos='mid')),
 'rabbits':   ('poison-rabbits-kv', Z / 'rabbits/hook', '*24* RABBITS|VS A CONTINENT', PS, dict(pos='bottom')),
 'tobacco':   ('poison-tobacco-kv', Z / 'tobacco/hook', 'THEY KNEW|FOR *50 YEARS*', PS, dict(pos='bottom')),
 # Indian heritage (English)
 'b1':        ('en-b1-kv', D / 'b1/look', 'NO ONE STAYS|HERE *AFTER DARK*', 'BHANGARH FORT · PART 1', dict(pos='bottom')),
 'b2':        ('en-b2-kv', D / 'b2/curse', 'ONE _CURSE_|EMPTIED A TOWN', 'BHANGARH FORT · PART 2', dict(pos='bottom')),
 'k1':        ('en-k1-kv', D / 'k1/angry', 'SUNRISE OR|*1200 HEADS*', 'KONARK SUN TEMPLE · PART 1', dict(pos='bottom')),
 'k2':        ('en-k2-kv', D / 'k2/climb', '1200 FAILED.|*HE DIDN\'T.*', 'KONARK SUN TEMPLE · PART 2', dict(pos='bottom')),
 'd3':        ('en-d3-kv', D / 'd3/hook', "KRISHNA'S CITY|*UNDER THE SEA?*", 'SECRETS OF DWARKA · EP 1', dict(pos='bottom')),
 'd1':        ('en-d1-kv', D / 'd1/krishna', 'BUILT IN|*ONE NIGHT?*', 'SECRETS OF DWARKA · EP 2', dict(pos='bottom')),
 'abbakka':   ('en-abbakka-kv', D / 'abbakka/refuse', '200 MEN|VS *PORTUGAL*', 'RANI ABBAKKA · TRUE STORY', dict(pos='bottom')),
 'lepakshi1': ('en-lepakshi1-kv', D / 'lepakshi1/fear', "IT DOESN'T|*TOUCH*|*THE GROUND*", 'LEPAKSHI TEMPLE · PART 1', dict(pos='bottom', z=1.2, cy=.6)),
 'lachit':    ('en-lachit-kv', D / 'lachit/hook', '7 BOATS VS|THE *MUGHALS*', 'LACHIT BORPHUKAN · TRUE STORY', dict(pos='bottom')),
 'd4':        ('en-d4-kv', D / 'd4/hook', 'ONE SIP.|ONE *CURSE.*', 'SECRETS OF DWARKA · EP 3', dict(pos='bottom')),
 'lepakshi2': ('en-lepakshi2-kv', D / 'lepakshi2/hook', 'WHOSE EYES|ARE ON|_THIS WALL?_', 'LEPAKSHI TEMPLE · PART 2', dict(pos='bottom')),
 'adalaj':    ('en-adalaj-kv', D / 'adalaj/hook', 'WHO REALLY|*BUILT THIS?*', 'ADALAJ STEPWELL · TRUE STORY', dict(pos='bottom')),
 'd2':        ('en-d2-kv', D / 'd2/curse', 'A MOTHER CURSED|*KRISHNA*', 'SECRETS OF DWARKA · EP 4', dict(pos='bottom')),
 'd5':        ('en-d5-kv', D / 'd5/hook', 'WHAT WAS IN|*THE BUNDLE?*', 'SECRETS OF DWARKA · EP 5', dict(pos='bottom')),
 'd6':        ('en-d6-kv', D / 'd6/hook', 'DID THEY TURN|INTO *CLAY?*', 'SECRETS OF DWARKA · EP 6', dict(pos='bottom')),
 'd7':        ('en-d7-kv', D / 'd7/hook', 'NO LADDER.|*NO MACHINE.*', 'SECRETS OF DWARKA · EP 7', dict(pos='bottom')),
 'd8':        ('en-d8-kv', D / 'd8/shock', 'THE ARROW THAT|HIT *KRISHNA*', 'SECRETS OF DWARKA · EP 8', dict(pos='bottom')),
 'jhalkari':  ('en-jhalkari-kv', D / 'jhalkari/hook', 'SHE RODE OUT|AS *THE QUEEN?*', 'JHALKARI BAI · TRUE STORY', dict(pos='bottom')),
 'kailasa':   ('en-kailasa-kv', D / 'kailasa/hook', 'CUT FROM|*ONE ROCK*', 'KAILASA TEMPLE · ELLORA', dict(pos='bottom')),
 'matangini': ('en-matangini-kv', D / 'matangini/hook', 'SHE WOULD NOT|*DROP THE FLAG*', 'MATANGINI HAZRA · TRUE STORY', dict(pos='bottom')),
 'hampi':     ('en-hampi-kv', D / 'hampi/hook', 'AS BIG AS ROME.|THEN *EMPTY.*', 'HAMPI · TRUE STORY', dict(pos='bottom')),
 'tirot':     ('en-tirot-kv', D / 'tirot/doubt', 'AN OATH ON|*SALT AND*|*A SWORD*', 'TIROT SING · TRUE STORY', dict(pos='bottom')),
 'gaidinliu': ('en-gaidinliu-kv', D / 'gaidinliu/lead', '16, AND|*JAILED*|*FOR LIFE*', 'RANI GAIDINLIU · TRUE STORY', dict(pos='bottom')),
 'q1':        ('en-q1-kv', D / 'q1/face', 'THE FORGOTTEN|*WARRIOR*', 'KUYILI · PART 1', dict(pos='bottom')),
 'q2':        ('en-q2-kv', D / 'q2/ghee', 'SWORDS UNDER|*THE FLOWERS*', 'KUYILI · PART 2', dict(pos='bottom')),
 'p1':        ('en-p1-kv', D / 'p1/smile', 'HE RODE OUT|AS *SHIVAJI*', 'PAVAN KHIND · PART 1', dict(pos='bottom')),
 'p2':        ('en-p2-kv', D / 'p2/wound', '300 MEN.|*ONE PASS.*', 'PAVAN KHIND · PART 2', dict(pos='bottom')),
 'midgley':   ('poison-midgley-kv', Z / 'mijli/face', 'ONE MAN.|*TWO POISONS.*', PS, dict(pos='bottom')),
 # Hindi (Kahani Pitara): Devanagari hooks like the old Hindi covers, backups as cover-v2.jpg
 'hi-centralia': ('zeher-centralia', Z / 'centralia/hook', '1962 से|*जल रहा शहर*', 'ज़हर की कहानी · सच्ची कहानी', dict(pos='top', hi=True)),
 'hi-tobacco':    ('zeher-tobacco', Z / 'tobacco/hook', '50 साल तक|*सब जानते थे*', 'ज़हर की कहानी · सच्ची कहानी', dict(pos='bottom', hi=True)),
 'hi-oxycontin':  ('zeher-oxycontin', Z / 'oxy/hook', 'लत का ख़तरा|*1% से भी कम?*', 'ज़हर की कहानी · सच्ची कहानी', dict(pos='top', cy=.6, hi=True)),
 'hi-sugar':      ('zeher-sugar', Z / 'sugar/hook', 'चीनी बचाने को|*फ़ैट को फँसाया*', 'ज़हर की कहानी · सच्ची कहानी', dict(pos='bottom', hi=True)),
 'hi-babymilk':   ('zeher-babymilk', Z / 'formula/dry', 'बच्चों का दूध,|*जो जान ले गया*', 'ज़हर की कहानी · सच्ची कहानी', dict(pos='bottom', hi=True)),
 'hi-scroll':     ('zeher-scroll', Z / 'scroll/hook', 'बनाने वाले को ही|*पछतावा है*', 'ज़हर की कहानी · सच्ची कहानी', dict(pos='bottom', hi=True)),
 'hi-bulbs':      ('zeher-bulbs', Z / 'bulbs/hook', 'बल्ब जानबूझकर|*फ़्यूज़ होते हैं?*', 'ज़हर की कहानी · सच्ची कहानी', dict(pos='bottom', hi=True)),
 'hi-lovecanal':  ('zeher-lovecanal', Z / 'lovecanal/hook', 'ज़हरीले कचरे पर|*बना स्कूल*', 'ज़हर की कहानी · सच्ची कहानी', dict(pos='mid', hi=True)),
 'hi-recycling':  ('zeher-recycling', Z / 'recycling/hook', 'सिर्फ़ *9%* प्लास्टिक|रीसाइकल हुआ', 'ज़हर की कहानी · सच्ची कहानी', dict(pos='bottom', hi=True)),
 'hi-rabbits':    ('zeher-rabbits', Z / 'rabbits/hook', '*24* ख़रगोश|बनाम एक महाद्वीप', 'ज़हर की कहानी · सच्ची कहानी', dict(pos='bottom', hi=True)),
 'hi-lepakshi1': ('lepakshi-1', D / 'lepakshi1/fear', 'हवा में|*लटका खंभा!*', 'लेपाक्षी के रहस्य · कहानी 1', dict(pos='bottom', hi=True, z=1.25, cy=.74)),
 'hi-lachit':    ('lachit', D / 'lachit/hook', 'तेज़ बुखार,|*सिर्फ़ 7 नावें*', 'अनसुने योद्धा · लाचित बरफुकन', dict(pos='bottom', hi=True)),
 'hi-d4':        ('dwarka-d4', D / 'd4/hook', 'एक घूँट पानी,|_एक श्राप_', 'द्वारका के रहस्य · कहानी 3', dict(pos='bottom', hi=True, z=1.12, cy=.62)),
 'hi-lepakshi2': ('lepakshi-2', D / 'lepakshi2/hook', 'दीवार पर|_किसकी आँखें?_', 'लेपाक्षी के रहस्य · कहानी 2', dict(pos='bottom', hi=True)),
 'hi-adalaj':    ('adalaj', D / 'adalaj/hook', 'सुल्तान ने|या *रानी ने?*', 'अडालज की वाव · गुजरात', dict(pos='bottom', hi=True, z=1.35, cy=.3)),
 'hi-d2':        ('dwarka-d2', D / 'd2/curse', 'माँ ने दिया|कृष्ण को _श्राप_', 'द्वारका के रहस्य · कहानी 4', dict(pos='bottom', hi=True)),
 'hi-d5':        ('dwarka-d5', D / 'd5/hook', 'एक मुट्ठी चावल,|*सोने का महल*', 'द्वारका के रहस्य · कहानी 5', dict(pos='bottom', hi=True)),
 'hi-d6':        ('dwarka-d6', D / 'd6/hook', 'गोपियाँ बनीं|*पीली मिट्टी?*', 'द्वारका के रहस्य · कहानी 6', dict(pos='bottom', hi=True)),
 'hi-d7':        ('dwarka-d7', D / 'd7/climb', 'बिना सीढ़ी,|*150 फ़ुट ऊपर*', 'द्वारका के रहस्य · कहानी 7', dict(pos='bottom', hi=True)),
 'hi-d8':        ('dwarka-d8', D / 'd8/shock', 'कृष्ण को लगा|_एक तीर_', 'द्वारका के रहस्य · कहानी 8', dict(pos='bottom', hi=True)),
 'hi-jhalkari':  ('jhalkari', D / 'jhalkari/hook', 'रानी के वेश में|*कौन थी?*', 'अनसुने योद्धा · झलकारी बाई', dict(pos='bottom', hi=True, z=1.15, cy=.35)),
 'hi-kailasa':   ('kailasa', D / 'kailasa/kokasa', 'एक चट्टान से|*पूरा मंदिर*', 'कैलाश मंदिर · एलोरा', dict(pos='bottom', hi=True)),
 'hi-matangini': ('matangini', D / 'matangini/hook', 'गोलियाँ लगीं,|*झंडा नहीं गिरा*', 'अनसुने योद्धा · मातंगिनी हाज़रा', dict(pos='bottom', hi=True, z=1.4, cy=.45)),
 'hi-hampi':     ('hampi', D / 'hampi/fire', 'रोम जितना शहर,|_खाली क्यों?_', 'हम्पी · विजयनगर', dict(pos='bottom', hi=True)),
 'hi-tirot':     ('tirot', D / 'tirot/doubt', 'तलवार पर|*नमक की क़सम*', 'अनसुने योद्धा · तिरोत सिंह', dict(pos='bottom', hi=True)),
 'hi-gaidinliu': ('gaidinliu', D / 'gaidinliu/lead', 'इस लड़की से|_डरे अंग्रेज़_', 'अनसुने योद्धा · रानी गाइदिन्ल्यू', dict(pos='bottom', hi=True, z=1.1, cy=.35)),
 'tilka':     ('en-tilka-kv', D / 'tilka/hook', 'AN ARROW|*OR A FEVER?*', 'TILKA MANJHI · TRUE STORY', dict(pos='bottom')),
 'chennamma': ('en-chennamma-kv', D / 'chennamma/hook', 'BEFORE JHANSI,|*A QUEEN AT WAR*', 'KITTUR CHENNAMMA · TRUE STORY', dict(pos='bottom')),
 'kanaklata': ('en-kanaklata-kv', D / 'kanaklata/hook', 'SEVENTEEN,|*FLAG IN HAND*', 'KANAKLATA BARUA · TRUE STORY', dict(pos='bottom')),
 'alluri':    ('en-alluri-kv', D / 'alluri/hook', 'A HOLY MAN|*RAIDS THE POLICE*', 'ALLURI SITARAMA RAJU · TRUE STORY', dict(pos='bottom')),
 'noor':      ('en-noor-kv', D / 'noor/hook', "TIPU'S DESCENDANT,|*A BRITISH SPY?*", 'NOOR INAYAT KHAN · TRUE STORY', dict(pos='bottom')),
 'pilecki':   ('en-pilecki-kv', D / 'pilecki/hook', 'HE GOT ARRESTED|*ON PURPOSE*', 'WITOLD PILECKI · TRUE STORY', dict(pos='bottom')),
 'asantewaa': ('en-asantewaa-kv', D / 'asantewaa/hook', 'A GOLDEN STOOL|*AND A QUEEN*', 'YAA ASANTEWAA · TRUE STORY', dict(pos='bottom')),
 'onoda':     ('en-onoda-kv', D / 'onoda/hook', 'THE WAR ENDED.|*HE FOUGHT 29 YEARS*', 'HIROO ONODA · TRUE STORY', dict(pos='bottom')),
 'hi-tilka':     ('tilka', D / 'tilka/hook', 'एक तीर या|*बुखार?*', 'अनसुने योद्धा · तिलका माँझी', dict(pos='bottom', hi=True)),
 'hi-chennamma': ('chennamma', D / 'chennamma/hook', 'झाँसी से पहले|*रानी की जंग*', 'अनसुने योद्धा · कित्तूर चेन्नम्मा', dict(pos='bottom', hi=True)),
 'hi-kanaklata': ('kanaklata', D / 'kanaklata/hook', 'सत्रह साल,|*हाथ में तिरंगा*', 'अनसुने योद्धा · कनकलता बरुआ', dict(pos='bottom', hi=True)),
 'hi-alluri':    ('alluri', D / 'alluri/hook', 'संन्यासी ने लूटे|*अंग्रेज़ी थाने*', 'अनसुने योद्धा · अल्लूरी सीताराम राजू', dict(pos='bottom', hi=True)),
 'hi-noor':      ('noor', D / 'noor/hook', 'टीपू की वंशज|*ब्रिटिश जासूस?*', 'अनसुने योद्धा · नूर इनायत ख़ान', dict(pos='bottom', hi=True)),
 'hi-pilecki':   ('pilecki', D / 'pilecki/hook', 'ख़ुद पकड़ा गया|*सच के लिए*', 'अनसुने योद्धा · विटोल्ड पिलेकी', dict(pos='bottom', hi=True)),
 'hi-asantewaa': ('asantewaa', D / 'asantewaa/hook', 'सोने की एक चौकी|*और एक रानी*', 'अनसुने योद्धा · या असांतेवा', dict(pos='bottom', hi=True)),
 'hi-onoda':     ('onoda', D / 'onoda/hook', 'युद्ध ख़त्म,|*फिर भी उनतीस साल*', 'अनसुने योद्धा · हिरू ओनोडा', dict(pos='bottom', hi=True)),
 'leprosy':   ('en-leprosy-kv', D / 'leprosy/hook', 'EVEN FAMILY LEFT.|*BUT WHY?*', 'LEPROSY · TRUE STORY', dict(pos='bottom')),
 'hi-leprosy': ('leprosy', D / 'leprosy/hook', 'अपनों ने भी छोड़ा|*पर क्यों?*', 'सच्ची कहानी · कुष्ठ रोग', dict(pos='bottom', hi=True)),
}
def crop(p, z=1.0, cx=.5, cy=.5):
    p = Path(p); up = p.parent / 'up' / (p.name + '.png')                 # prefer the 4x upscaled picture (sharp)
    im = Image.open(up if up.exists() else str(p) + '.png').convert('RGB'); s = max(W / im.width, H / im.height) * z
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(int(im.width * cx - W / 2), 0), im.width - W); y = min(max(int(im.height * cy - H / 2), 0), im.height - H)
    return im.crop((x, y, x + W, y + H))
def parse(line):
    """'PAID TO *BLAME FAT*' -> [('PAID', white), ('TO', white), ('BLAME', yel), ('FAT', yel)]"""
    res, col = [], WHITE
    for w in line.split(' '):
        start = w[:1] in '*_'; c = (YEL if w[0] == '*' else RED) if start else col
        if start: col = c
        res.append((w.strip('*_'), c))
        if w[-1:] in '*_': col = WHITE
    return res
def layout(lines, maxw=980, maxs=230):
    """size every line to fill the width (capped), return [(words, font, size)]"""
    out = []
    for ln in lines:
        ws = parse(ln); txt = ' '.join(w for w, _ in ws); s = maxs
        while s > 60 and font(s).getlength(txt) + s * .2 > maxw: s -= 4
        out.append((ws, s))
    m = min(s for _, s in out); out = [(ws, min(s, int(m * 1.35))) for ws, s in out]   # keep line sizes close to each other
    return out
def draw_line(d, ws, s, y):
    f = font(s); sp = f.getlength(' '); tw = sum(f.getlength(w) for w, _ in ws) + sp * (len(ws) - 1)
    x = (W - tw) / 2; st = max(6, int(s * (.07 if HI else .085)))
    for w, c in ws:
        d.text((x + s * .05, y + s * .06), w, font=f, fill=(0, 0, 0), stroke_width=st, stroke_fill=(0, 0, 0), anchor='ls')   # hard shadow
        d.text((x, y), w, font=f, fill=c, stroke_width=st, stroke_fill=(0, 0, 0), anchor='ls')
        x += f.getlength(w) + sp
def lh(ws, s):
    """(above, below) baseline for a line; English keeps the old fixed metric"""
    if not HI: return int(s * .86), 0
    b = font(s).getbbox(' '.join(w for w, _ in ws), anchor='ls'); return -b[1], max(b[3], 0)
def make(key):
    global HI
    folder, pic, hook, tag, o = C[key]; HI = o.get('hi', False)
    c = crop(pic, o.get('z', 1.0), o.get('cx', .5), o.get('cy', .5))
    c = ImageEnhance.Contrast(c).enhance(1.12); c = ImageEnhance.Color(c).enhance(1.15)
    c = c.filter(ImageFilter.UnsharpMask(2, 50, 3))
    yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H * .45) / (H * .62)) ** 2)
    dark = np.clip((r - .55) * 1.1, 0, .6)                                   # vignette
    L = layout(hook.split('|'), o.get('maxw', 980), o.get('maxs', 230))
    gap = 14 if not HI else 22; th = sum(sum(lh(ws, s)) + gap for ws, s in L) - gap; tagh = 70 if tag else 0
    pos = o.get('pos', 'bottom')
    if pos == 'top': y0 = TOP + 20 + tagh
    elif pos == 'mid': y0 = (H - th) // 2 - 40
    else: y0 = BOTTOM - 30 - th
    y0 += o.get('y', 0)
    band = np.clip(1 - np.abs(yy - (y0 + th / 2)) / (th / 2 + 330), 0, 1) ** 1.3 * .62   # soft dark band behind the words
    a = np.clip(np.maximum(dark, band), 0, .75)[..., None]
    c = Image.fromarray((np.asarray(c, np.float32) * (1 - a)).astype(np.uint8))
    d = ImageDraw.Draw(c)
    if tag:
        if HI: tag = tag.replace('·', '|')                                 # Noto Devanagari has no middle dot
        f = font(44 if not HI else 44, b'Condensed Bold'); tw = f.getlength(tag); tx = (W - tw) / 2; ty = y0 - tagh - 4
        d.rounded_rectangle((tx - 24, ty, tx + tw + 24, ty + 58), 14, fill=(200, 18, 18))
        if HI: d.text((W / 2, ty + 43), tag, font=f, fill=WHITE, anchor='ms')
        else: d.text((W / 2, ty + 29), tag, font=f, fill=WHITE, anchor='mm')
    y = y0
    for ws, s in L:
        a_, b_ = lh(ws, s); y += a_; draw_line(d, ws, s, y); y += b_ + gap
    OUT.mkdir(parents=True, exist_ok=True); c.save(OUT / f'{key}.jpg', quality=93)
    if '--dry' not in sys.argv:
        dst = SCHED / folder
        bk = dst / f'cover-{bak_name(folder)}.jpg'
        if not bk.exists() and (dst / 'cover.jpg').exists(): shutil.copy2(dst / 'cover.jpg', bk)
        c.save(dst / 'cover.jpg', quality=93)
    return c
def sheet(keys, name='covers_v2_sheet.jpg'):
    tw, th, cols = 270, 480, 8; rows = (len(keys) + cols - 1) // cols
    s = Image.new('RGB', (cols * tw, rows * (th + 30)), (30, 30, 30)); d = ImageDraw.Draw(s); f = font(24, b'Bold')
    for i, k in enumerate(keys):
        im = Image.open(OUT / f'{k}.jpg').resize((tw, th), Image.LANCZOS); x, y = (i % cols) * tw, (i // cols) * (th + 30)
        s.paste(im, (x, y)); d.text((x + 6, y + th + 2), k, font=f, fill='white')
    s.save(HERE / name, quality=88)
if __name__ == '__main__':
    keys = [a for a in sys.argv[1:] if not a.startswith('--')] or list(C)
    for k in keys: make(k)
    if '--sheet' in sys.argv: sheet(list(C) if len(keys) < 3 else keys)
    if '--hsheet' in sys.argv: sheet([k for k in C if k.startswith('hi-')], 'covers_v2_hindi_sheet.jpg')

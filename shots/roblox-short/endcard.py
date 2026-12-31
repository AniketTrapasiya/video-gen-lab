"""Clean 2D end card (sharp, no glow): python3 endcard.py <film folder> [--wide]  ->  <folder>/card/<last shot>.mp4 (finish.py prefers it)"""
import json, math, random, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parent; F = sys.argv[1]; H = R.parent / F; e = json.load(open(H / 'timeline.json'))[-1]; N = e['n']; WIDE = '--wide' in sys.argv; W, HH = (1920, 1080) if WIDE else (1080, 1920)
GOLD = (255, 205, 60); WHITE = (255, 255, 255); INK = (14, 13, 32)
CARDS = {'roblox-dream': ('star', GOLD, [('You still', 116, WHITE), ('remember him.', 116, WHITE), ('What was', 128, GOLD), ('his name?', 128, GOLD)]),
         'roblox-stars': ('star', GOLD, [('Would YOU', 128, WHITE), ('open it to save', 112, WHITE), ('the sun?', 164, GOLD)]),
         'roblox-zero': ('0', (120, 240, 150), [('Would YOU give up', 92, WHITE), ('magic to save', 118, WHITE), ('the world?', 158, GOLD)]),
         'roblox-dark': ('bulb', GOLD, [('Do you sleep', 124, WHITE), ('with the light', 124, WHITE), ('ON or OFF?', 154, GOLD)]),
         'roblox-undying': ('star', GOLD, [('Keep only', 128, WHITE), ('ONE MEMORY.', 112, GOLD), ('Which one?', 116, WHITE)]),
         'roblox-undying2': ('star', GOLD, [('If you forgot', 110, WHITE), ('everything, who', 110, WHITE), ('should REMIND', 112, GOLD), ('you?', 140, GOLD)]),
         'cringe': ('star', GOLD, [('What is the', 118, WHITE), ('CRINGIEST thing', 108, GOLD), ('you ever said?', 108, WHITE)]),
         'roblox-logout': ('on', (110, 235, 150), [('Who is', 140, WHITE), ('PLAYER 5?', 164, GOLD), ('Your guess?', 116, WHITE)]),
         'roblox-swap': ('star', GOLD, [('Switched', 150, WHITE), ('at birth?', 150, GOLD), ('Your guess?', 116, WHITE)])}
icon, col, lines = CARDS[F]; font = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/lato/Lato-Black.ttf', s)
def pop(t, a, d=.35):
    x = min(1, max(0, (t - a) / d)); return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2
def sprite(w, h, draw):
    im = Image.new('RGBA', (w * 2, h * 2)); draw(ImageDraw.Draw(im), 2); return im
def put(bg, sp, x, y, s=1.0, rot=0):
    if s <= .02: return
    q = sp.resize((max(1, int(sp.width * s / 2)), max(1, int(sp.height * s / 2))), Image.LANCZOS); q = q.rotate(rot, Image.BICUBIC, expand=True) if rot else q; bg.alpha_composite(q, (int(x - q.width / 2), int(y - q.height / 2))) if x - q.width / 2 >= 0 and y - q.height / 2 >= 0 else bg.paste(q, (int(x - q.width / 2), int(y - q.height / 2)), q)
def words(s, z, c): return sprite(int(font(z).getlength(s)) + 40, int(z * 1.5), lambda d, k: d.text(((font(z).getlength(s) + 40) / 2 * k, z * .75 * k), s, font=font(z * k), fill=c, anchor='mm'))
def star(d, k):
    p = lambda r, o=0: [(200 * k + r * k * (1 if i % 2 == 0 else .5) * math.sin(i * math.pi / 5), (205 + o) * k - r * k * (1 if i % 2 == 0 else .5) * math.cos(i * math.pi / 5)) for i in range(10)]
    d.polygon(p(180, 14), fill=(190, 130, 20)); d.polygon(p(180), fill=col)
def zero(d, k): f = font(380 * k); d.text((200 * k, 214 * k), '0', font=f, fill=(40, 140, 75), anchor='mm'); d.text((200 * k, 200 * k), '0', font=f, fill=col, anchor='mm')
def bulb(on):
    c = col if on else (92, 92, 130)
    def g(d, k):
        r = lambda *b, **q: d.rounded_rectangle([v * k for v in b], **q)
        r(95, 40, 305, 250, radius=70 * k, fill=c); r(145, 230, 255, 290, radius=8 * k, fill=c); r(140, 296, 260, 322, radius=10 * k, fill=(190, 190, 215)); r(150, 330, 250, 356, radius=10 * k, fill=(150, 150, 180))
    return sprite(400, 400, g)
def online(d, k): d.ellipse((40 * k, 54 * k, 360 * k, 374 * k), fill=(40, 140, 75)); d.ellipse((40 * k, 40 * k, 360 * k, 360 * k), fill=col); d.arc((125 * k, 125 * k, 275 * k, 275 * k), -55, 235, fill=WHITE, width=30 * k); d.line((200 * k, 100 * k, 200 * k, 200 * k), fill=WHITE, width=30 * k)
IC = {'on': lambda: [sprite(400, 420, online)] * 2, 'star': lambda: [sprite(400, 420, star)] * 2, '0': lambda: [sprite(400, 420, zero)] * 2, 'bulb': lambda: [bulb(0), bulb(1)]}[icon]()
panel = sprite(960, 700, lambda d, k: (d.rounded_rectangle((0, 0, 960 * k - 1, 700 * k - 1), 44 * k, fill=GOLD), d.rounded_rectangle((12 * k, 12 * k, 948 * k, 688 * k), 34 * k, fill=(32, 28, 72))))
btn = sprite(840, 160, lambda d, k: (d.rounded_rectangle((0, 14 * k, 840 * k - 1, 160 * k - 1), 36 * k, fill=(190, 130, 20)), d.rounded_rectangle((0, 0, 840 * k - 1, 146 * k), 36 * k, fill=GOLD), d.text((420 * k, 72 * k), 'Tell us in the comments', font=font(66 * k), fill=INK, anchor='mm')))
T = [words(*l) for l in lines]; r = random.Random(4); B = [(r.uniform(40, W - 40), r.uniform(0, HH + 200), r.randint(22, 58), r.uniform(70, 190), r.uniform(-50, 50), r.choice([(58, 50, 120), (70, 58, 140), (46, 60, 120), tuple(int(v * .45 + 20) for v in col)])) for _ in range(34)]
BS = [sprite(b[2], b[2], lambda d, k, b=b: d.rounded_rectangle((0, 0, b[2] * k - 1, b[2] * k - 1), b[2] * k // 6, fill=b[5])) for b in B]
base = Image.new('RGBA', (1, HH)); [base.putpixel((0, y), (int(24 - 8 * y / HH), int(20 - 6 * y / HH), int(58 - 18 * y / HH), 255)) for y in range(HH)]; base = base.resize((W, HH))
if F.startswith('roblox-undying'):   # light film: sky-blue to peach card, pastel cubes
    base = Image.new('RGBA', (1, HH)); [base.putpixel((0, y), (int(90 + 165 * y / HH), int(170 + 40 * y / HH), int(255 - 70 * y / HH), 255)) for y in range(HH)]; base = base.resize((W, HH))
    BS = [sprite(b[2], b[2], lambda d, k, b=b, c=c: d.rounded_rectangle((0, 0, b[2] * k - 1, b[2] * k - 1), b[2] * k // 6, fill=c)) for b, c in zip(B, [(255, 255, 255), (255, 214, 90), (255, 150, 190), (150, 240, 200)] * 9)]
LY = (820, 960, 1105, 1245) if len(T) == 4 else (770, 945, 1140)
XI, YI, XP, YP, YB = (400, 540, 1210, 430, 930) if WIDE else (540, 400, 540, 1010 if len(T) == 4 else 960, 1490 if len(T) == 4 else 1450)
if WIDE: LY = [y - (1032 if len(T) == 4 else 955) + YP for y in LY]
LY = LY if WIDE or len(T) != 4 else [y - 22 for y in LY]
(H / 'card').mkdir(exist_ok=True); out = H / 'card' / f"{e['id']}{'-wide' if WIDE else ''}.mp4"
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-video_track_timescale', '15360', str(out)], stdin=subprocess.PIPE)
for f in range(N):
    t = f / 30; im = base.copy()
    for b, s in zip(B, BS): put(im, s, b[0], (b[1] - b[3] * t) % (HH + 200) - 100, 1, b[4] * t + b[4])
    on = icon != 'bulb' or t % 1.2 > .5
    put(im, IC[on], XI, YI + 14 * math.sin(t * 3), pop(t, -.2) * (1.35 if WIDE else 1) * (1 + .03 * math.sin(t * 6)), 7 * math.sin(t * 2.4)); put(im, panel, XP, YP, pop(t, -.3) * (1 + .012 * t / 3.6))
    for i, s in enumerate(T): put(im, s, XP, LY[i], pop(t, .05 + .16 * i) * (1 + (.045 * max(0, math.sin((t - .8) * 5)) if i == len(T) - 1 and t > .8 else .012 * t / 3.6)))
    put(im, btn, XP, YB, pop(t, .5) * (1 + (.03 * math.sin((t - .9) * 6) if t > .9 else 0))); p.stdin.write(im.convert('RGB').tobytes())
p.stdin.close(); assert p.wait() == 0; print(out, N)

"""python3 poster_en.py [ep ...]: English click covers (1080x1920) -> posters/en/<ep>.jpg, copied to scheduled/en-<ep>-kv/cover.jpg.
Same layout as poster_d.py (Hindi), with Noto Sans Bold and lines that shrink to fit."""
import shutil, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
from poster_d import HERE, W, H, pic
F = '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
OUT = HERE / 'posters' / 'en'; SCHED = Path.home() / '.local/share/video-gen-lab/scheduled'
def text(d, xy, t, size, fill, stroke=14, anchor='mm', sc='black', maxw=W - 140):
    f = ImageFont.truetype(F, size)
    while size > 30 and d.textlength(t, font=f) + 2 * stroke > maxw:     # shrink a line that would run off the poster
        size -= 4; f = ImageFont.truetype(F, size)
    d.text(xy, t, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc, anchor=anchor)
def badge(d, t):
    f = ImageFont.truetype(F, 70); w = int(d.textlength(t, font=f)) + 80
    d.rounded_rectangle((50, 70, 50 + w, 190), 28, fill=(210, 20, 20)); text(d, (50 + w // 2, 128), t, 70, 'white', 0)
def save(name, c):
    OUT.mkdir(parents=True, exist_ok=True); c.save(OUT / f'{name}.jpg', quality=92)
    dst = SCHED / f'en-{name}-kv'
    if dst.is_dir(): shutil.copy(OUT / f'{name}.jpg', dst / 'cover.jpg')
def poster(name, top, bottom, bdg, line1, line2, t1, t2, s2=190, focus=.2, bfocus=.4):
    a = pic(top, W, 1250, focus); b = pic(bottom, W, 1100, bfocus)
    c = Image.new('RGB', (W, H)); c.paste(b, (0, H - 1100))
    m = np.ones((1250, W), np.float32); m[900:] = np.linspace(1, 0, 350)[:, None]
    c.paste(a, (0, 0), Image.fromarray((m * 255).astype(np.uint8)))
    c = ImageEnhance.Contrast(c).enhance(1.15)
    sh = Image.new('L', (W, H), 0); dd = ImageDraw.Draw(sh); dd.rectangle((0, 920, W, 1420), fill=170); sh = sh.filter(ImageFilter.GaussianBlur(60))
    c = Image.composite(Image.new('RGB', (W, H)), c, sh)
    d = ImageDraw.Draw(c); badge(d, bdg)
    text(d, (W // 2, 1015), t1, 104, (255, 214, 60), 16)
    text(d, (W // 2, 1250), t2, s2, (255, 60, 40), 18)
    text(d, (W // 2, 1440), line1, 76, 'white', 10)
    d.rounded_rectangle((90, 1530, W - 90, 1660), 30, fill=(0, 0, 0)); text(d, (W // 2, 1594), line2, 66, (255, 214, 60), 0, maxw=W - 240)
    save(name, c)
def lep1():   # the whole hanging pillar stays visible, as in poster_lep1.py
    im = Image.open(HERE / 'pics/lepakshi1/up/hook.png').convert('RGB').resize((W, H), Image.LANCZOS)
    c = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(40))).enhance(.45)
    s = .68; w, h = int(W * s), int(H * s); a = im.resize((w, h), Image.LANCZOS)
    m = np.ones((h, w), np.float32); e = 110; r = np.linspace(0, 1, e); m[:, :e] *= r; m[:, -e:] *= r[::-1]; m[-150:] *= np.linspace(1, 0, 150)[:, None]
    c.paste(a, ((W - w) // 2, 0), Image.fromarray((m * 255).astype(np.uint8))); c = ImageEnhance.Contrast(c).enhance(1.15); d = ImageDraw.Draw(c)
    badge(d, 'PART 1')
    text(d, (540, 1300), 'LEPAKSHI TEMPLE', 104, (255, 214, 60), 16); text(d, (540, 1490), 'HANGING PILLAR', 170, (255, 60, 40), 18)
    d.rounded_rectangle((90, 1620, 990, 1750), 30, fill=(0, 0, 0)); text(d, (540, 1684), 'How does it stand?', 70, (255, 214, 60), 0, maxw=W - 240)
    save('lepakshi1', c)
DW = 'SECRETS OF DWARKA'; UW = 'UNSUNG HEROES'
P = dict(
    b1=lambda: poster('b1', 'b1/face', 'b1/hook', 'PART 1', 'No one may stay after sunset', 'What did the princess see?', "INDIA'S MOST HAUNTED", 'BHANGARH FORT', focus=.15),
    b2=lambda: poster('b2', 'b2/curse', 'b2/night', 'PART 2', "A sorcerer's dying curse", 'Would you go there at night?', 'THE CURSE OF', 'BHANGARH', s2=220, focus=.15),
    k1=lambda: poster('k1', 'k1/brave', 'k1/hook', 'PART 1', 'One boy, 1200 lives', 'Could he save them all?', 'KONARK SUN TEMPLE', 'ONE NIGHT LEFT', focus=.15, bfocus=.2),
    k2=lambda: poster('k2', 'k2/climb', 'k2/done', 'PART 2', 'Midnight. The last stone.', 'What did the boy do?', 'KONARK SUN TEMPLE', 'DHARMAPADA', focus=.05),
    d3=lambda: poster('d3', 'd3/hook', 'd3/walls', 'EP 1', 'A city found under the sea', "Is it Krishna's Dwarka?", DW, 'LOST DWARKA', focus=.3),
    d1=lambda: poster('d1', 'd1/hook', 'd1/city', 'EP 2', 'Built in a single night', 'Why did the sea give land?', DW, 'GOLDEN CITY', focus=.3),
    abbakka=lambda: poster('abbakka', 'abbakka/hook', 'abbakka/sea', 'TRUE STORY', '200 soldiers vs Portugal', 'How did one queen win?', UW, 'RANI ABBAKKA'),
    lepakshi1=lep1,
    lachit=lambda: poster('lachit', 'lachit/hook', 'lachit/swarm', 'TRUE STORY', 'High fever. Only 7 boats.', 'What did he do next?', UW, 'LACHIT BORPHUKAN'),
    d4=lambda: poster('d4', 'd4/hook', 'd4/temple', 'EP 3', 'One sip of water, one curse', 'Why far from Krishna?', DW, "RUKMINI'S CURSE"),
    lepakshi2=lambda: poster('lepakshi2', 'lepakshi2/hook', 'lepakshi2/mandapa', 'PART 2', 'Two red marks on a wall', 'Whose eyes are they?', 'LEPAKSHI TEMPLE', 'THE EYE MARKS'),
    adalaj=lambda: poster('adalaj', 'adalaj/hook', 'adalaj/built', 'TRUE STORY', '5 floors under the ground', 'A sultan, or a queen?', "GUJARAT'S MYSTERY", 'ADALAJ STEPWELL'),
    d2=lambda: poster('d2', 'd2/hook', 'd2/fight', 'EP 4', 'Why curse Lord Krishna?', 'Did the curse come true?', DW, "A MOTHER'S CURSE"),
    d5=lambda: poster('d5', 'd5/hook', 'd5/palace', 'EP 5', 'One fistful of rice', 'How did his fate change?', DW, "SUDAMA'S RICE"),
    d6=lambda: poster('d6', 'd6/hook', 'd6/raas', 'EP 6', 'Gopis and the yellow clay', 'Did they turn to clay?', DW, 'GOPI TALAV'),
    d7=lambda: poster('d7', 'd7/hook', 'd7/temple', 'EP 7', 'A 52 yard flag, changed daily', 'Who climbs up there?', DW, 'DWARKA FLAG'),
    d8=lambda: poster('d8', 'd8/hook', 'd8/sky', 'EP 8', 'One hunter, one arrow', 'What secret did it hold?', DW, "KRISHNA'S LAST DAY"),
    jhalkari=lambda: poster('jhalkari', 'jhalkari/hook', 'jhalkari/fort', 'TRUE STORY', 'Disguised as the queen', 'What is the truth?', UW, 'JHALKARI BAI'),
    kailasa=lambda: poster('kailasa', 'kailasa/hook', 'kailasa/trench', 'TRUE STORY', 'One rock, one whole temple', 'How was it built?', 'ELLORA MYSTERY', 'KAILASA TEMPLE'),
    matangini=lambda: poster('matangini', 'matangini/hook', 'matangini/march', 'TRUE STORY', 'Guns ahead, flag in hand', 'Why not let go?', UW, 'MATANGINI HAZRA'),
    hampi=lambda: poster('hampi', 'hampi/hook', 'hampi/ruins', 'TRUE STORY', 'A city as big as Rome', 'Why did it empty?', 'VIJAYANAGARA MYSTERY', 'HAMPI', s2=250),
    tirot=lambda: poster('tirot', 'tirot/hook', 'tirot/hills', 'TRUE STORY', 'Salt on a sword, a promise', 'Was the promise kept?', UW, 'TIROT SING'),
    gaidinliu=lambda: poster('gaidinliu', 'gaidinliu/hook', 'gaidinliu/hills', 'TRUE STORY', 'Sixteen, and jailed for life', 'Why did the British fear her?', UW, 'RANI GAIDINLIU'),
    q1=lambda: poster('q1', 'q1/face', 'q1/fort', 'PART 1', 'She became a living torch', "What was Kuyili's plan?", 'THE FORGOTTEN WARRIOR', 'KUYILI', s2=250, focus=.1),
    q2=lambda: poster('q2', 'q2/ghee', 'q2/boom', 'PART 2', 'Flower baskets, swords inside', 'Why was she forgotten?', 'SIVAGANGA, 1780', 'KUYILI', s2=250, focus=.1),
    p1=lambda: poster('p1', 'p1/vow', 'p1/hook', 'PART 1', '300 warriors vs thousands', 'Can they hold the pass?', 'BAJI PRABHU', 'PAVAN KHIND', focus=.1),
    p2=lambda: poster('p2', 'p2/wound', 'p2/line', 'PART 2', 'Three cannons, one promise', 'Would you hold the pass?', 'BAJI PRABHU', 'PAVAN KHIND', focus=.1))
if __name__ == '__main__':
    for k in sys.argv[1:] or P: P[k]()

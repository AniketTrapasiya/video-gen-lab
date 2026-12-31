"""Kinetic captions and titles as an ASS subtitle file (burned in with ffmpeg -vf ass=...).

Timing numbers borrowed from OpenMotion's caption-styling / electric-impact-type / velocity-lines
recipes (re-implemented here):
  pop     2-3 words per chunk, chunks change only at phrase ends; the spoken word turns yellow
          (#FFE14D) and pops 80% -> 108% -> 100% in ~180 ms.
  marker  like pop, but a coloured box wipes in behind KEY words in ~200 ms (words listed in `keys`).
  punch   a big title punches in at 108% and settles to 100% in 250 ms, then shifts white -> red
          over 300 ms (for impact words: place names, "पकड़े गए", numbers).
  slide   a title slides in from the side over 220 ms with motion blur, then snaps still.

Everything sits inside the Shorts safe zone (centre 900x1400 of 1080x1920; bottom 320 px empty).

    from captions import Subs
    s = Subs()
    s.words(line_start, words, style='pop', keys={'हज़ारों'})   # words = [{'w','s','e'}] relative to line_start
    s.punch('घोड़खिंड', 74.5, 76.6)
    s.write('subs.ass')
"""
from PIL import ImageFont

W, H = 1080, 1920
DEVA = '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf'
YELLOW = '&H004DE1FF&'   # #FFE14D in ASS BGR
WHITE = '&H00FFFFFF&'
RED = '&H003838FF&'      # #FF3838
BOX = '&H002E7BFF&'      # warm orange box for marker
CAP_Y = 1330             # caption baseline-ish (centre); keeps clear of the bottom 320 px
MAX_CHARS = 18           # a chunk is at most ~18 characters (one line) and 3 words


def ts(t):
    t = max(0.0, t)
    return f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'


def _clean(w):
    return w.strip(' ,.:;!?।…"\'')


class Subs:
    def __init__(self, font_size=92, font='Noto Sans Devanagari', file=DEVA):
        self.size = font_size
        self.font = font
        self.ev = []
        a, d = ImageFont.truetype(file, font_size).getmetrics()
        self._k = font_size / (a + d)          # libass scales the font so ascent+descent = font size
        self._pil = ImageFont.truetype(file, max(8, round(font_size * self._k)))

    # ---------- word captions ----------
    def _chunks(self, words):
        out, cur = [], []
        for w in words:
            txt = ' '.join(_clean(x['w']) for x in cur + [w])
            if cur and (len(cur) == 3 or len(txt) > MAX_CHARS):
                out.append(cur)
                cur = []
            cur.append(w)
            if w['w'].rstrip()[-1:] in ',.!?।…:':   # phrase end: change chunk here
                out.append(cur)
                cur = []
        if cur:
            out.append(cur)
        return out

    def words(self, at, words, style='pop', keys=(), end=None):
        chunks = self._chunks(words)
        for ci, ch in enumerate(chunks):
            c_end = at + (chunks[ci + 1][0]['s'] if ci + 1 < len(chunks) else (end - at if end else ch[-1]['e'] + .25))
            texts = [_clean(x['w']) for x in ch]
            full = ' '.join(texts)
            tw = self._pil.getlength(full)
            for k, w in enumerate(ch):
                a = at + w['s']
                b = at + ch[k + 1]['s'] if k + 1 < len(ch) else c_end
                parts = []
                for j, t in enumerate(texts):
                    if j == k:
                        # pop: 80% -> 108% (0-110 ms) -> 100% (110-180 ms)
                        parts.append('{\\c' + YELLOW + '\\fscx80\\fscy80\\t(0,110,\\fscx108\\fscy108)\\t(110,180,\\fscx100\\fscy100)}' + t + '{\\c' + WHITE + '\\fscx100\\fscy100}')
                    else:
                        parts.append(t)
                self.ev.append((1, a, b, 'Cap', f'{{\\an5\\pos({W // 2},{CAP_Y})}}' + ' '.join(parts)))
                if style == 'marker' and texts[k] in keys:
                    # box behind the key word, wiped in left->right over 200 ms
                    pre = ' '.join(texts[:k]) + (' ' if k else '')
                    x0 = W / 2 - tw / 2 + self._pil.getlength(pre) - 16
                    ww = self._pil.getlength(texts[k]) + 32
                    hh = self.size * self._k * 1.05
                    y0 = CAP_Y - 4 - hh / 2
                    box = f'm 0 0 l {ww:.0f} 0 {ww:.0f} {hh:.0f} 0 {hh:.0f}'
                    clip_a = f'\\clip({x0:.0f},{y0:.0f},{x0 + 1:.0f},{y0 + hh:.0f})\\t(0,200,\\clip({x0:.0f},{y0:.0f},{x0 + ww:.0f},{y0 + hh:.0f}))'
                    self.ev.append((0, a, b, 'Box', f'{{\\an7\\pos({x0:.0f},{y0:.0f})\\1c{BOX}{clip_a}\\p1}}{box}{{\\p0}}'))
        return self

    # ---------- titles ----------
    def punch(self, text, a, b, y=760, size=170):
        """Impact title: punch 108% -> 100% in 250 ms, then white -> red over 300 ms."""
        tag = (f'{{\\an5\\pos({W // 2},{y})\\fs{size}\\fscx108\\fscy108\\t(0,250,\\fscx100\\fscy100)'
               f'\\c{WHITE}\\t(250,550,\\c{RED})\\fad(0,150)}}')
        self.ev.append((3, a, b, 'Title', tag + text))
        # a white flash frame behind (60 ms) helps the hit
        self.ev.append((2, a, a + .07, 'Flash', f'{{\\an7\\pos(0,0)\\1c&HFFFFFF&\\alpha&H60&\\p1}}m 0 0 l {W} 0 {W} {H} 0 {H}{{\\p0}}'))
        return self

    def slide(self, text, a, b, y=700, size=120, from_left=True):
        """Speed title: slides in over 220 ms with motion blur, snaps still, fades out."""
        x1 = W // 2
        x0 = -400 if from_left else W + 400
        tag = (f'{{\\an5\\move({x0},{y},{x1},{y},0,220)\\fs{size}\\blur14\\t(160,260,\\blur0)\\fad(0,150)}}')
        self.ev.append((3, a, b, 'Title', tag + text))
        return self

    def write(self, path):
        def st(name, size, col, outline, shadow=3, bold=1, border=1):
            return (f'Style: {name},{self.font},{size},{col},{col},&H00000000,&H90000000,{bold},0,0,0,100,100,0,0,'
                    f'{border},{outline},{shadow},5,60,60,0,1\n')
        head = ('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n'
                '[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, '
                'Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, '
                'Alignment, MarginL, MarginR, MarginV, Encoding\n'
                + st('Cap', self.size, WHITE, 7) + st('Box', self.size, BOX, 0, 0) + st('Title', 170, WHITE, 9, 4)
                + st('Flash', 10, '&H00FFFFFF&', 0, 0)
                + '\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n')
        lines = [f'Dialogue: {l},{ts(a)},{ts(b)},{s},,0,0,0,,{txt}' for l, a, b, s, txt in sorted(self.ev, key=lambda e: (e[1], e[0]))]
        with open(path, 'w') as f:
            f.write(head + '\n'.join(lines) + '\n')
        return path

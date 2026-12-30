"""Render an episode: each drawn still gets a camera move + effects (rain, dust, glow, speed lines, impact flash, shake, hush),
hard anime cuts, ElevenLabs lines, a synthesised score per mood, hits/whooshes, Hindi captions, title and end cards."""
import re, subprocess, wave
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from engine import HERE, ROOT, ep, take, pic, shot_lines

SR, FPS, W, H = 48000, 30, 1920, 1080
LEAD, GAP, TAIL = 0.2, 0.15, 0.35
DEVA = '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf'


def pcm(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ar', str(SR), '-ac', '1', '-f', 's16le', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    idx = np.where(np.abs(a) > 0.01)[0]
    if len(idx): a = a[max(0, idx[0] - 600): idx[-1] + 2400]
    return a / max(1e-6, np.abs(a).max()) * 0.85


def timeline(e, lang='hi'):
    out, t = [], 0.0
    for i, sh in enumerate(e.SHOTS):
        auds = [(who, text, pcm(take(who, text, lang))) for who, text in shot_lines(sh, lang)]
        need = LEAD + sum(len(a) / SR + GAP for *_, a in auds) + TAIL if auds else 0
        dur = round(max(need, min(sh.get("sec", 1.8), 2.6)), 2)
        placed, st = [], t + LEAD
        for who, text, a in auds:
            placed.append((st, who, text, a)); st += len(a) / SR + GAP
        out.append(dict(i=i, t=t, dur=dur, placed=placed, lang=lang, **sh)); t += dur
    return out, t


# ---------- pictures ----------
def source(name, i):
    up = HERE / 'pics' / name / 'up' / f'{i:02d}.png'
    if up.exists(): return Image.open(up).convert('RGB')
    im = Image.open(pic(name, i)).convert('RGB').resize((2496, 1404), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(2, 80, 2))


def rain_layer(seed, n, length, bright):
    rng = np.random.default_rng(seed); im = Image.new('L', (W + 300, H * 2), 0); d = ImageDraw.Draw(im)
    for _ in range(n):
        x, y = rng.uniform(0, W + 300), rng.uniform(0, H * 2); L = length * rng.uniform(.6, 1.3)
        d.line([(x, y), (x + .12 * L, y + L)], fill=int(bright * rng.uniform(.5, 1)), width=2 if length > 100 else 1)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(.6)), np.float32) / 255


def speed_lines(seed):
    rng = np.random.default_rng(seed); im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
    cx, cy = W / 2, H / 2
    for _ in range(140):
        a = rng.uniform(0, 2 * np.pi); r0 = rng.uniform(380, 620); r1 = r0 + rng.uniform(500, 1400); w = rng.uniform(.004, .014)
        d.polygon([(cx + r0 * np.cos(a), cy + r0 * np.sin(a)), (cx + r1 * np.cos(a - w), cy + r1 * np.sin(a - w)),
                   (cx + r1 * np.cos(a + w), cy + r1 * np.sin(a + w))], fill=int(rng.uniform(140, 255)))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(1)), np.float32) / 255


def blob(r):
    y, x = np.mgrid[-r:r + 1, -r:r + 1]; return np.clip(1 - np.sqrt(x * x + y * y) / r, 0, 1) ** 1.6


def text_card(lines, colour=(120, 230, 255)):
    im = Image.new('RGB', (W, H), (4, 6, 12)); d = ImageDraw.Draw(im)
    y = H * .36
    for txt, size in lines:
        f = ImageFont.truetype(DEVA, size); w = d.textlength(txt, font=f)
        d.text(((W - w) / 2, y), txt, font=f, fill=colour if size > 100 else (230, 235, 245)); y += size * 1.35
    glow = im.filter(ImageFilter.GaussianBlur(18))
    return np.maximum(np.asarray(im, np.float32), np.asarray(glow, np.float32) * 1.6)


def render(job):
    name, s, out = job
    n = max(1, int(round(s['dur'] * FPS))); fx = s.get('fx', ''); seed = s['i'] * 7 + 3
    rng = np.random.default_rng(seed)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p', str(out)], stdin=subprocess.PIPE)
    if s.get('title') or s.get('end'):
        e = ep(name)
        en = s.get('lang') == 'en'
        if s.get('title'): card = text_card([(e.TITLE_EN if en else e.TITLE, 230 if en else 260), (e.EP_EN if en else e.EP, 64)])
        else: card = text_card([(e.NEXT_EN if en else e.NEXT, 84), ('LIKE & SUBSCRIBE' if en else 'लाइक करें और सब्सक्राइब करें', 52)], (255, 210, 120))
        for f in range(n):
            u = f / n; a = min(1, u * 4) * min(1, (1 - u) * 5)
            fr = card * a * (1 + .06 * np.sin(f * .7)); ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
        ff.stdin.close(); ff.wait(); return out
    img = source(name, s.get('src', s['i'])); iw, ih = img.size
    # camera
    kind = 'punch' if fx in ('flash', 'zoom') else 'pan' if fx == 'speed' else 'push'
    if kind == 'pan':
        d = 1 if s['i'] % 2 else -1; z0 = z1 = 1.18; c0, c1 = (.5 - .07 * d, .5), (.5 + .07 * d, .5)
    elif kind == 'punch':
        z0, z1 = 1.0, 1.22; c0 = c1 = (.5 + rng.uniform(-.04, .04), .48)
    else:
        z0, z1 = (1.02, 1.16) if s['i'] % 3 else (1.16, 1.03)
        c0 = (.5 + rng.uniform(-.05, .05), .5 + rng.uniform(-.04, .04)); c1 = (.5 + rng.uniform(-.05, .05), .48)
    rain = [(rain_layer(seed, 900, 150, 150), 1500, .5), (rain_layer(seed + 9, 1400, 70, 110), 1000, .4)] if fx == 'rain' else []
    lines_ = speed_lines(seed) if fx == 'speed' else None
    parts = None
    if fx in ('dust', 'sparkle', 'glow'):
        k = 60; parts = dict(x=rng.uniform(0, W, k), y=rng.uniform(0, H, k), r=rng.integers(3, 9, k), vy=rng.uniform(-40, -8, k),
                             ph=rng.uniform(0, 6.3, k), sp=rng.uniform(.6, 1.8, k))
        tint = {'dust': (220, 230, 255), 'sparkle': (255, 220, 160), 'glow': (120, 230, 255)}[fx]
        blobs = {r: blob(r) for r in range(3, 10)}
    glyph = None
    if s.get('letter'):   # the burned letter क, drawn by us (Anima writes Latin letters)
        gi = Image.new('L', (W, H), 0); ImageDraw.Draw(gi).text((W * .5, H * .5), 'क', font=ImageFont.truetype(DEVA, 300), fill=255, anchor='mm')
        core = np.asarray(gi, np.float32) / 255; glyph = (core, np.asarray(gi.filter(ImageFilter.GaussianBlur(22)), np.float32) / 255)
    fog = None
    if fx == 'hush':
        f0 = rng.random((27, 48)).astype(np.float32)
        fog = np.asarray(Image.fromarray((f0 * 255).astype(np.uint8)).resize((W * 2, H), Image.BICUBIC), np.float32) / 255
    for f in range(n):
        t = f / FPS; u = f / max(1, n - 1)
        if kind == 'punch': e_ = 1 - (1 - min(1, t / .22)) ** 3; z = z0 + (z1 - z0) * (e_ * .8 + u * .2)
        else: e_ = u * u * (3 - 2 * u) * .5 + u * .5; z = z0 + (z1 - z0) * e_
        cx = c0[0] + (c1[0] - c0[0]) * (u if kind == 'pan' else e_); cy = c0[1] + (c1[1] - c0[1]) * e_
        sx = sy = 0.0
        if fx in ('flash', 'shake'):
            amp = 26 * np.exp(-t * 5); sx, sy = amp * np.sin(t * 71), amp * np.cos(t * 57)
        elif fx == 'speed': sx, sy = 4 * np.sin(t * 90), 4 * np.cos(t * 77)
        cw, ch = iw / z, ih / z
        x0 = min(max(cx * iw - cw / 2 + sx * iw / W, 0), iw - cw); y0 = min(max(cy * ih - ch / 2 + sy * ih / H, 0), ih - ch)
        fr = np.asarray(img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)), np.float32)
        fr *= 1 + .03 * np.sin(t * 1.4 + seed)
        if fx == 'flash' and f < 4:
            fr = 255 - fr if f in (1, 2) else fr * .2 + 230
        if fx == 'glow':
            g = .5 + .5 * np.sin(t * 3); fr += np.array([10, 30, 45], np.float32) * g
        for lay, speed, op in rain:
            off = int(t * speed) % (lay.shape[0] - H); ox = int(t * 40) % 300
            m = lay[off:off + H, ox:ox + W]; fr += (255 - fr) * (m * op)[..., None] * .55
        if lines_ is not None:
            m = np.roll(lines_, int(f * 37) % W, axis=1) if False else lines_
            fr += (255 - fr) * (m * (.55 + .2 * np.sin(f * 2.1)))[..., None]
        if fog is not None:
            ox = int(t * 60) % W; m = fog[:, ox:ox + W]
            k = min(1, .35 + u * .5); grey = fr.mean(axis=2, keepdims=True)
            fr = fr * (1 - k * .8) + grey * k * .8
            fr = fr * (1 - m[..., None] * .45 * k) + 175 * m[..., None] * .45 * k
        if parts is not None:
            for j in range(len(parts['x'])):
                px = parts['x'][j] + 18 * np.sin(t * parts['sp'][j] + parts['ph'][j]); py = (parts['y'][j] + parts['vy'][j] * t) % H
                r = int(parts['r'][j]); b = blobs[r]; a = .35 + .35 * np.sin(t * 2 * parts['sp'][j] + parts['ph'][j])
                xa, ya = int(px) - r, int(py) - r
                if xa < 0 or ya < 0 or xa + 2 * r + 1 > W or ya + 2 * r + 1 > H: continue
                fr[ya:ya + 2 * r + 1, xa:xa + 2 * r + 1] += b[..., None] * a * np.array(tint, np.float32)
        if glyph is not None:
            pulse = .75 + .25 * np.sin(t * 4)
            fr += glyph[1][..., None] * np.array([60, 220, 255], np.float32) * 1.4 * pulse
            fr = fr * (1 - glyph[0][..., None] * pulse) + glyph[0][..., None] * pulse * np.array([200, 255, 255], np.float32)
        ff.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
    return out


# ---------- sound ----------
def score(tl, total, path):
    """One continuous cinematic piece at a steady tempo: D minor theme (i-VI-III-VII), layers rise and fall with each shot's mood."""
    import sys; sys.path.insert(0, str(ROOT / 'audio-lib'))
    from fsynth import Band, write_wav
    b = Band(str(ROOT / 'audio-lib/GeneralUser-GS.sf2'), sr=SR)
    # 0 strings pad, 1 piano, 2 staccato strings, 3 cello, 4 brass, 5 choir, 6 taiko, 7 timpani, 8 solo strings (melody)
    for ch, p in ((0, 48), (1, 0), (2, 45), (3, 42), (4, 61), (5, 52), (6, 116), (7, 47), (8, 40)): b.prog(ch, p)
    for ch, v in ((0, 78), (1, 80), (2, 70), (3, 86), (4, 74), (5, 66), (6, 110), (7, 96), (8, 84), (9, 96)):
        b.cc(ch, 7, v); b.cc(ch, 91, 95)
    LEVEL = {'calm': 1, 'warm': 1, 'sad': 1, 'cliff': 1, 'tension': 2, 'rise': 3, 'fight': 4, 'hit': 4}
    def mood_at(t):
        for s in tl:
            if s['t'] <= t < s['t'] + s['dur']: return s.get('mood', 'calm')
        return 'cliff'
    bpm = 92; beat = 60 / bpm; bar = beat * 4
    minor = [(50, (0, 3, 7)), (46, (0, 4, 7)), (53, (0, 4, 7)), (48, (0, 4, 7))]      # Dm Bb F C
    major = [(53, (0, 4, 7)), (48, (0, 4, 7)), (50, (0, 3, 7)), (46, (0, 4, 7))]      # F C Dm Bb
    theme = [[(0, 69, 1.5), (2, 74, 1), (3, 77, .5), (3.5, 76, .5)],                  # 4-bar melody over the progression
             [(0, 74, 1.5), (2, 77, 1), (3, 79, .5), (3.5, 77, .5)],
             [(0, 72, 1), (1, 77, 1), (2, 81, 1), (3, 79, .5), (3.5, 77, .5)],
             [(0, 76, 2.5), (3, 74, 1)]]
    t, k, prev = 0.0, 0, 0
    while t < total + 1:
        mood = mood_at(t + .01); lv = LEVEL[mood]; prog = major if mood == 'warm' else minor
        root, tri = prog[k % 4]; chord = [root + x for x in tri]
        b.note(0, chord[0], t, bar * 1.02, 52 + 6 * lv); b.note(0, chord[1] + 12, t, bar * 1.02, 46 + 6 * lv); b.note(0, chord[2], t, bar * 1.02, 46 + 6 * lv)
        b.note(3, root - 12, t, bar, 66 + 8 * lv)
        if lv <= 2:   # piano arpeggio
            pat = [0, 1, 2, 1, 0 + 12, 1, 2, 1]
            for j, idx in enumerate(pat):
                b.note(1, (chord[idx % 3] + (12 if idx >= 12 else 0)) + 12, t + j * beat / 2, beat * .9, 56 + (8 if j == 0 else 0))
        if lv in (1, 3) or (lv == 2 and (k // 4) % 2):   # melody, solo strings, choir doubling when rising
            for off, n, d in theme[k % 4]:
                nn = n - (5 if mood == 'warm' else 0)
                b.note(8, nn, t + off * beat, d * beat * 1.05, 70 + 6 * lv)
                if lv >= 3: b.note(5, nn - 12, t + off * beat, d * beat * 1.05, 70)
        if lv >= 3:   # driving ostinato
            for j in range(16):
                b.note(2, chord[[0, 0, 2, 0, 1, 0, 2, 1][j % 8]] + (12 if j % 4 == 3 else 0), t + j * beat / 4, beat / 4 * .7, 62 + (14 if j % 4 == 0 else 0))
        if lv >= 2:   # taiko heartbeat
            for j in ((0, 2) if lv == 2 else (0, 1.5, 2, 3, 3.5)):
                b.note(6, 45, t + j * beat, .4, 96 if j in (0, 2) else 78)
        if lv == 4:
            for j in range(8):
                if j % 4 == 0: b.note(9, 36, t + j * beat / 2, .1, 110)
                if j % 4 == 2: b.note(9, 38, t + j * beat / 2, .1, 96)
            b.note(4, chord[0], t, beat * 1.5, 92); b.note(4, chord[2], t, beat * 1.5, 86)
        if lv > prev and lv >= 3:   # lift into a bigger section
            b.note(9, 49, t, 2, 100); b.note(7, root - 24 + 12, t, 1.5, 110)
        prev = lv; t += bar; k += 1
    write_wav(path, b.render(total + 2)[: int((total + 1) * SR)], SR)


CUE = {'calm': 'mystery', 'warm': 'warm', 'tension': 'tension', 'fight': 'battle', 'hit': 'battle', 'rise': 'battle', 'sad': 'sad', 'cliff': 'sad'}


def music(tl, total, path):
    """Real music (ElevenLabs cue library in music/): each run of shots plays its mood's cue, continuing where that cue left off, 0.8 s crossfades."""
    out = np.zeros(int((total + 1) * SR), np.float32); pos = {}; XF = int(.8 * SR)
    runs = []
    for s in tl:
        c = CUE.get(s.get('mood', 'calm'), 'mystery')
        if runs and runs[-1][0] == c: runs[-1][2] = s['t'] + s['dur']
        else: runs.append([c, s['t'], s['t'] + s['dur']])
    cache = {}
    for c, t0, t1 in runs:
        if c not in cache: cache[c] = pcm_raw(HERE / 'music' / f'{c}.mp3')
        a = cache[c]; n = int((t1 - t0) * SR) + XF; st = pos.get(c, 0)
        seg = np.concatenate([a[st:], a] * 3)[:n] if st + n > len(a) else a[st:st + n]
        pos[c] = (st + n - XF) % len(a)
        env = np.ones(len(seg), np.float32); f = min(XF, len(seg) // 2)
        env[:f] = np.linspace(0, 1, f); env[-f:] = np.linspace(1, 0, f)
        i0 = int(t0 * SR); out[i0:i0 + len(seg)] += (seg * env)[:len(out) - i0]
    write(path, out)


def pcm_raw(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ar', str(SR), '-ac', '1', '-f', 's16le', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    return a / max(1e-6, np.abs(a).max()) * .9


def write(path, a):
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())


def sfx(kind, rng):
    if kind == 'whoosh':
        n = int(.3 * SR); z = rng.standard_normal(n).astype(np.float32)
        return np.convolve(z, np.ones(30) / 30, 'same') * np.sin(np.linspace(0, np.pi, n)) ** 2 * .35
    n = int(.6 * SR); t = np.arange(n) / SR      # impact: low thump + noise crack
    thump = np.sin(2 * np.pi * (55 + 90 * np.exp(-t * 18)) * t) * np.exp(-t * 6)
    crack = rng.standard_normal(n) * np.exp(-t * 30) * .6
    return ((thump + crack) * .9).astype(np.float32)


def boom(rng):
    n = int(2.4 * SR); t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * (38 + 60 * np.exp(-t * 9)) * t) * np.exp(-t * 1.6)
    hit = np.tanh(rng.standard_normal(n) * np.exp(-t * 14) * 3) * .5
    return (np.tanh((sub + hit) * 1.8) * .95).astype(np.float32)


def riser(rng, d=1.6):
    n = int(d * SR); t = np.arange(n) / SR; z = rng.standard_normal(n)
    k = np.convolve(z, np.ones(12) / 12, 'same') * (t / d) ** 2.5
    tone = np.sin(2 * np.pi * (200 + 900 * (t / d) ** 2) * t) * (t / d) ** 3 * .25
    return ((k * .5 + tone) * .8).astype(np.float32)


def ts(t): return f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'


def clean(text): return re.sub(r'\[[^\]]*\]\s*', '', text).strip()


def build(name, lang='hi'):
    e = ep(name); tl, total = timeline(e, lang)
    work = HERE / 'work' / (name if lang == 'hi' else f'{name}-{lang}'); work.mkdir(parents=True, exist_ok=True)
    jobs = [(name, s, work / f'{s["i"]:02d}.mp4') for s in tl]
    with Pool(6) as p:
        for o in p.imap_unordered(render, jobs): print('clip', o.name, flush=True)
    lst = work / 'list.txt'; lst.write_text(''.join(f"file '{j[2]}'\n" for j in jobs))
    raw = work / 'video.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(raw)], check=True)
    vo = np.zeros(int((total + 1) * SR), np.float32); fxt = np.zeros_like(vo); rng = np.random.default_rng(1)
    for s in tl:
        for st, who, text, a in s['placed']:
            i0 = int(st * SR); vo[i0:i0 + len(a)] += a[:len(vo) - i0]
        k = 'impact' if s.get('fx') == 'flash' else None
        if k:
            a = sfx(k, rng); i0 = max(0, int((s['t'] - (.12 if k == 'whoosh' else 0)) * SR)); fxt[i0:i0 + len(a)] += a[:len(vo) - i0]
    sp = work / 'music.wav'; music(tl, total, sp)
    m = pcm(sp)[:len(vo)]; m = np.pad(m, (0, len(vo) - len(m)))
    env = np.convolve(np.abs(vo), np.ones(SR // 10) / (SR // 10), 'same')
    mix = vo + fxt * .3 + m * .42 * (1 - .6 * np.clip(env * 12, 0, 1)); mix = mix / max(1e-6, np.abs(mix).max()) * .9
    aud = work / 'audio.wav'
    with wave.open(str(aud), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    ev = [(st, st + len(a) / SR + .15, clean(text)) for s in tl for st, who, text, a in s['placed']]
    ass = work / 'subs.ass'
    ass.write_text(f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{'Noto Sans Devanagari' if lang == 'hi' else 'Lato Black'},{58 if lang == 'hi' else 54},&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,1,0,0,0,100,100,0,0,1,5,2,2,120,120,60,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(f'Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{c}' for a, b, c in ev) + '\n')
    out = ROOT / 'exports' / (f'benam-{name}.mp4' if lang == 'hi' else f'nameless-{name}-english.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(raw), '-i', str(aud), '-vf', f'ass={ass},eq=saturation=1.08:contrast=1.04',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-shortest', str(out)], check=True)
    print(out, round(total, 1), 's')


TEASERS = {1: dict(shots=[22, 23, 7, 24, 25, 26, 27, 29, 30, 32, 33, 34, 35, 36, 37, 38, 47, 49, 56], booms=[],
                   name={'at': 7, 'en': ['KABIR', 'THE BOY WITH NO NAME'], 'hi': ['कबीर', 'बिना नाम का लड़का']},
                   hits=[4.53, 9.10],
                   hook={'en': 'NO COMMAND WORKS ON THIS BOY', 'hi': 'इस लड़के पर कोई हुक्म नहीं चलता'},
                   end={'en': ['EPISODE 1', 'COMING SOON', 'Follow so you don’t miss it'], 'hi': ['एपिसोड 1', 'जल्द आ रहा है', 'फ़ॉलो करें']})}


def teaser(name, lang='en', n='1'):
    """Vertical 1080x1920 teaser from the episode's rendered clips: blurred backdrop, 4:3 window, title + hook on top, captions below."""
    T = TEASERS[int(n)]; e = ep(name); tl, _ = timeline(e, lang)
    src = HERE / 'work' / (name if lang == 'hi' else f'{name}-{lang}')
    work = HERE / 'work' / f'teaser{n}-{lang}'; work.mkdir(parents=True, exist_ok=True)
    parts, t, sel = [], 0.0, []
    vf = ('[0:v]split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.25[bg];'
          '[b]crop=1440:1080,scale=1080:810[fg];[bg][fg]overlay=0:520,fps=30,format=yuv420p')
    # cut on the music: beat grid of teaser.mp3 (first beat 0.53 s, 0.574 s apart), big hits forced where T['hits'] says
    grid = [0.53 + 0.574 * k for k in range(200)]
    hits = list(T.get('hits', []))
    for n_, i in enumerate(T['shots']):
        s = tl[i]; out = work / f'{i:02d}.mp4'
        need = t + max(1.0, s['dur'] - (0.25 if not s['placed'] else 0))
        if not s['placed']: need = t + min(s['dur'], 1.5)
        end = next(g for g in grid if g >= need - 0.12)
        if hits and hits[0] >= need - 0.3 and hits[0] - t < s['dur'] + 2.5: end = hits.pop(0)
        while hits and hits[0] <= end: hits.pop(0)
        d = end - t
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src / f'{i:02d}.mp4'), '-filter_complex', vf + f',tpad=stop_mode=clone:stop_duration=4,trim=duration={d:.3f}',
                        '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-an', str(out)], check=True)
        parts.append(out); sel.append((t, dict(s, dur=d))); t = end
    # end card
    big = ImageFont.truetype('/usr/share/fonts/truetype/lato/Lato-Black.ttf' if lang == 'en' else DEVA, 120)
    small = ImageFont.truetype('/usr/share/fonts/truetype/lato/Lato-Bold.ttf' if lang == 'en' else DEVA, 58)
    card = Image.new('RGB', (1080, 1920), (4, 6, 12)); d = ImageDraw.Draw(card)
    a, b, c = T['end'][lang]
    d.text((540, 820), a, font=big, fill=(120, 230, 255), anchor='mm'); d.text((540, 960), b, font=big, fill=(255, 210, 120), anchor='mm')
    d.text((540, 1110), c, font=small, fill=(230, 235, 245), anchor='mm')
    card = Image.fromarray(np.clip(np.maximum(np.asarray(card, np.float32), np.asarray(card.filter(ImageFilter.GaussianBlur(16)), np.float32) * 1.7), 0, 255).astype(np.uint8))
    card.save(work / 'end.png'); endd = 3.5
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', str(work / 'end.png'), '-t', str(endd), '-vf', 'fade=in:0:10,fps=30,format=yuv420p',
                    '-c:v', 'libx264', '-crf', '17', str(work / 'end.mp4')], check=True)
    parts.append(work / 'end.mp4'); total = t + endd
    lst = work / 'list.txt'; lst.write_text(''.join(f"file '{p}'\n" for p in parts))
    raw = work / 'video.mp4'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(raw)], check=True)
    # sound: the episode's lines and hits re-placed, score for the chosen moods
    vo = np.zeros(int((total + 1) * SR), np.float32); fxt = np.zeros_like(vo); rng = np.random.default_rng(2); ev = []
    shifted = []; name_at = None
    for t0, s in sel:
        for st, who, text, a_ in s['placed']:
            nt = t0 + st - s['t']; i0 = int(nt * SR); vo[i0:i0 + len(a_)] += a_[:len(vo) - i0]; ev.append((nt, min(nt + len(a_) / SR + .15, t0 + s['dur']), clean(text)))
        if T.get('name') and s['i'] == T['name']['at']: name_at = (t0, t0 + s['dur'])
        if s.get('fx') == 'flash':
            a_ = sfx('impact', rng); i0 = int(t0 * SR); fxt[i0:i0 + len(a_)] += a_[:len(vo) - i0]
        shifted.append(dict(s, t=t0))
        if i_ := (s['i'] in T.get('booms', [])):
            b_ = boom(rng); i0 = int(t0 * SR); fxt[i0:i0 + len(b_)] += b_[:len(vo) - i0] * 1.3
            if t0 > 1.7:
                r_ = riser(rng); j0 = int((t0 - 1.6) * SR); fxt[j0:j0 + len(r_)] += r_
    shifted.append(dict(t=t, dur=endd, mood='cliff'))
    sp = work / 'music.wav'; tm = pcm_raw(HERE / 'music' / 'teaser.mp3')[: int((total + 1) * SR)]
    fo = int(1.2 * SR); tm[-fo:] *= np.linspace(1, 0, fo); write(sp, tm)
    m = pcm(sp)[:len(vo)]; m = np.pad(m, (0, len(vo) - len(m)))
    env = np.convolve(np.abs(vo), np.ones(SR // 10) / (SR // 10), 'same')
    mix = vo + fxt * .35 + m * .5 * (1 - .55 * np.clip(env * 12, 0, 1)); mix = mix / max(1e-6, np.abs(mix).max()) * .9
    aud = work / 'audio.wav'
    with wave.open(str(aud), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    font = 'Lato Black' if lang == 'en' else 'Noto Sans Devanagari'
    title = e.TITLE_EN if lang == 'en' else e.TITLE
    ass = work / 'subs.ass'
    ass.write_text(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{font},82,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,1,0,0,0,100,100,0,0,1,6,2,8,70,70,1330,1
Style: Title,{font},130,&H00FFE678,&H00FFE678,&H00000000,&H00000000,1,0,0,0,100,100,6,0,1,6,0,8,40,40,170,1
Style: Big,{font},118,&H0078D2FF,&H0078D2FF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,8,3,5,50,50,0,1
Style: Name,{font},150,&H00FFFFFF,&H00FFFFFF,&H00FF9A28,&H00000000,1,0,0,0,100,100,14,0,1,7,4,2,50,50,250,1
Style: Sub,{font},64,&H0078D2FF,&H0078D2FF,&H00000000,&H00000000,1,0,0,0,100,100,4,0,1,5,0,2,50,50,170,1
Style: Hook,{font},76,&H0078D2FF,&H0078D2FF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,5,0,8,50,50,320,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + f'Dialogue: 2,{ts(0)},{ts(2.4)},Big,,0,0,0,,{{\\fscx130\\fscy130\\t(0,180,\\fscx100\\fscy100)}}{T["hook"][lang]}\nDialogue: 1,{ts(0)},{ts(t)},Title,,0,0,0,,{title}\nDialogue: 1,{ts(2.4)},{ts(t)},Hook,,0,0,0,,{T["hook"][lang]}\n'
      + (f'Dialogue: 3,{ts(name_at[0] + .1)},{ts(name_at[1])},Name,,0,0,0,,{{\\fad(120,200)\\fscx160\\fscy160\\t(0,220,\\fscx100\\fscy100)}}{T["name"][lang][0]}\n'
         f'Dialogue: 3,{ts(name_at[0] + .45)},{ts(name_at[1])},Sub,,0,0,0,,{{\\fad(200,200)}}{T["name"][lang][1]}\n' if name_at else '')
      + '\n'.join(f'Dialogue: 0,{ts(a_)},{ts(b_)},Cap,,0,0,0,,{{\\fscx110\\fscy110\\t(0,100,\\fscx100\\fscy100)}}{c_}' for a_, b_, c_ in ev) + '\n')
    out = ROOT / 'exports' / (f'nameless-teaser{n}-english.mp4' if lang == 'en' else f'benam-teaser{n}.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(raw), '-i', str(aud), '-vf', f'ass={ass}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                    '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart',
                    '-shortest', str(out)], check=True)
    print(out, round(total, 1), 's')

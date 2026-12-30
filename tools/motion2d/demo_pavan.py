"""Before/after test: two stretches of the published Hindi film "Pavankhind part 1", rebuilt with
mocap figures + kinetic captions over the SAME pictures, voice and music.

    python3 tools/motion2d/demo_pavan.py
-> exports/motion2d-test-pavankhind-new.mp4      (new version only)
   exports/motion2d-test-pavankhind-compare.mp4  (left: current film, right: new)
"""
import json
import math
import os
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(ROOT / 'shots/anime/nameless'))
import build as B  # noqa: E402  (rain layers from the existing pipeline)
from puppet import Actor, draw_actor, shadow, SILHOUETTE  # noqa: E402
from captions import Subs  # noqa: E402

W, H, FPS = 1080, 1920, 30
B.W, B.H = W, H
PICS = ROOT / 'shots/heritage/pavankhind/pics/p1/up'
OLD = Path.home() / '.local/share/video-gen-lab/scheduled/pavankhind-1/video.mp4'
WORK = ROOT / 'shots/heritage/pavankhind/work/motion2d'
SEGS = [(44.276, 56.570), (74.511, 86.291)]   # times in the current film

SIL = dict(SILHOUETTE)
SIL_FAR = dict(SILHOUETTE, body=(28, 30, 44))   # far figures a little lighter (air)
SIL_GLOW = dict(SILHOUETTE, halo=(150, 200, 255), halo_k=.7)   # for dark scenes (forest at night)


def picture(name):
    return Image.open(PICS / f'{name}.png').convert('RGB')


def sky_only(name, keep=0.68):
    """Top part of a picture (sky + lightning), stretched to fill the frame."""
    im = picture(name)
    top = im.crop((0, 0, im.width, int(im.height * keep)))
    s = max(im.width / top.width, im.height / top.height)
    top = top.resize((int(top.width * s), int(top.height * s)), Image.LANCZOS)
    x = (top.width - im.width) // 2
    return top.crop((x, 0, x + im.width, im.height))


def ridge(img, y, seed=3, col=(9, 8, 13)):
    rng = np.random.default_rng(seed)
    xs = np.linspace(0, img.width, 36)
    ys = y + np.cumsum(rng.normal(0, img.height * .003, 36))
    ys -= ys.mean() - y
    m = Image.new('L', img.size, 0)
    ImageDraw.Draw(m).polygon([(0, img.height)] + list(zip(xs, ys)) + [(img.width, img.height)], fill=255)
    img.paste(Image.new('RGB', img.size, col), (0, 0), m.filter(ImageFilter.GaussianBlur(1.5)))
    return img


def palanquin(canvas, a, b, t, col=(12, 10, 16)):
    """Two bearers carry a palanquin on poles resting on their shoulders."""
    pa, _ = a.at(t)
    pb, _ = b.at(t)
    sa = ((pa['LeftArm'][0] + pa['RightArm'][0]) / 2, (pa['LeftArm'][1] + pa['RightArm'][1]) / 2)
    sb = ((pb['LeftArm'][0] + pb['RightArm'][0]) / 2, (pb['LeftArm'][1] + pb['RightArm'][1]) / 2)
    d = ImageDraw.Draw(canvas)
    h = a.height
    d.line([(sa[0] - (sb[0] - sa[0]) * .15, sa[1]), (sb[0] + (sb[0] - sa[0]) * .15, sb[1])], fill=col, width=max(2, int(h * .022)))
    mx, my = (sa[0] + sb[0]) / 2, (sa[1] + sb[1]) / 2
    bw, bh = abs(sb[0] - sa[0]) * .5, h * .34
    d.rectangle([mx - bw / 2, my - bh * .25, mx + bw / 2, my + bh * .75], fill=col)
    d.polygon([(mx - bw * .62, my - bh * .25), (mx, my - bh * .62), (mx + bw * .62, my - bh * .25)], fill=col)


# ---------------------------------------------------------------- shots
# Each shot: picture, start/end in the OLD film, camera zoom, and what moves.
def make_shots():
    shots = []

    def add(pic, t0, t1, z0, z1, cy=.48, fx='rain', layer=None, bg=None):
        shots.append(dict(pic=pic, t0=t0, t1=t1, z0=z0, z1=z1, cy=cy, fx=fx, layer=layer, bg=bg))

    # 1. midnight gate: soldiers walk out past the camera, two carry a palanquin
    def gate(t, k):
        acts = []
        g = 2040
        for i, (x, ht) in enumerate([(-360, 980), (-1250, 1000)]):
            acts.append(Actor(x=x, ground=g, height=ht, face=1, props=['spear'], turban=True).do('walk', 0, 20))
        b1 = Actor(x=-500, ground=1980, height=760, face=1, turban=True).do('walk', 0, 20, speed=.95)
        b2 = Actor(x=-1050, ground=1980, height=760, face=1, turban=True).do('walk', 0, 20, speed=.95)
        return acts, [(b1, b2)]
    add('night', 44.276, 46.33, 1.14, 1.03, fx='rain', layer=gate)
    add('night', 46.33, 48.232, 1.32 * 1.03, 1.32 * 1.14, cy=.42, fx='rain', layer=None)

    # 2. forest run: six hundred mavle run (mid-ground runners + a palanquin team)
    def forest(t, k):
        acts = []
        for i, (x, g, ht) in enumerate([(-250, 1830, 560), (-800, 1850, 580), (-1400, 1820, 550), (-1900, 1860, 590)]):
            acts.append(Actor(x=x, ground=g, height=ht, face=1, props=['sword'] if i % 2 else ['spear'], turban=True, style=SIL_GLOW).do('run', 0, 20, speed=1.0 + .04 * i))
        b1 = Actor(x=-60, ground=1880, height=600, face=1, turban=True, style=SIL_GLOW).do('run', 0, 20)
        b2 = Actor(x=-520, ground=1880, height=600, face=1, turban=True, style=SIL_GLOW).do('run', 0, 20)
        return acts, [(b1, b2)]
    add('run', 48.232, 50.72, 1.03, 1.14, fx='rain', layer=forest)
    add('run', 50.72, 53.016, 1.32 * 1.14, 1.32 * 1.03, cy=.40, fx='rain', layer=forest)

    # 3. caught: enemy soldiers close in from both sides of the frame (foreground)
    def close_in(t, k):
        acts = []
        acts.append(Actor(x=-260, ground=2000, height=900, face=1, props=['spear'], turban=True).do('walk', 0, 1.6).do('guard', 1.6, 6, travel=False))
        acts.append(Actor(x=W + 260, ground=2010, height=920, face=-1, props=['sword'], turban=True).do('walk', 0, 1.5).do('guard', 1.5, 6, travel=False))
        return acts, []
    add('caught', 53.016, 56.57, 1.02, 1.2, fx='rain', layer=None)   # tried close_in: figures over a busy crowd read as blobs

    # 4. the pass: runners cross Ghodkhind
    def runners(t, k):
        acts = []
        for i, (x, g, ht) in enumerate([(-60, 1700, 215), (-230, 1716, 225), (90, 1690, 205), (-380, 1726, 230), (-520, 1708, 220)]):
            acts.append(Actor(x=x, ground=g, height=ht, face=1, props=['spear'] if i % 2 else ['sword'], turban=True, style=SIL).do('run', 0, 20, speed=1 + .05 * i))
        return acts, []
    add('pass', 74.511, 77.042, 1.03, 1.14, fx='rain', layer=runners)

    # 5. plan (unchanged: two men talking; camera move only)
    add('plan', 77.042, 79.6, 1.32 * 1.45 * 1.14, 1.32 * 1.45 * 1.03, cy=.40, fx='', layer=None)
    add('plan', 79.6, 82.147, 1.45 * 1.03, 1.45 * 1.14, cy=.40, fx='', layer=None)

    # 6. vow: first a silhouette sword fight on a ridge under lightning, then the close-up
    def fight(t, k):
        a = Actor(x=330, ground=1690, height=600, face=1, props=['sword'], turban=True).do('sword', 0, 4, travel=False)
        b = Actor(x=800, ground=1690, height=600, face=-1, props=['sword', 'shield'], turban=True).do('guard', 0, .9).do('kick', .9, 1.1).do('guard', 2.0, 3)
        return [a, b], []
    add('two', 82.147, 84.2, 1.0, 1.06, fx='rain', layer=fight, bg='sky')
    add('vow', 84.2, 86.291, 1.45 * 1.02, 1.45 * 1.2, cy=.40, fx='flash', layer=None)
    return shots


def render(job):
    i, out = job
    s = make_shots()[i]
    n = round((s['t1'] - s['t0']) * FPS)
    img = sky_only(s['pic']) if s['bg'] == 'sky' else picture(s['pic'])
    if s['bg'] == 'sky':
        img = ridge(img, img.height * .88)
    iw, ih = img.size
    bh = min(ih, iw * H / W)
    bw = bh * W / H
    seed = i * 7 + 3
    rain = [(B.rain_layer(seed, 800, 150, 150), 1500, .5), (B.rain_layer(seed + 9, 1200, 70, 110), 1000, .35)] if s['fx'] == 'rain' else []
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', str(out)], stdin=subprocess.PIPE)
    layer = s['layer']
    for f in range(n):
        t = f / FPS
        u = f / max(1, n - 1)
        z = s['z0'] + (s['z1'] - s['z0']) * u
        cw, ch = bw / z, bh / z
        x0 = min(max(.5 * iw - cw / 2, 0), iw - cw)
        y0 = min(max(s['cy'] * ih - ch / 2, 0), ih - ch)
        fr = img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
        if layer:
            # figures live in the picture: follow the camera (scale around the frame centre)
            k = (z / s['z0'])
            acts, pairs = layer(t, k)
            def place(a):
                a.x0 = W / 2 + (a.x0 - W / 2) * k
                a.ground = H / 2 + (a.ground - H / 2) * k
                a.height *= k
                return a
            for a in acts:
                place(a)
            for a, b in pairs:
                place(a), place(b)
            for a in acts + [x for p in pairs for x in p]:
                if a.ground < H + a.height * .2:
                    shadow(fr, a, t, .45)
            for a, b in pairs:
                draw_actor(fr, a, t)
                draw_actor(fr, b, t)
                palanquin(fr, a, b, t)
            for a in sorted(acts, key=lambda a: a.height):
                draw_actor(fr, a, t)
        arr = np.asarray(fr, np.float32)
        if s['fx'] == 'flash' and f < 3:
            arr = arr * (.35 + .2 * f) + 165 - 45 * f
        for lay, sp, op in rain:
            off = int(lay.shape[0] - H - (t * sp) % (lay.shape[0] - H))
            arr += (255 - arr) * (lay[off:off + H, 60:60 + W] * op)[..., None] * .5
        ff.stdin.write(np.clip(arr, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close()
    ff.wait()
    return out


def captions(path):
    lines = json.load(open(ROOT / 'shots/heritage/pavankhind/p1.json'))
    sys.path.insert(0, str(ROOT / 'shots/heritage/pavankhind'))
    from tl_p import timeline
    tl = timeline('p1')[0]
    subs = Subs()
    offset = 0.0
    keys = {'मावले', 'दुश्मन', 'घोड़खिंड', 'बाजी', 'पालकियाँ', 'शिवा'}
    for a, b in SEGS:
        for l in tl:
            if a - .01 <= l['at'] < b - .2:
                at = l['at'] - a + offset
                subs.words(at, l['words'], style='marker', keys=keys, end=min(b, l['at'] + l['dur'] + .1) - a + offset)
                for w in l['words']:
                    if w['w'].startswith('घोड़खिंड'):
                        subs.punch('घोड़खिंड', at + w['s'], at + w['s'] + 1.6, y=700)
                if l['text'].startswith('दूसरी में शिवा काशिद'):
                    subs.slide('शिवा काशिद', at + .1, at + 1.9, y=640, size=130)
        offset += b - a
    return subs.write(path)


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    shots = make_shots()
    jobs = [(i, WORK / f'shot{i:02d}.mp4') for i, s in enumerate(shots)]
    redo = os.environ.get('REDO')
    todo = [j for j in jobs if not j[1].exists() or (redo and str(j[0]) in redo.split(','))] if redo is not None else jobs
    with Pool(3) as p:
        for out in p.imap_unordered(render, todo):
            print('rendered', out.name, flush=True)
    (WORK / 'list.txt').write_text(''.join(f"file '{j[1]}'\n" for j in jobs))
    # same voice + music: cut from the current film
    aud = WORK / 'audio.wav'
    filt = ';'.join(f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}]' for i, (a, b) in enumerate(SEGS))
    filt += ';' + ''.join(f'[a{i}]' for i in range(len(SEGS))) + f'concat=n={len(SEGS)}:v=0:a=1[a]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(OLD), '-filter_complex', filt, '-map', '[a]', str(aud)], check=True)
    ass = captions(WORK / 'subs.ass')
    new = ROOT / 'exports/motion2d-test-pavankhind-new.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(WORK / 'list.txt'), '-i', str(aud),
                    '-vf', f'ass={ass}', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '192k', '-shortest', str(new)], check=True)
    # old film, same stretches, for the side-by-side
    oldcut = WORK / 'old.mp4'
    vf = ';'.join(f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]' for i, (a, b) in enumerate(SEGS))
    vf += ';' + ''.join(f'[v{i}]' for i in range(len(SEGS))) + f'concat=n={len(SEGS)}:v=1:a=0[v]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(OLD), '-filter_complex', vf, '-map', '[v]', '-c:v', 'libx264', '-crf', '18', str(oldcut)], check=True)
    cmp_ = ROOT / 'exports/motion2d-test-pavankhind-compare.mp4'
    lab = "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:fontsize=44:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=12:x=(w-tw)/2:y=40:text="
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(oldcut), '-i', str(new),
                    '-filter_complex', f"[0:v]scale=720:1280,{lab}'NOW'[l];[1:v]scale=720:1280,{lab}'NEW (motion + captions)'[r];[l][r]hstack[v]",
                    '-map', '[v]', '-map', '1:a', '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-shortest', str(cmp_)], check=True)
    print(new)
    print(cmp_)


if __name__ == '__main__':
    main()

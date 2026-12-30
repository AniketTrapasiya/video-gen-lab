"""Play named mocap moves on 2D figures and draw them (silhouette or simple cutout colours).

    from puppet import Actor, draw_actor
    a = Actor(x=300, ground=1500, height=420, face=1, style=SILHOUETTE)
    a.do('run', 0.0, 2.0)          # move name, start time, duration (loops if the move loops)
    a.do('sword', 2.0, 3.8, travel=False)
    a.at(t) -> dict joint -> (x, y) in pixels;  draw_actor(img, a, t)

Rules (from the OpenMontage ink-theater idea): scripts only pick named moves; blends between
moves are automatic (0.25 s); travelling moves carry the figure across the frame at the speed
the real performer moved, so feet do not slide.
"""
import json
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
MOVES_DIR = os.path.join(HERE, 'moves')
_cache = {}


def move(name):
    if name not in _cache:
        with open(os.path.join(MOVES_DIR, name + '.json')) as f:
            _cache[name] = json.load(f)
    return _cache[name]


def spring(u, overshoot=1.6, settle=8.0):
    """Ease 0->1 with a little anticipation-free overshoot and settle (closed form)."""
    u = max(0.0, min(1.0, u))
    return 1 - math.exp(-settle * u) * math.cos(overshoot * math.pi * u) if u < 1 else 1.0


SILHOUETTE = dict(kind='silhouette', body=(12, 10, 16), rim=(255, 190, 110), rim_w=0.0, costume='tunic', bulk=1.35)
JOINTS = ['Hips', 'LowerBack', 'Spine1', 'Neck', 'Head', 'LeftUpLeg', 'LeftLeg', 'LeftFoot', 'LeftToeBase',
          'RightUpLeg', 'RightLeg', 'RightFoot', 'RightToeBase', 'LeftArm', 'LeftForeArm', 'LeftHand',
          'RightArm', 'RightForeArm', 'RightHand']


class Actor:
    def __init__(self, x, ground, height, face=1, style=None, props=(), turban=False, scale_speed=1.0):
        self.x0, self.ground, self.height, self.face = x, ground, height, face
        self.style = style or SILHOUETTE
        self.props = set(props)
        self.turban = turban
        self.speed = scale_speed
        self.plan = []  # (name, t0, dur, travel, face)

    def do(self, name, t0, dur, travel=True, face=None, speed=1.0):
        self.plan.append((name, t0, dur, travel, self.face if face is None else face, speed))
        return self

    def _pose(self, name, local, speed):
        mv = move(name)
        fr, n = mv['frames'], len(mv['frames'])
        f = local * 30 * speed
        if mv.get('loop'):
            cyc = int(f // n)
            k = f - cyc * n
            i0, i1, w = int(k) % n, (int(k) + 1) % n, k - int(k)
            tr = cyc * mv.get('cycle_travel', mv['travel'][-1]) + mv['travel'][i0] * (1 - w) + (mv['travel'][i1] if i1 else mv.get('cycle_travel', mv['travel'][-1])) * w
        else:
            k = min(f, n - 1.001)
            i0, i1, w = int(k), min(int(k) + 1, n - 1), k - int(k)
            tr = mv['travel'][i0] * (1 - w) + mv['travel'][i1] * w
        pose = {j: [fr[i0][j][q] * (1 - w) + fr[i1][j][q] * w for q in range(3)] for j in JOINTS}
        return pose, tr

    def at(self, t):
        """Pixel positions of the joints at time t (plus depth), and the current facing."""
        plan = sorted(self.plan, key=lambda s: s[1])
        x = self.x0
        ci = 0
        for i, st in enumerate(plan):
            if t >= st[1]:
                ci = i
        for i in range(ci):  # finished moves: add the distance they travelled
            name, t0, dur, travel, face, speed = plan[i]
            if travel:
                span = min(dur, plan[i + 1][1] - t0)
                x += face * self._pose(name, span, speed)[1] * self.height
        name, t0, dur, travel, face, speed = plan[ci]
        local = max(0.0, min(t - t0, dur))
        pose, tr = self._pose(name, local, speed)
        if travel:
            x += face * tr * self.height
        if ci > 0 and t - t0 < 0.25:  # blend from the previous move's last pose over 0.25 s
            pname, pt0, pdur, ptravel, pface, pspeed = plan[ci - 1]
            ppose, _ = self._pose(pname, min(pdur, t0 - pt0), pspeed)
            w = spring((t - t0) / 0.25, overshoot=0.5, settle=5)
            if pface != face:
                ppose = {j: [v[0] * pface * face, v[1], v[2]] for j, v in ppose.items()}
            pose = {j: [ppose[j][q] * (1 - w) + pose[j][q] * w for q in range(3)] for j in JOINTS}
        px = {j: (x + face * v[0] * self.height, self.ground - v[1] * self.height, v[2] * face) for j, v in pose.items()}
        return px, face


def _hull(points):
    pts = sorted(set((float(x), float(y)) for x, y in points))
    if len(pts) < 3:
        return pts
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def _capsule(d, a, b, r, fill):
    d.line([a, b], fill=fill, width=max(1, int(2 * r)))
    for p in (a, b):
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=fill)


def draw_actor(canvas, actor, t, ss=2, alpha=1.0):
    """Draw the actor onto an RGB PIL image (in place). ss = supersampling for smooth edges."""
    P, face = actor.at(t)
    h = actor.height
    xs = [p[0] for p in P.values()]
    ys = [p[1] for p in P.values()]
    pad = int(h * 0.45)
    x0, y0 = int(min(xs) - pad), int(min(ys) - pad)
    x1, y1 = int(max(xs) + pad), int(max(ys) + pad)
    W, H = x1 - x0, y1 - y0
    if W <= 0 or H <= 0:
        return
    lay = Image.new('L', (W * ss, H * ss), 0)
    d = ImageDraw.Draw(lay)
    q = lambda j: ((P[j][0] - x0) * ss, (P[j][1] - y0) * ss)
    s = h * ss
    # far side first does not matter for a flat silhouette; widths in figure heights
    k = actor.style.get('bulk', 1.35)
    limbs = [('LeftUpLeg', 'LeftLeg', .052), ('LeftLeg', 'LeftFoot', .040), ('LeftFoot', 'LeftToeBase', .028),
             ('RightUpLeg', 'RightLeg', .052), ('RightLeg', 'RightFoot', .040), ('RightFoot', 'RightToeBase', .028),
             ('LeftArm', 'LeftForeArm', .036), ('LeftForeArm', 'LeftHand', .030),
             ('RightArm', 'RightForeArm', .036), ('RightForeArm', 'RightHand', .030)]
    for a, b, r in limbs:
        _capsule(d, q(a), q(b), r * k * s, 255)
    _capsule(d, q('Hips'), q('Spine1'), .085 * k * s, 255)
    _capsule(d, q('LeftArm'), q('RightArm'), .05 * k * s, 255)
    _capsule(d, q('LeftUpLeg'), q('RightUpLeg'), .065 * k * s, 255)
    _capsule(d, q('Spine1'), q('Neck'), .045 * k * s, 255)
    costume = actor.style.get('costume', 'tunic')
    if costume in ('tunic', 'dhoti'):
        # a garment that hangs from the waist and follows both knees (convex hull = cloth stretched between legs)
        lo = .72 if costume == 'tunic' else .45   # how far down the thigh->shin the hem reaches
        pts = [q('Hips'), q('LeftUpLeg'), q('RightUpLeg'), q('LowerBack')]
        for side in ('Left', 'Right'):
            kx, ky = q(side + 'Leg')
            ax, ay = q(side + 'UpLeg')
            fx_, fy_ = q(side + 'Foot')
            hx_ = kx + (fx_ - kx) * (lo - .45) if lo > .45 else ax + (kx - ax) * (lo / .45)
            hy_ = ky + (fy_ - ky) * (lo - .45) if lo > .45 else ay + (ky - ay) * (lo / .45)
            pts += [(hx_ - .05 * s, hy_), (hx_ + .05 * s, hy_)]
        hull = _hull(pts)
        d.polygon(hull, fill=255)
    # head: a little above the Head joint, along the neck direction
    nx, ny = q('Neck')
    hx, hy = q('Head')
    vx, vy = hx - nx, hy - ny
    L = math.hypot(vx, vy) or 1
    ux, uy = vx / L, vy / L
    cx, cy = hx + ux * .045 * s, hy + uy * .045 * s
    r = .066 * s
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    fx = face  # nose and chin on the facing side so the direction reads
    d.polygon([(cx + fx * r * .8, cy - r * .2), (cx + fx * r * 1.22, cy + r * .18), (cx + fx * r * .75, cy + r * .45)], fill=255)
    if actor.turban:
        d.ellipse([cx - r * 1.15, cy - r * 1.45, cx + r * 1.1, cy + r * .1], fill=255)
        d.polygon([(cx - fx * r * .9, cy - r * .6), (cx - fx * r * 2.1, cy + r * .9), (cx - fx * r * 1.5, cy + r * 1.1), (cx - fx * r * .6, cy)], fill=255)
    if 'sword' in actor.props:  # curved blade from the right hand, along the forearm
        ex, ey = q('RightForeArm')
        wx, wy = q('RightHand')
        ux2, uy2 = wx - ex, wy - ey
        Lu = math.hypot(ux2, uy2) or 1
        ux2, uy2 = ux2 / Lu, uy2 / Lu
        nx2, ny2 = -uy2, ux2
        bl = .46 * s
        pts = []
        for i in range(12):
            u = i / 11
            bend = .06 * s * u * u
            pts.append((wx + ux2 * bl * u + nx2 * bend, wy + uy2 * bl * u + ny2 * bend))
        back = [(x - nx2 * .018 * s * (1 - i / 11), y - ny2 * .018 * s * (1 - i / 11)) for i, (x, y) in enumerate(pts)]
        d.polygon(pts + back[::-1], fill=255)
        d.line([(wx - nx2 * .05 * s, wy - ny2 * .05 * s), (wx + nx2 * .05 * s, wy + ny2 * .05 * s)], fill=255, width=max(1, int(.016 * s)))
    if 'shield' in actor.props:
        lx, ly = q('LeftForeArm')
        rr = .1 * s
        d.ellipse([lx - rr, ly - rr, lx + rr, ly + rr], fill=255)
    if 'spear' in actor.props:
        ex, ey = q('RightForeArm')
        wx, wy = q('RightHand')
        d.line([(wx - face * .1 * s, wy + .35 * s), (wx + face * .1 * s, wy - .75 * s)], fill=255, width=max(1, int(.014 * s)))
        tx_, ty_ = wx + face * .1 * s, wy - .75 * s
        d.polygon([(tx_, ty_ - .07 * s), (tx_ - .02 * s, ty_), (tx_ + .02 * s, ty_)], fill=255)
    if ss > 1:
        lay = lay.resize((W, H), Image.LANCZOS)
    m = np.asarray(lay, np.float32) / 255 * alpha
    st = actor.style
    region = canvas.crop((x0, y0, x1, y1))
    arr = np.asarray(region, np.float32)
    col = np.array(st['body'], np.float32)
    if st.get('halo'):  # soft backlight so a dark figure reads on a dark painting
        g = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(max(2, h * .045))), np.float32) / 255
        hc = np.array(st['halo'], np.float32)
        arr = arr + (hc - arr) * (g * st.get('halo_k', .6))[..., None]
    out = arr * (1 - m[..., None]) + col * m[..., None]
    if st.get('rim_w', 0) > 0:  # thin warm rim on the side facing the light
        sh = np.roll(m, int(-face * max(1, h * st['rim_w'])), axis=1)
        rim = np.clip(m - sh, 0, 1)[..., None]
        out = out * (1 - rim * .8) + np.array(st['rim'], np.float32) * rim * .8
    canvas.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)), (x0, y0))


def shadow(canvas, actor, t, strength=.35):
    """Soft contact shadow under the feet."""
    P, _ = actor.at(t)
    fx = (P['LeftFoot'][0] + P['RightFoot'][0]) / 2
    w = actor.height * .32
    lay = Image.new('L', canvas.size, 0)
    ImageDraw.Draw(lay).ellipse([fx - w, actor.ground - w * .12, fx + w, actor.ground + w * .12], fill=int(255 * strength))
    lay = lay.filter(ImageFilter.GaussianBlur(actor.height * .03))
    black = Image.new('RGB', canvas.size, (0, 0, 0))
    canvas.paste(black, (0, 0), lay)

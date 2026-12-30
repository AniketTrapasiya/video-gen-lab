"""The Player Who Never Logged Out, vertical remake. blender -b --factory-startup -P logout.py -- --shots 1A --out f [--at 0/0.5/0.9]
Uses the toolkit and actors of ../roblox-dream (rb.py, cast.py). The camera usually looks toward +Z, so +x is on screen LEFT."""
import os, sys; HZ = os.path.dirname(os.path.abspath(__file__)); D_ = os.path.join(os.path.dirname(HZ), 'roblox-dream'); sys.path.insert(0, D_)
import rb, cast
from cast import *
TL.clear(); TL.update({s['id']: s for s in json.load(open(os.path.join(HZ, 'timeline.json')))}); SHOT.clear(); cast.OUT = os.path.join(HZ, arg('--out', 'frames'))
CY, PINK, RED, AMB, GRN, WHITE = (.2, .85, 1), (1, .25, .65), (1, .14, .1), (1, .62, .2), (.3, 1, .5), (1, 1, 1)
MAT['cyan'] = glow('cyan', 7.0); MAT['hot'] = glow('hot', 4.0); MAT['label'] = glow('label', 2.2)
G = {}
def lerp(a, b, u): return V(a).lerp(V(b), u)
def cam(p0, p1, q0, q1, u, fov=46, fs=3.5, shake=0.0, roll=0.0, soft=True, focus=None):
    a = smooth(0, 1, u) if soft else u; s = shk(NOW['t'], shake) if shake else V((0, 0, 0)); shoot(lerp(p0, p1, a) + s, lerp(q0, q1, a) + s, fov, focus, fs, roll)
def TM(p, yaw=0.0, k=1.0, rx=0.0, rz=0.0): return T(*p) @ R(0, yaw, 0) @ R(rx, 0, rz) @ Matrix.Diagonal((k, k, k, 1))

# ------------------------------------------------ people
def nochest(a): a.part['Dream'].matrix_basis = Matrix.Diagonal((.001, .001, .001, 1)); return a
def hood(s, col, dk):
    s.add('Torso', (1.5, .75, .5), (0, .74, .62), 'cloth', dk, (.35, 0, 0), .16); s.add('Torso', (1.3, .55, .12), (0, -.55, -.52), 'cloth', dk, bevel=.05)
    [s.add('Torso', (.08, .7, .06), (q * .22, .45, -.54), 'plastic', (.93, .95, 1), bevel=.02) for q in (-1, 1)]; [s.add(n, (1.07, .2, 1.07), (0, -.95, 0), 'cloth', dk, bevel=.05) for n in ('ArmL', 'ArmR')]
    for n in ('ShoeL', 'ShoeR'): s.add(n, (1.1, .14, 1.12), (0, -.18, -.02), 'plastic', (.96, .96, .96), bevel=.04)
def alex_dress(s):
    hc = (.09, .08, .11); hood(s, (.14, .46, .9), (.08, .3, .66))
    for x, y, z, w, h, d, rz in ((-.42, .06, -.62, .42, .5, .26, .25), (-.06, .14, -.66, .4, .42, .26, -.18), (.34, .08, -.64, .42, .52, .26, .2), (.62, -.05, .15, .24, .75, .8, 0), (-.62, -.05, .15, .24, .75, .8, 0), (-.3, .42, .0, .5, .44, .7, .3), (.25, .46, -.15, .52, .5, .6, -.25), (.05, .44, .35, .7, .4, .5, .1)): s.add('Hair', (w, h, d), (x, y, z), 'hair', hc, (0, 0, rz), .08)
def mia_dress(s):
    hc, dk = (.34, .17, .1), (.72, .2, .45); s.add('Torso', (.62, 1.95, .08), (0, 0, -.52), 'cloth', (1, .94, .97), bevel=.03); [s.add('Torso', (.66, 2.04, 1.1), (q * .7, 0, 0), 'cloth', (.92, .36, .64), bevel=.08) for q in (-1, 1)]
    for q in (-1, 1): s.add('Hair', (.24, 1.1, .9), (q * .64, -.42, .15), 'hair', hc); s.add('Hair', (.62, .34, .2), (q * .34, -.08, -.62), 'hair', hc, (0, 0, q * .24), .07)
    s.add('Hair', (.55, .55, .55), (0, .35, .7), 'hair', hc, bevel=.14); s.add('Hair', (.45, 1.3, .42), (0, -.4, .9), 'hair', hc, (.2, 0, 0), .14); s.add('Hair', (.58, .18, .3), (0, .24, .76), 'plastic', (1, .8, .25), bevel=.05)
    for n in ('ShoeL', 'ShoeR'): s.add(n, (1.08, .14, 1.1), (0, -.17, -.02), 'plastic', (.96, .94, .9), bevel=.04)
def jack_dress(s):
    hc, cap, dk = (.2, .12, .08), (.95, .66, .18), (.08, .4, .27); s.add('Torso', (.55, 1.95, .08), (0, 0, -.52), 'cloth', (.86, .93, .86), bevel=.03); [s.add('Torso', (.66, 2.04, 1.1), (q * .7, 0, 0), 'cloth', (.14, .55, .37), bevel=.08) for q in (-1, 1)]
    s.add('Hair', (1.4, .45, 1.4), (0, .34, .02), 'cloth', cap, bevel=.16); s.add('Hair', (1.15, .12, .65), (0, .18, -.92), 'cloth', cap, (.12, 0, 0), .05); [s.add('Hair', (.22, .6, .9), (q * .63, -.18, .12), 'hair', hc) for q in (-1, 1)]
    for n in ('ShoeL', 'ShoeR'): s.add(n, (1.08, .14, 1.1), (0, -.17, -.02), 'plastic', (.9, .86, .76), bevel=.04)
EYES = []
def ethan_dress(s):
    hc = (.05, .05, .07); hood(s, (.1, .12, .2), (.06, .07, .13))
    s.add('Hair', (1.5, .5, 1.5), (0, .34, .08), 'cloth', (.09, .1, .17), bevel=.18); s.add('Hair', (1.5, 1.35, .34), (0, -.18, .66), 'cloth', (.09, .1, .17), bevel=.14)
    for q in (-1, 1): s.add('Hair', (.26, 1.45, 1.0), (q * .66, -.34, .16), 'cloth', (.09, .1, .17), bevel=.1); s.add('Hair', (.45, .3, .2), (q * .36, .2, -.62), 'hair', hc, (0, 0, q * .15), .07)
    for q in (-1, 1): EYES.append(s.add('Head', (.1, .04, .02), (q * .25, .02, -.66), 'cyan', CY, bevel=.01))
ALEX = nochest(Actor('kael', 'ALEX', .8, (.74, .52, .36), (.14, .46, .9), (.1, .13, .24), (.09, .08, .11), None, (.95, .95, .97), 'cloth', alex_dress))
MIA = nochest(Actor('girl', 'MIA', .76, (.87, .65, .49), (.92, .36, .64), (.24, .22, .36), (.34, .17, .1), None, (.96, .94, .9), 'cloth', mia_dress))
JACK = nochest(Actor('brock', 'JACK', .79, (.84, .6, .44), (.14, .55, .37), (.14, .17, .2), (.2, .12, .08), None, (.88, .85, .76), 'cloth', jack_dress))
ETHAN = nochest(Actor('extra', 'ETHAN', .8, (.76, .6, .44), (.1, .12, .2), (.06, .08, .13), (.05, .05, .07), None, (.14, .16, .22), 'cloth', ethan_dress))
KA = nochest(Actor('kael', 'ALEX', .52, (.74, .52, .36), (.14, .46, .9), (.1, .13, .24), (.09, .08, .11), None, (.95, .95, .97), 'cloth', alex_dress))
KE = nochest(Actor('extra', 'ETHAN', .52, (.76, .6, .44), (.8, .34, .2), (.2, .24, .34), (.05, .05, .07), None, (.9, .9, .9), 'cloth', ethan_dress))
def eyes(g):
    for o in EYES[:2]: o.scale = (1, 1, 1) if g > .05 else (0, 0, 0); o.color = (*lin(tuple(v * max(.1, g) for v in CY)), 1)
    for o in EYES[2:]: o.scale = (0, 0, 0)
FRIENDS = lambda: (ALEX, MIA, JACK)
def trio(z=0.0, kind='idle', yaw=PI, spread=2.0, emo='n', t=None, **k):
    """Alex in the middle and a step ahead, Mia screen left, Jack screen right. yaw PI = facing +Z, 0 = facing -Z."""
    ALEX.do((0, 0, z), yaw, kind, emo=emo, t=t, **k); MIA.do((spread, 0, z - .8 * math.cos(yaw)), yaw, kind, emo=emo, t=None if t is None else t + .31, **k); JACK.do((-spread, 0, z - .8 * math.cos(yaw)), yaw, kind, emo=emo, t=None if t is None else t + .63, **k)

# ------------------------------------------------ effects shared by shots
CUBES = Swarm(420, 'spark', (CY, PINK, (1, .5, .25), (.6, .4, 1)), .5); DUST = Swarm(130, 'soft', ((.75, .85, 1),), .09)
def motes(c, box_=(9, 8, 9), sp=.25, z=1.0): t = NOW['t']; c = V(c); DUST.set(lambda i: (c + V(((hash_(i) - .5) * box_[0] + .3 * math.sin(t + i), ((hash_(i, 1) + t * sp * (.4 + hash_(i, 3))) % 1 - .5) * box_[1], (hash_(i, 2) - .5) * box_[2])), z * (.5 + hash_(i, 4)), i + t))
class Prop(Auto):
    def __init__(s, fn): Auto.__init__(s); rb.ROOT = SETS['cast']; s.r = empty(); s.k = fn(s.r)
    def objs(s): return s.k
    def at(s, m): s.used = True; s.r.matrix_world = UP @ m
class Words(Prop):
    """3D words that face the camera side they are turned to (yaw PI = readable from -Z)."""
    def __init__(s, lines, col, mat='label', gap=1.25, sizes=None):
        Prop.__init__(s, lambda r_: []); 
        for i, l in enumerate(lines):
            o = text(l, (sizes or [1] * len(lines))[i], mat, col, T(0, 0, 0), depth=.06); o.parent = s.r; o.matrix_basis = T(0, -i * gap, 0); s.k.append(o)
TITLE = Words(['THE PLAYER', 'WHO NEVER', 'LOGGED OUT'], (1, 1, 1), sizes=[1.0, 1.0, 1.0], gap=1.1)
TITLE2 = Words(['THREE FRIENDS ONLINE'], CY, sizes=[.46])
CARD = Words(['ETHAN', 'OFFLINE', 'friend request'], (1, 1, 1), sizes=[.62, .34, .3], gap=.56)
PANEL = Prop(lambda r_: [box((3.7, 2.2, .12), 'glass', (.06, .1, .2), .1, T(0, -.55, .12), r_), box((3.86, .12, .14), 'cyan', CY, .03, T(0, .58, .12), r_), box((3.86, .12, .14), 'cyan', CY, .03, T(0, -1.68, .12), r_), box((.34, .34, .14), 'label', (.55, .56, .6), .05, T(1.25, -.55, 0), r_)])
DEL = Words(['DELETE', 'QUEUED'], (1, .2, .12), 'hot', gap=1.0, sizes=[.95, .6])
STAY = Words(['1 PLAYER', 'MUST STAY'], (1, .85, .3), gap=1.0, sizes=[.9, .7])
NUMS = [Words([c], RED, sizes=[2.2]) for c in ('3', '2', '1')]
def monster_build(r_):
    k = []; b = lambda s, p, m='hollow', c=(.06, .05, .09), rz=0.0, bev=.16: k.append(box(s, m, c, bev, T(*p) @ R(0, 0, rz), r_))
    b((3.4, 3.4, 1.9), (0, 5.0, 0)); b((2.2, 1.9, 1.9), (0, 7.7, 0)); b((1.0, .26, .2), (-.52, 8.0, -1.0), 'hot', RED, -.22); b((1.0, .26, .2), (.52, 8.0, -1.0), 'hot', RED, .22)
    for q in (-1, 1):
        b((1.0, 3.6, 1.1), (q * 2.5, 5.0, 0), rz=q * .25); b((1.3, 1.5, 1.3), (q * 3.2, 2.6, -.2)); [b((.22, .9, .22), (q * 3.2 + (j - 1) * .42, 1.5, -.5), 'hot', (.75, .05, .15), (j - 1) * .1, .05) for j in range(3)]; b((1.2, 3.2, 1.3), (q * 1.0, 1.7, 0))
    [b((.4, 1.1 + .4 * (i % 3), .4), ((i - 3) * .46, 9.0 + .2 * (i % 2), 0), 'hot', (.7, .08, .2), (i - 3) * .2, .06) for i in range(7)]
    [b((.55, .55, .55), (((i * 37) % 70) / 10 - 3.5, 2 + ((i * 23) % 70) / 10, ((i * 11) % 20) / 10 - .2), rz=i) for i in range(26)]
    [b((.34, .34, .1), ((i % 3 - 1) * .7, 4.2 + (i // 3) * .75, -.99), 'hot', (.55, .03, .12), PI / 4) for i in range(6)]
    return k
MON = Prop(monster_build)
def monster(z, k=1.0, y=0.0): t = NOW['t']; MON.at(T(.18 * math.sin(t * 3), y + .25 * abs(math.sin(t * 4)), z) @ R(.05 * math.sin(t * 4), 0, .05 * math.sin(t * 2)) @ Matrix.Diagonal((k, k, k, 1))); PT[2].at((0, y + 7 * k, z - 2.5), None, RED, 900 * k * k, 1)

# ------------------------------------------------ the city
TOW = []
@build('city')
def _():
    r_ = random.Random(4); TOW.clear()
    box((15, .2, 220), 'road', (1, 1, 1), 0, T(0, -.1, 20)); [box((7, .5, 220), 'pave', (.3, .34, .5), .08, T(q * 11, .05, 20)) for q in (-1, 1)]; [box((.3, .06, 2.4), 'sign', (.9, .7, .2), .02, T(0, .03, z)) for z in range(-60, 110, 7)]
    [box((.22, .08, 220), 'neon', CY if q < 0 else PINK, .03, T(q * 7.5, .34, 20)) for q in (-1, 1)]
    for q in (-1, 1):
        z = -66.0
        while z < 112:
            w, d, h = r_.uniform(8, 13), r_.uniform(8, 12), r_.uniform(16, 44); col = r_.choice(((.14, .16, .34), (.2, .13, .32), (.1, .2, .34), (.24, .14, .26)))
            o = box((w, h, d), 'tower', col, .2, T(q * (15 + w / 2), h / 2, z + d / 2)); ks = [o]
            c = r_.choice((CY, PINK, AMB, (.6, .4, 1))); ks.append(box((.3, h * .8, .3), 'neon', c, .05, T(q * 15.05, h * .5, z + .2)))
            if r_.random() < .55: ks.append(box((.3, 2.2, d * .55), 'sign', r_.choice((CY, PINK, AMB, GRN)), .1, T(q * 14.9, r_.uniform(6, 12), z + d / 2)))
            ks.append(box((w + .5, .8, d + .5), 'wall', (.08, .09, .18), .15, T(q * (15 + w / 2), h + .4, z + d / 2)))
            TOW.append((ks, q, z + d / 2, w, h, d)); z += d + r_.uniform(.5, 2.5)
        for z in range(-48, 100, 16):
            box((.3, 6.4, .3), 'metal', (.3, .34, .48), .06, T(q * 8.6, 3.2, z)); box((1.6, .3, .7), 'lamp', (1, .78, .45), .1, T(q * 8.0, 6.4, z))
        for z in range(-30, 90, 22): light('POINT', (1, .7, .42), 1500, T(q * 7.4, 6, z), .6, False); light('POINT', CY if q < 0 else PINK, 1200, T(q * 10, 3, z + 11), .8, False)
    for k in range(5): h = 30 + 9 * ((k * 7) % 4); box((11, h, 8), 'tower', (.12, .14, .3), .2, T((k - 2) * 13, h / 2, 128))
    for p, c in (((-9, 1.0, 26), (.9, .2, .3)), ((9.6, 1.0, 48), (.95, .7, .15))): box((3, 1.3, 6), 'car', c, .4, T(p[0], p[1], p[2])); box((2.8, 1.0, 3.2), 'glass', (.2, .3, .45), .3, T(p[0], p[1] + 1.05, p[2])); [box((.5, .3, .1), 'lamp', (1, .9, .7), .05, T(p[0] + s * .9, p[1], p[2] - 3.02)) for s in (-1, 1)]
    box((9, 9, .6), 'lamp', (.75, .82, 1), 3.8, T(-42, 66, 180))
    G['csun'] = light('AREA', (.62, .72, 1), 30000, aim((-25, 45, -15), (0, 0, 20)), 30, False); light('AREA', (1, .5, .75), 14000, aim((28, 30, 50), (0, 2, 20)), 20, False)
def city(erase=None, day=False):
    """erase = z of the wave: every building behind it (smaller z) is gone and turned into flying cubes."""
    if day: sky((1.0, .42, .18), (.8, .4, .5), (.18, .28, .62), 1.0); SC.view_settings.exposure = .5; G['csun'].data.color = lin((1, .72, .45)); G['csun'].data.energy = 80000
    else: sky((.3, .12, .42), (.1, .08, .34), (.015, .02, .1), 1.0); SC.view_settings.exposure = .75; G['csun'].data.color = lin((.62, .72, 1)); G['csun'].data.energy = 30000
    gone = []
    for ks, q, z, w, h, d in TOW:
        g = erase is not None and z < erase
        for o in ks: o.hide_render = g
        if erase is not None and -6 < erase - z + 9 and erase - z < 26: gone.append((q, z, w, h, d, min(1, max(0, (erase - z + 9) / 20))))
    if erase is not None:
        def fly(i):
            if not gone: return None
            q, z, w, h, d, a = gone[i % len(gone)]
            if a <= .02 or a >= 1 and hash_(i, 5) > .5: return None
            p = V((q * (15 + w * hash_(i)), h * hash_(i, 1), z + d * (hash_(i, 2) - .5))); v = V((-q * (4 + 9 * hash_(i, 3)), 14 * (hash_(i, 4) - .3), 12 * (hash_(i, 6) - .5))) * a * a
            return p + v, (1.6 + 2.6 * hash_(i, 7)) * (1.15 - a), i + NOW['t'] * 3
        CUBES.set(fly)

# ------------------------------------------------ Alex's room
@build('room')
def _():
    r_ = random.Random(8); [box((1.6, .3, 22), 'wall', (.55, .34, .2) if i % 2 else (.48, .29, .17), .03, T(-11.2 + i * 1.6, -.15, 0)) for i in range(15)]
    box((24, 13, .5), 'wall', (.2, .28, .46), 0, T(0, 6.5, 6)); [box((.5, 13, 20), 'wall', (.17, .23, .4), 0, T(q * 11, 6.5, -4)) for q in (-1, 1)]; box((24, .6, .4), 'wall', (.85, .7, .5), .05, T(0, .3, 5.6))
    box((5.6, 4.6, .2), 'soft', (.06, .1, .3), 0, T(-3.6, 6.6, 5.7)); [box((.45, r_.uniform(.8, 3), .12), 'neon', r_.choice((CY, PINK, AMB)), .02, T(-5.9 + i * .56, 5.0, 5.55)) for i in range(9)]
    for x, y, w, h in ((-3.6, 9, 6, .3), (-3.6, 4.2, 6, .3), (-6.45, 6.6, .3, 5), (-.75, 6.6, .3, 5), (-3.6, 6.6, .18, 5)): box((w, h, .3), 'wall', (.9, .86, .8), .05, T(x, y, 5.5))
    for y in (6.2, 8.4):
        box((5, .2, .9), 'wall', (.5, .32, .2), .04, T(5.6, y, 5.4)); x = 3.4
        while x < 7.8: w = r_.uniform(.25, .55); h = r_.uniform(.9, 1.6); box((w, h, .7), 'plastic', r_.choice(((.9, .3, .3), (.2, .6, .9), (.95, .75, .2), (.4, .8, .45), (.7, .45, .9))), .05, T(x, y + .1 + h / 2, 5.4)); x += w + .06
    for x, y, c in ((1.3, 8.2, PINK), (1.3, 5.6, AMB)): box((1.7, 2.1, .1), 'plastic', c, .05, T(x, y, 5.65)); box((.9, .9, .12), 'plastic', (1, .95, .9), .2, T(x, y, 5.6) @ R(0, 0, PI / 4))
    box((5, .35, 2.4), 'wall', (.55, .36, .22), .08, T(4.8, 2.3, 3.4)); [box((.3, 2.3, .3), 'wall', (.4, .26, .16), .05, T(4.8 + q * 2.3, 1.15, 3.4 + s * .9)) for q in (-1, 1) for s in (-1, 1)]
    box((2.6, 1.7, .2), 'metal', (.1, .11, .16), .08, T(4.8, 3.9, 4.0)); G['mon'] = box((2.35, 1.45, .05), 'screen', (.25, .6, 1), .02, T(4.8, 3.9, 3.87)); box((.3, .7, .3), 'metal', (.2, .2, .26), .03, T(4.8, 2.85, 4.1))
    box((5.4, 1.1, 8), 'cloth', (.16, .3, .62), .35, T(-7.6, .9, 0)); box((5.2, .6, 2), 'cloth', (.92, .93, .97), .25, T(-7.6, 1.6, 2.6)); box((5.8, 2.6, .5), 'wall', (.5, .32, .2), .15, T(-7.6, 1.4, 4.4))
    box((8, .1, 6), 'cloth', (.62, .16, .34), .04, T(0, .06, .5))
    box((.14, 3.6, .14), 'metal', (.6, .55, .45), .03, T(8.4, 1.8, 2)); box((1.3, 1.1, 1.3), 'lamp', (1, .72, .4), .3, T(8.4, 4.0, 2)); light('POINT', (1, .7, .42), 1900, T(8.0, 4.4, 1.2), .6)
    light('AREA', (.45, .65, 1), 900, aim((-9, 8, -2), (0, 2, 2)), 6, False); light('AREA', (1, .86, .72), 700, aim((2, 11, -12), (0, 3, 2)), 8, False); G['clk'] = None
def room(): sky((.03, .04, .1), (.03, .03, .08), (.02, .02, .05)); SC.view_settings.exposure = .55

# ------------------------------------------------ the lab under the station
RACK = []
@build('lab')
def _():
    r_ = random.Random(9); RACK.clear()
    [box((3.9, .4, 3.9), 'car', (.1, .14, .24) if (i + j) % 2 else (.14, .2, .32), .08, T(i * 4, -.2, j * 4)) for i in range(-5, 6) for j in range(-6, 10)]
    for q in (-1, 1):
        for z in range(-10, 30, 4):
            box((2.2, 9, 2.8), 'metal', (.1, .13, .2), .2, T(q * 9, 4.5, z))
            for y in range(9): o = box((.14, .22, r_.uniform(.7, 2.0)), 'neon', CY if r_.random() < .8 else PINK, .03, T(q * 7.85, .9 + y * .9, z)); RACK.append(o)
    box((26, 20, 1), 'wall', (.08, .12, .22), 0, T(0, 10, 32)); [box((.25, 16, .2), 'neon', CY, .05, T(x, 8, 31.3)) for x in (-9, -4.5, 4.5, 9)]
    [box((18, .25, .5), 'neon', (.3, .7, 1), .05, T(0, 11.6, z)) for z in range(-8, 30, 8)]; box((6, 1.2, 2.6), 'metal', (.18, .24, .36), .25, T(0, .6, 9)); box((5.4, .2, 2.2), 'sign', CY, .05, T(0, 1.3, 9))
    e = empty(); G['globe'] = e; [box((.36,) * 3, 'glassy' if i % 3 else 'soft', r_.choice((CY, (.5, 1, .8), (.6, .5, 1))), .06, T(*(lambda a, b: (2.3 * math.cos(a) * math.sin(b), 2.3 * math.cos(b), 2.3 * math.sin(a) * math.sin(b)))(i * 2.4, math.acos(1 - 2 * (i + .5) / 170))), e) for i in range(170)]; box((1.1,) * 3, 'neon', CY, .2, T(0, 0, 0), e)
    light('AREA', (.4, .7, 1), 3500, aim((0, 14, 4), (0, 0, 10)), 12); light('AREA', (.9, .5, 1), 900, aim((-8, 6, -8), (0, 2, 6)), 6, False); haze((18, 12, 44), T(0, 6, 10), .006, (.6, .8, 1))
def lab(red=0.0, globe=True):
    for o in G['globe'].children: o.hide_render = not globe
    t = NOW['t']; sky((.02, .05, .1), (.01, .03, .08), (.01, .01, .04)); SC.view_settings.exposure = .6; ev.volumetric_end = 70
    G['globe'].matrix_world = UP @ T(0, 6.2, 12) @ R(.3, t * .9, .15) @ Matrix.Diagonal((1 + .03 * math.sin(t * 5),) * 3 + (1,))
    for i, o in enumerate(RACK): on = math.sin(t * (3 + 5 * hash_(i)) + i) > -.4; c = RED if red > .5 and hash_(i, 2) < red else (CY if hash_(i, 1) < .8 else PINK); o.color = (*lin(tuple(v * (1 if on else .15) for v in c)), 1)
    PT[1].at((0, 6.2, 9.5), None, RED if red > .5 else CY, 900, 1)

# ------------------------------------------------ the memory
@build('mem')
def _():
    r_ = random.Random(12); box((90, .4, 90), 'pave', (.34, .66, .3), 0, T(0, -.2, 20))
    box((9, .5, 7), 'plastic', (.66, .42, .24), .2, T(0, .02, 1))
    for q in (-1, 1): box((.35, 7.4, .35), 'metal', (.9, .3, .25), .08, T(5 + q * 2.4, 3.6, 8) @ R(0, 0, q * .16))
    box((4.6, .35, .35), 'metal', (.9, .3, .25), .08, T(5, 7.2, 8)); G['swing'] = Prop(lambda r2: [box((.08, 4.6, .08), 'metal', (.75, .75, .8), .02, T(q * .8, -2.3, 0), r2) for q in (-1, 1)] + [box((2.0, .2, .9), 'wall', (.95, .75, .2), .05, T(0, -4.6, 0), r2)])
    box((2, 3, 2), 'plastic', (.25, .6, .85), .15, T(-6, 1.5, 10)); box((2.2, .2, 5.2), 'plastic', (1, .8, .25), .08, T(-6, 1.7, 6.8) @ R(-.55)); box((2.4, 1.6, .4), 'plastic', (.9, .3, .25), .1, T(-6, 3.8, 11))
    for k in range(34):
        x, z, h = r_.uniform(-34, 34), r_.uniform(17, 52), r_.uniform(4, 8); box((.8, h * .6, .8), 'wall', (.45, .28, .17), .1, T(x, h * .3, z)); [box((2.6 - .6 * j,) * 3, 'plastic', r_.choice(((.95, .45, .3), (.98, .65, .2), (.35, .62, .3))), .4, T(x, h * .66 + j * 1.25, z) @ R(0, j)) for j in range(3)]
    [box((.22, .3, .22), 'plastic', r_.choice(((1, .9, .3), (1, .45, .6), (1, 1, 1))), .06, T(r_.uniform(-14, 14), .15, r_.uniform(-6, 16))) for _ in range(160)]
    G['bsun'] = box((11, 11, .4), 'lamp', (1, .62, .25), 5, T(4, 7, 62)); light('AREA', (1, .66, .35), 7000, aim((10, 14, 24), (0, 2, 2)), 8); light('AREA', (1, .82, .7), 1800, aim((-8, 10, -12), (0, 2, 2)), 10, False); haze((60, 20, 60), T(0, 9, 22), .0018, (1, .7, .5))
def mem(): sky((1.0, .5, .2), (.95, .45, .42), (.3, .3, .62), 1.1); SC.view_settings.exposure = -.3; ev.volumetric_end = 80; G['swing'].at(T(5, 7.2, 8) @ R(.35 * math.sin(NOW['t'] * 2)))

# ------------------------------------------------ the corridor
PLAT = []
@build('cor')
def _():
    PLAT.clear()
    for i in range(34):
        z = -44 + i * 3.6; o = box((11, .9, 3.45), 'metal', (.16, .14, .24), .15, T(0, -.45, z)); a = box((11.1, .14, .16), 'neon', RED if i % 3 == 0 else CY, .03, T(0, .03, z - 1.72)); PLAT.append((o, a, z))
        for q in (-1, 1):
            if i % 2 == 0: box((1.4, 15, 1.4), 'wall', (.12, .09, .2), .2, T(q * 8.4, 5, z)); box((.2, 9, .2), 'neon', RED if i % 4 == 0 else (.6, .2, 1), .04, T(q * 7.65, 5, z))
        if i % 3 == 0: box((18, .8, .8), 'wall', (.12, .09, .2), .1, T(0, 12.6, z)); box((4, .16, .3), 'neon', RED, .03, T(0, 12.1, z))
    light('AREA', (1, .3, .3), 7000, aim((0, 18, 24), (0, 2, 0)), 10, False); light('AREA', (.45, .6, 1), 6000, aim((-6, 12, -26), (0, 2, 0)), 10); haze((18, 16, 120), T(0, 7, 16), .0035, (.85, .6, 1))
def cor(gap=None, fall=None):
    """gap = z of a missing tile. fall = z: tiles behind it drop away."""
    sky((.2, .02, .1), (.08, .01, .1), (.01, .0, .04)); SC.view_settings.exposure = .2; ev.volumetric_end = 90
    for o, a, z in PLAT:
        d = 0.0 if fall is None or z > fall else min(30, (fall - z) ** 2 * .5); gn = gap is not None and abs(z - gap) < 2.0
        for ob, y, dz in ((o, -.45, 0), (a, .03, -1.72)): ob.matrix_world = UP @ T(0, y - d, z + dz) @ R(d * .06, 0, d * .03 * (1 if int(z) % 2 else -1)); ob.hide_render = gn or d > 29

# ------------------------------------------------ the central server
@build('core')
def _():
    disc_ = [box((3.8, .5, 3.8), 'car', (.13, .17, .3) if (i + j) % 2 else (.18, .24, .4), .1, T(i * 3.9, -.25, j * 3.9)) for i in range(-5, 6) for j in range(-5, 8) if i * i + (j - 1) ** 2 < 34]
    for k in [q for q in range(16) if q not in (7, 8, 9)]: a = k * PI / 8; box((1.3, 2.6, 1.3), 'metal', (.14, .18, .3), .2, T(math.sin(a) * 17, 1.3, 8 + math.cos(a) * 17)); box((.3, 1.8, .3), 'neon', CY, .05, T(math.sin(a) * 16.2, 1.5, 8 + math.cos(a) * 16.2))
    box((5, 1.0, 5), 'metal', (.2, .26, .42), .3, T(0, .5, 13)); box((3, .6, 3), 'sign', CY, .2, T(0, 1.2, 13))
    G['pil'] = [box((1.1, 26, 1.1), 'soft', (.35, .8, 1), .2, T(0, 14, 13)), box((2.0, 26, 2.0), 'glassy', (.6, .85, 1), .3, T(0, 14, 13))]
    G['rings'] = []
    for r2, n_ in ((3.6, 16), (5.4, 24), (7.4, 32)):
        e = empty(); G['rings'].append(e); [box((.85, .22, .4), 'cyan' if k % 4 == 0 else 'metal', CY if k % 4 == 0 else (.45, .55, .75), .05, T(math.sin(a) * r2, 0, math.cos(a) * r2) @ R(0, a, 0), e) for k, a in enumerate(i * 2 * PI / n_ for i in range(n_))]
    light('AREA', (.45, .7, 1), 3800, aim((-10, 16, -8), (0, 2, 6)), 10); light('AREA', (1, .5, .75), 1800, aim((12, 8, 2), (0, 3, 6)), 8, False); haze((44, 30, 44), T(0, 13, 8), .004, (.6, .75, 1))
def core(power=1.0, col=CY, rings=True):
    for e in G['rings']:
        for o in e.children: o.hide_render = not rings
    t = NOW['t']; sky((.03, .08, .2), (.02, .03, .14), (.005, .008, .05)); SC.view_settings.exposure = .55; ev.volumetric_end = 70
    for k, e in enumerate(G['rings']): e.matrix_world = UP @ T(0, 5.6 + k * .5, 13) @ R((.35, -.22, .12)[k], t * (1.6, -1.1, .7)[k] * power, (.1, .2, -.15)[k])
    for o in G['pil']: o.color = (*lin(tuple(min(1, v * (.7 + .3 * power)) for v in col)), 1)
    PT[1].at((0, 6, 10.5), None, col, 1400 * power, 1)
def stream(a, b, n=150, k=1.0): t = NOW['t']; a, b = V(a), V(b); CUBES.set(lambda i: (lambda q: (a.lerp(b, q) + V((math.sin(i * 2.4 + q * 7), math.cos(i * 1.7 + q * 5), math.sin(i + q * 6))) * (.3 + 1.4 * math.sin(PI * q)), .3 * k * (1 - q * .6), i + t * 4))((t * .7 + hash_(i)) % 1) if i < n else None)

@build('card')
def _(): box((2, 2, .5), 'wall', (.05, .05, .1), .1, T(0, 0, 0))

# ================================================================ the shots
# ---- cold open
@shot('1A', 'core')
def _(t, u):
    core(.7, rings=False); ETHAN.do((0, 1.5, 8.2), 0, 'idle', emo='s', head=(.1 - .2 * ease(.3, 1.6, t), 0, 0)); eyes(ease(.7, 1.4, t)); lit((0, 5, 8.2), k=(.7, .85, 1), kp=100, front=0, dist=4); motes((0, 5, 7))
    cam((.3, 5.3, 3.2), (0, 5.15, 5.0), (0, 5.0, 8.2), (0, 5.1, 8.2), u, 44, 2.0)
@shot('1B', 'city')
def _(t, u):
    city(); trio(40, 'run', PI, 2.0, 'j', t=t); motes((0, 8, 30), (20, 16, 30), .1, 1.6)
    cam((0, 40, -26), (0, 13, 12), (0, 8, 60), (0, 3, 44), u, 54, 9, focus=40)
@shot('1C', 'city')
def _(t, u):
    city(); z = 6 + t * 5; trio(z, 'run', PI, 2.0, 'j', mouth='grin'); TITLE.at(TM((0, 12.2 + .2 * math.sin(t * 2), z + 4), 0, 1.0 * pop(0, t + .1, .4))); TITLE2.at(TM((0, 8.2, z + 4), 0, 1.05 * pop(0, t - .5, .35)))
    lit((0, 3, z), kp=220, front=PI, dist=7, rp=260, r_=PINK); cam((0, 2.4, z + 17), (0, 3.2, z + 14), (0, 8.2, z), (0, 8.0, z), u, 62, 7, soft=False)
@shot('1D', 'city')
def _(t, u):
    city(); z = 20 + t * 9; JACK.do((-1.0, 0, z + 1.6), PI, 'run', emo='j', mouth=None, head=(0, .7 * math.sin(min(PI, t * 2.2)), 0)); ALEX.do((1.6, 0, z - .2), PI, 'run', emo='j', mouth='grin'); MIA.do((.3, 0, z - 2.4), PI, 'run', emo='j', mouth='smile')
    lit((0, 3, z), kp=200, front=PI, dist=6, rp=280, r_=CY); cam((-8.5, 2.2, z + 6), (-6.5, 2.6, z + 8), (0, 3.2, z), (0, 3.4, z + .5), u, 50, 2.8, .05, -.06, False)
@shot('1E', 'city')
def _(t, u):
    city(); z = 38; q = min(1, t / 1.3); y = 4.4 * math.sin(PI * q); ALEX.do((0, y, z + q * 9), PI, 'fall' if q < 1 else 'cheer', emo='j', mouth='grin', armL=(2.8, .6) if q < 1 else None, armR=(2.8, .6) if q < 1 else None, legL=(.9, .1) if q < 1 else None, legR=(-.4, .1) if q < 1 else None)
    MIA.do((3, 0, z - 2 + t * 6), PI, 'run', emo='j'); JACK.do((-3, 0, z - 3 + t * 6), PI, 'run', emo='j'); lit((0, 4, z + 4), kp=220, front=PI, dist=7, rp=300, r_=PINK)
    cam((2, .5, z + 15), (-1, .7, z + 14), (0, 3.5, z + 3), (0, 4.6, z + 6), u, 52, 4, hit(t, 1.3, .35, 7))
@shot('1F', 'city')
def _(t, u):
    city(); MIA.do((0, 0, 40), 0, 'idle', emo='W' if t > .5 else 'n', head=(0, -.25 * ease(0, .6, t), 0), armR=(1.4 * ease(.4, .8, t), -.1)); ALEX.do((2.4, 0, 43), .3, 'idle', emo='W'); JACK.do((-2.6, 0, 42), -.3, 'idle', emo='n')
    lit((0, 3.4, 40), kp=130, front=0, dist=5, rp=300, r_=CY); cam((-.9, 3.6, 33.4), (-.2, 3.7, 35.2), (0, 3.4, 40), (0, 3.5, 40), u, 44, 2.0)
@shot('1G', 'city')
def _(t, u):
    city(); z = 60; ETHAN.do((0, 0, z), 0, 'idle', emo='n', head=(.22 - .3 * ease(.2, 1.1, t), 0, 0)); eyes(ease(.5, 1.0, t)); stream((0, 0, z + 1), (0, 9, z + 1), 60, .8)
    lit((0, 3.4, z), k=(.6, .8, 1), kp=90, front=0, dist=5, rp=420, r_=CY); s = 1 - .0; cam((.0, .8, z - 11), (0, 3.6, z - 5.4), (0, 3.0, z), (0, 3.6, z), u, 46, 2.2)
# ---- warning
@shot('2A', 'room')
def _(t, u):
    room(); ALEX.do((.4, 0, 0), .15, 'idle', emo='a', armL=(.1, .25), armR=(.1, .25), head=(-.04, 0, 0)); ETHAN.do((-2.6, 0, 3.2), .45, 'idle', emo='n'); eyes(1); lit((.4, 3.6, 0), kp=80, front=.15, dist=4, rp=200, r_=CY)
    cam((2.6, 3.7, -7.2), (1.4, 3.7, -5.6), (.0, 3.4, 0), (.3, 3.6, 0), u, 46, 2.2)
@shot('2B', 'room')
def _(t, u):
    room(); ETHAN.do((0, 0, 1), 0, 'idle', emo='s', armR=(1.7 * ease(1.2, 1.7, t), .05), head=(-.05, 0, 0)); eyes(1); G['mon'].color = (*lin(RED if t > 1.5 else (.25, .6, 1)), 1)
    PT[0].at((0, 2, -1.5), None, CY, 140, .5); lit((0, 3.6, 1), k=(.65, .8, 1), kp=70, front=0, dist=4, rp=260, r_=CY); cam((-.5, 2.6, -4.6), (.2, 3.5, -3.6), (0, 3.6, 1), (0, 3.65, 1), u, 46, 1.8, roll=.07 * u)
@shot('2C', 'room')
def _(t, u):
    room(); JACK.do((0, 0, 0), 0, 'idle', emo='j', mouth=None, armL=(1.1, .4), armR=(1.1, .4), head=(0, 0, .18)); MIA.do((2.6, 0, 2.2), .4, 'idle', emo='w', look='r'); ALEX.do((-2.8, 0, 2.6), -.4, 'idle', emo='n')
    lit((0, 3.5, 0), kp=100, front=0, dist=4, rp=170, r_=AMB); cam((-1.6, 3.5, -7.4), (-.6, 3.5, -6.4), (0, 3.2, 0), (0, 3.3, 0), u, 46, 2.4)
@shot('2D', 'room')
def _(t, u):
    room(); q = ease(.3, 1.4, t); ALEX.do((-1.4, 0, 2), -.2, 'idle', emo='W'); MIA.do((1.4, 0, 2), .2, 'idle', emo='W', head=(-.2, 0, 0)); JACK.do((3.6, 0, 3), .4, 'idle', emo='W')
    G['mon'].color = (*lin(RED if int(t * 9) % 2 else (.25, .6, 1)), 1); CUBES.set(lambda i: (V((mix(-10, 10, hash_(i)), 10 - ((hash_(i, 1) + t * .5) % 1) * 9 * q, mix(1, 5, hash_(i, 2)))), .5 * q * hash_(i, 3), i + t * 6) if i < 110 else None)
    lit((0, 3, 2), k=(1, .6, .6), kp=110, front=0, dist=6, rp=260, r_=RED); cam((0, 9, -10), (0, 4, -9), (0, 2, 3), (0, 3.6, 3), u, 52, 4, .12, -.08 + .16 * u)
@shot('2E', 'room')
def _(t, u):
    room(); MIA.do((0, 0, 0), 0, 'idle', emo='W', mouth=None, armL=(2.2, -.25), armR=(2.2, -.25), head=(-.1, .12 * math.sin(t * 8), 0)); ALEX.do((-3, 0, 3), -.3, 'idle', emo='W')
    G['mon'].color = (*lin(RED), 1); lit((0, 3.3, 0), k=(1, .75, .75), kp=100, front=0, dist=4, rp=320, r_=RED); cam((1.2, 3.0, -6.6), (.1, 3.45, -4.2), (0, 3.2, 0), (0, 3.45, 0), u, 46, 1.8, .06)
# ---- erasure
@shot('3A', 'city')
def _(t, u):
    w = -26 + t * 26; city(w); trio(44, 'idle', 0, 2.2, 'W'); lit((0, 3, 44), kp=200, front=0, dist=7, rp=300, r_=PINK); s = shk(t, .25 + .5 * u)
    cam((3, 5.0, 66), (1, 4.2, 58), (0, 9, 20), (0, 8, 20), u, 58, 9, .2 + .3 * u, focus=20)
@shot('3B', 'city')
def _(t, u):
    z = 14 + t * 13; city(z - 17); trio(z, 'run', PI, 2.0, 'W', rate=1.15); lit((0, 3, z), kp=220, front=PI, dist=6, rp=350, r_=PINK)
    cam((2.2, 1.6, z + 9.5), (.6, 2.0, z + 8.5), (0, 3.4, z - 2), (0, 3.8, z - 3), u, 56, 3.5, .22, .08, False)
@shot('3C', 'city')
def _(t, u):
    z = 36 + t * 13; city(z - 11); ALEX.do((.6, 0, z), PI, 'run', emo='W', head=(0, -.9 * ease(.3, .8, t) * (1 - ease(1.5, 1.9, t)), 0)); MIA.do((-1.7, 0, z + 1.6), PI, 'run', emo='W'); JACK.do((2.7, 0, z + 2.6), PI, 'run', emo='W')
    lit((0, 3, z), kp=220, front=PI, dist=6, rp=300, r_=CY); cam((9.5, 3.0, z + 3), (8.0, 1.6, z - 1), (0, 3.2, z + 1), (0, 3.6, z - 1), u, 55, 2.8, .2, -.05, False)
@shot('3D', 'city')
def _(t, u):
    w = 8 + t * 24; city(w); z = 70 + t * 10; trio(z, 'run', PI, 2.0, 'W')
    cam((-4, 34, 96), (3, 46, 108), (0, 3, 40), (0, 0, 56), u, 62, 11, .2, .12 - .24 * u, focus=60)
@shot('3E', 'city')
def _(t, u):
    z = 62 + t * 12; city(z - 14); k = min(2, int(t / (NOW['d'] / 3))); q = t - k * NOW['d'] / 3; NUMS[k].at(TM((0, 10.6, z + 3), 0, 1.3 * pop(0, q + .08, .25)))
    trio(z, 'run', PI, 2.0, 'W', rate=1.25); lit((0, 3, z), k=(1, .7, .7), kp=240, front=PI, dist=7, rp=350, r_=RED); PT[0].at((0, 10, z + 1), None, RED, 1600, 1)
    cam((0, 2.0, z + 16), (0, 2.4, z + 13), (0, 6.6, z), (0, 6.6, z), u, 56, 4, .25, soft=False)
@shot('3F', 'city')
def _(t, u):
    city(80); ETHAN.do((0, 0, 108), 0, 'idle', emo='a', armL=(2.6, .35), head=(0, 0, 0)); eyes(1); z = 93 + min(t * 3, 4); trio(z, 'run' if t < 1.35 else 'idle', PI, 3.2, 'W')
    lit((0, 3.6, 108), k=(.7, .85, 1), kp=150, front=0, dist=5, rp=320, r_=CY); PT[0].at((4, 3, 110), None, RED, 900, .6)
    cam((1.0, 8.0, 83), (.4, 6.0, 88), (0, 3.2, 106), (0, 3.6, 108), u, 44, 4)
# ---- underground
@shot('4A', 'lab')
def _(t, u):
    lab(); trio(-6 + t * 2.6, 'walk', PI, 1.8, 'W'); motes((0, 6, 6), (16, 10, 24), .06, 1.2); lit((0, 3, -6 + t * 2.6), k=(.7, .85, 1), kp=100, front=PI, dist=6, rp=300, r_=PINK)
    cam((0, 10.6, -15), (0, 4.6, -12.5), (0, 2, 4), (0, 4.6, 12), u, 56, 6, focus=12)
@shot('4B', 'lab')
def _(t, u):
    lab(); trio(1.5, 'idle', PI, 2.5, 'W', head=(-.3, 0, 0)); lit((0, 3, 1.5), k=(.6, .85, 1), kp=90, front=PI, dist=6, rp=300, r_=CY)
    a = mix(-.4, .45, smooth(0, 1, u)); c = V((0, 4.8, 9)); shoot(c + V((math.sin(a) * 15, mix(-.6, 1.4, u), -math.cos(a) * 15)), c, 56, 14, 4)
@shot('4C', 'lab')
def _(t, u):
    lab(ease(.2, .9, t), False); MIA.do((0, 0, 3), 0, 'idle', emo='s', armR=(1.7, .05), head=(-.05, 0, 0)); DEL.at(TM((0, 6.0, 5.6), PI, .78 * pop(.5, t, .3))); lit((0, 3.4, 3), k=(1, .7, .7), kp=100, front=0, dist=4, rp=320, r_=RED)
    cam((.7, 3.2, -5.4), (.1, 3.6, -4.2), (0, 4.0, 3), (0, 4.1, 3), u, 52, 2.2, hit(t, .6, .3, 6))
@shot('4D', 'lab')
def _(t, u):
    lab(.3); ALEX.do((0, 0, 3), 0, 'idle', emo='W', armR=(1.45, -.12), head=(.02, 0, 0), lean=.08 * u)
    PANEL.at(T(-1.0, 4.0, 1.2) @ Matrix.Diagonal((.42, .42, .42, 1))); o = [box_ for box_ in ()]; CARD.used = False; lit((0, 3.5, 3), kp=80, front=0, dist=4, rp=300, r_=CY)
    G.setdefault('mark', Prop(lambda r_: [box((.2, .75, .08), 'cyan', CY, .02, T(0, 0, 0) @ R(0, 0, a), r_) for a in (0, PI / 2)] + [box((.55, .55, .06), 'label', AMB, .02, T(0, 0, .04) @ R(0, 0, PI / 4), r_)])).at(T(-1.0, 3.8, 1.05) @ R(0, 0, t * 1.2))
    cam((1.6, 4.0, -4.6), (.6, 3.8, -3.6), (-.2, 3.6, 3), (-.1, 3.7, 3), u, 46, 1.8)
# ---- memory
@shot('5A', 'mem')
def _(t, u):
    mem(); w = math.sin(t * 7); KA.do((1.1, 0, 2), PI / 2 + .25, 'kneel', emo='j', armR=(1.3 + .25 * w, .1), head=(.2, 0, 0)); KE.do((-1.1, 0, 2), -PI / 2 - .25, 'kneel', emo='j', armL=(1.3 - .25 * w, .1), head=(.2, 0, 0))
    SPK_ = [box_ for box_ in ()]; CUBES.set(lambda i: (V((0, 1.0, 2.0)) + V((math.sin(i * 2.4), 0, math.cos(i * 2.4))) * (2.6 * ((t * .6 + hash_(i)) % 1)) + V((0, 3.4 * ((t * .6 + hash_(i)) % 1), 0)), .28 * (1 - (t * .6 + hash_(i)) % 1), i + t) if i < 50 else None)
    lit((0, 1.8, 2), k=(1, .8, .55), kp=90, front=0, dist=5, rp=300, r_=(1, .55, .25)); motes((0, 4, 4), (14, 8, 12), .08, 1.3); cam((-6, 7.0, -8), (1.4, 3.0, -7), (0, 2.0, 2), (0, 2.1, 2), u, 46, 2.4)
@shot('5B', 'mem')
def _(t, u):
    mem(); x = -3 + t * 2.4; KA.do((x + 1.2, 0, 3), PI / 2, 'run', emo='j', mouth=None if t < 1.8 else 'grin'); KE.do((x - 1.6, .1, 3), PI / 2, 'run', emo='j', mouth='grin')
    lit((x, 2, 3), k=(1, .8, .55), kp=110, front=0, dist=6, rp=300, r_=(1, .55, .25)); motes((x, 3, 3), (14, 8, 10), .08, 1.3); cam((x, 2.6, -8.6), (x + .2, 2.4, -7.8), (x, 2.3, 3), (x, 2.3, 3), u, 46, 2.0, roll=-.05, soft=False)
@shot('5C', 'mem')
def _(t, u):
    mem(); KE.do((0, 0, 2), 0, 'idle', emo='s', armR=(1.4, .1), head=(.06, 0, .08)); KA.do((1.9, 0, 7 + t * 2.6), PI, 'walk', emo='n'); lit((0, 2.2, 2), k=(1, .78, .55), kp=90, front=0, dist=4, rp=330, r_=(1, .5, .25)); motes((0, 3, 3), (10, 7, 8), .05)
    cam((-.5, 2.5, -4.6), (-.1, 2.6, -3.4), (.1, 2.2, 2), (0, 2.35, 2), u, 46, 1.8)
@shot('5D', 'mem')
def _(t, u):
    mem(); KE.do((0, 0, 2), 0, 'sit', emo='s', head=(.3, 0, 0)); g = ease(1.0, 2.4, t); G['bsun'].color = (*lin(tuple(mix(a, b, g) for a, b in zip((1, .62, .25), (.5, .2, .5)))), 1); SC.view_settings.exposure = -.3 - .5 * g
    lit((0, 1.6, 2), k=(.8, .65, .9), kp=60 * (1 - .4 * g), front=0, dist=5, rp=240, r_=(.6, .4, 1)); motes((0, 3, 3), (12, 8, 10), -.1); cam((0, 3.0, -6), (0, 11, -17), (0, 1.8, 2), (0, 2.6, 2), u, 46, 3)
    G['bsun'].color = G['bsun'].color
@shot('5E', 'lab')
def _(t, u):
    lab(.2); ALEX.do((0, 0, 3), 0, 'idle', emo='s', tears=t > 1.0, head=(.12, 0, .06)); lit((0, 3.5, 3), k=(.75, .85, 1), kp=85, front=0, dist=4, rp=300, r_=CY); motes((0, 4, 3), (7, 6, 6), .05)
    cam((-.6, 3.7, -2.6), (-.2, 3.75, -1.2), (0, 3.6, 3), (0, 3.65, 3), u, 44, 1.6)
@shot('5F', 'core')
def _(t, u):
    core(.5, rings=False); ETHAN.do((0, 1.5, 8.2), 0, 'idle', emo='j' if t > 1.3 else 's', head=(.1 - .12 * u, 0, -.08)); eyes(.8); lit((0, 5, 8.2), k=(.75, .85, 1), kp=100, front=0, dist=4); motes((0, 5, 7), (7, 7, 6), .05)
    cam((-2.6, 5.6, 2.2), (-.8, 5.3, 3.6), (0, 4.9, 8.2), (0, 5.0, 8.2), u, 46, 1.8)
# ---- betrayal
@shot('6A', 'lab')
def _(t, u):
    lab(ease(2.2, 3.0, t)); JACK.do((0, 0, 3), 0, 'idle', emo='s', armR=(.6, .5 + .3 * math.sin(t * 6)), armL=(.6, .5), head=(.16, .14 * math.sin(t * 5), 0)); ALEX.do((3.0, 0, 6.4), .7, 'idle', emo='a'); MIA.do((-3.0, 0, 6.4), -.7, 'idle', emo='W')
    lit((0, 3.4, 3), k=(1, .85, .75), kp=90, front=0, dist=4, rp=300, r_=PINK); cam((2.4, 4.6, -5.6), (-.4, 3.4, -3.6), (0, 3.3, 3), (0, 3.55, 3), u, 46, 2.0, .04)
@shot('6B', 'lab')
def _(t, u):
    lab(1, False); SC.view_settings.exposure = .0; trio(2, 'idle', 0, 2.2, 'W', head=(-.35, 0, 0)); DEL.at(TM((0, 8.0, 5), PI, 1.0 + .15 * math.sin(t * 12))); CUBES.set(lambda i: (V((mix(-7, 7, hash_(i)), 13 - ((hash_(i, 1) + t * .9) % 1) * 13, mix(-2, 14, hash_(i, 2)))), .45 * hash_(i, 3), i + t * 7))
    PT[0].at((0, 9, 0), None, RED, 700, 1); lit((0, 3, 2), k=(1, .5, .5), kp=90, front=0, dist=6, rp=300, r_=RED); cam((0, 1.0, -11), (0, 1.6, -9), (0, 5, 4), (0, 5.4, 4), u, 58, 4, .3, -.1 + .2 * u)
@shot('6C', 'cor')
def _(t, u):
    cor(); z = 26 - 6 * u; q = ease(.3, 1.8, t); monster(z, 1.35 * q + .15, -6 * (1 - q)); trio(2, 'idle', PI, 2.0, 'W', head=(-.3, 0, 0), legL=(-.35 * ease(2.0, 2.4, t), .05)); s = shk(t, hit(t, 1.8, .9, 3) + .06)
    lit((0, 3, 2), k=(.8, .7, 1), kp=90, front=PI, dist=6, rp=300, r_=RED); CUBES.set(lambda i: (V((mix(-5, 5, hash_(i)), 9 * q * hash_(i, 1) * (t * .5 % 1 + .4), z + mix(-3, 3, hash_(i, 2)))), .7 * hash_(i, 3), i + t * 4) if i < 120 else None)
    cam((.5, 2.4, -13), (0, 1.4, -10.5), (0, 5.0, z), (0, 8.4, z), u, 52, 7, hit(t, 1.8, .9, 3) + .05, focus=18)
@shot('6D', 'cor')
def _(t, u):
    cor(); ETHAN.do((0, 0, 0), 0, 'idle', emo='a', armL=(.3, .9), armR=(.3, .9), head=(0, .2 * (1 - ease(0, .5, t)), 0)); eyes(1); monster(16 - 3 * u, 1.3)
    lit((0, 3.5, 0), k=(.7, .85, 1), kp=110, front=0, dist=4, rp=340, r_=RED); cam((1.2, 3.5, -6.6), (.4, 3.6, -5.0), (0, 4.0, 0), (0, 3.8, 0), u, 50, 2.6, .1)
# ---- chase
@shot('7A', 'cor')
def _(t, u):
    z = 6 - t * 13; cor(fall=z + 19); monster(z + 17, 1.25); trio(z, 'run', 0, 2.0, 'W', rate=1.2); ETHAN.do((1.0, 0, z + 4), 0, 'run', emo='a'); eyes(1); lit((0, 3, z), kp=200, front=0, dist=6, rp=350, r_=RED)
    cam((3.0, 2.0, z - 10), (.6, 2.4, z - 9), (0, 4.2, z + 4), (0, 4.6, z + 6), u, 56, 4, .25, .1, False)
@shot('7B', 'cor')
def _(t, u):
    z = -8 - t * 13; cor(fall=z + 8); monster(z + 13, 1.2); ALEX.do((1.6, 0, z), 0, 'run', emo='W', rate=1.3); MIA.do((-1.4, 0, z - 2), 0, 'run', emo='W', rate=1.3); JACK.do((0, 0, z + 2.4), 0, 'run', emo='W', rate=1.2)
    lit((0, 3, z), kp=200, front=0, dist=6, rp=350, r_=CY); cam((7.0, 7.0, z - 9), (6.6, 4.0, z - 8), (0, 3.0, z + 3), (0, 3.0, z + 3), u, 62, 4, .3, -.08, False)
@shot('7C', 'cor')
def _(t, u):
    cor(gap=-.8, fall=None); f = ease(.1, 1.7, t); JACK.do((0, -3.0 * f * f, -.8), 0, 'fall', emo='W', mouth='o'); ALEX.do((0, 0, -5.4 - .1), PI, 'run', emo='W'); monster(19, 1.2)
    lit((0, 1.6, -1), kp=130, front=0, dist=5, rp=320, r_=RED); cam((3.2, 7.6, 7.5), (1.8, 6.6, 5.6), (0, 2.0, -1.4), (0, .4, -1.2), u, 50, 2.6, .12, .2 * u)
@shot('7D', 'cor')
def _(t, u):
    cor(gap=-.8); g = ease(1.7, 2.6, t); ALEX.do((0, 0, -3.3), PI, 'prone' if t < 1.7 else 'kneel', emo='a', armR=(mix(2.9, 1.9, g), -.05), armL=(mix(.4, 1.6, g), .2))
    h = ALEX.hand('R') if g < 1 else V((0, 0, 0)); JACK.do((0, mix(-3.9, 0, g), mix(-.8, 1.9, g) if g < 1 else 1.9), 0, 'idle', emo='W' if g < 1 else 's', armR=(3.05 * (1 - g) + .1, .05), armL=(1.2 * (1 - g), .6), legL=(.3 * math.sin(t * 9) * (1 - g), .1), legR=(-.3 * math.sin(t * 9) * (1 - g), .1))
    monster(17 - 4 * u, 1.2); lit((0, 1.6, -1), k=(1, .85, .7), kp=140, front=0, dist=5, rp=320, r_=RED); SC.view_settings.exposure = .4
    cam((13.0, 5.0, -5.5), (11.5, 3.6, -3.6), (0, .6, -2.2), (0, 1.8, -1.4), u, 50, 2.2, .05 + hit(t, 1.7, .3, 5))
@shot('7E', 'cor')
def _(t, u):
    cor(); ETHAN.do((0, 0, 0), PI, 'idle', emo='a', armL=(1.6, .45), armR=(1.6, .45), legL=(.45, .1), legR=(-.45, .1), lean=-.14, head=(-.12, -1.0 * ease(.1, .4, t) * (1 - ease(1.2, 1.6, t)), 0)); eyes(1); monster(13 - 2 * u, 1.3)
    shield = [(V((0, 4, 3.4)) + V((math.sin(i * 2.4) * 4.6 * hash_(i) ** .5, math.cos(i * 2.4) * 4.2 * hash_(i) ** .5, .3 * math.sin(t * 9 + i)))) for i in range(150)]; k = pop(.2, t, .4); CUBES.set(lambda i: (shield[i], .55 * k, i + t * 2) if i < 150 and k > .02 else None)
    PT[0].at((0, 5, 2), None, CY, 1500 * k, 1); cam((5.6, 2.0, -8), (3.6, 2.6, -7), (0, 4.6, 3), (0, 4.4, 3), u, 56, 3.5, .15, -.08)
@shot('7F', 'cor')
def _(t, u):
    cor(); z = -2 - t * 11; trio(z, 'run', 0, 1.9, 's', rate=1.15); ETHAN.do((0, 0, 4), PI, 'idle', emo='a', armL=(1.6, .5), armR=(1.6, .5), lean=-.2); eyes(1); monster(11, 1.3)
    k = 1 + u; CUBES.set(lambda i: (V((0, 4, 7)) + V((math.sin(i * 2.4) * 5 * hash_(i) ** .5, math.cos(i * 2.4) * 4.6 * hash_(i) ** .5, .4 * math.sin(t * 9 + i))) * k, .55, i + t * 3) if i < 200 else None); PT[0].at((0, 6, 6), None, CY, 2600, 1)
    lit((0, 3, z), kp=200, front=0, dist=6, rp=300, r_=CY); cam((0, 3.0, z - 10), (0, 7.5, z - 13), (0, 3.6, z + 5), (0, 3.8, z + 8), u, 56, 5, .1, soft=False)
# ---- choice
@shot('8A', 'core')
def _(t, u):
    core(1.0, (1, .72, .3) if t > .6 else CY); trio(-3 + min(t, 1.4) * 2.6, 'walk' if t < 1.4 else 'idle', PI, 2.1, 'W', head=(-.3, 0, 0)); STAY.at(TM((0, 10.4, 6), PI, 1.3 * pop(.5, t, .35))); lit((0, 3, 0), kp=110, front=PI, dist=6, rp=320, r_=PINK)
    cam((0, 2.0, -15), (0, 3.0, -13), (0, 7.4, 9), (0, 7.2, 9), u, 62, 5, focus=14)
@shot('8B', 'core')
def _(t, u):
    core(1.0); ALEX.do((0, 0, 3.6), 0, 'walk' if t > .9 else 'idle', emo='a', armR=(1.0, .3), head=(-.05, 0, 0)); MIA.do((3.0, 0, .4), PI + .3, 'idle', emo='W'); JACK.do((-3.0, 0, .4), PI - .3, 'idle', emo='W')
    lit((0, 3.4, 3.6), k=(1, .85, .75), kp=100, front=0, dist=4, rp=360, r_=CY); cam((.9, 3.3, -3.6), (.2, 3.6, -1.8), (0, 3.6, 3.6), (0, 3.7, 3.6), u, 46, 1.8)
@shot('8C', 'core')
def _(t, u):
    core(1.0); ETHAN.do((-1.2, 0, 3.6), -.9, 'idle', emo='j' if t > 1.6 else 's', armR=(1.45 * ease(.3, .9, t), -.1), head=(.05, -.2 * math.sin(t * 4) * (t < 1.0), 0)); eyes(.7); ALEX.do((1.5, 0, 3.6), .9, 'idle', emo='s')
    lit((0, 3.4, 3.6), k=(.9, .9, 1), kp=130, front=0, dist=5, rp=360, r_=CY); cam((-2.0, 3.8, -6.6), (.2, 3.6, -5.6), (0, 3.4, 3.6), (0, 3.5, 3.6), u, 50, 2.4)
@shot('8D', 'core')
def _(t, u):
    core(1.0); ALEX.do((0, 0, 3), 0, 'idle', emo='s', tears=True, head=(.14, .1 * math.sin(t * 3), 0)); lit((0, 3.4, 3), k=(1, .85, .8), kp=90, front=0, dist=4, rp=380, r_=CY)
    cam((-.4, 3.5, -2.4), (0, 3.6, -1.0), (0, 3.6, 3), (0, 3.65, 3), u, 44, 1.6)
@shot('8E', 'core')
def _(t, u):
    core(1.2); ETHAN.do((0, 0, 3), 0, 'idle', emo='j' if t > 1.5 else 'n', head=(.06, 0, -.1)); eyes(.8); g = ease(1.6, 3.0, t); motes((0, 4, 3), (8, 8, 7), .2, 1.6); lit((0, 3.5, 3), k=(1, .88, .72), kp=100 + 60 * g, front=0, dist=4, rp=380, r_=CY)
    cam((.5, 3.6, -2.8), (0, 3.6, -1.0), (0, 3.6, 3), (0, 3.65, 3), u, 46, 1.6)
@shot('8F', 'core')
def _(t, u):
    core(1.5 + u * 2); g = ease(0, 1.6, t); ETHAN.do((0, 1.5 + 2.6 * g, 11.2), 0, 'idle', emo='j', armL=(.3, 1.5 * g), armR=(.3, 1.5 * g), head=(-.3 * g, 0, 0)); eyes(1); trio(-2, 'idle', PI, 2.1, 's', head=(-.3, 0, 0))
    stream((0, 6 + 2 * g, 11), (0, 22, 13), 260, 1.4); lit((0, 3, -2), k=(.8, .9, 1), kp=130, front=PI, dist=6, rp=400, r_=CY); cam((1.0, 2.4, -13), (-1.0, 3.4, -11), (0, 6, 11), (0, 9, 11), u, 58, 5, focus=16)
@shot('8G', 'core')
def _(t, u):
    g = ease(.4, 1.9, t); core(4, (.8, .95, 1)); trio(-2 - 3 * u, 'idle', PI, 2.1, 's', head=(-.3, 0, 0)); ETHAN.do((0, 4.1 + 3 * u, 11.2), 0, 'idle', emo='j', armL=(.3, 1.5), armR=(.3, 1.5)); eyes(1)
    CUBES.set(lambda i: (V((0, 8, 12)) + V((math.sin(i * 2.4) * math.sqrt(hash_(i)), math.cos(i * 1.7), math.cos(i * 2.4) * .6 - .4)).normalized() * (1 + 32 * g * (.4 + hash_(i, 1))), 1.3 * g * hash_(i, 2) + .2, i + t * 3))
    SC.view_settings.exposure = .55 + 3.6 * ease(1.4, 2.4, t); PT[0].at((0, 8, 8), None, WHITE, 6000 * g, 2); cam((0, 3.4, -13), (0, 4.0, -15), (0, 7.5, 11), (0, 8, 11), u, 60, 5, .35 * g, focus=18)
# ---- return and twist
@shot('9A', 'city')
def _(t, u):
    city(day=True); trio(40, 'idle', PI, 2.2, 'j' if t > 1 else 'W', head=(-.1, .2 * math.sin(t * 1.5), 0)); SC.view_settings.exposure = .5 + 2.4 * (1 - ease(0, .7, t)); lit((0, 3, 40), k=(1, .82, .6), kp=200, front=PI, dist=7, rp=300, r_=(1, .7, .4)); motes((0, 8, 40), (20, 14, 20), .05, 1.5)
    cam((-5, 3.0, 56), (3, 14, 64), (0, 4, 36), (0, 5, 26), u, 56, 6, focus=22)
@shot('9B', 'city')
def _(t, u):
    city(day=True); JACK.do((-.9, 0, 40), .75, 'idle', emo='s', head=(.2 - .2 * ease(1.2, 2, t), 0, 0), armR=(1.3 * ease(1.0, 1.5, t), -.1)); ALEX.do((1.5, 0, 40), -.75, 'idle', emo='n' if t < 1.4 else 'j', armR=(1.3 * ease(1.2, 1.7, t), -.1))
    lit((.3, 3.2, 40), k=(1, .82, .6), kp=130, front=0, dist=5, rp=300, r_=(1, .6, .3)); cam((1.6, 3.6, 29), (-.4, 3.4, 30.5), (.3, 3.0, 40), (.3, 3.1, 40), u, 52, 2.4)
@shot('9C', 'city')
def _(t, u):
    city(day=True); MIA.do((0, 0, 40), 0, 'idle', emo='j', armR=(2.6 * ease(.9, 1.3, t), .3)); ALEX.do((2.6, 0, 41.6), .2, 'cheer' if t > 1.5 else 'idle', emo='j'); JACK.do((-2.6, 0, 41.6), -.2, 'cheer' if t > 1.6 else 'idle', emo='j')
    CUBES.set(lambda i: (lambda q: (V((mix(-8, 8, hash_(i, 1)), q * 9 * hash_(i, 2) if q < 1 else 0, 43 + mix(-3, 9, hash_(i, 3)))), .55 * (1 - q * .2), i + t * 2 * (1 - q)))(min(1, max(0, t * .6 - hash_(i) * .5))) if i < 160 else None)
    lit((0, 3.2, 40), k=(1, .85, .65), kp=130, front=0, dist=5, rp=300, r_=(1, .7, .4)); cam((-.6, 2.6, 32), (0, 3.8, 30), (0, 3.4, 40), (0, 3.8, 40), u, 50, 3)
@shot('10A', 'room')
def _(t, u):
    room(); ALEX.do((0, 0, 1), 0, 'idle', emo='n' if t < 1.3 else 'W', armR=(1.0, -.2), armL=(1.0, -.2), head=(.32 - .3 * ease(1.3, 1.7, t), 0, 0))
    g = ease(1.2, 1.5, t); G['mon'].color = (*lin((.25, .6, 1)), 1); PT[0].at((0, 3.0, -.6), None, CY, 30 + 200 * g, .4); PANEL.at(T(-.3, 5.6, -.2) @ Matrix.Diagonal((.5 * pop(1.2, t, .3),) * 3 + (1,))) if g else None
    lit((0, 3.4, 1), k=(.5, .65, 1), kp=40, front=0, dist=4, rp=200, r_=AMB); cam((-6, 6.0, -10), (-1.6, 4.6, -8), (0, 3.2, 1), (0, 4.0, 1), u, 46, 2.6)
@shot('10B', 'room')
def _(t, u):
    room(); ALEX.do((1.3, 0, 4.0), -.9, 'idle', emo='W'); k = pop(0, t + .15, .3); PANEL.at(T(0, 4.6, -1.0) @ R(0, .14 * math.sin(t * 1.5), 0) @ Matrix.Diagonal((.95 * k,) * 3 + (1,))); CARD.at(T(0, 4.75, -1.15) @ R(0, .14 * math.sin(t * 1.5), 0) @ R(0, PI, 0) @ Matrix.Diagonal((.95 * k,) * 3 + (1,)))
    PT[0].at((0, 4, -2.6), None, CY, 80, .5); lit((1.3, 3.2, 4), k=(.6, .75, 1), kp=50, front=-.9, dist=4); motes((0, 4, 0), (7, 6, 4), .05, .6); cam((.3, 4.3, -9.4), (-.1, 4.4, -7.6), (0, 4.2, -1), (0, 4.2, -1), u, 46, 2.0)
@shot('10C', 'room')
def _(t, u):
    room(); ALEX.do((0, 0, 1), 0, 'idle', emo='W', head=(.03, 0, .05)); PT[0].at((-.8, 3.4, -.8), None, CY, 130, .4); lit((0, 3.5, 1), k=(.55, .72, 1), kp=55, front=0, dist=4, rp=240, r_=CY)
    cam((.5, 3.6, -4.0), (0, 3.65, -2.6), (0, 3.55, 1), (0, 3.65, 1), u, 44, 1.6)
@shot('10D', 'room')
def _(t, u):
    room(); o = ease(.0, .5, t); ALEX.do((-1.6, 0, 0), .0 + PI * ease(1.2, 2.0, t) * .85, 'idle', emo='W'); ETHAN.do((1.5, 0, 3.4), .25, 'idle', emo='j' if t > 1.4 else 'n', head=(.12 - .2 * ease(.6, 1.4, t), 0, 0)); eyes(ease(.3, 1.0, t))
    G['mon'].color = (*lin(CY), 1); SC.view_settings.exposure = .55 - .35 * (1 - o); PT[0].at((2.8, 4.6, 4.8), None, CY, 700 * o, .6); lit((1.5, 3.6, 3.4), k=(.55, .75, 1), kp=60, front=.25, dist=4, rp=420, r_=CY)
    stream((1.5, .2, 3.8), (1.5, 9, 3.8), 40, .5); cam((-1.8, 4.2, -8.4), (.4, 3.9, -5.0), (.4, 3.3, 2.4), (1.2, 3.7, 3.4), u, 48, 2.4)
FIVE = Words(['PLAYER 5', 'has joined'], (1, .16, .1), 'hot', gap=.95, sizes=[.95, .55])
def five_build(r_):
    b = lambda sz, at, m='hollow', c=(.015, .01, .02): box(sz, m, c, .1, T(*at), r_)
    return [b((2, 2, 1), (0, 3.0, 0)), b((1.35, 1.35, 1.35), (0, 4.75, 0)), b((1, 2, 1), (-1.55, 3.0, 0)), b((1, 2, 1), (1.55, 3.0, 0)), b((1, 2, 1), (-.52, 1.0, 0)), b((1, 2, 1), (.52, 1.0, 0)), b((.34, .14, .06), (-.3, 4.85, -.71), 'hot', RED), b((.34, .14, .06), (.3, 4.85, -.71), 'hot', RED)]
SHADE = Prop(five_build)
@shot('10E', 'room')
def _(t, u):
    room(); L_ = TL['10E']['lines'][0]; q = ease(.1, 1.0, t); ALEX.do((-2.1, 0, .6), PI * .85, 'idle', emo='W'); ETHAN.do((2.1, 0, .9), PI * 1.15, 'idle', emo='W'); eyes(1)
    SHADE.at(T(0, 0, 4.4 - 1.2 * u) @ Matrix.Diagonal((1.05, 1.05, 1.05, 1))); FIVE.at(TM((0, 8.0, 2.0), PI, pop(.25, t, .3))); G['mon'].color = (*lin(RED if int(t * 7) % 2 else (.1, .02, .02)), 1)
    SC.view_settings.exposure = .3 - .25 * q; PT[0].at((0, 5.5, 2.0), None, RED, 260 * q, .6); lit((0, 3.4, 1), k=(1, .5, .5), kp=35, front=0, dist=5, rp=260, r_=RED)
    cam((0, 3.4, -10.5), (0, 4.0, -8.0), (0, 4.6, 3), (0, 5.0, 3), u, 50, 4, hit(t, .25, .3, 5))
@shot('10F', 'card')
def _(t, u): sky((.02, .02, .05), (.02, .02, .05), (.02, .02, .05)); shoot((0, 0, -12), (0, 0, 0), 40, None, 8)

ids = arg('--shots', '').split(','); at = arg('--at', ''); film(ids if ids != ['all'] else list(TL), (lambda N: [min(N - 1, int(N * float(x))) for x in at.split('/')]) if at else None)

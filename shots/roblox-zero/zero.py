"""The Boy Born With Zero Magic. blender -b --factory-startup -P zero.py -- --shots 1A --out f [--at 0/0.5/0.9]   Uses the village, star shapes and actors of ../roblox-stars/stars.py."""
import os, sys; HZ = os.path.dirname(os.path.abspath(__file__)); _s = os.path.join(os.path.dirname(HZ), 'roblox-stars', 'stars.py')
_src = open(_s).read().split("ids = arg('--shots'")[0].replace('os.path.abspath(__file__)', repr(_s)); exec(compile(_src, _s, 'exec'), globals())
TL.clear(); TL.update({s['id']: s for s in json.load(open(os.path.join(HZ, 'timeline.json')))}); SHOT.clear(); import cast; cast.OUT = os.path.join(HZ, arg('--out', 'frames'))
VIO, HOT = (.62, .2, 1), (1, .3, .75); MAT['vio'] = glow('vio', 1.25); MAT['num'] = glow('num', 1.5)

# ------------------------------------------------ people
def milo_dress(s):
    hc, dn, yl = (.10, .08, .10), (.24, .36, .58), (.98, .76, .2)
    for x, y, z, w, h, d, rz in ((-.42, .02, -.62, .42, .46, .26, .25), (0, .06, -.66, .42, .4, .26, -.15), (.4, .02, -.62, .4, .46, .26, .15), (.63, -.1, .1, .24, .8, .8, 0), (-.63, -.1, .1, .24, .8, .8, 0)): s.add('Hair', (w, h, d), (x, y, z), 'hair', hc, (0, 0, rz), .1)
    s.add('Hair', (1.42, .5, 1.42), (0, .32, .02), 'cloth', yl, bevel=.14); s.add('Hair', (1.2, .12, .6), (0, .12, -.92), 'cloth', yl, (.15, 0, 0), .05)
    s.add('Torso', (1.4, 1.1, .1), (0, -.35, -.53), 'cloth', dn, bevel=.05); [s.add('Torso', (.3, 2.05, 1.1), (q * .55, 0, 0), 'cloth', dn, bevel=.05) for q in (-1, 1)]; s.add('Torso', (2.06, .6, 1.08), (0, -.78, 0), 'cloth', dn, bevel=.06); [s.add('Torso', (.2, .2, .1), (q * .55, .28, -.58), 'metal', yl, bevel=.03) for q in (-1, 1)]; s.add('Torso', (.6, .45, .08), (0, -.35, -.6), 'cloth', tuple(v * .8 for v in dn), bevel=.03)
MILO = nochest(Actor('kael', 'MILO', .66, (.70, .47, .31), (.93, .9, .84), (.24, .36, .58), (.10, .08, .10), None, (.86, .3, .2), 'cloth', milo_dress))
def hat(s, col, band, y=.35, k=1.0):
    s.add('Hair', (2.2 * k, .16, 2.2 * k), (0, y - .1, 0), 'cloth', col, bevel=.06); [s.add('Hair', ((1.42 - i * .3) * k, .62, (1.42 - i * .3) * k), (.05 * i * i, y + .25 + i * .5, .06 * i), 'cloth', col, (0, 0, -.06 * i), .1) for i in range(4)]; s.add('Hair', (1.5 * k, .24, 1.5 * k), (0, y + .08, 0), 'metal', band, bevel=.04)
def robe(s, col, band):
    s.add('Torso', (2.12, .3, 1.12), (0, .85, 0), 'metal', band, bevel=.06); s.add('Torso', (.34, 1.9, .1), (0, -.05, -.53), 'metal', band, bevel=.03); s.add('Torso', (2.3, 1.5, 1.4), (0, -1.55, 0), 'cloth', col, bevel=.14); s.add('Torso', (2.36, .2, 1.46), (0, -2.2, 0), 'metal', band, bevel=.05); [s.add(n, (1.2, .8, 1.2), (0, -.62, 0), 'cloth', col, bevel=.1) for n in ('ArmL', 'ArmR')]
def rival_dress(s): hc = (.97, .82, .4); [s.add('Hair', (.2, .7, .9), (q * .64, -.35, .1), 'hair', hc) for q in (-1, 1)]; s.add('Hair', (1.2, .3, .3), (.1, -.05, -.62), 'hair', hc, (0, 0, .15)); robe(s, (.62, .1, .2), (1, .76, .28)); hat(s, (.62, .1, .2), (1, .76, .28))
RIVAL = nochest(Actor('brock', 'RIVAL', .74, (.97, .8, .66), (.62, .1, .2), (.2, .1, .12), (.97, .82, .4), None, (.2, .1, .1), 'cloth', rival_dress))
def master_dress(s): father_dress(s); robe(s, (.22, .14, .5), (.9, .85, 1)); hat(s, (.22, .14, .5), (.9, .85, 1), .45, 1.05); s.add('Head', (1.0, 1.5, .4), (0, -.95, -.62), 'hair', (.9, .9, .95), bevel=.14)
MASTER = nochest(Actor('wren', 'MASTER', .95, (.9, .74, .62), (.22, .14, .5), (.1, .08, .2), (.9, .9, .95), None, (.1, .08, .1), 'cloth', master_dress))
WZ = []
def wizards(n):
    while len(WZ) < n:
        k = len(WZ); c = ((.16, .36, .72), (.14, .5, .4), (.55, .2, .6), (.75, .4, .12), (.2, .2, .46), (.6, .16, .3))[k % 6]
        def dr(s, c=c, k=k): hat(s, c, (1, .8, .35)); robe(s, c, (1, .8, .35)); [s.add('Hair', (.24, 1.0, .9), (q * .64, -.5, .15), 'hair', HC[k % 4]) for q in (-1, 1) if k % 2]
        WZ.append(nochest(Actor(('extra', 'lyra', 'extra', 'girl')[k % 4], None, .62 + .05 * (k % 3), SK[k % 4], c, (.12, .1, .16), HC[k % 4], None, (.15, .1, .1), 'cloth', dr)))
    return WZ[:n]
class Prop(Auto):
    def __init__(s, fn): Auto.__init__(s); rb.ROOT = SETS['cast']; s.r = empty(); s.k = fn(s.r)
    def objs(s): return s.k
    def at(s, m): s.used = True; s.r.matrix_world = UP @ m
BROOM = Prop(lambda r_: [box((.16, 4.4, .16), 'wall', (.62, .42, .24), .05, T(0, .3, 0), r_), box((.9, .3, .4), 'wall', (.8, .2, .2), .06, T(0, -1.95, 0), r_)] + [box((.16, .9, .3), 'leaf', (.92, .76, .36) if k % 2 else (.82, .64, .28), .03, T((k - 3) * .15, -2.5, 0) @ R(0, 0, (k - 3) * .06), r_) for k in range(7)])
def broom(p, a=0.0, f=0.0, yaw=0.0): BROOM.at(TV(p) @ R(0, yaw, 0) @ R(f, 0, a) @ Matrix.Diagonal((.8, .8, .8, 1)))
class Nums(Auto):
    """Magic numbers that float over the heads."""
    T_ = ('0', '0', '0', '0', '0', '0', '0', '0', '92', '87', '64', '75', '98', '81', '70', '100')
    def __init__(s): Auto.__init__(s); rb.ROOT = SETS['cast']; s.o = [text(c, 1.15, 'num', (1, 1, 1), T(0, 0, 0), depth=.12) for c in s.T_]; s.on_ = set()
    def objs(s): return s.o
    def put(s, i, p, col, k=1.0, z=1.0, yaw=PI): s.used = True; s.on_.add(i); s.o[i].matrix_world = UP @ TV(p) @ R(0, yaw, 0) @ Matrix.Diagonal((z, z, z, 1)); s.o[i].color = (*(v * k for v in lin(col)), 1)
    def apply(s): [setattr(o, 'hide_render', i not in s.on_) for i, o in enumerate(s.o)]; s.on_ = set()
NUM = Nums(); RED, GRN = (1, .16, .14), (.35, 1, .5)
def over(A, i, col=GOLDC, z=1.0, k=1.0, dy=0.0, yaw=PI): NUM.put(i, A.head() + V((0, (1.35 if A is MILO else 2.45) * A.scale / .66 + .12 * math.sin(NOW['t'] * 2.4 + i) + dy, 0)), col, k, z, yaw)

# ------------------------------------------------ the hungry spell: a turning storm of blocks round one great eye, seen from +Z
VB, VD = Swarm(300, 'vio', ((.5, .1, 1), (1, .15, .6), (.25, .12, 1), (.7, .2, 1)), 1.0), Swarm(210, 'hollow', ((.09, .04, .14), (.05, .03, .09)), 1.0)
EYE = Prop(lambda r_: [disc(1, .3, 'vio', (.86, .62, 1), T(0, 0, 0), 24), disc(.72, .34, 'vio', HOT, T(0, 0, .02), 24), disc(.42, .4, 'hollow', (.01, .005, .02), T(0, 0, .04), 20), box((.2, .2, .1), 'white', (1, 1, 1), .03)])
for _o in EYE.k[:3]: _m = UP.inverted() @ _o.matrix_world; _o.parent = EYE.r; _o.matrix_basis = _m @ R(0, 0, 0)
EYE.k[3].parent = EYE.r
FL = Matrix()       # discs lie flat; the eye stands upright
def eye_put(c, r, look=(0, 0), lid=1.0): EYE.at(TV(c) @ Matrix.Diagonal((r, r * max(.04, lid), r, 1))); [o.__setattr__('matrix_basis', T(look[0] * q, look[1] * q, z) @ FL) for o, q, z in zip(EYE.k, (0, .16, .30), (0, .12, .24))]; EYE.k[3].matrix_basis = T(look[0] * .3 - .16, look[1] * .3 + .18, .5)
def vortex(c, r, eye=1.0, look=(0, 0), lid=1.0, pull=None, sp=1.0, tilt=0.0):
    """pull = (point, spread): part of the blocks fly from there into the storm"""
    c = V(c); t = NOW['t'] * sp; TM = TV(c) @ R(tilt)
    def f(i, n, dk):
        h, g = hash_(i, dk), hash_(i, dk + 1)
        if pull and i % 3 == 0: q = (NOW['t'] * .45 + h) % 1; a = i * 2.4 + q * 7; p = V(pull[0]) + V((mix(-1, 1, g), .2 * hash_(i, 7), mix(-1, 1, hash_(i, 8)))) * pull[1]; e = c + V((math.sin(a), math.cos(a), 0)) * r * .5; p = p.lerp(e, q * q) + V((math.sin(a), 0, math.cos(a))) * r * .5 * math.sin(PI * q); return p, r * .05 * (.6 + g) * (1.2 - .5 * q), a
        u = h ** .7; a = i * 2.39996 + t * (.7 + 1.5 / (.35 + u)); rad = r * (.42 + .75 * u); return TM @ V((math.sin(a) * rad, math.cos(a) * rad, (g - .5) * r * .5 - u * r * .35)), r * (.045 + .075 * g) * (1.25 if dk else 1), a * 1.3 + i
    VB.set(lambda i: f(i, 300, 0)); VD.set(lambda i: f(i, 210, 3))
    if eye > .02: eye_put(c + V((0, 0, r * .12)), r * .34 * eye, look, lid)
def night_v(d=.2): vil(d); sky((.22, .08, .3), (.10, .04, .2), (.02, .01, .07)); G['vfill'].data.color = lin((.62, .4, 1))

# ------------------------------------------------ the academy hall
@build('acad')
def _():
    r_ = random.Random(3); [box((3.9, .4, 3.9), 'car', (.34, .28, .5) if (i + j) % 2 else (.82, .78, .9), .06, T(i * 4, -.2, j * 4)) for i in range(-5, 6) for j in range(-12, 9)]
    for q in (-1, 1):
        box((2, 46, 100), 'wall', (.38, .34, .5), .1, T(q * 21, 22, -8))
        for z in range(-48, 34, 12):
            box((3.4, 40, 3.4), 'wall', (.62, .58, .74), .3, T(q * 17, 20, z)); box((4.6, 2, 4.6), 'wall', (.5, .46, .62), .3, T(q * 17, 1, z)); box((4.6, 2, 4.6), 'wall', (1, .8, .4), .3, T(q * 17, 26, z)); c = r_.choice(COLS); box((.4, 17, 5.4), 'soft', tuple(v * .7 for v in c), .4, T(q * 19.8, 17, z + 6)); [box((.6, .4, 5.8), 'wall', (.3, .26, .4), .05, T(q * 19.6, y, z + 6)) for y in (12, 17, 22)]; box((.6, 17, .4), 'wall', (.3, .26, .4), .05, T(q * 19.6, 17, z + 6))
            box((.3, 9, 3), 'cloth', r_.choice(((.6, .1, .2), (.16, .3, .66), (.2, .45, .3))), .06, T(q * 15.1, 17, z)); box((.34, 1.4, 1.4), 'metal', (1, .8, .35), .1, T(q * 15, 18, z) @ R(PI / 4))
    box((44, 46, 2), 'wall', (.42, .38, .55), .1, T(0, 22, -50)); G['rose'] = disc(8, .6, 'soft', (.75, .5, 1), T(0, 24, -48.6) @ R(PI / 2), 12); [box((.6, 16, .6), 'wall', (.3, .26, .4), .05, T(0, 24, -48.2) @ R(0, 0, k * PI / 6)) for k in range(6)]; box((44, 2, 100), 'wall', (.3, .27, .42), .1, T(0, 45, -8)); box((44, 46, 2), 'wall', (.42, .38, .55), .1, T(0, 22, 36))
    for k in range(40): x, y, z = r_.uniform(-13, 13), r_.uniform(9, 20), r_.uniform(-42, 24); box((.35, 1.1, .35), 'plastic', (.95, .92, .84), .06, T(x, y, z)); box((.2, .42, .2), 'lamp', (1, .7, .3), .06, T(x, y + .8, z))
    for q in (-1, 1):
        for z in range(-36, 26, 9): box((5, 14, 2), 'wall', (.4, .25, .16), .1, T(q * 12.6, 7, z + 2) @ R(0, q * -PI / 2)) if False else None
    [box((1.2 + .3 * hash_(k), .3, 1.6), 'plastic', COLS[k % 6], .05, T(q * (11.4 + .5 * hash_(k)), .2 + .32 * (k % 7), z)) for k in range(98) for q, z in [((-1) ** (k // 7), -34 + (k // 7) * 4.4)]]
    box((3, 4, 3), 'wall', (.5, .46, .62), .2, T(0, 2, -26)); box((3.8, .5, 3.4), 'wall', (1, .8, .4), .12, T(0, 4.2, -26) @ R(.3)); G['bk'] = [box((1.5, .28, 2), 'cloth', (.16, .05, .2), .06, T(q * .78, 4.7, -25.9) @ R(.3)) for q in (-1, 1)] + [box((1.36, .2, 1.8), 'soft', (.95, .85, .7), .04, T(q * .76, 4.9, -25.9) @ R(.3)) for q in (-1, 1)]
    light('AREA', (1, .84, .62), 9000, aim((0, 40, 0), (0, 0, -4)), 30, False); light('AREA', (.55, .5, 1), 5200, aim((-14, 26, 22), (0, 2, -6)), 18); [light('POINT', (1, .66, .34), 900, T(q * 9, 12, z), 1, False) for q in (-1, 1) for z in (-24, 4)]; haze((42, 44, 86), T(0, 22, -8), .004, (.85, .8, 1))
def acad(k=1.0): sky((.2, .16, .3), (.14, .1, .26), (.06, .05, .14)); ev.volumetric_end = 110; SC.view_settings.exposure = .25

# ------------------------------------------------ inside the spell: the machine
HEART = [(x, y, z) for x in range(-5, 6) for y in range(-6, 6) for z in range(-2, 3) if (lambda X, Y: (X * X + Y * Y - 1) ** 3 - X * X * Y ** 3 < 0)(x / 4.4, (y + .6) / 4.4) and (abs(z) < 2 or abs(x) + abs(y) < 6)]
HT = Swarm(len(HEART), 'vio', ((1, 1, 1),), .93); HC0 = V((0, 14, -24)); FLOWP = []
def pipe_pt(k, u): sx = -1 if k % 2 else 1; j = k // 2; a, b, c, d = V((sx * (12 + j * 4), -1, -12 - j * 8)), V((sx * (12 + j * 4), 9 + j * 3, -14 - j * 6)), V((sx * (9), 12 + j * 3, -24)), HC0 + V((sx * 4, (j - 1) * 2, 0)); return a * (1 - u) ** 3 + b * 3 * u * (1 - u) ** 2 + c * 3 * u * u * (1 - u) + d * u ** 3
@build('mach')
def _():
    r_ = random.Random(6); [box((5.8, .6, 5.8), 'metal', (.26, .22, .34) if (i + j) % 2 else (.2, .17, .28), .1, T(i * 6, -.3, -j * 6 + 12)) for i in range(-5, 6) for j in range(11)]
    for k in range(6):
        for s_ in range(16): a, b = pipe_pt(k, s_ / 16), pipe_pt(k, (s_ + 1) / 16); seg_(a, b, 1.7, 'glassy', (.7, .9, 1)); s_ % 4 == 0 and seg_(a, a + (b - a) * .3, 2.3, 'metal', (.75, .56, .28))
        p = pipe_pt(k, 0); disc(3.6, 1.4, 'wall', (.34, .24, .18), T(p.x, .3, p.z), 10); box((1.1, 6, 1.1), 'wall', (.38, .3, .26), .12, T(p.x + 2.2, 3, p.z + 1)); [box((3.2 - .8 * j, .5, .5), 'wall', (.38, .3, .26), .08, T(p.x + 2.2, 4 + j * 1.2, p.z + 1) @ R(0, j * 1.3, .5 * (-1) ** j)) for j in range(3)]; G.setdefault('dead', []).append([box((w, w * .7, w), 'leaf', (.36, .3, .26), .3, T(p.x + 2.2, 6 + b, p.z + 1)) for w, b in ((4.4, 0), (3, 2.2), (1.8, 3.8))])
    G['gear'] = []
    for z_, r2, n_ in ((-28, 11, 18), (-31, 15.5, 26)):
        e = empty(); e.matrix_world = UP @ TV((HC0.x, HC0.y, z_)); G['gear'].append(e); [box((3.1, 2.6, 1.6), 'metal', (.8, .6, .3) if n_ == 18 else (.45, .36, .55), .15, T(math.sin(a) * r2, math.cos(a) * r2, 0) @ R(0, 0, -a), e) for a in [k * 2 * PI / n_ for k in range(n_)]]; [box((1.6, 3, 1.4), 'metal', (.7, .5, .25), .15, T(math.sin(a) * (r2 + 2), math.cos(a) * (r2 + 2), 0) @ R(0, 0, -a), e) for a in [k * 2 * PI / (n_ // 2) for k in range(n_ // 2)]]
    [box((3.2, 2.4 + 2 * (k % 2), 3.2), 'metal', (1, .78, .34), .2, T(-4.8 + k * 2.4, 27.5 + (k % 2), -26)) for k in range(5)]; box((13.4, 2.6, 3.4), 'metal', (1, .78, .34), .2, T(0, 25.6, -26)); [box((1.2, 1.2, .6), 'neon', c, .1, T(x, 25.6, -24.2) @ R(0, 0, PI / 4)) for x, c in ((-4, HOT), (0, (.3, .8, 1)), (4, HOT))]
    box((4, 2.4, 3), 'metal', (.36, .3, .44), .2, T(0, 1.2, -9)); G['lev'] = Prop(lambda r2: [box((.5, 4.6, .5), 'metal', (.75, .75, .82), .1, T(0, 2.3, 0), r2), box((1.3, 1.3, 1.3), 'neon', (1, .2, .2), .2, T(0, 4.8, 0), r2)])
    box((160, 200, 1), 'wall', (.07, .05, .12), 0, T(0, 50, -62)); light('AREA', (.7, .55, 1), 5200, aim((-16, 26, 16), (0, 6, -14)), 18); light('AREA', (1, .6, .35), 1500, aim((16, 10, 12), (0, 4, -12)), 12, False)
def mach(good=0.0, beat=1.0, eye=None):
    t = NOW['t']; sky((.10, .05, .18), (.07, .03, .14), (.02, .01, .05)); ev.volumetric_end = 60; SC.view_settings.exposure = .5; col = tuple(mix(a, b, good) for a, b in zip((.8, .2, 1), (.3, 1, .45))); p = 1 + .055 * beat * max(0, math.sin(t * 5.2)) ** 3; TB = lin(col); HT.set(lambda i: (HC0 + V(HEART[i]) * p * 1.12, 1.12 * p, 0)); [o.__setattr__('color', (*(v * (.65 + .6 * hash_(i) + .3 * math.sin(t * 4 + i)) for v in TB), 1)) for i, o in enumerate(HT.o)]; HT.dirty = True
    for k, e in enumerate(G['gear']): e.matrix_world = UP @ TV((HC0.x, HC0.y, (-28, -31)[k])) @ R(0, 0, t * (.5, -.32)[k] * (1 - good))
    KEYS.used = False; d = 1 if good < .5 else -1; SPK.set(lambda i: (lambda u: (pipe_pt(i % 6, u) + V((.25 * math.sin(i), .25 * math.cos(i * 2), 0)), 2.0, t * 3 + i))((hash_(i) + d * t * .28) % 1)); lf = lin((.4, 1, .45)); vi = lin((.8, .25, 1))
    for i, o in enumerate(SPK.o): u = (hash_(i) + d * t * .28) % 1; w = 0 if good > .5 else ease(.35, .75, u); o.color = (*(mix(a, b, w) for a, b in zip(lf, vi)), 1)
    PT[1].at(HC0 + V((0, 0, 9)), None, col, 9000 * (.8 + .4 * max(0, math.sin(t * 5.2)) ** 3), 3)
    for L in G['dead']:
        for o in L: o.color = (*lin(tuple(mix(a, b, good) for a, b in zip((.36, .3, .26), (.3, .8, .32)))), 1)

# ================================================================ the shots
def cast_magic(A, i, t, col): h = A.hand('R') + V((0, .5, -.2)); return h, col
@shot('1A', 'acad')
def _(t, u):
    acad(); W = wizards(6); hs = []
    for i, w in enumerate(W): x = (i - 2.5) * 2.9; w.do((x, 0, 5.4 + 1.8 * (i % 2)), .06 * (i - 2.5), 'idle', emo='j' if i % 2 else 'n', armR=(2.5 + .2 * math.sin(t * 3 + i), .25), head=(-.05, .1 * math.sin(t * 2 + i), 0)); over(w, 8 + i, GOLDC, 1.05); hs.append(w.hand('R'))
    SPK.set(lambda i: (lambda h, q, a: (h + V((math.sin(a) * (.3 + 1.6 * q), .4 + 4.4 * q - 1.6 * q * q, math.cos(a) * (.3 + 1.6 * q))), .8 * (1.1 - q), a))(hs[i % 6], (t * .8 + hash_(i)) % 1, i * 2.4 + t * 2)); [setattr(o, 'color', (*lin(COLS[(i % 6) % 6]), 1)) for i, o in enumerate(SPK.o)]
    z = ease(2.4, 3.4, t); MILO.do((0, 0, 0), 0, 'idle', emo='s' if t > 1 else 'w', armR=(1.15, -.1), armL=(.1, .1), head=(.14 - .3 * z, .12 * math.sin(t * 1.4), 0), look='c'); broom(MILO.hand('R') + V((0, -.1, -.1)), .06 * math.sin(t * 2), 0); NUM.put(0, MILO.head() + V((0, 1.5 + .1 * math.sin(t * 3), -.2)), RED, 1.1 + .5 * z, 1.7 + .5 * z); lit((0, 2.4, 0), kp=90, front=0, dist=5, rp=190, r_=(.7, .5, 1)); shoot((mix(.7, 0, z), 3.4, mix(-9.0, -6.4, z)), (0, mix(3.6, 3.7, z), 0), 46, None, 3.4)
@shot('1B', 'acad')
def _(t, u):
    acad(); b = ease(.9, 1.15, t); RIVAL.do((1.35, 0, 0), .55, 'idle', emo='a' if t < 1.9 else 'j', mouth=None if t < 2.2 else 'grin', armL=(1.5, .25 - .5 * b), armR=(.3, .3), head=(.08, .35, .06 * math.sin(t * 6))); over(RIVAL, 12, GOLDC, 1.1, 1.2)
    MILO.do((-1.35, 0, -.1), -.5, 'idle', emo='s' if t < 1.1 else 'W' if t < 1.7 else 's', armR=(1.15, -.1), head=(.25 * ease(1.4, 2.2, t), -.3, 0), lean=.12 * hit(t, 1.15, 1, 3)); broom(MILO.hand('R') + V((0, -.1, -.1)), .05); over(MILO, 0, RED, 1.2, 1.2)
    s0 = V((-.2, 3.6, -.6)); SPK.set(lambda i: (s0.lerp(V((-1.2, .2, -.9)), min(1, (t - 1.0) * 2.4 - .5 * hash_(i))) + V((math.sin(i * 2.4) * .9 * hash_(i, 1), 1.4 * math.sin(PI * min(1, max(0, (t - 1.0) * 2.4 - .5 * hash_(i)))) * hash_(i, 2), math.cos(i * 2.4) * .6)), .55, i) if i < 80 and t > 1.0 + .2 * hash_(i) else None); [setattr(o, 'color', (*lin((.35, .85, .3)), 1)) for o in SPK.o]
    for i, w in enumerate(wizards(4)): w.do(((i - 1.5) * 3.2, abs(math.sin(t * 9 + i)) * .2, 6.5), 0, 'idle', emo='j', mouth='grin', armR=(1.6, -.3))
    lit((0, 2.8, 0), kp=120, front=0, dist=6, rp=200, r_=(.7, .5, 1)); shoot((mix(-.3, .3, u), 3.0, mix(-10.8, -9.8, u)), (0, 3.4, 0), 46, None, 4)
@shot('2A', 'acad')
def _(t, u):
    acad(); SC.view_settings.exposure = -.05; w = t < 2.7; x = 1.3 * math.sin(t * 2.2) if w else 1.3 * math.sin(2.7 * 2.2); z = -6 - t * 1.1
    if w: MILO.do((x, 0, z), .35 * math.cos(t * 2.2), 'walk', emo='n', armR=(1.1, -.3), armL=(1.25, -.35), rate=.8, amp=.6, head=(.3, 0, 0)); broom((MILO.hand('L') + MILO.hand('R')) / 2 + V((.2 * math.sin(t * 7), .35, -.4)), .22 * math.sin(t * 7), -.35); DUST.set(lambda i: (V((x + mix(-1.4, 1.4, hash_(i)), .15 + .5 * ((t * 1.5 + hash_(i, 1)) % 1), z - 1.6 - 1.2 * hash_(i, 2))), .16 * (1 - (t * 1.5 + hash_(i, 1)) % 1), i) if i < 50 else None)
    else:
        q = t - 2.7; up = ease(0, .5, q); MILO.do((x, 0, z), .1, 'idle', emo='a' if q < 1.0 else 'W' if q < 1.4 else 's', mouth='o' if q < 1.2 else 'sad', armR=(mix(1.1, 2.1, up) - .8 * ease(1.5, 2, q), .1), armL=(.4, .3), lean=-.1 * up, head=(.3 * ease(1.4, 2, q), 0, 0)); broom(MILO.hand('R') + V((0, .3, -1.0)), .3 * math.sin(q * 16) * (q < 1), PI * .62)
        SPK.set(lambda i: (MILO.hand('R') + V((mix(-.2, .2, hash_(i)), 1.2 + .8 * (q - .9), -2.4)), .5 * (1 - (q - .9) * 2), i) if i < 3 and .9 < q < 1.4 else None)
    over(MILO, 0, RED, 1.1, .9); lit((x, 2.4, z), kp=110, front=0, dist=5, rp=220, r_=(.6, .5, 1), k=(1, .82, .6)); shoot((mix(-2.2, 1.6, u), mix(2.6, 2.2, u), z - 8.6), (x * .5, 3.4, z), 47, None, 3)
@shot('3A', 'acad')
def _(t, u):
    acad(); o_ = ease(.5, 1.1, t); SC.view_settings.exposure = mix(-.1, .2, o_); c = V((0, 6 + 5.5 * ease(1.0, 3.4, t), -26)); r2 = .2 + 6.5 * ease(.9, 3.8, t) ** 1.5
    for k, o in enumerate(G['bk']): q = (-1) ** (k + 1); o.matrix_world = UP @ T(0, 4.7 + .2 * (k > 1), -25.9) @ R(.3) @ R(0, 0, q * 1.5 * (1 - o_)) @ T(q * .77, 0, 0)
    if t > .8: vortex(c, r2, ease(2.6, 3.0, t), (0, -.6), ease(2.7, 3.1, t), sp=1.6)
    RIVAL.do((2.0 + 1.5 * ease(1.4, 2.0, t), 0, -21 + 4 * ease(1.4, 2.2, t)), .4, 'idle' if t < 1.4 else 'run', emo='W', armL=(1.6, -.2) if t < 1.4 else None, head=(-.1, 0, 0)); PT[0].at(c + V((0, 0, 3)), None, (.7, .3, 1), 300 + 9000 * ease(.7, 3, t), 1.5)
    WHT.set(lambda i: (V((0, 5, -25.6)) + V((math.sin(i * 2.4) * q_ * 3, q_ * 14, math.cos(i * 2.4) * q_ * 2)), .6 * (1 - q_), i) if (q_ := (t * 1.4 + hash_(i)) % 1) and .5 < t and i < 70 else None); [setattr(o, 'color', (*lin(VIO), 1)) for o in WHT.o]; s_ = shk(t, .3 * ease(1, 3.5, t)); shoot(V((mix(-2.4, .6, u), mix(5.6, 4.4, u), mix(-12.5, -7.5, ease(.8, 3, t)))) + s_, V((0, mix(5.2, 9.4, ease(.9, 3, t)), -26)) + s_, 50, None, 6)
@shot('3B', 'vil')
def _(t, u):
    night_v(.22); c = V((0, 47, -72)); vortex(c, mix(19, 24, u), 1, (.5 * math.sin(t * 1.5), -.7), 1, pull=((0, 16, -84), 34), sp=1.1); PT[1].at(c + V((0, -6, 14)), None, (.72, .3, 1), 90000, 6); DUST.set(lambda i: (lambda q: (V((mix(-30, 30, hash_(i, 1)), mix(20, 46, q), -90 + 20 * q)), 2.6 * (1 - .6 * q), i + t * 3))((t * .5 + hash_(i)) % 1)); [setattr(o, 'color', (*lin((.5, .5, .62)), 1)) for o in DUST.o]
    for i, x in enumerate(wizards(6)): a = 1.2 + .15 * i; x.do(((i - 2.5) * 3.4, 0, -8 + 3 * (i % 2) + max(0, t - a) * 3), 0 if t < a else PI, 'idle' if t < a else 'run', emo='W', head=(-.35, 0, 0) if t < a else (0, 0, 0))
    s_ = shk(t, .12); shoot(V((mix(-2, 1, u), 2.4, mix(9, 6, u))) + s_, V((0, mix(20, 24, u), -44)) + s_, 62, 60, 9)
BM = Auto(); rb.ROOT = SETS['cast']; BM.o = [box((1, 1, 1), 'star', COLS[k % 6], 0) for k in range(7)]; BM.objs = lambda: BM.o
def beam(k, a, b, w_): d = V(b) - V(a); BM.o[k].matrix_world = UP @ Matrix.Translation((V(a) + V(b)) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Diagonal((w_, w_, d.length, 1))
@shot('4A', 'vil')
def _(t, u):
    night_v(.2); f = ease(.5, .8, t); g = ease(1.3, 4.0, t); c = V((0, 30, -62)); r2 = mix(12, 22, g) * (1 + .03 * math.sin(t * 20)); vortex(c + V((0, 6 * g, 0)), r2, 1, (0, -.8), 1, sp=1.4); PT[1].at(c + V((0, -4, 20)), None, (.75, .35, 1), 30000 + 60000 * g, 5); BM.used = f > .02 and t < 4.2
    for i, w in enumerate(([MASTER] + wizards(6))): x = 0 if i == 0 else (-1) ** i * (2.6 + 2.4 * ((i - 1) // 2)); w.do((x, 0, -9 + (0 if i == 0 else 1.6 * ((i + 1) // 2)) + 1.2 * g), 0, 'idle', armR=(1.95 + .05 * math.sin(t * 25 + i), -.1), armL=(1.5, .3), lean=-.12 + .3 * g, legL=(.35, .1), legR=(-.3, .1)); h = w.hand('R'); beam(i, h, c + V((x * .4, 6 * g, r2 * .2)), .34 * f * (1 + .3 * math.sin(t * 30 + i))); over(w, 15 if i == 0 else 7 + i, GOLDC, 1.0, 1.0, 0, 0)
    s_ = shk(t, .1 + .25 * g); shoot(V((mix(2.5, -1, u), mix(3.6, 4.6, u), mix(5.5, 8.5, g))) + s_, V((0, mix(12, 19, g), -40)) + s_, 60, 40, 9)
@shot('4B', 'vil')
def _(t, u):
    night_v(.2); q = ease(1.6, 2.6, t); P_ = [(MASTER, 0, -.4)] + [(w, (-1) ** i * (2.5 + 1.6 * (i // 2)), 2.2 + 1.3 * (i // 2)) for i, w in enumerate(wizards(5))]
    for i, (w, x, z) in enumerate(P_): dn = ease(1.9 + .15 * i, 2.5 + .15 * i, t); w.do((x, -.0, z), 0, 'kneel' if dn > .5 else 'idle', emo='W' if dn < .5 else 's', armR=(mix(1.9, .3, dn), .2), armL=(mix(1.6, .3, dn), .2), head=(-.25 + .5 * dn, .1 * math.sin(t * 9), 0), lean=.12 * (1 - dn)); z0 = t > 1.7 + .15 * i; over(w, (i if z0 else 15 if i == 0 else 7 + i), RED if z0 else GOLDC, (1.25 if i == 0 else 1.0) * (1 + .4 * hit(t, 1.7 + .15 * i, 1, 6)), 1.2)
    HS_ = [w.chest() for w, *_ in P_]; SPK.set(lambda i: (lambda v: (HS_[i % 6].lerp(V((0, 17, -14)), v * v) + V((math.sin(i + v * 6), 0, math.cos(i + v * 6))) * (1 - v) * 1.6, .5, i + t * 4))((t * .9 + hash_(i)) % 1) if t < 3.2 or (t * .9 + hash_(i)) % 1 > .4 else None); [setattr(o, 'color', (*lin(COLS[i % 6]), 1)) for i, o in enumerate(SPK.o)]
    lit((0, 3, 0), kp=170, front=0, dist=7, k=(.85, .6, 1), rp=240, r_=(1, .4, .7)); s_ = shk(t, .1); shoot(V((mix(-.6, .4, u), 3.0, mix(-10.4, -9.2, u))) + s_, V((0, mix(4.2, 3.6, q), 0)) + s_, 50, None, 4.5)
@shot('5A', 'vil')
def _(t, u):
    night_v(.16); c = V((0, 13.5, -27)); a = ease(.0, .9, t); lk = mix(-1.1, 1.1, ease(.6, 1.6, t)) if t < 2.2 else mix(1.1, 0, ease(2.2, 2.7, t)) if t < 3.5 else mix(0, -1.6, ease(3.6, 4.2, t)); sq = 1 - .45 * ease(2.6, 2.9, t) * (1 - ease(3.4, 3.7, t)); vortex(c, 15.5, 1.15, (lk, -.75), sq, sp=.8); MILO.do((0, 0, -4), 0, 'idle', armR=(1.15, -.1), armL=(.6 - .4 * ease(3.6, 4.4, t), .5 - .4 * ease(3.6, 4.4, t)), lean=.14 * (1 - ease(3.4, 4, t)), head=(-.2, .5 * lk * -.3, 0)); broom(MILO.hand('R') + V((0, 0, -.1)), .03 * math.sin(t * 25) * (t < 3.4)); over(MILO, 0, RED, 1.3, 1.2, 0, 0)
    G.setdefault('sp5', Lamp('SPOT')).at((0, 13, -21), (lk * 7, 0, -3), (.9, .6, 1), 60000, 1.0); G['sp5'].o.data.spot_size = .42; G['sp5'].o.data.spot_blend = .4; PT[1].at(c + V((0, -5, 10)), None, (.72, .3, 1), 9000, 3); s_ = shk(t, .06); shoot(V((mix(2.0, .4, u), mix(2.6, 3.2, u), mix(6.4, 4.4, u))) + s_, V((0, mix(7.4, 7.0, u), -14)), 60, 12, 8)
@shot('5B', 'vil')
def _(t, u):
    night_v(.2); L = TL['5B']['lines'][0]; k = ease(L['end'] - .5, L['end'], t); MILO.do((0, .35 * abs(math.sin(t * 8)) * (t > L['end']), 0), 0, 'idle', emo='W' if t < 1.3 else 'n' if t < 2.0 else 'j' if t > L['end'] - .3 else 'n', armR=(1.15 + 1.5 * k, .1), armL=(1.2 * (1 - k), -.5 * (1 - k)), head=(-.05, .15 * math.sin(t * 3), 0)); broom(MILO.hand('R') + V((0, .5 * k, -.1)), .1 * math.sin(t * 5), 0); NUM.put(0, MILO.head() + V((0, 1.55 + .1 * math.sin(t * 3), -.2)), RED if k < .5 else GRN, 1.2, 1.7 + .6 * hit(t, L['end'] - .25, 1, 4)); lit((0, 2.6, 0), kp=110, front=0, dist=5, k=(1, .8, .7), rp=420, r_=(.75, .35, 1)); vortex((3, 26, 46), 20, 0); shoot((mix(.8, -.2, u), 2.8, mix(-7.4, -5.8, u)), (0, 3.6, 0), 48, None, 3)
@shot('6A', 'vil')
def _(t, u):
    night_v(.18); z = 2 - t * 3.4; c = V((0, 12, -26)); vortex(c, 15 + 3 * u, 0, sp=2.2); MILO.do((0, 0, z), 0, 'walk', armR=(1.15, -.1), lean=-.16, rate=1.0); broom(MILO.hand('R') + V((0, .1, -.1)), .06 * math.sin(t * 9)); over(MILO, 0, GRN, 1.3, 1.2, 0, 0); PT[0].at(c + V((0, 0, 2)), None, (.9, .7, 1), 26000 * (1 + u), 4); WHT.set(lambda i: (c + V((math.sin(i * 2.4) * 2.8 * hash_(i) ** .5, math.cos(i * 2.4) * 2.8 * hash_(i) ** .5, 1)), 2.2, i + t) if i < 120 else None); [setattr(o, 'color', (*lin((.9, .75, 1)), 1)) for o in WHT.o]
    DUST.set(lambda i: (lambda q: (V((mix(-9, 9, hash_(i, 1)) * (1 - .5 * q), mix(.5, 13, hash_(i, 2)), mix(8, -24, q))), .7 * (.4 + hash_(i, 3)), i + t * 7))((t * 1.3 + hash_(i)) % 1)); s_ = shk(t, .16); shoot(V((mix(1.8, .3, u), mix(2.4, 3.2, u), z + 9.4)) + s_, V((0, mix(5.4, 7.4, u), z - 10)) + s_, 58, None, 7)
@shot('7A', 'mach')
def _(t, u):
    mach(0); G['lev'].at(T(0, 2.2, -9) @ R(-.45)); z = 13 - 6.5 * ease(0, 2.6, t); MILO.do((0, 0, z), 0, 'walk' if t < 2.4 else 'idle', armR=(1.15, -.1) if t < 2.6 else (.5, .1), head=(-.35 * ease(1, 2, t), 0, 0), rate=.8); broom(MILO.hand('R') + V((0, 0, -.1)), .04); a = ease(0, 1, u); shoot((mix(-2.2, .5, a), mix(1.6, 4.6, a), mix(17.5, 19.5, a)), (0, mix(5.4, 12.6, a), -16), 58, 24, 9)
@shot('7B', 'mach')
def _(t, u):
    mach(0); G['lev'].at(T(0, 2.2, -9) @ R(-.45)); q = min(1, t / 4.6); a = pipe_pt(0, min(1, q * 1.0)); a0 = pipe_pt(0, .0); tg = V((mix(13.2, 1.5, ease(.15, 1, q)), mix(3.6, 15, ease(.1, 1, q)), mix(-11, -24, q))); cp = V((mix(6.5, -1.5, q), mix(4.4, 14.5, ease(0, 1, q)), mix(5.5, 1.0, q))); PT[0].at((11, 5, -5), None, (.5, 1, .6), 700, 1); shoot(cp, tg, 52, None, 6)
@shot('8A', 'mach')
def _(t, u):
    mach(0, .6); G['lev'].at(T(0, 2.2, -9) @ R(-.45)); o_ = ease(.2, .7, t); eye_put(HC0 + V((0, .5, 4.6)), 3.1, (.0, -.8), o_ * (1 - .95 * (2.9 < t < 3.05))); MILO.do((0, 0, .5), 0, 'idle', armR=(.6, .1), head=(-.35, 0, .08 * math.sin(t * 2))); broom(MILO.hand('R') + V((0, .1, -.1)), .05); over(MILO, 0, GRN, 1.1, .9, -.2, 0); PT[0].at((0, 7, 3), None, (.8, .6, 1), 420, 1); shoot((mix(-1.8, 1.4, u), mix(3.0, 3.6, u), mix(11.5, 9.6, u)), (0, mix(8.2, 8.8, u), -14), 56, 22, 9)
@shot('8B', 'mach')
def _(t, u):
    e = TL['8B']['lines'][0]['end']; pl = e + .15; q = ease(pl, pl + .45, t); g = ease(pl + .4, pl + 1.4, t); mach(g, 1 + g); G['lev'].at(T(0, 2.2, -9) @ R(mix(-.45, .75, q))); hx_ = V((0, 2.2, -9)); tip = (T(0, 2.2, -9) @ R(mix(-.45, .75, q))) @ V((0, 4.4, 0)); run_ = ease(.2, 1.4, t); zc = mix(1, -4.6, run_) + 1.0 * q; MILO.do((0, 0, zc), 0, 'walk' if t < 1.4 else 'idle', armR=(1.9 - .5 * q, -.12), armL=(1.9 - .5 * q, -.12), lean=.0 + .22 * q, emo='a'); broom(V((1.6, 1.8, -6.2)), .35, -.2); over(MILO, 0, GRN, 1.2, .9, -.2, 0); PT[0].at(tip + V((0, 1, 2)), None, (1, .4, .3) if g < .3 else (.4, 1, .5), 300, .6)
    WHT.set(lambda i: (HC0 + V((math.sin(i * 2.4), math.cos(i * 1.7), .5 + math.cos(i * 2.4) * .5)) * (t - pl - .4) * (8 + 14 * hash_(i)), 1.6 * max(0, 1 - (t - pl - .4) / 1.3), i) if t > pl + .4 else None); [setattr(o, 'color', (*lin((.5, 1, .6)), 1)) for o in WHT.o]; s_ = shk(t, hit(t, pl + .4, .7, 3)); shoot(V((mix(4.6, 2.6, u), mix(3.4, 4.2, u), mix(4.5, 6.4, g))) + s_, V((0, mix(4.6, 9.5, g), -14)) + s_, 54, None, 6)
@shot('9A', 'vil')
def _(t, u):
    vil(.55 + .35 * ease(0, 1.5, t)); G['vsun'].data.color = lin((1, .85, .6)); b = ease(2.8, NOW['d'], t); W = wizards(6)
    for i, w in enumerate(W): x = (i - 2.5) * 3.0; s2 = math.sin(t * 5 + i); w.do((x, abs(math.sin(t * 6 + i)) * .3 * (i % 2), 5 + 2 * (i % 2)), .12 * s2, 'idle', emo='j', mouth='grin' if i % 2 else 'smile', armR=(2.8, .2) if i % 2 else (1.2, -.2), armL=(.3, .2)); over(w, 1 + i, GRN, 1.05)
    RIVAL.do((1.45, 0, 0), .25, 'idle', emo='n' if t < 1.4 else 'j', armR=(1.15, -.3), armL=(1.2, -.35), lean=-.05, head=(.1, .25, 0)); over(RIVAL, 7, GRN, 1.1); BR2.at(TV((RIVAL.hand('L') + RIVAL.hand('R')) / 2 + V((1.25, .3, -.3))) @ R(-.15, 0, -.16 + .06 * math.sin(t * 5)) @ Matrix.Diagonal((.8, .8, .8, 1)))
    MILO.do((-1.2, .22 * abs(math.sin(t * 6)) * (t > 2.6), -.2), -.1, 'idle', emo='W' if t < .8 else 'n' if t < 1.8 else 'j', mouth='o' if t < .8 else 'smile' if t < 1.8 else 'grin', armR=(1.15, -.1), armL=(.3, .2) if t < 2.4 else (2.7, .3), head=(-.05, -.25 * (t < 2.4), 0)); broom(MILO.hand('R') + V((0, 0, -.1)), .08 * math.sin(t * 5)); over(MILO, 0, GRN, 1.3, 1.2)
    CONF.set(lambda i: (V((mix(-12, 12, hash_(i)) + math.sin(t * 2 + i), 22 - ((t * 3.4 + 22 * hash_(i, 1)) % 22), mix(-4, 14, hash_(i, 2)))), .9, t * 3 + i)); [setattr(o, 'color', (*lin(((.45, .9, .4), (1, .7, .8), (1, .9, .5))[i % 3]), 1)) for i, o in enumerate(CONF.o)]
    lit((0, 2.6, 0), kp=110, front=0, dist=6, k=(1, .88, .7), rp=360, r_=(1, .8, .5)); shoot((mix(-.5, .3, u), mix(2.8, 3.4, b), mix(-9.2, -14.5, b)), (0, mix(3.6, 7.0, b), 2), mix(47, 56, b), mix(9, 14, b), 7)
BR2 = Prop(lambda r_: [box((.16, 4.4, .16), 'wall', (.62, .42, .24), .05, T(0, .3, 0), r_), box((.9, .3, .4), 'wall', (.2, .4, .8), .06, T(0, -1.95, 0), r_)] + [box((.16, .9, .3), 'leaf', (.92, .76, .36), .03, T((k - 3) * .15, -2.5, 0) @ R(0, 0, (k - 3) * .06), r_) for k in range(7)])
@build('card3')
def _():
    X = 900; box((60, 90, 1), 'wall', (.05, .04, .12), 0, T(X, 0, -8)); box((17.5, 13.6, .6), 'plastic', (.11, .09, .24), .7, T(X, 1.6, -.8)); box((17.9, 14, .4), 'plastic', (1, .74, .2), .7, T(X, 1.6, -1.1)); [text(s_, z, 'card', c, T(X, y, 0), depth=.06) for s_, z, c, y in (('Would YOU give up', 1.85, (1, 1, 1), 5.6), ('magic to save', 2.2, (1, 1, 1), 2.4), ('the world?', 2.8, (1, .8, .25), -1.5))]; box((16, 3.1, .6), 'plastic', (1, .74, .2), .6, T(X, -8.6, -.8)); text('Tell us in the comments', 1.32, 'card', (.05, .045, .11), T(X, -8.6, -.35), depth=.05); light('AREA', (1, .93, .85), 4500, aim((X + 16, 4, 22), (X, -3, 0)), 14)
@shot('9B', 'card3')
def _(t, u): sky((.03, .03, .06), (.03, .03, .07), (.02, .02, .06)); SC.view_settings.exposure = .2; NUM.put(0, (900, 12.4, .3), GRN, 1.2, 4.4 * pop(0, t + .25, .4), .35 * math.sin(t * 1.8)); shoot((900, 0, 36), (900, 0, 0), 52, 36, 11)

ids = arg('--shots', '').split(','); at = arg('--at', ''); film(ids if ids != ['all'] else list(TL), (lambda N: [min(N - 1, int(N * float(x))) for x in at.split('/')]) if at else None)

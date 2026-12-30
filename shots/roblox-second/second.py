"""The Boy Who Could Stop Time for One Second. blender -b --factory-startup -P second.py -- --shots 1A --out f [--at 0/0.5/0.9]   Uses the town, mages and actors of ../roblox-zero/zero.py."""
import os, sys; HX = os.path.dirname(os.path.abspath(__file__)); _z = os.path.join(os.path.dirname(HX), 'roblox-zero', 'zero.py')
_zs = open(_z).read().split("\nids = arg('--shots'")[0]; _me = __file__; __file__ = _z; exec(compile(_zs, _z, 'exec'), globals()); __file__ = _me
TL.clear(); TL.update({s['id']: s for s in json.load(open(os.path.join(HX, 'timeline.json')))}); SHOT.clear(); NEED.clear(); import cast; cast.OUT = os.path.join(HX, arg('--out', 'frames'))
CY, EMB = (.25, .85, 1), (1, .34, .08); MAT['cy'] = glow('cy', 1.5); MAT['emb'] = glow('emb', 1.3)

# ------------------------------------------------ people
SIL = (.80, .84, .92)
def watch(s, y=-.05, k=1.0): s.add('Torso', (.1, .62, .06), (0, y + .5, -.55), 'metal', (1, .78, .3), bevel=.02); s.add('Torso', (.56 * k, .56 * k, .14), (0, y, -.58), 'metal', (1, .78, .3), (0, 0, PI / 4), .12); s.add('Torso', (.34 * k, .34 * k, .1), (0, y, -.65), 'cy', CY, (0, 0, PI / 4), .05)
def shag(s, hc, long=0.0):
    for x, y, z, w, h, d, rz in ((-.42, .06, -.62, .42, .5, .26, .3), (-.05, .12, -.68, .44, .46, .28, -.22), (.36, .06, -.62, .42, .52, .26, .2), (.63, -.05 - long, .05, .24, .8 + long, .8, 0), (-.63, -.05 - long, .05, .24, .8 + long, .8, 0), (-.34, .4, .1, .6, .5, .7, .32), (.28, .44, -.1, .62, .5, .6, -.28), (0, .52, .35, .6, .44, .5, .1), (.1, .1 - long, .62, 1.2, .9 + long, .24, 0)): s.add('Hair', (w, h, d), (x, y, z), 'hair', hc, (0, 0, rz), .1)
def theo_dress(s):
    shag(s, SIL); tl, dk = (.08, .52, .55), (.06, .33, .38); s.add('Torso', (1.5, .75, .5), (0, .72, .62), 'cloth', dk, (.35, 0, 0), .16); s.add('Torso', (2.06, .3, 1.06), (0, -.86, 0), 'cloth', dk, bevel=.05); [s.add('Torso', (.12, .5, .08), (q * .3, .55, -.54), 'cloth', (.95, .95, .9), bevel=.03) for q in (-1, 1)]; watch(s)
    for n in ('ArmL', 'ArmR'): s.add(n, (1.06, .24, 1.06), (0, -.45, 0), 'cloth', (1, .62, .18), bevel=.05)
THEO = nochest(Actor('kael', 'THEO', .66, (.93, .74, .58), (.08, .52, .55), (.25, .24, .34), SIL, None, (1, .62, .18), 'cloth', theo_dress))
def old_dress(s):
    shag(s, SIL, .35); dk = (.05, .24, .27); s.add('Head', (1.05, 1.0, .36), (0, -.72, -.6), 'hair', SIL, bevel=.14); s.add('Head', (.7, .7, .3), (0, -1.3, -.6), 'hair', SIL, bevel=.12); s.add('Torso', (2.3, 1.7, 1.4), (0, -1.6, 0), 'cloth', dk, bevel=.12); [s.add('Torso', (.44, .7, .3), (x, -2.6 - .16 * (k % 2), -.5), 'cloth', dk, (0, 0, .08 * (-1) ** k), .06) for k, x in enumerate((-.85, -.3, .3, .85))]; s.add('Torso', (1.6, .5, 1.3), (0, .98, 0), 'knit', (1, .62, .18), bevel=.12); watch(s, .05, 1.1)
    for n in ('ArmL', 'ArmR'): s.add(n, (1.08, .24, 1.08), (0, -.45, 0), 'cloth', (.6, .36, .14), bevel=.05)
OLD = nochest(Actor('father', 'OLD', .86, (.90, .72, .58), (.06, .30, .34), (.16, .15, .2), SIL, None, (.24, .16, .12), 'cloth', old_dress))
def helm(s, m, plume=None):
    s.add('Hair', (1.44, .62, 1.44), (0, .3, .02), 'metal', m, bevel=.16); s.add('Hair', (1.5, .2, 1.5), (0, .06, .02), 'metal', tuple(v * .75 for v in m), bevel=.05); [s.add('Hair', (.2, .8, 1.0), (q * .66, -.42, .12), 'metal', m, bevel=.06) for q in (-1, 1)]
    if plume: [s.add('Hair', (.3, .62 - .06 * k, .4), (0, .82 - .06 * k * k * .5, -.5 + k * .34), 'cloth', plume, (.2 * k, 0, 0), .1) for k in range(5)]
def plate(s, m, c): s.add('Torso', (2.1, 1.3, 1.14), (0, .38, 0), 'metal', m, bevel=.12); s.add('Torso', (.5, 1.1, .1), (0, .38, -.6), 'metal', c, bevel=.05); [s.add(n, (1.24, .6, 1.24), (0, .55, 0), 'metal', m, bevel=.16) for n in ('ArmL', 'ArmR')]; s.add('Torso', (2.08, .7, 1.1), (0, -.95, 0), 'cloth', c, bevel=.06)
def cap_dress(s): helm(s, (1, .76, .28), (.85, .12, .16)); plate(s, (1, .76, .28), (.72, .1, .16)); s.add('Torso', (2.2, 2.5, .16), (0, -.3, .66), 'cloth', (.72, .1, .16), bevel=.06); s.add('Head', (.9, .2, .16), (0, -.02, -.66), 'hair', (.42, .24, .12), bevel=.06)
CAP = nochest(Actor('brock', 'CAP', .92, (.95, .77, .62), (.55, .12, .16), (.2, .16, .2), (.42, .24, .12), None, (.2, .1, .1), 'cloth', cap_dress))
GD = []
def guards(n):
    while len(GD) < n:
        k = len(GD); c = ((.2, .36, .72), (.72, .14, .2))[k % 2]
        def dr(s, c=c): helm(s, (.68, .72, .8), c); plate(s, (.68, .72, .8), c); s.add('ArmR', (.14, .14, 5.2), (0, -1.25, -.2), 'wall', (.5, .33, .2), bevel=.03); s.add('ArmR', (.34, .1, .8), (0, -1.25, -3.0), 'metal', (.85, .88, .95), bevel=.03)
        GD.append(nochest(Actor(('extra', 'wreny', 'extra', 'lyra')[k % 4], None, .78, SK[k % 4], c, (.18, .18, .24), HC[k % 4], None, (.15, .13, .15), 'cloth', dr)))
    return GD[:n]

# ------------------------------------------------ the clock ring of stopped time, the iron ball, the spyglass
RING = [Prop(lambda r_: [box((.22 if k % 3 else .3, .2 if k % 3 else .36, .1), 'cy', CY, .03, T(math.sin(k * PI / 6), math.cos(k * PI / 6), 0) @ R(0, 0, -k * PI / 6) @ Matrix.Diagonal((.55, .55, .55, 1)), r_) for k in range(12)] + [box((.035, .1, .05), 'cy', CY, 0, T(math.sin(k * PI / 24) * .8, math.cos(k * PI / 24) * .8, 0) @ R(0, 0, -k * PI / 24 + PI / 2) @ Matrix.Diagonal((.7, 1.1, 1, 1)), r_) for k in range(48)]) for _ in range(3)]
HANDR = [Prop(lambda r_: [box((.07, .72, .06), 'cy', (1, .95, .6), .02, T(0, .34, 0), r_)]) for _ in range(3)]
def ring(i, p, z, a=0.0, yaw=0.0, k=1.0, turn=0.0, pitch=0.0):
    if z < .03: return
    m = TV(p) @ R(pitch, yaw, 0) @ R(0, 0, turn) @ Matrix.Diagonal((z, z, z, 1)); RING[i].at(m); HANDR[i].at(m @ R(0, 0, -a)); [o.__setattr__('color', (*(v * k for v in lin(CY)), 1)) for o in RING[i].k]
def ball_(r_):
    o = [box((2.3,) * 3, 'metal', (.16, .17, .22), .8, T(0, 0, 0), r_, 5)] + [box((.5,) * 3, 'metal', (.5, .52, .6), .14, T(*(V(d) * 1.12)) @ R(.78, .78, 0), r_) for d in ((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1), (0, -1, 0), (.62, .62, .5), (-.62, .62, .5), (.62, -.62, -.5), (-.62, -.62, -.5), (.62, -.5, .62), (-.62, .5, -.62))]
    return o + [box((.34, .62, .16), 'metal', (.42, .43, .5), .07, T(0, 1.5 + k * .5, 0) @ R(0, PI / 2 * (k % 2), 0), r_) for k in range(26)]
BALLS = [Prop(ball_), Prop(ball_)]
def swing(i, a, piv=(0, 16, 0), L=12.6): BALLS[i].at(TV(piv) @ R(0, 0, a) @ T(0, -L, 0)); return V(piv) + V((math.sin(a) * L, -math.cos(a) * L, 0))
GLASS = Prop(lambda r_: [box((.34, .34, .8), 'metal', (.8, .56, .25), .1, T(0, 0, -.3), r_), box((.44, .44, .7), 'metal', (.62, .4, .2), .1, T(0, 0, -.95), r_), box((.56, .56, .2), 'metal', (1, .8, .35), .1, T(0, 0, -1.35), r_)])

# ------------------------------------------------ the thing in the sky: a small dark planet with the same castle hanging from it. Local radius 10; ruin 1 = burnt, 0 = green
RM, FUT = [], None
def two(o, c0, c1): RM.append((o, lin(c0), lin(c1))); return o
CAS = ((-3.0, 3.4, 1.2, 0), (3.0, 3.0, 1.2, 1), (-1.2, 4.9, 1.1, 0), (1.2, 4.7, 1.1, 0))
def fut_(r_):
    q = random.Random(8); O = []
    for x in range(-10, 11, 2):
        for y in range(-10, 11, 2):
            for z in range(-6, 11, 2):
                d = math.sqrt(x * x + y * y + z * z)
                if 7.9 < d < 10.1: g = q.uniform(.7, 1.2); w = q.random() < .13; O.append(two(box((2.05, 2.05, 2.05), 'emb' if w else 'wall', (0, 0, 0), .16, T(x, y, z) @ R(0, 0, 0), r_), EMB if w else (.17 * g, .14 * g, .18 * g), (.5, .9, 1) if w else ((.24 * g, .6 * g, .28 * g) if y < 2 or q.random() < .5 else (.2 * g, .45 * g, .8 * g))))
    c = T(0, -9.6, 1.5) @ R(PI, 0, 0)
    O.append(two(box((9.5, 1.4, 6), 'wall', (0, 0, 0), .2, c @ T(0, 0, 0), r_), (.2, .17, .2), (.3, .66, .32)))
    for x, h, w, br in CAS:
        O.append(two(box((w, h, w), 'wall', (0, 0, 0), .06, c @ T(x, .6 + h / 2, 0), r_), (.36, .33, .38), (.72, .72, .82)))
        for k in range(0 if br else 4): O.append(two(box((w * (1.05 - k * .25), .46, w * (1.05 - k * .25)), 'wall', (0, 0, 0), .05, c @ T(x + (.12 * k if x < -2 else 0), .8 + h + k * .44, 0), r_), (.16, .2, .36), (.26, .36, .78)))
        for k in range(2): O.append(two(box((.24, .42, .1), 'emb', (0, 0, 0), .02, c @ T(x, 1.4 + k * 1.2, -w / 2 * 1), r_), EMB, (1, .8, .4))); O.append(two(box((.24, .42, .1), 'emb', (0, 0, 0), .02, c @ T(x, 1.4 + k * 1.2, w / 2), r_), EMB, (1, .8, .4)))
    O.append(two(box((6.6, 2.2, .8), 'wall', (0, 0, 0), .06, c @ T(0, 1.6, 0), r_), (.33, .3, .35), (.68, .68, .78))); O += [two(box((1.1, 1.4, 1.0), 'wall', (0, 0, 0), .05, c @ T(0, 1.3, 0), r_), (.05, .04, .05), (.2, .13, .1))]
    for k in range(16): a = k * .4; x, z = math.sin(a) * q.uniform(4.6, 6), math.cos(a) * 3.4; O.append(two(box((.9, .8, .8), 'wall', (0, 0, 0), .05, c @ T(x, .1 + .7 - .05 * x * x, z), r_), (.3, .25, .25), (.93, .84, .7))); O.append(two(box((1.05, .4, 1.0), 'wall', (0, 0, 0), .08, c @ T(x, .1 + 1.25 - .05 * x * x, z), r_), (.18, .12, .14), (.76, .26, .22)))
    return O
def fut(p, s=3.0, green=0.0, blue=0.0, spin=0.0, tilt=0.0):
    global FUT
    if FUT is None: FUT = Prop(fut_)
    FUT.at(TV(p) @ R(tilt, spin, 0) @ Matrix.Diagonal((s, s, s, 1))); recol(RM, green, blue)
def recol(L, g, b=0.0):
    t = NOW['t']
    for i, (o, a, c) in enumerate(L): w = min(1, max(0, g * 1.8 - .8 * hash_(i))); m = b * (.8 + .2 * hash_(i, 2)); o.color = (*(mix(mix(x, y, w), z, m) for x, y, z in zip(a, c, (.03, .16, .32))), 1)
def eat(c, k=1.0, base=(0, 4, -80), sp=46):   # pieces of the town rise into the planet
    DUST.set(lambda i: (lambda q: (V(base).lerp(V(c), q * q) + V((mix(-1, 1, hash_(i, 1)) * sp * (1 - q), 0, mix(-.3, .5, hash_(i, 2)) * sp * (1 - q))), 1.9 * (.4 + hash_(i, 3)) * k, i + NOW['t'] * 3))((NOW['t'] * .42 + hash_(i)) % 1)); [setattr(o, 'color', (*lin((.62, .6, .68) if i % 3 else (.3, .4, .72)), 1)) for i, o in enumerate(DUST.o)]
def doom(d=.3): vil(d); sky((.42, .16, .16), (.2, .08, .2), (.05, .02, .1)); G['vfill'].data.color = lin((1, .6, .5)); G['vsun'].data.color = lin((1, .5, .32))
def frost(): sky((.42, .74, .95), (.16, .42, .8), (.05, .14, .45), .8); G['vsun'].data.energy = 1.7; G['vsun'].data.color = lin((.5, .8, 1)); G['vfill'].data.color = lin((.35, .65, 1))
def motes(c, w=5, n=90): WHT.set(lambda i: (V(c) + V((mix(-w, w, hash_(i)), mix(-w, w, hash_(i, 1)), mix(-w * .4, w, hash_(i, 2)))), .10 + .22 * hash_(i, 3), i) if i < n else None); [setattr(o, 'color', (*lin(CY), 1)) for o in WHT.o]
def stop(t, a, b): return t if t < a else a if t < b else t - (b - a)        # the clock everybody else lives by

# ------------------------------------------------ the top of the clock tower, and the other world hanging above it
US = 9.5; UPC = []
def tower_(par, burnt):
    add = lambda sz, mat, c1, c0, m, bev=.1: (lambda o: UPC.append((o, lin(c0), lin(c1))) if burnt else None)(box(sz, mat, c0 if burnt else c1, bev, m, par)); q = random.Random(5 + burnt)
    add((8, 1, 8), 'wall', (.72, .7, .8), (.3, .27, .32), T(0, -.5, 0), .15); add((8.8, .6, 8.8), 'wall', (1, .78, .36), (.36, .24, .16), T(0, -1.2, 0), .12); add((7, 44, 7), 'wall', (.62, .62, .74), (.27, .24, .29), T(0, -23.5, 0), .2)
    for x in (-3.5, 3.5):
        for z in (-3.5, 0, 3.5):
            if not (burnt and x > 0 and z == 0): add((1, 1.0, 1), 'wall', (.72, .7, .8), (.3, .27, .32), T(x, .4, z), .12)
    for x in (-1.2, 1.2): add((1, 1.0, 1), 'wall', (.72, .7, .8), (.3, .27, .32), T(x, .4, 3.5), .12)
    for z in (-3.6, 3.6):
        add((5, 5, .3), 'soft', (1, .93, .74), (.35, .12, .06), T(0, -5.6, z) @ R(0, 0, 0), .5); [add((.3, .6, .4), 'wall', (.2, .16, .2), (.05, .04, .05), T(math.sin(k * PI / 6) * 2, -5.6 + math.cos(k * PI / 6) * 2, z) @ R(0, 0, -k * PI / 6), .04) for k in range(12)]; add((.22, 1.9, .5), 'wall', (.2, .16, .2), (.05, .04, .05), T(0, -4.8, z), .04); add((.22, 1.4, .5), 'wall', (.2, .16, .2), (.05, .04, .05), T(.6, -5.6, z) @ R(0, 0, -PI / 2), .04)
    for x, y, z, w in ((-15, -9, 14, 7), (16, -13, 12, 7), (-24, -18, -8, 8), (25, -16, -14, 8), (-13, -22, 30, 9), (14, -20, 34, 9), (0, -15, 44, 10), (-34, -24, 24, 9), (36, -26, 22, 9)):
        add((w, 60, w), 'wall', (.64, .64, .76), (.29, .26, .31), T(x, y - 30, z), .3); br = burnt and x > 20
        [add((w * (1.08 - k * .25), w * .42, w * (1.08 - k * .25)), 'wall', (.28, .38, .78), (.13, .15, .27), T(x + (.5 * k if burnt else 0), y + w * .2 + k * w * .4, z), .2) for k in range(1 if br else 4)]; [add((1.3, 2.6, .3), 'emb', (1, .72, .3), EMB, T(x + e * w * .22, y - 6 - k * 7, z - w / 2), .05) for k in range(3) for e in (-1, 1)]
    for k in range(70): a, d = q.uniform(0, 6.28), q.uniform(14, 90); x, z, h = math.sin(a) * d, math.cos(a) * d, q.uniform(5, 9); add((7, h, 7), 'wall', (.92, .82, .7), (.26, .22, .24), T(x, -60 + h / 2, z), .2); add((8, 3, 8), 'wall', q.choice(((.76, .26, .22), (.28, .42, .72), (.86, .5, .2))), (.15, .1, .13), T(x, -60 + h + 1, z), .5)
    add((400, 4, 400), 'wall', (.26, .52, .26), (.13, .11, .13), T(0, -62, 0), 0); burnt and [add((q.uniform(2, 14), .5, q.uniform(1, 2.4)), 'emb', (.4, .8, 1), EMB, T(q.uniform(-80, 80), -59.8, q.uniform(-60, 80)) @ R(0, q.uniform(0, 3), 0), .1) for _ in range(46)]
@build('top')
def _():
    e = empty(); e.matrix_world = UP; tower_(e, False); G['up'] = empty(); tower_(G['up'], True)
    G['tsun'] = light('SUN', (1, .62, .42), 2.2, aim((-40, 26, -40), (0, 0, 0))); G['tfill'] = light('AREA', (.6, .66, 1), 5200, aim((0, 4, -46), (0, 5, 0)), 34, False); haze((240, 200, 240), T(0, 0, 0), .0022, (1, .82, .78))
def top(gap, green=0.0, blue=0.0):
    sky(*(((.42, .74, .95), (.16, .42, .8), (.05, .14, .45)) if blue > .5 else ((.55, .22, .2), (.3, .12, .24), (.08, .04, .14)) if green < .01 else tuple(tuple(mix(a, b, green) for a, b in zip(p, q)) for p, q in zip(((.55, .22, .2), (.3, .12, .24), (.08, .04, .14)), ((1, .74, .5), (.7, .6, .8), (.3, .45, .9))))))
    ev.volumetric_end = 160; SC.view_settings.exposure = .45; G['tsun'].data.color = lin((.5, .8, 1) if blue > .5 else (1, mix(.55, .82, green), mix(.36, .6, green))); G['tfill'].data.color = lin((.4, .75, 1) if blue > .5 else (.75, .66, 1)); G['up'].matrix_world = UP @ T(0, US + gap, 0) @ R(0, 0, PI); recol(UPC, green)
def rocks(t, k=1.0, n=60, up=1): BLK.set(lambda i: (lambda q: (V((mix(-1, 1, hash_(i, 1)) * 16, mix(-6, 26, q), mix(2, 26, hash_(i, 2)))), (.3 + .9 * hash_(i, 3)) * k, i + t * 2))((t * .22 * up + hash_(i)) % 1) if i < n else None); [setattr(o, 'color', (*lin((.3, .26, .32) if i % 3 else (.5, .47, .56)), 1)) for i, o in enumerate(BLK.o)]
TX = -.95
def theo_up(t, q=1.0, emo='a', at=(TX, 0, 0), yaw=0.0, **k): return THEO.do(at, yaw, 'idle', emo=emo, armR=(mix(.2, 2.85, q), mix(.1, -.34, q)), **k)
def old_up(gap=0.0, q=1.0, emo='s', meet=None, **k):
    """The old man hangs head down from his own tower; with meet his hand lies on that point."""
    c = OLD.full; f = lambda dx, dy: OLD.do((0, 0, 0), M=T(1.05 + dx, US + gap - 3 * c + dy, 0) @ R(0, 0, PI), emo=emo, armR=(mix(.1, 2.75, q), mix(.1, -.26, q)), **k); f(0, 0)
    if meet is not None: d = V(meet) - OLD.hand('R'); f(d.x, d.y)
    return OLD
def join_glow(p, k=1.0): PT[0].at(V(p) + V((0, 0, -.9)), None, (1, .8, .45), 260 * k, .3); SPK.set(lambda i: (V(p) + V((math.sin(i * 2.4), math.cos(i * 1.7), math.sin(i) * .4)) * (.3 + 2.6 * ((NOW['t'] * .5 + hash_(i)) % 1)), .5 * k * (1 - (NOW['t'] * .5 + hash_(i)) % 1), i) if i < 70 else None); [setattr(o, 'color', (*lin((1, .8, .4) if i % 2 else CY), 1)) for i, o in enumerate(SPK.o)]

# ================================================================ the shots
def crew(n, z=6.2, emo='n', dx=2.7, **k):
    for i, g in enumerate(guards(n)): g.do(((i - (n - 1) / 2) * dx, 0, z + 1.0 * (i % 2)), .06 * (i - n / 2), 'idle', emo=emo if isinstance(emo, str) else emo[i % len(emo)], armR=(.25, .12), **k)
@shot('1A', 'vil')
def _(t, u):
    A, B = 2.35, 4.25; w = t - A; fr = t < A; vil(.95); SC.view_settings.exposure = mix(.15, .3, fr); NOW['t'] = 1.0 if fr else 1 + w; crew(5, 6.4, 'W' if t < 3.3 else 'n' if t < B + .15 else 'j', mouth='grin' if t > B + .15 else None); NOW['t'] = t
    if fr: frost(); motes((0, 3.6, 1), 5)
    a0 = -.20; a = a0 if fr else a0 + .05 * w + 1.25 * w * w * .9; p = swing(0, a if a < 1.4 else 1.4, (0, 15.6, -.05), 12.2); b = 1.45 - 1.62 * ease(3.35, B + .1, t) ** 1.0 - .5 * ease(B + .1, 5.4, t)
    if t > 3.3: swing(1, b, (0, 15.6, -.05), 12.2)
    dk = ease(A, A + .22, t) * (1 - ease(3.2, 3.5, t)); up_ = ease(3.5, 3.75, t); hitq = max(0, t - B - .02); fl = hitq > 0
    if not fl: THEO.do((mix(.45, .2, ease(A, 3.4, t)), 0, 0), -.12 if fr else .1, 'idle', emo='W' if t < .9 or 3.6 < t else 'w' if fr else 'W', mouth=('o' if t < .9 else 'grit') if t < A else ('grin' if 3.1 < t < 3.55 else 'o'), armL=(1.75, .45) if fr else (.3, .5), armR=(mix(.4, 1.8, up_), mix(.4, .5, up_)), lean=(-.12 if fr else 0) + 1.0 * dk, roll=-.16 if fr else 0, head=(.0, .25 if fr else -.35 * up_, .1 * fr))
    else: THEO.do((0, 0, 0), M=T(.1 - 8.5 * hitq, 2.2 + 5 * hitq - 4 * hitq ** 2, 0) @ R(0, 0, 9 * hitq), emo='W', mouth='o', armL=(2.6, .8), armR=(2.6, .8), legL=(.6, .3), legR=(-.6, .3))
    if fr: ring(0, V((-1.55, 3.55, -.1)) + V((0, 0, -1.35)), 1.75 * pop(0, t + .3, .3), t / A * 2 * PI, 0, 1.0); PT[0].at(p + V((1.4, .2, -1.6)), None, CY, 160, .3)
    if 3.6 < t < B: ring(0, THEO.hand('R') + V((0, 0, -.5)), .5 * (1 - ease(3.85, 4.2, t)), 0, 0, .5)
    SPK.set(lambda i: (V((.4, 3.2, -.4)) + V((math.sin(i * 2.4), math.cos(i * 1.7), -.3)) * hitq * (5 + 4 * hash_(i)), .8 * max(0, 1 - hitq * 2.4), i) if fl and i < 50 else None); [setattr(o, 'color', (*lin((1, .85, .4)), 1)) for o in SPK.o]
    lit((0, 3, 0), kp=95, front=0, dist=5, k=(.7, .9, 1) if fr else (1, .9, .76), rp=200, r_=CY if fr else (1, .8, .5)); s_ = shk(t, hit(t, B + .02, .5, 5)); z = ease(0, A, t); shoot(V((mix(-.5, -.1, z), 3.2, mix(-7.2, -6.3, z) - 2.6 * ease(A, A + .6, t))) + s_, V((mix(-.45, 0, ease(A, 3, t)), 3.35, 0)) + s_, 48, None, 3.6)
@shot('1B', 'vil')
def _(t, u):
    vil(.95); SC.view_settings.exposure = .15; L = TL['1B']['lines'][0]; lg = t > L['end'] - .1; crew(4, 6.6, 'j', mouth='grin'); y = abs(math.sin(t * 10)) * .12 * lg
    CAP.do((1.35, y, .3), .42, 'idle', emo='n' if t < .5 else 'a' if t < 1.5 else 'j', mouth='grin' if lg else None, armR=(.3, .5), armL=(1.65 + .1 * math.sin(t * 9), .1 - .25 * ease(.3, .6, t)), head=(.22 - .3 * lg, .35, .06 * math.sin(t * 7)), lean=.10 - .2 * lg)
    THEO.do((-1.35, -.0, -.7), -.25, 'sit', emo='s' if t > .7 else 'w', armL=(-.5, .4), armR=(-.5, .4), head=(-.15 + .4 * ease(1.8, 2.6, t), -.2, .18 * math.sin(t * 5) * (t < 1)), tears=False); h = THEO.head(); SPK.set(lambda i: (h + V((math.sin(t * 5 + i * 1.257) * 1.0, .95 + .1 * math.sin(t * 9 + i), math.cos(t * 5 + i * 1.257) * .8)), .8, t * 4) if i < 5 and t < 2.6 else None); [setattr(o, 'color', (*lin((1, .85, .3)), 1)) for o in SPK.o]
    lit((0, 2.8, 0), kp=120, front=0, dist=6, rp=230, r_=(1, .8, .5)); shoot((mix(-.7, .3, u), mix(1.9, 2.4, u), mix(-9.6, -8.6, u)), (.05, mix(3.0, 3.2, u), 0), 48, None, 4)
@shot('2A', 'vil')
def _(t, u):
    vil(.72); sky((1, .66, .42), (.62, .5, .74), (.2, .28, .66)); G['vsun'].data.color = lin((1, .68, .4)); SC.view_settings.exposure = .15; z = -4 - t * 1.25; THEO.do((-.9, 0, z), .06, 'walk', emo='s', rate=.75, amp=.55, head=(.34 + .05 * math.sin(t * 2), .1 * math.sin(t), 0)); WZs = wizards(5); o_ = ease(1.2, 1.9, t)
    for i, w in enumerate(WZs): w.do((-5.6 + i * 2.9, 0, 11 + 1.6 * (i % 2)), .04 * (i - 2), 'idle', emo='n' if i % 2 else 'j', armR=(mix(.3, 2.7, o_), .2), armL=(mix(.3, 2.7, o_), .2), head=(-.2 * o_, 0, 0))
    c = V((1.6, 13, 17)); ring(1, c, 5.6 * pop(1.2, t, .5), .6 + .05 * t, 0, .9); CONF.set(lambda i: (c + V((mix(-6, 6, hash_(i)), mix(-7, 6, hash_(i, 1)) - (0 if t > 1.5 else (1.5 - t) * -4), mix(1, 9, hash_(i, 2)))), 2.0, i) if i < 130 else None); [setattr(o, 'color', (*lin((.45, .85, 1) if i % 3 else (1, .85, .5)), 1)) for i, o in enumerate(CONF.o)]
    PT[1].at(c + V((0, -6, -3)), None, CY, 5200 * o_, 2); lit((-.9, 2.4, z), kp=95, front=0, dist=5, k=(1, .8, .6), rp=260, r_=(1, .6, .35)); shoot((mix(.5, 1.0, u), mix(2.2, 2.5, u), z - 8.4), (mix(.1, .3, u), 4.3, z), 52, None, 5)
PL = V((0, 92, -96))
@shot('3A', 'vil')
def _(t, u):
    doom(mix(.6, .3, ease(0, 1.6, t))); q = ease(0, 3.2, t); c = V((0, mix(112, 88, q), -100)); fut(c, 3.3, 0, 0, .25 - .12 * u); PT[1].at(c + V((0, -44, 40)), None, (1, .42, .2), 130000 * q, 8); THEO.do((-1.7, 0, -3), -.12, 'idle', emo='W', head=(-.55 * ease(.0, .6, t), 0, 0), armL=(.4, .3))
    for i, g in enumerate(guards(4)): a = 1.4 + .14 * i; g.do(((i - .8) * 3.2, 0, -10 - 2.4 * (i % 2) + max(0, t - a) * 4), 0 if t < a else PI, 'idle' if t < a else 'run', emo='W', head=(-.5, 0, 0) if t < a else (0, 0, 0))
    BLK.set(lambda i: (lambda k: (V((mix(-50, 50, hash_(i, 1)), 80 - 90 * k, mix(-90, -30, hash_(i, 2)))), .8 + 1.4 * hash_(i, 3), i + t * 5))((t * .35 + hash_(i)) % 1) if i < 46 else None); [setattr(o, 'color', (*lin((.45, .3, .3)), 1)) for o in BLK.o]
    s_ = shk(t, .05 + .16 * q); shoot(V((mix(1.4, .2, u), mix(2.6, 2.0, u), mix(6.4, 4.6, u))) + s_, V((0, mix(17, 24, q), -44)) + s_, 66, 60, 9)
@shot('3B', 'vil')
def _(t, u):
    doom(.3); fz = ease(.7, 1.1, t) * (1 - ease(2.1, 2.5, t)); f = ease(.4, .7, t) * (1 - ease(2.3, 2.6, t)); y = 88 - 3 * min(t, .9) - 11 * ease(2.1, 3.9, t); c = V((0, y, -100)); fut(c, 3.3, 0, .85 * fz, .13); PT[1].at(c + V((0, -44, 40)), None, (1, .42, .2) if fz < .5 else CY, 130000, 8); BM.used = f > .02
    for i, w in enumerate(([MASTER] + wizards(6))): x = 0 if i == 0 else (-1) ** i * (2.6 + 2.4 * ((i - 1) // 2)); g = ease(2.2, 2.8, t); w.do((x, 0, -9 + (0 if i == 0 else 1.6 * ((i + 1) // 2)) + 1.6 * g), 0, 'idle', armR=(2.3 - 1.3 * g, .0), armL=(2.3 - 1.0 * g, .1 + .6 * g), lean=-.1 + .3 * g, head=(-.4, 0, 0)); h = (w.hand('R') + w.hand('L')) / 2; beam(i, h, c + V((x * 2.2, -44, 14)), .3 * f * (1 + .3 * math.sin(t * 30 + i))); [setattr(BM.o[i], 'color', (*lin(CY), 1))]
    ring(2, c + V((0, -26, 40)), 17 * pop(.6, t, .5) * (1 - ease(2.3, 2.55, t)), t * .4, 0, 1.0); WHT.set(lambda i: (c + V((math.sin(i * 2.4) * 17, -26 + math.cos(i * 2.4) * 17, 40)) + V((math.sin(i * 5.1), -.6 + math.cos(i * 3.3), .5)) * (t - 2.35) * 26, 4.0 * max(0, 1 - (t - 2.35)), i) if t > 2.35 and i < 90 else None); [setattr(o, 'color', (*lin(CY), 1)) for o in WHT.o]
    s_ = shk(t, .06 + hit(t, 2.35, .7, 3) + .1 * ease(2.4, 3, t)); shoot(V((mix(2.2, -.6, u), mix(3.4, 4.2, u), mix(5.6, 7.2, u))) + s_, V((0, 23, -44)) + s_, 64, 60, 9)
@shot('4A', 'vil')
def _(t, u):
    CT = 2.55
    if t < CT:      # close: the spyglass comes up
        doom(.34); k = ease(.3, .8, t); THEO.do((0, 0, 0), -.45, 'idle', emo='a' if t < .5 else 'W' if t > 1.5 else 'n', mouth='o' if t > 1.5 else 'flat', armR=(mix(.4, 1.95, k), -.12), armL=(mix(.4, 2.0, k), -.4), head=(-.42 * k, 0, 0)); h = THEO.head(); GLASS.at(TV(h + V((.42, .02, -.42))) @ R(0, -.45, 0) @ R(.5) @ Matrix.Diagonal((.95 * k + .01,) * 3 + (1,)))
        for i, g in enumerate(guards(4)): g.do(((i - 1.5) * 3 + math.sin(t * 3 + i) * .5, 0, 7 + 2 * (i % 2)), (-1) ** i * 1.4, 'run', emo='W')
        lit((0, 2.8, 0), kp=110, front=0, dist=5, k=(1, .72, .55), rp=300, r_=(1, .4, .25)); shoot((mix(1.5, .9, t / CT), 2.7, mix(-7, -5.4, t / CT)), (.1, 3.55, 0), 45, None, 3.4)
    else:           # wide: the castle and its burnt twin, tip to tip
        q = (t - CT) / (NOW['d'] - CT); doom(.42); c = V((0, mix(100, 95, q), -96)); fut(c, 3.5, 0, 0, 0); PT[1].at((0, 52, -58), None, (1, .5, .28), 120000, 8); shoot((mix(3, -2, q), mix(9, 13, q), mix(-14, -24, q)), (0, mix(41, 43, q), -96), mix(56, 50, q), 80, 12)
@shot('4B', 'vil')
def _(t, u):
    doom(.34); e = TL['4B']['lines'][0]['end']; tr = ease(.0, .3, t); up_ = ease(e - .9, e - .5, t); THEO.do((0, 0, 0), .5 * (1 - tr), 'idle', emo='W', armR=(.5 + 2.2 * up_, .25), armL=(1.1, -.2), head=(-.05 - .12 * up_, .1 * math.sin(t * 5), .05 * math.sin(t * 7)), lean=-.05); GLASS.at(TV(THEO.hand('L') + V((0, .15, -.3))) @ R(.2, .4, 0) @ Matrix.Diagonal((.9, .9, .9, 1)))
    for i, g in enumerate(guards(4)): g.do(((i - 1.5) * 3.4 + (t - 1) * 2 * (-1) ** i, 0, 7 + 2 * (i % 2)), (-1) ** i * -1.4, 'run', emo='W')
    lit((0, 2.8, 0), kp=125, front=0, dist=5, k=(1, .74, .56), rp=320, r_=(1, .4, .25)); s_ = shk(t, .06); shoot(V((mix(-.5, .2, u), 3.0, mix(-7.2, -5.6, u))) + s_, V((0, 3.65, 0)) + s_, 46, None, 3.2)
@shot('5A', 'vil')
def _(t, u):
    doom(.32); c = V((0, mix(92, 82, u), -92)); fut(c, 3.6, 0, 0, .1); eat(c - V((0, 44, 0)), 1.2, (0, 6, -76), 34); PT[1].at(c + V((0, -46, 34)), None, (1, .42, .2), 170000, 8); s_ = shk(t, .12)
    for i, w in enumerate(guards(4) + crowd(4)): w.do(((i - 3.5) * 2.4, 0, -14 + 2.2 * (i % 3) + t * (3.4 + .4 * (i % 3))), PI + .1 * (i % 2), 'run', emo='W', **({'scale': .7} if i > 3 else {}))
    shoot(V((mix(-3, 2, u), mix(3.6, 5.0, u), mix(9, 12, u))) + s_, V((0, mix(25, 27, u), -60)) + s_, 64, 60, 9)
@shot('5B', 'top')
def _(t, u):
    top(46); k = ease(2.6, 3.6, t); OLD.do((0, 0, 0), M=T(0, US + 46 - 3 * OLD.full, 0) @ R(0, 0, PI) @ R(0, -.18, 0), emo='s', look='c', head=(.22 - .25 * ease(.4, 1.2, t) + .25 * k, .12 * math.sin(t * 1.1), 0), armR=(mix(.2, 1.35, ease(.8, 1.6, t)) - .9 * k, -.1), armL=(.1, .1), tears=t > 2.4); y = US + 46 - 3.7; WHT.set(lambda i: None); SPK.set(lambda i: (V((mix(-6, 6, hash_(i)), US + 46 - 9 * ((t * .16 + hash_(i, 1)) % 1), mix(-3, 9, hash_(i, 2)))), .28, i + t) if i < 60 else None); [setattr(o, 'color', (*lin(EMB), 1)) for o in SPK.o]
    KEYL.at((3, y - 1.5, -5), (0, y, 0), (1, .74, .52), 260, 3); RIML.at((-4, y - 3, 4.5), (0, y, 0), (1, .36, .16), 620, 3); shoot((mix(.9, -.4, u), mix(y + .5, y + .1, u), mix(-7.6, -6.0, u)), (0, mix(y + .2, y - .2, u), 0), 46, None, 3.4, PI)
@shot('6A', 'top')
def _(t, u):
    g = mix(44, 25, ease(0, 1, u) * .5 + u * .5); top(g); rocks(t, 1.0, 80); j = ease(.4, 1.1, t); THEO.do((0, 0, mix(2.8, -.2, j)), PI if False else 0, 'run' if t < 1.1 else 'idle', emo='a', head=(-.55 * j, 0, 0), armL=(.5, .5) if t > 1.1 else None, armR=(.5, .5) if t > 1.1 else None); s_ = shk(t, .05); lit((0, 2.5, 0), kp=120, front=0, dist=6, k=(1, .76, .6), rp=320, r_=(1, .4, .2)); shoot(V((mix(3.2, 1.4, u), mix(-.2, .5, u), mix(-9.5, -8, u))) + s_, V((0, mix(5.6, 7.4, u), 2)) + s_, 66, None, 8)
@shot('6B', 'top')
def _(t, u):
    g = mix(24, 13, u); top(g); rocks(t, .8, 60); cl = ease(2.4, 2.8, t); THEO.do((0, 0, 0), 0, 'idle', emo='W' if t < 1.4 else 'w' if t < 2.5 else 'sleep', mouth='grit' if t < 2.5 else 'flat', armR=(mix(.6, 1.7, ease(.2, 1.0, t)) - .35 * cl, -.05 + .02 * math.sin(t * 40)), armL=(.7, .2), head=(-.28 + .36 * cl, .22 * math.sin(t * 3) * (1 - cl), 0)); ring(0, THEO.chest() + V((0, .1, -.6)), .52 + .05 * math.sin(t * 6), t * 5 * (1 + .6 * math.sin(t * 3)), 0, .8); PT[0].at(THEO.chest() + V((0, .1, -1.2)), None, CY, 36, .2); lit((0, 2.8, 0), kp=120, front=0, dist=5, k=(1, .74, .58), rp=330, r_=(1, .4, .2)); s_ = shk(t, .05 + .05 * u); shoot(V((mix(-.8, .5, u), 2.9, mix(-6.8, -5.0, u))) + s_, V((0, mix(3.5, 3.3, u), 0)) + s_, 47, None, 3.2)
def meet_pose(t, blue): THEO_ = theo_up(t, 1, 'W'); return THEO_.hand('R') + V((0, .16, -.05))
@shot('7A', 'top')
def _(t, u):
    N_ = TL['7A']['lines'][2]['at']; fr = t > N_ + .1; g = mix(13, 1.0, min(1, t / (N_ + .1)) ** 1.15) if not fr else 1.0; top(g, 0, 1.0 if fr else 0); tb = min(t, N_ + .1); rocks(tb, .8, 70); q = ease(N_ - .12, N_ + .08, t); THEO.do((TX, 0, 0), 0, 'idle', emo='sleep' if t < N_ - .1 else 'W', armR=(mix(1.3, 2.85, q), mix(0, -.34, q)), armL=(.7, .25), head=(mix(.12, -.35, q), .08 * math.sin(t * 4) * (1 - q), 0), lean=-.04)
    NOW['t'] = tb; old_up(g, mix(.55, 1, ease(.5, N_, t)), 's'); NOW['t'] = t
    if fr: motes((0, 4.4, 1), 6, 120); ring(0, (0, 4.6, 1.6), 3.7 * pop(N_ + .1, t, .3), 0, 0, 1.0); PT[0].at((0, 4.6, -1.6), None, CY, 420 * (1 - .5 * ease(N_ + .1, N_ + .7, t)), .5)
    lit((0, 3.8, 0), kp=125, front=0, dist=6, k=(.7, .9, 1) if fr else (1, .74, .58), rp=330, r_=CY if fr else (1, .4, .2)); s_ = shk(t, 0 if fr else .05 + .13 * u); z = ease(N_ - .3, N_ + .3, t); shoot(V((mix(1.8, -.4, u), mix(2.6, 4.2, z), mix(-8.6, -11.2, z))) + s_, V((mix(-.5, 0, z), mix(4.0, 4.7, z), 0)) + s_, 50, None, 5)
@shot('7B', 'top')
def _(t, u):
    top(1.0, 0, 1.0); NOW['t'] = 9.0; rocks(TL['7A']['lines'][2]['at'] + .1, .8, 70); NOW['t'] = t; motes((0, 4.4, 1), 6, 120); j = ease(1.5, 2.9, t); hp = .55 * ease(.3, 1.3, t); a = THEO.do((TX, hp + .0, 0), 0, 'idle', emo='W' if t < 1.6 else 'n', armR=(2.85, -.34), armL=(.5, .3), legL=(.0, .1), legR=(-.25, .1), head=(-.35, .0, 0), lean=0); p = a.hand('R') + V((0, .2, 0)); o = old_up(1.0, 1, 's' if t < 3.4 else 'W', tears=t > 3.0); r_ = o.hand('R'); d = p - r_; old_up(1.0, 1, 's' if t < 3.4 else 'W', meet=r_ + d * j, tears=t > 3.0)
    ring(0, (0, 4.6, 1.6), 3.7, min(1, t / (NOW['d'] - .1)) * 2 * PI, 0, 1.0); g = ease(2.7, 3.2, t); join_glow(p, g) if g > .02 else PT[0].at(p + V((0, 0, -1.2)), None, CY, 90, .4); lit((0, 3.8, 0), kp=135, front=0, dist=6, k=(.8, .92, 1), rp=330, r_=CY); z = ease(.4, 3.4, t); an = mix(.42, -.32, u); D_ = mix(10.6, 6.6, z); shoot((math.sin(an) * D_, mix(3.7, 4.5, z), -math.cos(an) * D_), (0, mix(4.8, 4.45, z), 0), 50, None, 4.5)
@shot('8A', 'top')
def _(t, u):
    top(1.0 + .0, .04 + .5 * ease(1.6, 3.6, t)); rocks(4 + t * .4, .7, 50); a = THEO.do((TX, .55, 0), 0, 'idle', emo='n' if t < 1.8 else 'j', armR=(2.85, -.34), armL=(.4, .25), head=(-.2, -.1, .1), look='c'); p = a.hand('R') + V((0, .2, 0)); o = old_up(1.0, 1, 's' if t < 1.9 else 'n', meet=p, tears=True, head=(0, .1, .12 * math.sin(t * 1.4))); join_glow(p, 1.0 + ease(1.6, 3, t)); lit((0, 3.8, 0), kp=130, front=0, dist=6, k=(1, .82, .62), rp=360, r_=(1, .6, .3)); shoot((mix(-.7, .5, u), mix(4.3, 4.6, u), mix(-7.6, -6.6, u)), (.05, 4.55, 0), 46, None, 3.6)
@shot('8B', 'vil')
def _(t, u):
    g = ease(.5, 3.6, t); vil(mix(.4, .95, g)); [None]; sky(tuple(mix(a, b, g) for a, b in zip((.42, .16, .16), (1, .8, .6))), tuple(mix(a, b, g) for a, b in zip((.2, .08, .2), (.5, .68, 1))), tuple(mix(a, b, g) for a, b in zip((.05, .02, .1), (.18, .36, .85)))); G['vsun'].data.color = lin((1, mix(.5, .85, g), mix(.32, .62, g))); c = V((0, 88 + 16 * ease(1.6, NOW['d'], t), -96 - 22 * ease(1.6, NOW['d'], t))); fut(c, 3.5, g, 0, .1 * t); PT[1].at((0, 50, -50), None, (1, .8, .45), 90000 * (1 - .5 * g), 8)
    CONF.set(lambda i: (V((mix(-34, 34, hash_(i)), 60 - 62 * ((t * .16 + hash_(i, 1)) % 1), mix(-70, 0, hash_(i, 2)))), 2.6 * ease(.8, 1.6, t), i + t * 2)); [setattr(o, 'color', (*lin(((1, .85, .4), (.5, .95, .5), (.5, .85, 1))[i % 3]), 1)) for i, o in enumerate(CONF.o)]
    for i, w in enumerate(guards(4) + crowd(4)): w.do(((i - 3.5) * 2.5, 0, -8 + 2.2 * (i % 3)), 0, 'idle' if t < 2.4 + .1 * i else 'cheer', emo='W', head=(-.45, 0, 0), **({'scale': .7} if i > 3 else {}))
    shoot((mix(2.2, -1.4, u), mix(3.4, 4.6, u), mix(7, 10, u)), (0, mix(23, 26, u), -50), 64, 60, 9)
@shot('9A', 'vil')
def _(t, u):
    vil(.95); SC.view_settings.exposure = .12; b = ease(2.4, NOW['d'], t); fut((9, 96, 150), 2.2, 1, 0, .2 * t); NOW['t'] = t
    for i, g in enumerate(guards(5)): g.do(((i - 2) * 2.9, 0, 5.8 + 1.2 * (i % 2)), .08 * (i - 2), 'idle', emo='j' if t > 2.4 else 'n', mouth='grin' if t > 2.4 else 'smile', armR=(.25, .12), armL=(.2, .1) if t < 2.4 else (2.8 + .2 * math.sin(t * 9 + i), .2))
    kn = ease(.5, 1.0, t); CAP.do((1.75, 0, .2), .75, 'kneel' if kn > .5 else 'idle', emo='n' if t < 2.6 else 'j', armR=(.3, .1), armL=(1.3 * kn, -.5), head=(.3 * kn - .3 * ease(2.2, 2.8, t), .2, 0)); up_ = ease(2.6, 3.0, t); THEO.do((-1.2, .3 * abs(math.sin(t * 6)) * (t > 3.2), -.3), -.15, 'idle', emo='W' if t < 1.3 else 'n' if t < 2.6 else 'j', mouth='o' if t < 1.3 else 'smile' if t < 2.6 else 'grin', armR=(mix(.2, 2.75, up_), mix(.1, .1, up_)), armL=(.2, .2), head=(-.05, -.3 * (t < 2.4), 0)); ring(0, THEO.hand('R') + V((0, .9, -.1)), .75 * pop(2.9, t, .35), (t - 2.9) * 2.2, 0, 1.0)
    CONF.set(lambda i: (V((mix(-12, 12, hash_(i)) + math.sin(t * 2 + i), 22 - ((t * 3.4 + 22 * hash_(i, 1)) % 22), mix(-3, 14, hash_(i, 2)))), .9, t * 3 + i)); [setattr(o, 'color', (*lin(((1, .85, .4), (.4, .85, 1), (1, .6, .5))[i % 3]), 1)) for i, o in enumerate(CONF.o)]
    lit((0, 2.8, 0), kp=110, front=0, dist=6, k=(1, .9, .74), rp=330, r_=(1, .8, .5)); shoot((mix(-.6, .3, u), mix(2.9, 3.0, b), mix(-8.8, -14, b)), (0, mix(3.4, 8.6, b), 2), mix(47, 58, b), mix(9, 14, b), 7)
@build('blank')
def _(): box((60, 90, 1), 'wall', (.09, .07, .2), 0, T(900, 0, -8))
@shot('9B', 'blank')      # the finished film uses the clean card of ../roblox-short/endcard.py here
def _(t, u): sky((.05, .04, .1), (.05, .04, .1), (.05, .04, .1)); shoot((900, 0, 36), (900, 0, 0), 52, 36, 11)

for _l in AUTO:
    for _o in _l.objs(): _o.type == 'LIGHT' and _o.data.type == 'AREA' and setattr(_o.data, 'volume_factor', 0)
ids = arg('--shots', '').split(','); at = arg('--at', ''); film(ids if ids != ['all'] else list(TL), (lambda N: [min(N - 1, int(N * float(x))) for x in at.split('/')]) if at else None)

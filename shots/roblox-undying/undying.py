"""The Boy Who Couldn't Die. blender -b --factory-startup -P undying.py -- --shots 1A --out f
Camera stands at -Z looking +Z (+x is screen LEFT); actors with yaw 0 face it. Kael head ~y 3.6, Lily ~y 3.1."""
import os, sys; HZ = os.path.dirname(os.path.abspath(__file__)); D_ = os.path.join(os.path.dirname(HZ), 'roblox-dream'); sys.path.insert(0, D_)
import rb, cast
from cast import *
TL.clear(); TL.update({s['id']: s for s in json.load(open(os.path.join(HZ, 'timeline.json')))}); SHOT.clear(); cast.OUT = os.path.join(HZ, arg('--out', 'frames'))
GOLD, WHITE, SKYB, PINK, VIO, MINT, RED = (1, .8, .2), (1, 1, 1), (.45, .75, 1), (1, .45, .7), (.62, .42, 1), (.35, .95, .65), (1, .25, .2)
MAT['gold'] = glow('gold_', 3.2); MAT['petal'] = plastic('petal', .4, .3)
def lerp(a, b, u): return V(a).lerp(V(b), u)
def cam(p0, p1, q0, q1=None, u=None, fov=48, fs=4.0, shake=0.0, roll=0.0):
    u = NOW['t'] / NOW['d'] if u is None else u; a = .75 * u + .25 * smooth(0, 1, u); s = shk(NOW['t'], shake) if shake else V((0, 0, 0))
    q = lerp(q0, q1 or q0, a); p = lerp(p0, p1, a) + s; shoot(p, q + s, fov, (q - p).length, fs, roll)
def TM(p, yaw=0.0, k=1.0, rz=0.0): return T(*p) @ R(0, yaw, 0) @ R(0, 0, rz) @ Matrix.Diagonal((k, k, k, 1))
class Prop(Auto):
    def __init__(s, fn): Auto.__init__(s); rb.ROOT = SETS['cast']; s.r = empty(); s.k = fn(s.r)
    def objs(s): return s.k
    def at(s, m): s.used = True; s.r.matrix_world = UP @ m; return s
# ------------------------------------------------ a real five-point star, used in the sky and as the spark
def star_mesh(mat):
    bm = bmesh.new(); f = [bm.verts.new((0, 0, z)) for z in (-.22, .22)]; ring = [bm.verts.new((math.sin(i * PI / 5) * (1 if i % 2 == 0 else .45), math.cos(i * PI / 5) * (1 if i % 2 == 0 else .45), 0)) for i in range(10)]
    for i in range(10): a, b = ring[i], ring[(i + 1) % 10]; bm.faces.new((f[0], a, b)); bm.faces.new((f[1], b, a))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new('st'); bm.to_mesh(me); bm.free(); me.materials.append(MAT[mat]); return me
class Stars(Auto):
    def __init__(s, n, cols): Auto.__init__(s); rb.ROOT = SETS['cast']; me = {}; s.o = []; [s.o.append(link(bpy.data.objects.new('s', star_mesh('gold')))) for _ in range(1)]; m0 = s.o[0].data; s.o += [link(bpy.data.objects.new('s', m0)) for _ in range(n - 1)]; [setattr(o, 'color', (*lin(cols[i % len(cols)]), 1)) for i, o in enumerate(s.o)]
    def objs(s): return s.o
    def apply(s):
        if not s.used and s.vis is not False: [setattr(o, 'hide_render', True) for o in s.o]
        s.vis = s.used
    def set(s, fn):
        s.used = True
        for i, o in enumerate(s.o):
            r_ = fn(i); h = r_ is None or r_[1] <= .01; o.hide_render = h
            if not h: p, z, a = r_; o.matrix_world = UP @ Matrix.Translation(p) @ R(0, math.sin(a) * .5, a * .25) @ Matrix.Diagonal((z, z, z, 1))
SKY = Stars(110, (GOLD, WHITE, (1, .6, .25), (.6, .85, 1), PINK)); SPARK = Stars(24, (GOLD,)); DRAWN = Stars(14, (GOLD, WHITE, PINK, (.6, .85, 1)))
CONF = Swarm(260, 'spark', ((1, .8, .25), PINK, (.4, .8, 1), MINT, VIO), .2); PUFF = Swarm(220, 'spark', (VIO, (.4, .15, .6), PINK), .5)
def confetti(c, box_=(12, 10, 10), sp=-.12, z=1.0, n=260):
    t = NOW['t']; c = V(c); CONF.set(lambda i: (c + V(((hash_(i) - .5) * box_[0] + .4 * math.sin(t * 1.3 + i), ((hash_(i, 1) + t * sp * (.5 + hash_(i, 3))) % 1 - .5) * box_[1], (hash_(i, 2) - .5) * box_[2])), z * (.35 + .65 * hash_(i, 4)), i + t * 2) if i < n else None)
def skystars(gone=0.0, back=1.0, z=60, size=1.6, y0=14):
    """gone 0..1: how many have vanished, back: how many have appeared."""
    t = NOW['t']
    def f(i):
        h = hash_(i, 9)
        if h < gone or hash_(i, 8) > back: return None
        k = 1 - smooth(gone, gone + .06, h) if h < gone + .06 else 0
        return V(((hash_(i) - .5) * 62, y0 + hash_(i, 1) * 36, z + hash_(i, 2) * 14)), size * (.4 + .6 * hash_(i, 4)) * (1 + .22 * math.sin(t * 4 + i)) * (1 + 1.6 * k), t + i
    SKY.set(f)
def sparks(actors, k=1.0):
    t = NOW['t']; P = [a.head() + V((0, 1.25 * a.scale + .12 * math.sin(t * 3 + i), 0)) for i, a in enumerate(actors)]
    SPARK.set(lambda i: (P[i], .3 * k * (1 + .15 * math.sin(t * 7 + i)), t * 2 + i) if i < len(P) else None)
# ------------------------------------------------ sets
def house(x, z, col, roof, w=6.0, h=5.0):
    box((w, h, 5), 'wall', col, .25, T(x, h / 2, z))
    for i in range(4): box((w + 1 - i * 1.6, .8, 5.6), 'plastic', roof, .12, T(x, h + .4 + i * .8, z))
    box((1.3, 2.4, .2), 'plastic', (.55, .32, .18), .08, T(x, 1.2, z - 2.55)); [box((1.2, 1.2, .2), 'glass', (.55, .85, 1), .06, T(x + q * w * .3, h * .62, z - 2.55)) for q in (-1, 1)]
def tree(x, z, k=1.0, col=(.25, .72, .3)):
    box((1 * k, 3 * k, 1 * k), 'wall', (.5, .32, .18), .12, T(x, 1.5 * k, z)); box((3.4 * k, 2.6 * k, 3.4 * k), 'plastic', col, .5 * k, T(x, 4 * k, z)); box((2.2 * k, 1.6 * k, 2.2 * k), 'plastic', tuple(min(1, c * 1.2) for c in col), .4 * k, T(x, 5.8 * k, z))
def clouds(r_, y0, y1, z0, z1, n=16, span=90):
    for i in range(n):
        x, y, z = r_.uniform(-span / 2, span / 2), r_.uniform(y0, y1), r_.uniform(z0, z1)
        for j in range(3): box((r_.uniform(5, 9), r_.uniform(1.6, 3), 3), 'soft', (.9, .93, .98), 1.2, T(x + (j - 1) * 3.5, y + r_.uniform(-.8, .8), z))
def sun(col, power, frm): light('SUN', col, power, aim(frm, (0, 0, 0)), .08)
def flowers(r_, n, x0=-16, x1=16, z0=-6, z1=24, path=3.2):
    for i in range(n):
        x, z = r_.uniform(x0, x1), r_.uniform(z0, z1)
        if abs(x) < path: continue
        box((.12, .5, .12), 'plastic', (.2, .6, .25), .03, T(x, .25, z)); box((.4, .3, .4), 'petal', r_.choice((PINK, GOLD, WHITE, VIO, RED)), .1, T(x, .62, z))
@build('village')
def _():
    r_ = random.Random(3); box((150, .4, 150), 'pave', (.42, .76, .34), 0, T(0, -.2, 40)); box((6, .12, 90), 'wall', (.93, .82, .6), 0, T(0, .06, 30))
    cols = (((1, .72, .42), (.9, .3, .28)), ((.55, .82, 1), (.25, .42, .85)), ((1, .9, .55), (.95, .55, .2)), ((.95, .62, .8), (.55, .3, .7)), ((.7, .95, .8), (.2, .6, .5)))
    for i, z in enumerate((14, 25, 37, 50)):
        for q in (-1, 1): c, rf = cols[(i * 2 + (q > 0)) % 5]; house(q * 11, z, c, rf, 6.5, 4.6 + (i % 2))
    for x, z, k in ((-7, 6, .9), (8, 8, 1.1), (-18, 20, 1.3), (17, 33, 1.2), (-8, 56, 1.3), (9, 60, 1.1), (-20, 44, 1.5), (21, 12, 1.4), (-15, 2, 1.2), (15, -3, 1.0)): tree(x, z, k, r_.choice(((.25, .72, .3), (.45, .8, .25), (1, .62, .75))))
    for i in range(14): box((5 - i * .12, 2.6, 5 - i * .12), 'wall', (.86, .84, .9) if i % 2 else (.74, .72, .82), .18, T(0, 1.3 + i * 2.6, 74))
    box((8, 1.2, 8), 'plastic', (.9, .35, .3), .2, T(0, 37.4, 74)); flowers(r_, 240); clouds(r_, 24, 46, 85, 130, 14, 130)
    for i in range(9): box((34, r_.uniform(10, 24), 10), 'plastic', (.35, .66, .5), 4, T((i - 4) * 27, 0, 120 + (i % 2) * 8))
    sun((1, .95, .84), 3.2, (-18, 34, -22))
def village(mood='day'):
    if mood == 'day': sky((.62, .86, 1.0), (.3, .66, 1.0), (.1, .36, .92), 1.0); SC.view_settings.exposure = -.35
    elif mood == 'dusk': sky((1.0, .72, .45), (.95, .5, .68), (.36, .34, .82), 1.0); SC.view_settings.exposure = -.25
    else: sky((.85, .6, .85), (.6, .42, .85), (.28, .25, .7), 1.0); SC.view_settings.exposure = -.3
@build('peak')
def _():
    r_ = random.Random(5)
    for i in range(8): box((14 + i * 5, 3, 14 + i * 4), 'pave', (.55, .5, .75) if i % 2 else (.64, .58, .84), .5, T(0, -1.5 - i * 3, 6))
    for i in range(34):
        a = i / 34 * 2 * PI; box((1.6, r_.uniform(.8, 3.4), 1.6), 'glassy' if i % 3 == 0 else 'plastic', r_.choice(((.6, .85, 1), (.8, .65, 1), (1, .8, .9))), .3, T(math.sin(a) * 8.5, 1.0, 8 + abs(math.cos(a)) * 6))
    for i in range(60): box((r_.uniform(8, 14), r_.uniform(3, 6), r_.uniform(8, 12)), 'soft', (.92, .86, .98), 2.4, T(r_.uniform(-70, 70), r_.uniform(-24, -14), r_.uniform(-20, 110)))
    sun((1, .86, .7), 3.0, (-20, 24, -18))
def peak(): sky((1.0, .76, .5), (.9, .52, .72), (.24, .26, .74), 1.0); SC.view_settings.exposure = -.3
@build('old')
def _():
    r_ = random.Random(7)
    for i in range(34):
        x, y, z = r_.uniform(-34, 34), r_.uniform(-14, 22), r_.uniform(14, 80); w = r_.uniform(3, 8); box((w, 1, w), 'pave', r_.choice(((.5, .9, .7), (.55, .8, 1), (1, .7, .8))), .3, T(x, y, z)); box((w * .7, 1.6, w * .7), 'wall', (.62, .46, .72), .5, T(x, y - 1.2, z))
        if i % 3 == 0: box((1, r_.uniform(2, 5), 1), 'glassy', (.8, .95, 1), .3, T(x, y + 2, z))
    box((9, 1, 9), 'pave', (.55, .9, .75), .4, T(0, -.5, 2)); sun((1, .92, .95), 2.4, (-12, 20, -20))
def old(): sky((.72, 1.0, .92), (1.0, .72, .86), (.55, .52, 1.0), 1.0); SC.view_settings.exposure = -.35
# ------------------------------------------------ people
def nochest(a): a.part['Dream'].matrix_basis = Matrix.Diagonal((.001, .001, .001, 1)); return a
nochest(KAEL); KAEL.voice = None; nochest(GIRL); GIRL.voice = None; LILY = GIRL
def face_on(p, k=1.0, kp=34, rim=PINK): lit(p, k=(1, .94, .86), kp=kp * k, r_=rim, rp=kp * 2.4, front=0, dist=5)
def kael(at=(0, 0, 0), yaw=0.0, kind='idle', light_=True, **k):
    KAEL.scarf = True; KAEL.wind = V((.5, -.1, .35)); KAEL.do(at, yaw, kind, **k)
    if light_: face_on(V(at) + V((0, 3.2, 0)))
    return KAEL
def lily(at=(2, 0, 0), yaw=0.0, kind='idle', **k): LILY.do(at, yaw, kind, **k); return LILY
def folk(spots, kind='idle', emo='n', sp=True, **k):
    E = extras(len(spots))
    for i, (a, (x, z, yaw)) in enumerate(zip(E, spots)): a.do((x, 0, z), yaw, kind, t=NOW['t'] + i * .37, emo=emo, scale=.72 + .08 * hash_(i), **k)
    if sp: sparks(E)
    return E
CROWD = [(-3.2, 6, -.3), (3.4, 7, .35), (-1.4, 10, -.1), (1.8, 11, .15), (-4.6, 11, -.4), (5, 12, .4), (0, 14, 0), (-3, 15, -.2)]
# ------------------------------------------------ Star Eaters
def eater_build(r_):
    k = []; q = random.Random(2)
    def b(s, p, m='plastic', c=(.2, .1, .34), bev=.25, rz=0.0): k.append(box(s, m, c, bev, T(*p) @ R(0, 0, rz), r_))
    b((3.6, 3.2, 2.4), (0, 0, 0), c=(.26, .12, .46), bev=.7)
    for s_ in (-1, 1):
        b((1.0, .9, .3), (s_ * .85, .35, -1.3), 'gold', (1, .9, .3), .2, s_ * .3); b((.34, .4, .32), (s_ * .85, .3, -1.42), c=(.1, .02, .2), bev=.08); b((.6, 1.9, .6), (s_ * 1.35, 2.2, 0), c=(.45, .2, .7), rz=-s_ * .45); b((.9, .9, .9), (s_ * 2.5, -.7, -.2), c=(.36, .16, .6))
    b((2.0, .7, .3), (0, -.7, -1.25), 'gold', (1, .25, .6), .1); [b((.26, .3, .34), ((i - 3) * .28, -.45 - (i % 2) * .4, -1.4), c=(1, 1, 1), bev=.04) for i in range(7)]
    for i in range(16): b((q.uniform(.3, .75),) * 3, (q.uniform(-1.7, 1.7), q.uniform(-2.9, -1.6), q.uniform(-.8, .8)), c=q.choice(((.35, .15, .6), (.55, .2, .65))), bev=.1, rz=i)
    return k
EAT = [Prop(eater_build) for _ in range(7)]
def eater(i, p, k=1.0, yaw=0.0):
    t = NOW['t']; EAT[i].at(TM((p[0] + .25 * math.sin(t * 2 + i), p[1] + .4 * math.sin(t * 3 + i * 2), p[2]), yaw + .12 * math.sin(t + i), k, .1 * math.sin(t * 2.4 + i)))
def stream(a, b, n=90, z=.45):
    """memories flowing from a to b"""
    t = NOW['t']; a, b = V(a), V(b)
    PUFF.set(lambda i: (lambda u: (a.lerp(b, u) + V((math.sin(i * 2.4 + t * 3), math.cos(i * 1.7 + t * 4), math.sin(i))) * (.8 * math.sin(u * PI)), z * (1 - .5 * u), i + t * 3))((hash_(i) + t * .55) % 1) if i < n else None)
def sword(p, ang, k=1.0):
    return T(*p) @ R(0, 0, ang) @ Matrix.Diagonal((k, k, k, 1))
SWORD = [Prop(lambda r_: [box((.28, 2.6, .12), 'gold', (.75, .92, 1), .04, T(0, 1.6, 0), r_), box((1.0, .22, .3), 'metal', GOLD, .06, T(0, .25, 0), r_), box((.24, .7, .24), 'wall', (.45, .25, .15), .06, T(0, -.15, 0), r_)]) for _ in range(3)]
PAPER = Prop(lambda r_: [box((2.0, 1.5, .08), 'wall', (.98, .96, .9), .03, T(0, 0, 0), r_)] + [box((.3, .3, .06), 'gold', c, .03, T(x, y, -.08) @ R(0, 0, PI / 4), r_) for x, y, c in ((-.6, .35, GOLD), (.1, .1, PINK), (.55, .45, (.4, .8, 1)), (-.25, -.35, VIO), (.6, -.3, GOLD))])
# ================================================ 1 the boy
@shot('1A', 'village')
def _(t, u):
    village(); kael((0, 0, 2), emo='n', head=(-.08, 0, 0)); confetti((0, 5, 6), (16, 12, 12)); sparks([])
    cam((3.5, 2.0, -9), (0, 3.9, -2.6), (0, 3.0, 2), (0, 3.5, 2), fov=48, fs=2.2)
@shot('1B', 'village')
def _(t, u):
    village(); folk([(-2.2, 3, -.15), (0, 4.5, 0), (2.2, 3, .15), (-3.4, 8, -.2), (3.4, 8, .2), (0, 10, 0)], emo='j'); face_on((0, 3, 3)); confetti((0, 6, 8), (16, 10, 12), n=80)
    cam((-4, 6.5, -10), (3, 5.0, -8), (0, 3.6, 5), fov=50)
@shot('1C', 'village')
def _(t, u):
    village(); E = extras(1)[0]; fall = smooth(.25, .42, u); rise = smooth(.55, .7, u)
    E.do((0, 0, 3), PI * .5 if fall > .5 and rise < .5 else 0, 'lie' if fall > .5 and rise < .5 else ('cheer' if rise > .5 else 'idle'), emo='j' if rise > .5 else 'n', scale=.8); face_on((0, 3, 3))
    p = V((0, 5.6, 3)).lerp(V((0, 1.6, 2.4)), smooth(.3, .55, u)) if u < .55 else V((0, 1.6, 2.4)).lerp(V((0, 5.6, 3)), smooth(.55, .72, u))
    SPARK.set(lambda i: (p, .55 * (1 + .6 * rise), t * 3) if i == 0 else None)
    if rise > .1: confetti((0, 3.5, 3), (6, 6, 4), .5, rise)
    cam((0, 4.6, -7.5), (0, 3.8, -6), (0, 3.0, 3), fov=50)
@shot('1D', 'village')
def _(t, u):
    village(); E = folk([(-2.3, 4, -.2), (2.3, 4, .2)], emo='n'); kael((0, 0, 2), emo='s', head=(.12 + .1 * u, 0, 0))
    cam((0, 5.6, -10), (0, 4.6, -7.4), (0, 3.2, 3), (0, 3.6, 2), fov=48)
@shot('1E', 'village')
def _(t, u):
    village(); h = 30 * max(0, 1 - (u / .55) ** 2)
    if u < .56: kael((0, h, 14), kind='fall', emo='W', light_=False); face_on((0, h + 3, 14), 2)
    else:
        kael((0, 0, 14), kind='idle', emo='n' if u > .75 else 'W', roll=.0); face_on((0, 3.4, 14), 2)
        PUFF.set(lambda i: (V((math.sin(i * 2.4), .1 + .9 * hash_(i), math.cos(i * 2.4))) * (1 + (u - .56) * 14 * (.4 + hash_(i, 2))) + V((0, 0, 14)), .7 * max(0, 1 - (u - .56) * 2.6), i) if i < 80 else None)
    cam((5, 1.4, 0), (2.5, 2.6, 4), (0, max(3.2, h * .8 + 3), 14), (0, 3.2, 14), fov=56, shake=hit(t, .56 * NOW['d'], .6, 4))
@shot('1F', 'village')
def _(t, u):
    village(); kael((0, 0, 1.5), emo='s', head=(.15, 0, 0)); folk([(-3, 5, -.6), (3, 5, .6), (-1.6, 7.5, -.3), (1.8, 8, .3), (-4, 9, -.5), (4.2, 9, .5)], emo='a', armR=(1.5, -.1), lean=.12)
    cam((0, 5.4, -10.5), (0, 4.4, -8.4), (0, 2.9, 3), fov=50)
@shot('1G', 'village')
def _(t, u):
    village(); kael((.95, 0, 2), kind='sit', emo='n', head=(0, .3 * smooth(.4, .8, u), 0)); x = -5 + 4.0 * smooth(0, .55, u)
    lily((x, 0, 2), PI * -.5 if u < .55 else 0, 'walk' if u < .55 else 'sit', emo='j'); sparks([LILY]); box_ = None; face_on((-.9, 2.5, 2))
    cam((0, 3.8, -8), (0, 3.2, -6.2), (0, 2.2, 2), (0, 2.4, 2), fov=48)
@shot('1H', 'village')
def _(t, u):
    village('dusk'); kael((1.0, 0, 2), kind='sit', emo='j', armR=(1.45 + .12 * math.sin(t * 9), -.2), armL=(1.2, -.2)); lily((-1.0, 0, 2), 0, 'sit', emo='j', head=(.2, -.35, 0))
    PAPER.at(TM((.55, 1.75, .7), 0, 1.0, .06)); n = int(1 + u * 13)
    DRAWN.set(lambda i: (V((1.4 - 2.8 * hash_(i), 4.2 + 3.2 * hash_(i, 1) + .2 * math.sin(t * 2 + i), 1.4 + hash_(i, 2))), .28 * pop(i * .32, t, .3), t + i) if i < n else None)
    face_on((0, 2.4, 2)); cam((0, 3.0, -6.6), (0, 4.4, -8.6), (0, 2.4, 2), (0, 3.8, 2), fov=50)
# ================================================ 2 the stars
@shot('2A', 'village')
def _(t, u):
    village('night'); skystars(.04 * u, z=60)
    big = 1 - smooth(.35, .6, u); SPARK.set(lambda i: (V((0, 17, 34)), 3.2 * big * (1 + .3 * math.sin(t * 25) * smooth(.15, .35, u)), t) if i == 0 else None)
    kael((-1.6, 0, 6), PI, light_=False, head=(-.45, 0, 0)); face_on((-1.6, 3, 6), rim=GOLD)
    cam((0, 2.4, -6), (0, 2.8, -3), (0, 11, 34), (0, 13, 34), fov=54, fs=8)
@shot('2B', 'village')
def _(t, u):
    village('night'); skystars(.08 + .34 * smooth(.1, .9, u)); cam((-3, 3, -8), (3, 3, -8), (-1, 16, 40), (1, 18, 40), fov=56, fs=8)
@shot('2C', 'village')
def _(t, u):
    village('night'); skystars(.45); folk([(-2.3, 3, .5), (2.3, 3, -.5), (-.2, 6, 0), (3.8, 7, .2)], emo='j', head=(0, 0, .1)); kael((0, 0, 9), PI * .0, emo='W', head=(-.3, 0, 0), light_=False); face_on((0, 3, 4))
    cam((-3, 5, -9), (1.5, 4.4, -7.4), (0, 3.4, 5), fov=52)
@shot('2D', 'village')
def _(t, u):
    village('night'); skystars(.45); kael((0, 0, 2), emo='W', head=(-.25, 0, 0), armR=(2.6, .1)); confetti((0, 4, 4), (8, 6, 4), .05, .5, 60)
    cam((.6, 3.0, -5.4), (.1, 3.5, -3.0), (0, 3.6, 2), (0, 3.7, 2), fov=48, fs=2)
@shot('2E', 'village')
def _(t, u):
    village('night'); skystars(.55); d = 1 - smooth(0, .75, u)
    for i, (x, y, z, k) in enumerate(((-6, 9, 24, 1.5), (5, 12, 28, 1.9), (0, 16, 34, 2.6), (-9, 15, 40, 1.8), (10, 8, 30, 1.3))): eater(i, (x, y + 30 * d, z), k)
    folk([(-2.5, 5, -.2), (2.5, 5, .2), (0, 8, 0)], emo='W', head=(-.45, 0, 0), sp=True); face_on((0, 3, 6), rim=VIO)
    cam((0, 2.2, -10), (0, 3.0, -8), (0, 9, 24), (0, 11, 26), fov=58, fs=8, shake=.06 + hit(t, .75 * NOW['d'], .5, 3))
@shot('2G', 'village')
def _(t, u):
    village('night'); skystars(.55); E = extras(3)
    for i, (a, x) in enumerate(zip(E, (-2.3, 0, 2.3))):
        z = -2 + 6.5 * smooth(0, .45, u) - .4 * (i != 1); run = u < .45; sw = math.sin((t + i * .2) * 7)
        a.do((x, 0, z), PI, 'run' if run else 'idle', t=t + i * .3, emo='a', armR=(2.4 + .8 * sw * (not run), .1), scale=.8)
        h = a.hand('R'); SWORD[i].at(sword(h, -.5 + 1.2 * sw * (not run), .8))
    for i, x in enumerate((-4, 0, 4)): eater(i, (x, 4.6, 8), 1.25)
    if u > .5: PUFF.set(lambda i: (V((-4 + 4 * (i % 3), 4.6, 6.6)) + V((math.sin(i * 2.4), math.cos(i * 1.3), 0)) * ((t * 2 + hash_(i)) % 1) * 2.4, .4 * (1 - (t * 2 + hash_(i)) % 1), i) if i < 90 else None)
    face_on((0, 3, 2), rim=VIO); cam((6, 7, -11), (2.5, 5.4, -8.6), (0, 3.6, 5), fov=56)
@shot('2H', 'village')
def _(t, u):
    village('night'); E = folk([(0, 3, 0)], emo='W', sp=False); eater(0, (1.2, 7.6, 7), 1.3); stream(E[0].head() + V((0, .5, 0)), (1.2, 7.0, 6), 160, .55); face_on((0, 3, 3), rim=VIO)
    cam((-2.5, 3.6, -8.4), (-.8, 4.2, -6.4), (.3, 4.8, 4), fov=54)
# ================================================ 3 the loss
@shot('3A', 'village')
def _(t, u):
    village('night'); E = folk([(-1.7, 3, -.7), (1.7, 3, .7), (-2.6, 8, .2), (.4, 9, -.2), (3, 10, .5)], emo='s' if u > .4 else 'j', head=(0, 0, .14))
    for i, p in enumerate(((-4, 9, 9), (4, 10, 11), (0, 12, 14))): eater(i, p, 1.1)
    stream(E[0].head(), (-4, 8.6, 8), 110); face_on((0, 3, 3), rim=VIO); cam((-3, 4.6, -9), (3, 4.6, -9), (0, 4.2, 4), fov=54)
@shot('3B', 'village')
def _(t, u):
    village('night'); lily((-.6, 0, 3), 0, 'idle', emo='W', armL=(1.2, .5), armR=(1.2, .5), lean=-.08 * u); eater(0, (.8, 13 - 7.2 * smooth(0, .9, u), 10 - 4.5 * smooth(0, .9, u)), 1.5); face_on((-.6, 2.6, 3), rim=VIO)
    cam((-1, 1.6, -7), (-.6, 2.2, -5.2), (0, 4.4, 4), (-.2, 3.8, 4), fov=56, shake=.04 * u)
@shot('3C', 'village')
def _(t, u):
    village('night'); j = smooth(0, .35, u); lily((-.8, 0, 5), 0, emo='W', lean=-.1); x = 5 - 5.2 * j
    kael((x, 2.2 * math.sin(j * PI), 2), kind='idle', emo='a', armL=(.2, 1.45), armR=(.2, 1.45), legL=(.3, .2), legR=(-.3, .2)); eater(0, (0, 5.4, 7.6 - 2.4 * smooth(.3, .55, u) + 3 * smooth(.6, .9, u)), 1.5)
    if u > .45: confetti((0, 3.6, 3), (9, 7, 2), .9, max(0, 1 - (u - .45) * 1.8))
    cam((2, 2.4, -8), (0, 3.2, -7.4), (.3, 3.6, 3), fov=56, shake=hit(t, .5 * NOW['d'], .7, 4))
@shot('3D', 'village')
def _(t, u):
    village('night'); kael((1.15, 0, 3), -.55, emo='W' if u > .5 else 'n', light_=False); lily((-1.15, 0, 3), .55, emo='n', head=(0, 0, .22 * smooth(.45, .7, u))); face_on((0, 3, 3), rim=VIO)
    stream(LILY.head() + V((0, .3, 0)), (-6, 11, 10), 110, .5 * (1 - smooth(.3, .6, u))); eater(0, (-6, 11 + 10 * u, 10), 1.2)
    cam((0, 3.8, -8.6), (0, 3.4, -6.4), (0, 3.0, 3), fov=48)
@shot('3E', 'village')
def _(t, u):
    village('dusk'); z = 6 + 22 * smooth(.25, 1, u); skystars(.55)
    kael((0, 0, z), PI if u > .25 else 0, 'run' if u > .25 else 'idle', emo='a', light_=False); face_on((0, 3, z), 1.6, rim=GOLD)
    for i, p in enumerate(((-5, 12, 52), (4, 15, 58), (0, 20, 66))): eater(i, p, 2.0, 0)
    cam((0, 4.6, -3), (0, 6.5, z - 9), (0, 3.2, 8), (0, 6, z + 10), fov=56)
# ================================================ 4 the truth
@shot('4A', 'peak')
def _(t, u):
    peak(); skystars(.62, z=75, y0=6); z = -4 + 5 * u; kael((0, 0, z), PI, 'walk', light_=False); face_on((0, 3, z), 1.8, rim=GOLD); eater(0, (0, 9.5, 17), 3.2); confetti((0, 6, 6), (18, 14, 16), .08, .8, 90)
    cam((2.6, 2.0, -13), (.8, 4.6, -11), (0, 6.4, 8), (0, 6.8, 9), fov=56, fs=6)
@shot('4B', 'peak')
def _(t, u):
    peak(); eater(0, (0, 6.4, 7.4), 2.2); kael((0, 0, 2), PI, armR=(1.9, -.1), light_=False, lean=-.06); face_on((0, 3, 2), 1.6, rim=GOLD); f = smooth(.45, .8, u)
    confetti((0, 4.6, 4), (4 + 14 * f, 4 + 12 * f, 3 + 8 * f), .7, f * 1.3 + .01); SPARK.set(lambda i: (V((0, 4.6, 4.6)), 3.4 * pop(.45 * NOW['d'], t, .5) * (1 - .4 * f), t * 3) if i == 0 else None)
    cam((4.5, 3.4, -8), (-2.5, 4.4, -6.4), (0, 4.6, 4), fov=52, shake=hit(t, .45 * NOW['d'], .5, 3))
@shot('4C', 'old')
def _(t, u):
    old(); skystars(0, smooth(0, .55, u) + .1, z=48, size=2.6, y0=-4); kael((0, 0, 2), PI, head=(-.3, 0, 0), light_=False); face_on((0, 3, 2), 1.5, rim=(.5, 1, .9)); confetti((0, 6, 10), (24, 18, 20), .06)
    cam((0, 2.4, -6), (0, 6.6, -11), (0, 6, 14), (0, 8, 18), fov=58, fs=8)
@shot('4D', 'old')
def _(t, u):
    old(); skystars(.75 * smooth(.5, 1, u), z=48, size=2.4, y0=-6); E = folk([(-2.6, 2.6, -.1), (0, 4, 0), (2.6, 2.6, .1)], emo='j', sp=False, armR=(2.7, .3) if u < .5 else None); face_on((0, 3, 3), rim=(.5, 1, .9))
    cam((-5, 6, -11), (4, 5, -10), (0, 4.4, 8), fov=56)
@shot('4E', 'old')
def _(t, u):
    old(); skystars(.75 + .25 * u, z=48, size=2.4, y0=-6); E = extras(3)
    for i, (a, x) in enumerate(zip(E, (-2.4, 0, 2.4))):
        s = .78 * (1 - smooth(.1 + i * .18, .4 + i * .18, u))
        if s > .02: a.do((x, 0, 3 + (i == 1) * 1.5), 0, 'idle', emo='s', scale=s)
    PUFF.set(lambda i: (V((-2.4 + 2.4 * (i % 3), 0, 3)) + V((math.sin(i * 2.4) * .8, 8 * ((t * .35 + hash_(i)) % 1), math.cos(i) * .8)), .34 * smooth(.1, .4, u), i + t) if i < 150 else None)
    k = smooth(.7, .95, u); SPARK.set(lambda i: (V((0, 4.4, 2)), 1.5 * k * (1 + .12 * math.sin(t * 8)), t * 2) if i == 0 else None)
    face_on((0, 3, 3)); cam((0, 5.6, -11), (0, 4.6, -8), (0, 3.6, 3), fov=52)
@shot('4F', 'old')
def _(t, u):
    old(); f = smooth(.05, .55, u)
    if u < .5: SPARK.set(lambda i: (V((0, 3.6, 2)), 2.2 * (1 - smooth(.35, .5, u)) + .1, t * 4) if i == 0 else None)
    else: kael((0, 0, 2), emo='n' if u < .75 else 'j', head=(-.05, 0, 0))
    CONF.set(lambda i: (V((0, 3.2, 2)) + V((math.sin(i * 2.4) * math.sin(i), math.cos(i), math.cos(i * 2.4) * math.sin(i))) * (10 * (1 - f) if u < .5 else 1.5 + 9 * (u - .5) * (1 + hash_(i))), .7 * (.3 + hash_(i, 4)), i + t * 3))
    cam((0, 3.6, -10), (0, 3.6, -6), (0, 3.2, 2), fov=50, shake=hit(t, .5 * NOW['d'], .5, 4))
@shot('4G', 'old')
def _(t, u):
    old(); a = mix(-.8, .8, smooth(0, 1, u)); kael((0, 0, 2), emo='n', armL=(.3, .5), armR=(.3, .5)); DRAWN.set(lambda i: (V((math.sin(t * 1.2 + i * .9) * 2.6, 1.2 + (i % 7) * .6, 2 + math.cos(t * 1.2 + i * .9) * 2.6)), .28, t + i))
    cam((math.sin(a) * 8, 4.6, 2 - math.cos(a) * 8), (math.sin(a) * 8, 4.6, 2 - math.cos(a) * 8), (0, 3.0, 2), fov=50)
@shot('4H', 'peak')
def _(t, u):
    peak(); skystars(.8, z=75, y0=6)
    for i, (x, y, z, k) in enumerate(((0, 11, 18, 3.4), (-7, 7, 14, 1.7), (7, 8, 15, 1.9), (-10, 14, 26, 2.2), (10, 15, 27, 2.0), (-4, 17, 30, 1.8), (5, 19, 32, 2.1))): eater(i, (x, y - 2 * (1 - u), z), k)
    kael((0, 0, 2), PI, emo='a', light_=False); h = KAEL.hand('R'); SWORD[0].at(sword(h - V((2.4 * u, 2.2 * u * u, 0)), 2.6 * u, .9)); face_on((0, 3, 2), 1.6, rim=VIO)
    cam((0, 2.4, -11), (0, 3.6, -8), (0, 7, 14), (0, 8, 15), fov=58, fs=8, shake=.05)
# ================================================ 5 the choice
@shot('5A', 'peak')
def _(t, u):
    peak(); kael((0, 0, 2), emo='n' if u < .5 else 'a', head=(-.2 * smooth(.4, .8, u), 0, 0)); eater(0, (-5, 8, 14), 2.0); eater(1, (6, 10, 17), 2.0)
    n = 9; DRAWN.set(lambda i: (V((math.sin(t * .9 + i * 2 * PI / n) * 2.0, 3.6 + .25 * math.sin(t * 2 + i), 2 + math.cos(t * .9 + i * 2 * PI / n) * 1.6)), .24, t + i) if i < n else None)
    cam((2.6, 3.4, -7), (-.6, 3.6, -6), (0, 3.4, 2), fov=50, fs=2.4)
@shot('5B', 'peak')
def _(t, u):
    peak(); skystars(.8 - .25 * smooth(.3, 1, u), z=75, y0=6); kael((0, 0, 1), PI, armL=(.2, .9 * u), armR=(.2, .9 * u), light_=False); face_on((0, 3, 1), 1.6, rim=GOLD)
    DRAWN.set(lambda i: (V((0, 4, 2)).lerp(V(((i - 6.5) * 2.2, 14 + 5 * hash_(i), 30)), smooth(.15 + i * .03, .7 + i * .02, u)), .4 + .6 * smooth(.3, 1, u), t * 2 + i))
    cam((0, 3.0, -9), (0, 4.4, -11), (0, 5, 6), (0, 9, 16), fov=56, fs=8)
@shot('5C', 'peak')
def _(t, u):
    peak(); kael((0, 0, 2), emo='s', head=(.2, 0, 0), armR=(1.5, -.25), armL=(1.5, -.25)); h = (KAEL.hand('R') + KAEL.hand('L')) / 2
    SPARK.set(lambda i: (h + V((0, .2 + .06 * math.sin(t * 3), 0)), .28, t) if i == 0 else None); cam((0, 4.6, -7.6), (0, 4.0, -5.2), (0, 2.8, 2), (0, 3.0, 2), fov=48, fs=2)
@shot('5D', 'peak')
def _(t, u):
    peak(); o = smooth(.45, .75, u); kael((0, 0, 2), emo='j' if u > .35 else 's', armL=(.6 + 1.2 * o, .2 + .8 * o), armR=(.6 + 1.2 * o, .2 + .8 * o))
    PAPER.at(TM((0, 6.4, 3.2), 0, .9 * pop(.1, t, .4) * (1 - smooth(.55, .8, u)), .05 * math.sin(t * 2))); confetti((0, 5, 3), (8, 8, 5), .5, o + .01)
    cam((.8, 3.6, -8.4), (0, 4.0, -9.4), (0, 3.8, 2), (0, 4.4, 2), fov=52)
@shot('5E', 'peak')
def _(t, u):
    peak(); skystars(.8 * (1 - smooth(0, .95, u)), z=62, size=2.2, y0=4); kael((0, 0, 0), PI, armL=(2.6, .5), armR=(2.6, .5), light_=False); face_on((0, 3, 0), 1.7, rim=GOLD)
    DRAWN.set(lambda i: (lambda q: (V((0, 5, 1)).lerp(V(((hash_(i) - .5) * 40, 10 + 20 * hash_(i, 1), 46)), q), .2 + 1.6 * q, t * 3 + i) if 0 < q < 1 else None)((t * .42 + i / 14) % 1))
    a = mix(-.35, .35, u); cam((math.sin(a) * 13, 2.2, -math.cos(a) * 13), (math.sin(a) * 13, 2.2, -math.cos(a) * 13), (0, 8, 10), fov=60, fs=8)
@shot('5F', 'peak')
def _(t, u):
    peak(); skystars(0, z=62, size=2.4 * (1 + .5 * hit(t, .5, 1, 2)), y0=2); f = smooth(.15, .8, u)
    for i, (x, y, z, k) in enumerate(((0, 10, 17, 3.0), (-7, 7, 14, 1.7), (7, 8, 15, 1.9), (-10, 14, 26, 2.2), (10, 15, 27, 2.0))): eater(i, (x * (1 + f), y + 12 * f, z), k * max(.01, 1 - f))
    PUFF.set(lambda i: (V((((i % 5) - 2) * 6, 10, 17)) + V((math.sin(i * 2.4), math.cos(i * 1.7), math.sin(i))) * 9 * f * hash_(i), .6 * (1 - f) if f > .02 else 0, i + t * 4))
    confetti((0, 8, 8), (22, 18, 14), -.25); kael((0, 0, 1), PI, 'cheer', light_=False); face_on((0, 3, 1), 1.7, rim=GOLD)
    cam((0, 3.0, -10), (0, 5.0, -13), (0, 8, 10), fov=60, fs=8, shake=hit(t, .5, .4, 3))
# ================================================ 6 home
@shot('6A', 'village')
def _(t, u):
    village(); folk([(-2.6, 4, .5), (-1.2, 4.3, -.5), (2.2, 6, .4), (3.4, 6.2, -.4), (0, 10, 0)], 'cheer' if u > .3 else 'idle', emo='j'); kael((.2, 0, 1), emo='n', head=(-.15, .25 * math.sin(t), 0)); confetti((0, 6, 6), (16, 12, 10))
    cam((-4, 6.4, -10), (2.5, 5.2, -9), (0, 3.2, 4), fov=52)
@shot('6B', 'village')
def _(t, u):
    village(); x = -7 + 5.9 * smooth(0, .45, u); kael((1.1, 0, 3), -.3 - .2 * u, emo='j' if u > .7 else 'n', light_=False); lily((x, 0, 3), -PI / 2 if u < .45 else .45, 'run' if u < .45 else 'idle', emo='j', armR=(1.4, -.1) if u > .65 else None); face_on((0, 3, 3))
    sparks([LILY]); PAPER.at(TM((-.3, 2.1, 2.0), 0, .55 if u > .65 else .001)); confetti((0, 5, 6), (14, 10, 8), n=60)
    cam((0, 3.6, -9), (0, 3.4, -6.8), (0, 2.8, 3), fov=50)
@shot('6C', 'village')
def _(t, u):
    village(); k = pop(.55, t, .5); kael((0, 0, 2), emo='j' if u > .4 else 'n', head=(-.3 * smooth(.3, .6, u), 0, 0)); sparks([KAEL], 1.5 * k + .001); confetti((0, 6, 6), (10, 8, 4), .4, smooth(.2, .5, u) * .5 + .01, 70)
    cam((0, 3.6, -5.6), (0, 4.4, -6.6), (0, 3.9, 2), (0, 4.3, 2), fov=52, fs=2.2)
@shot('6D', 'village')
def _(t, u):
    village('dusk'); kael((1.0, 0, 2), kind='sit', emo='j', head=(-.25, 0, 0)); lily((-1.0, 0, 2), 0, 'sit', emo='j', head=(-.25, -.2, 0)); sparks([KAEL, LILY]); skystars(0, z=62, size=2.0, y0=8); face_on((0, 2.4, 2), rim=GOLD)
    cam((0, 2.6, -7), (0, 3.6, -12), (0, 3.0, 4), (0, 7.5, 18), fov=54, fs=6)
@shot('6E', 'village')
def _(t, u):
    village('dusk'); kael((1.0, 0, 2), kind='sit', emo='j', armR=(2.4, .2)); lily((-1.0, 0, 2), 0, 'sit', emo='j'); sparks([KAEL, LILY]); skystars(0, z=62, size=2.0, y0=8); confetti((0, 7, 8), (18, 14, 12))
    cam((0, 3.6, -12), (0, 4.2, -14), (0, 7.5, 18), fov=54, fs=6)

SC.view_settings.view_transform = 'Standard'
film(arg('--shots', '1A').split(','), (lambda n: [min(n - 1, int(float(a) * n)) for a in arg('--at', '').split('/')]) if '--at' in argv else None)

"""The Boy Who Collected Broken Stars. blender -b --factory-startup -P stars.py -- --shots 1A,1B --out f [--at 0/0.5/0.9]   Uses the toolkit in ../roblox-dream."""
import os, sys; HS = os.path.dirname(os.path.abspath(__file__)); HD_ = os.path.join(os.path.dirname(HS), 'roblox-dream'); sys.path.insert(0, HD_)
from cast import *
exec(compile(open(os.path.join(HD_, 'part_1.py')).read(), 'part_1.py', 'exec'), globals())
TL.clear(); TL.update({s['id']: s for s in json.load(open(os.path.join(HS, 'timeline.json')))}); SHOT.clear()
if not os.path.isabs(arg('--out', 'frames')): import cast; cast.OUT = os.path.join(HS, arg('--out', 'frames'))
GOLDC, COLS = (1, .72, .18), ((1, .72, .18), (.3, .75, 1), (1, .42, .7), (.45, 1, .6), (.75, .5, 1), (1, .55, .25))
MAT['star'] = glow('star', 1.5); MAT['sunm'] = glow('sunm', 1.7); MAT['dull'] = plastic('dull', .3, .4); MAT['leaf'] = plastic('leaf', .6, 0)

# ------------------------------------------------ star shapes: whole star, the one missing arm (the key), the star without that arm
P5 = [(math.sin(i * PI / 5) * (1 if i % 2 == 0 else .48), math.cos(i * PI / 5) * (1 if i % 2 == 0 else .48)) for i in range(10)]
JAG = [(-.15, .10), (.0, .24), (.13, .05)]
SHAPE = dict(full=P5, key=[P5[0], P5[1], *JAG[::-1], P5[9]], rest=[*P5[1:10], *JAG])
_sm = {}
def smesh(kind, mat, d=.34):
    if (kind, mat) in _sm: return _sm[kind, mat]
    bm = bmesh.new(); vs = [bm.verts.new((x, y, -d / 2)) for x, y in SHAPE[kind]]; fc = bm.faces.new(vs); e = bmesh.ops.extrude_face_region(bm, geom=[fc]); [setattr(v.co, 'z', d / 2) for v in e['geom'] if isinstance(v, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.bevel(bm, geom=[x for x in bm.edges if x.calc_face_angle(0) > .5], offset=.045, segments=2, affect='EDGES'); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); me = bpy.data.meshes.new('s'); bm.to_mesh(me); bm.free(); me.materials.append(MAT[mat]); _sm[kind, mat] = me; return me
class Stars(Auto):
    """Pool of star shapes: put(i, matrix, size, colour, strength)."""
    def __init__(s, n, kind, mat='star'): Auto.__init__(s); rb.ROOT = SETS['cast']; s.o = [link(bpy.data.objects.new('st', smesh(kind, mat))) for _ in range(n)]; s.on_ = set(); s.was = set(range(n))
    def objs(s): return s.o
    def put(s, i, m, z=1.0, col=GOLDC, k=1.0):
        if z <= .01: return
        s.used = True; s.on_.add(i); o = s.o[i]; o.matrix_world = UP @ m @ Matrix.Diagonal((z, z, z, 1)); o.color = (*(v * k for v in lin(col)), 1)
    def apply(s):
        for i in range(len(s.o)):
            if s.o[i].hide_render != (i not in s.on_): s.o[i].hide_render = i not in s.on_
        s.on_ = set()
FULL, KEYS, REST_ = Stars(44, 'full'), Stars(150, 'key'), Stars(40, 'rest'); MYKEY = Stars(1, 'key')
def TV(p): return Matrix.Translation(V(p))
def key_at(p, z=.8, a=0.0, k=1.0, yaw=0.0, lamp=60): MYKEY.put(0, TV(p) @ R(0, yaw, 0) @ R(0, 0, a) @ T(0, -.5 * z, 0), z, GOLDC, k); PT[0].at(V(p) + V((0, .2, -.6)), None, (1, .7, .25), lamp * k, .3)

# ------------------------------------------------ people
def nochest(a): a.part['Dream'].matrix_basis = Matrix.Diagonal((.001, .001, .001, 1)); return a
def finn_dress(s):
    hc, dk, lt = (.62, .27, .10), (.13, .33, .24), (.86, .74, .5)
    for x, y, z, w, h, d, rz in ((-.42, .1, -.62, .42, .5, .26, .3), (-.05, .16, -.66, .42, .42, .26, -.2), (.34, .1, -.64, .42, .5, .26, .15), (.63, -.05, -.2, .24, .7, .6, 0), (-.63, -.05, -.2, .24, .7, .6, 0), (-.3, .36, .1, .6, .4, .7, .3), (.25, .4, -.1, .6, .44, .6, -.25), (.05, .42, .38, .7, .4, .5, .1)): s.add('Hair', (w, h, d), (x, y, z), 'hair', hc, (0, 0, rz), .1)
    s.add('Torso', (2.06, .28, 1.06), (0, -.72, 0), 'cloth', (.36, .22, .13), bevel=.04); s.add('Torso', (.42, .36, .1), (0, -.72, -.54), 'metal', (.85, .7, .35), bevel=.04); s.add('Torso', (2.1, .5, 1.12), (0, -1.12, 0), 'cloth', dk, bevel=.07); s.add('Torso', (.24, 2.3, .08), (0, .05, -.53), 'cloth', (.36, .22, .13), (0, 0, .75), .03); s.add('Torso', (1.4, .3, 1.2), (0, .98, 0), 'cloth', lt, bevel=.1)
    for n in ('ArmL', 'ArmR'): s.add(n, (1.07, .22, 1.07), (0, -.42, 0), 'cloth', lt, bevel=.05)
FINN = nochest(Actor('extra', 'FINN', .64, (.96, .77, .62), (.17, .45, .32), (.42, .3, .2), (.62, .27, .10), None, (.3, .19, .12), 'cloth', finn_dress))
def bully_dress(s):
    hc = (.97, .82, .4); s.add('Hair', (1.4, .55, 1.4), (0, .3, 0), 'hair', hc, bevel=.05); [s.add('Hair', (.2, .5, .9), (q * .64, -.25, .1), 'hair', hc) for q in (-1, 1)]; s.add('Hair', (1.5, .26, 1.5), (0, .72, 0), 'metal', (1, .75, .25), bevel=.04); [s.add('Hair', (.24, .4, .24), (math.sin(k * 1.257) * .6, 1.0, math.cos(k * 1.257) * .6), 'metal', (1, .75, .25), bevel=.04) for k in range(5)]
    s.add('Torso', (2.3, 2.3, .16), (0, -.2, .62), 'cloth', (.7, .1, .16), bevel=.06); s.add('Torso', (2.06, .24, 1.06), (0, -.85, 0), 'metal', (1, .75, .25), bevel=.04)
BULLY = nochest(Actor('brock', 'BULLY', .76, (.97, .8, .66), (.3, .22, .66), (.22, .2, .36), (.97, .82, .4), None, (.25, .16, .12), 'cloth', bully_dress))
def crowd(n): return [nochest(e) for e in extras(n)]

# ------------------------------------------------ the sun, built of blocks that can be eaten
SUNP = sorted([(x, y) for x in range(-5, 6) for y in range(-5, 6) if x * x + y * y <= 27], key=lambda p: -(p[0] * .8 + p[1] * .6) + .9 * hash_(p[0] * 7 + p[1]))
SUN = Swarm(len(SUNP), 'sunm', ((1, .6, .08), (1, .68, .14), (1, .5, .05)), .94)
def sun(c, z, eaten): c = V(c); n = eaten * len(SUNP); t = NOW['t']; SUN.set(lambda i: None if n > i + 1 else (c + V((SUNP[i][0], SUNP[i][1], .25 * math.sin(t * 2 + i))) * z - V((0, 0, 0)), z * (1 if n < i else max(0, 1 - (n - i))), 0))
CRUMB = Swarm(70, 'sunm', ((1, .66, .16),), .5)

# ------------------------------------------------ the kingdom
@build('vil')
def _():
    r_ = random.Random(4); box((260, 2, 260), 'pave', (.25, .5, .22), 0, T(0, -1.02, 0)); box((9, .1, 200), 'pave', (.72, .6, .42), .02, T(0, .02, 0)); box((200, .1, 7), 'pave', (.72, .6, .42), .02, T(0, .01, 9))
    def house(x, z, a, s_=1.0):
        c = r_.choice(((.93, .86, .72), (.86, .78, .7), (.95, .8, .62))); rf = r_.choice(((.72, .22, .2), (.24, .38, .66), (.5, .26, .5), (.8, .42, .16))); m = T(x, 0, z) @ R(0, a, 0) @ Matrix.Diagonal((s_, s_, s_, 1)); box((9, 8, 8), 'wall', c, .15, m @ T(0, 4, 0)); [box((.7, 8.2, .7), 'wall', (.4, .26, .17), .08, m @ T(q * 4.4, 4.1, w * 3.9)) for q in (-1, 1) for w in (-1, 1)]; box((9.4, .7, 8.4), 'wall', (.4, .26, .17), .08, m @ T(0, 7.9, 0))
        for k in range(5): box((10.6, 1.3, 9.6 - k * 2.05), 'wall', tuple(v * (1 - .05 * (k % 2)) for v in rf), .12, m @ T(0, 8.8 + k * 1.2, 0))
        box((2.4, 4.6, .4), 'plastic', (.42, .26, .16), .08, m @ T(-1.8, 2.3, 4.05)); [box((2, 2, .3), 'window', (1, .74, .35), .05, m @ T(x_, y_, 4.05)) for x_, y_ in ((2, 3.4), (2, 6.2), (-1.8, 6.4))]; box((1.6, 5, 1.6), 'wall', (.5, .45, .45), .1, m @ T(2.8, 13, 0))
    for x, z, a, k in ((-15, 16, .5, 1), (15, 17, -.5, 1.05), (-17, 2, 1.2, 1), (18, 1, -1.3, 1), (-28, 26, .5, 1.3), (29, 27, -.5, 1.2), (-20, -16, 1.4, 1), (21, -17, -1.4, 1), (-22, -36, 1.5, 1.1), (23, -38, -1.5, 1.1)): house(x, z, a + PI if z > 0 else a, k)
    for sx in (1,):      # the castle closes the view on both ends of the street
        for zz in (58, -96):
            for x, h, w in ((-26, 34, 11), (26, 34, 11), (-10, 44, 10), (10, 44, 10)):
                box((w, h, w), 'wall', (.66, .66, .76), .3, T(x, h / 2, zz)); [box((2, 2.4, 2), 'wall', (.6, .6, .7), .15, T(x + q * w * .4, h + 1, zz + e * w * .4)) for q in (-1, 0, 1) for e in (-1, 1)]; [box((w * (.95 - k * .22), 4, w * (.95 - k * .22)), 'wall', (.28, .36, .7), .2, T(x, h + 3 + k * 4, zz)) for k in range(4)]; [box((1.6, 3.4, .4), 'window', (1, .72, .3), .05, T(x, h * .4 + k * 9, zz - w / 2 * (1 if zz > 0 else -1))) for k in range(2)]
            box((62, 22, 7), 'wall', (.6, .6, .7), .3, T(0, 11, zz)); box((10, 13, 8), 'wall', (.2, .13, .1), .3, T(0, 6.5, zz))
    for k in range(46):
        a = r_.uniform(0, 6.28); d = r_.uniform(30, 105); x, z = math.sin(a) * d, math.cos(a) * d
        if abs(x) < 12: continue
        h = r_.uniform(5, 9); box((1.4, h, 1.4), 'wall', (.4, .26, .17), .1, T(x, h / 2, z)); g = r_.uniform(.8, 1.15); [box((w, w * .7, w), 'leaf', (.2 * g, .52 * g, .24 * g), .3, T(x + a_, h + b, z)) for w, a_, b in ((7, 0, 0), (5, .6, 3.4), (3, -.2, 6))]
    for k in range(120): x = r_.choice((-1, 1)) * r_.uniform(5.2, 12); box((.3, r_.uniform(.4, .9), .3), 'leaf', r_.choice(((.3, .65, .25), (1, .8, .3), (1, .5, .6), (.35, .7, .3))), .05, T(x, .3, r_.uniform(-40, 40)))
    G['vsun'] = light('SUN', (1, .9, .72), 3, aim((-40, 60, -50), (0, 0, 0))); G['vfill'] = light('AREA', (.6, .75, 1), 9000, aim((0, 60, -50), (0, 0, 5)), 60, False); G['hz'] = haze((230, 90, 230), T(0, 44, 0), .0016, (.8, .85, 1))
def vil(day=1.0):
    """1 = bright day, 0 = no sun at all"""
    d = day; sky(tuple(mix(a, b, d) for a, b in zip((.06, .05, .13), (.75, .88, 1))), tuple(mix(a, b, d) for a, b in zip((.02, .02, .07), (.36, .62, 1))), tuple(mix(a, b, d) for a, b in zip((.004, .005, .02), (.12, .32, .85))), mix(1, .85, d)); G['vsun'].data.energy = 3.2 * d ** 1.4; G['vsun'].data.color = lin((1, mix(.45, .9, d), mix(.2, .72, d))); G['vfill'].data.energy = mix(5200, 16000, d); G['vfill'].data.color = lin((mix(.35, .75, d), mix(.45, .85, d), 1)); SC.view_settings.exposure = mix(.5, .05, d); ev.volumetric_end = 260

# ------------------------------------------------ under the universe: a floating rock, the star prison and what is inside it
C0 = V((0, 13.5, -30)); RG = 11.5
SLOT = [(C0 + V((math.sin(a) * RG, math.cos(a) * RG, 0)), -a, 1.9) for a in [k * 2 * PI / 34 for k in range(34)]]
for bx in (-8.4, -5.2, 5.2, 8.4): h_ = math.sqrt(RG ** 2 - bx ** 2) - 1; n_ = int(h_ * 2 / 1.75); SLOT += [(C0 + V((bx, -h_ + (k + .5) * h_ * 2 / n_, 0)), PI * (k % 2), 1.7) for k in range(n_)]
for bx in (-1.7, 1.7): SLOT += [(C0 + V((bx, s_ * (4.9 + k * 1.75), 0)), PI * (k % 2), 1.7) for s_ in (-1, 1) for k in range(4)]
@build('space')
def _():
    r_ = random.Random(2); disc(6.5, 1, 'leaf', (.2, .46, .24), T(0, -.5, 0), 14); [disc(6.4 - k * 1.25, 2.2, 'wall', (.3 - .03 * k, .24 - .02 * k, .34), T(.3 * (-1) ** k, -2 - k * 2, 0), 9) for k in range(5)]; [box((q, q, q), 'wall', (.26, .21, .32), .1, T(r_.uniform(-40, 40), r_.uniform(-24, 40), r_.uniform(-70, -8)) @ R(k, k * 2)) for k, q in enumerate([r_.uniform(.8, 3.2) for _ in range(40)]) if False]
    for k in range(30): a = k * 2 * PI / 30; box((2.6, 2.2, 3), 'metal', (.2, .18, .32), .2, TV(C0 + V((math.sin(a) * (RG + 2.1), math.cos(a) * (RG + 2.1), -.4))) @ R(0, 0, -a))
    light('AREA', (.45, .5, 1), 5200, aim((-18, 26, 12), (0, 6, -14)), 22); light('AREA', (.9, .35, .8), 3600, aim((22, 4, 2), (0, 10, -28)), 16, False); G['spsun'] = light('SUN', (1, .8, .5), 0, aim((-30, 20, 20), (0, 0, 0)))
    for k in range(9): box((34, 26, .2), 'soft', r_.choice(((.05, .02, .12), (.02, .04, .13), (.08, .02, .1))), 0, T(r_.uniform(-160, 160), r_.uniform(-80, 140), -300 - k * 6) @ R(0, 0, r_.uniform(0, 3))) if False else None
def space(): sky((.055, .025, .13), (.03, .018, .10), (.008, .008, .045)); ev.volumetric_end = 60; SC.view_settings.exposure = .6
def gate(p=1.0, k=1.0, lock=0.0):
    """p: how many pieces have arrived (they fly in from behind the camera), k: glow, lock: colour turns from gold to white blue"""
    t = NOW['t']; col = tuple(mix(a, b, lock) for a, b in zip(GOLDC, (.6, .85, 1)))
    for i, (q, a, z) in enumerate(SLOT):
        w = ease(0, 1, (p * 1.5 - hash_(i) * .5)); st = V((mix(-9, 9, hash_(i, 1)), mix(-3, 10, hash_(i, 2)), 12)); pt_ = st.lerp(q, w) + V((math.sin(i + w * 5) * 5, math.cos(i * 1.7 + w * 4) * 4, 0)) * math.sin(PI * w)
        if w > .001: KEYS.put(i, TV(pt_) @ R((1 - w) * 7, (1 - w) * 9, a) @ T(0, -.52 * z, 0), z, COLS[i % 6] if lock < .01 and w < .98 else col, k * (1 if w > .98 else 1.3) * (.85 + .15 * math.sin(t * 3 + i)))
    f = ease(.75, 1, p); REST_.put(0, TV(C0 + V((0, 0, .4))), 4.3 * f, col, k * .8)
def slot_pose(z=4.3): return TV(C0 + V((0, 0, .4)))
class Prisoner(Auto):
    """A horned head of black blocks behind the bars, with two hands that can hold them."""
    def __init__(s):
        Auto.__init__(s); rb.ROOT = SETS['cast']; r_ = random.Random(9); s.c = []
        for k in range(330):
            ax = r_.randrange(3); v = [r_.uniform(-1, 1) for _ in range(3)]; v[ax] = r_.choice((-1, 1)) * r_.uniform(.85, 1.05); q = r_.uniform(1.6, 3.6); p = V((v[0] * 13, v[1] * 12, v[2] * 6))
            if p.z > 2 and ((-1 < p.y < 7 and 1.5 < abs(p.x) < 10) or (-11.5 < p.y < -6 and abs(p.x) < 8)): continue
            g = r_.uniform(.03, .08); s.c.append((box((q,) * 3, 'hollow', (g * 1.4, g, g * 1.7), q * .08), p, r_.uniform(0, 6), r_.uniform(.5, 1.5)))
        for g_ in (-1, 1):
            for k in range(8): q = 3.6 - k * .36; s.c.append((box((q,) * 3, 'hollow', (.16, .05, .12), .2), V((g_ * (8 + k * 1.3), 12 + k * 1.9 - .0 * k, 0)), k * .2, .5))
        s.core = box((22, 20, 8), 'hollow', (.02, .015, .03), .5); s.eye = [box((6, 1, .8), 'eye', (1, .1, .22), .1) for _ in 'LR']; s.teeth = [box((1.3, 2.4, .8), 'eye', (1, .16, .3), .1) for _ in range(9)]
        s.f = [[box((1.5, 1.5, 1.5), 'hollow', (.09, .05, .12), .18) for _ in range(5)] for _ in range(8)]
    def objs(s): return [c[0] for c in s.c] + [s.core] + s.eye + s.teeth + [o for f in s.f for o in f]
    def do(s, eye=1.0, grip=1.0, at=(0, 13, -46), mouth=.4, look=(0, 0), k=1.0, one=False):
        s.used = True; t = NOW['t']; M = T(*at) @ R(.05 * math.sin(t * .8), .08 * math.sin(t * .6), .03 * math.sin(t)); sp = V((look[0], look[1], 0))
        for o, p, a, w in s.c: j = .22; o.matrix_world = UP @ M @ TV(p + V((math.sin(t * w * 2 + a), math.cos(t * w * 2.3 + a), 0)) * j) @ R(a + .2 * math.sin(t * w), a * .3)
        s.core.matrix_world = UP @ M @ T(0, 0, -1)
        for i, (o, g) in enumerate(zip(s.eye, (-1, 1))): e = eye if not (one and i == 0) else .0; o.hide_render = e <= .02; o.color = (*(v * k for v in lin((1, .1, .22))), 1); o.matrix_world = UP @ M @ TV(V((g * 5.4, 3, 6.6)) + sp) @ R(0, 0, g * .28) @ Matrix.Diagonal((1, 4.2 * max(.02, e), 1, 1))
        for i, o in enumerate(s.teeth): x = (i - 4) * 1.6; o.hide_render = mouth <= .02; o.color = s.eye[0].color; o.matrix_world = UP @ M @ T(x, -9.2 + abs(i - 4) * .36, 6.4) @ Matrix.Diagonal((1, mouth * (1 if i % 2 else .6) + .05, 1, 1))
        for h, f in enumerate(s.f):
            g = -1 if h < 4 else 1; bx = g * 6.8; y = C0.y - 4 + (h % 4) * 1.75 + (2 if g > 0 else 0)
            for j, o in enumerate(f): a = (j / 4) * 2.6; r2 = 2.4; o.hide_render = grip <= .02; o.matrix_world = UP @ TV((bx + g * (2.2 - 2.4 * math.sin(a)) * 1.0, y + .12 * math.sin(t * 5 + h), C0.z - 1.4 - 3 * (1 - grip) * 3 + r2 * (1 - math.cos(a)) * .9)) @ R(0, a * g)
_P = None
def prisoner():
    global _P
    if _P is None: _P = Prisoner()
    return _P
def reset_hide(a):
    ap = a.apply
    def f():
        if a.used and a.vis is not True: a.vis = True; [setattr(c[0], 'hide_render', False) for c in a.c]; a.core.hide_render = False
        if not a.used and a.vis is not False: a.vis = False; [setattr(o, 'hide_render', True) for o in a.objs()]
    a.apply = f
_p0 = prisoner
def prisoner():
    n = _P is None; p = _p0()
    if n: reset_hide(p)
    return p
prisoner()
def basket(M, n=9, seed=0):
    BK.used = True; M = M @ Matrix.Diagonal((.6, .6, .6, 1)); BK.r.matrix_world = UP @ M
    for i in range(n): KEYS.put(100 + i, M @ T(-.75 + 1.5 * hash_(i, seed), .75 + .5 * hash_(i, 5), -.35 + .7 * hash_(i, 7)) @ R(.5 * hash_(i, 2), i, i * 1.3), .62, COLS[i % 6], .9)
BK = Auto(); rb.ROOT = SETS['cast']; BK.r = empty(); BK.k = [box((2.2, .2, 1.4), 'wall', (.55, .36, .2), .05, T(0, -.3, 0), BK.r)] + [box((2.3, .3, .16), 'wall', (.62 - .06 * (k % 2), .42 - .05 * (k % 2), .22), .05, T(0, -.1 + k * .32, q * .7), BK.r) for k in range(3) for q in (-1, 1)] + [box((.16, .3, 1.4), 'wall', (.62 - .06 * (k % 2), .42 - .05 * (k % 2), .22), .05, T(q * 1.1, -.1 + k * .32, 0), BK.r) for k in range(3) for q in (-1, 1)]; BK.objs = lambda: BK.k

# ================================================================ the shots
def kids(t, z=5.0, n=7, laugh=0.0, star=1.0, k=1.0):
    for i, e in enumerate(crowd(n)):
        x = (i - (n - 1) / 2) * 2.7; zz = z + 1.6 * (i % 2); up = abs(math.sin(t * 9 + i)) * .3 * laugh; e.do((x, up, zz), 0, 'idle', scale=.6 + .05 * (i % 3), emo='j' if laugh or i % 2 else 'n', mouth='grin' if laugh else None, armR=(2.9 + .15 * math.sin(t * 3 + i), .15), head=(-.05, .1 * math.sin(t * 2 + i), 0)); h = e.hand('R') + V((0, .95 + .1 * math.sin(t * 2.5 + i), 0)); FULL.put(i, TV(h) @ R(0, t * 1.6 + i, 0), .95 * star, COLS[(i + 1) % 6], k)
@shot('1A', 'vil')
def _(t, u):
    vil(.8); kids(t, 5.2, 7); z = ease(1.9, 3.0, t); FINN.do((0, 0, 0), 0, 'idle', emo='s' if t < 3.4 else 'w', armL=(1.25, -.42), armR=(1.25, -.42), head=(.12 + .22 * z, .08 * math.sin(t * 1.6), 0)); h = (FINN.hand('L') + FINN.hand('R')) / 2 + V((0, .18 + .06 * math.sin(t * 3), -.35)); key_at(h, .6, .3 * math.sin(t * 1.3), 1.1, .3 * math.sin(t), 26); lit((0, 2.4, 0), kp=80, front=0, dist=5, rp=200, r_=(1, .8, .5)); shoot((mix(.5, .1, z), mix(3.3, 3.5, z), mix(-7.4, -4.7, z)), (0, mix(3.0, 2.35, z), 0), mix(46, 44, z), None, 3.2)
@shot('1B', 'vil')
def _(t, u):
    vil(.8); kids(t, 5.5, 7, 1.0 if t > 1.0 else .4); a = ease(0, .35, t); BULLY.do((mix(4.5, 1.3, a), abs(math.sin(t * 10)) * .22 * (t > 2.0), -.3), .5, 'walk' if t < .35 else 'idle', emo='a' if t < 1.9 else 'j', mouth=None if t < 2.2 else 'grin', armL=(1.45 + .1 * math.sin(t * 9), .28), armR=(2.8, .3), head=(.05, .35, .08 * math.sin(t * 6))); FULL.put(20, TV(BULLY.hand('R') + V((-.3, 1.2, 0))) @ R(0, t * 2, 0), 1.25, GOLDC, 1.2)
    FINN.do((-1.35, 0, -.2), -.3, 'idle', emo='s', armL=(1.25, -.42), armR=(1.25, -.42), head=(.38 * ease(.9, 1.6, t), -.25, 0)); h = (FINN.hand('L') + FINN.hand('R')) / 2 + V((0, .15, -.3)); key_at(h, .55, .2, .9, 0, 18); lit((.2, 2.6, 0), kp=110, front=0, dist=6, rp=200, r_=(1, .8, .5)); s_ = shk(t, hit(t, .3, .12, 6)); shoot(V((mix(-.4, .3, u), 2.7, mix(-10.6, -9.8, u))) + s_, V((.0, 3.1, 0)) + s_, 46, None, 4)
@shot('2A', 'vil')
def _(t, u):
    vil(.62); G['vsun'].data.color = lin((1, .7, .4)); z = 16 - t * 5.2; FINN.do((0, 0, z), 0, 'walk', emo='n', armL=(1.3, -.12), armR=(1.3, -.12), head=(.12, .25 * math.sin(t * 1.5), 0), rate=1.15); m = FINN.M; b = (FINN.hand('L') + FINN.hand('R')) / 2 + V((0, -.05, -.25)); basket(TV(b), 5 + int(t * 1.6))
    for i in range(9):       # pieces hop off the ground into the basket as he passes
        pz = 13 - i * 3.0; x = 2.2 * (-1) ** i + .6 * hash_(i); g = min(1, max(0, (pz + 1.6 - z) / 2.2)); g = min(1, max(0, (pz + 2.4 - z + 0) / 3)) ; p = V((x, .55, pz)).lerp(b + V((0, .8, 0)), g) + V((0, 2.6 * math.sin(PI * g), 0))
        if g < 1: KEYS.put(110 + i, TV(p) @ R(g * 6, i + g * 5, .6 + i), .72, COLS[i % 6], 1.1)
    lit((0, 2.4, z), kp=90, front=0, dist=5, rp=260, r_=(1, .65, .3), k=(1, .88, .7)); shoot((mix(2.6, -1.6, ease(0, 1, u)), 2.5, z - 7.8), (0, 2.6, z), 47, None, 3)
@shot('3A', 'vil')
def _(t, u):
    e = ease(.9, 4.2, t) * .62; vil(mix(.95, .3, ease(1.0, 4.0, t))); c = V((0, 46, -78)); sun(c, 3.3, e); PT[1].at(c + V((0, 0, 8)), None, (1, .7, .3), 40000 * (1 - e), 6)
    CRUMB.set(lambda i: (lambda q: (c + V((mix(4, 16, hash_(i)), mix(0, 14, hash_(i, 1)), 2)) + V((q * 12, -q * q * 24 + q * 5, q * 8)), 2.4 * (1 - q), q * 6 + i) if 0 < q < 1 else None)((t - 1.1 - hash_(i, 2) * 2.6) / 1.1))
    for i, x in enumerate(crowd(6)): x.do(((i - 2.5) * 3.1, 0, -6 + 2.2 * (i % 2)), .1 * (i - 3), 'idle' if t < 1.4 else 'tip', scale=.8 + .12 * (i % 3), head=(-.4, 0, 0), armR=(2.3, .1) if i % 2 and t > 1 else None)
    s_ = shk(t, hit(t, 1.1, .25, 3) + hit(t, 2.2, .2, 3) + hit(t, 3.2, .2, 3)); shoot(V((mix(1.6, -.6, u), 2.2, mix(8, 5, u))) + s_, V((0, mix(18, 22, u), -40)), 62, 60, 9)
@shot('3B', 'vil')
def _(t, u):
    vil(.24); z = 8 - 15 * ease(.6, 3.4, t); y = 5.5 * ease(2.7, 3.7, t) ** 2; w = math.sin(t * 30) * .05; FINN.do((0, 0, 0), M=T(w, 3 * .64 + y, z) @ R(.5 - .9 * ease(2.5, 3.4, t), 0, w), emo='W', armL=(1.65, -.3), armR=(1.65, -.3), legL=(.7 + .1 * math.sin(t * 25), .1), legR=(.45 - .1 * math.sin(t * 23), .1), head=(-.1, 0, 0)); h = (FINN.hand('L') + FINN.hand('R')) / 2 + V((0, -.55, -.9)); key_at(h, .8, PI + .2 * math.sin(t * 20), 1.8, 0, 110)
    SPK.set(lambda i: (h + V((math.sin(i * 2.4) * (.3 + hash_(i) * 1.4), math.cos(i * 1.7) * 1.2, ((t * 14 + 9 * hash_(i, 1)) % 9))), .3, i + t * 5) if i < 70 else None); DUST.set(lambda i: (V((mix(-1.2, 1.2, hash_(i)), .3 + hash_(i, 1) * 1.2 * ((t * 1.6 + hash_(i, 2)) % 1), z + 1 + ((t * 1.6 + hash_(i, 2)) % 1) * 4)), .28 * (1 - (t * 1.6 + hash_(i, 2)) % 1), i + t) if i < 50 and .6 < t < 2.9 else None)
    for i, x in enumerate(crowd(4)): x.do(((-5, 5.2, -7, 7.4)[i], 0, (13, 14, 6, 4)[i]), .3 * (-1) ** i, 'tip', emo='W', scale=.7, armL=(2.2, .5), armR=(2.2, .5))
    lit((0, 2.4 + y, z), kp=60, front=0, dist=5, k=(1, .8, .45), rp=220, r_=(.4, .5, 1)); s_ = shk(t, .05 + .05 * u); shoot(V((mix(2.2, 1.0, u), mix(2.0, 1.6, u), z - 8.0)) + s_, V((0, 2.6 + y * .75, z)) + s_, 48, None, 3.5)
@shot('4A', 'space', 'stars')
def _(t, u):
    space(); p = ease(.2, 4.0, t); gate(p, 1 + 1.6 * hit(t, 4.0, 1, 2)); FINN.do((0, 0, 0), 0, 'idle', head=(-.3, .1 * math.sin(t), 0), armL=(.5, .5), armR=(1.5, .1), emo='W'); key_at(FINN.hand('R') + V((0, .4, -.1)), .7, 0, 1.2, 0, 40); lit((0, 2.4, 0), kp=60, front=PI, dist=6, rp=0, k=(1, .75, .5)); PT[1].at(C0 + V((0, 0, 6)), None, (1, .75, .35), 5200 * p, 4); s_ = shk(t, hit(t, 4.0, .35, 4)); shoot(V((mix(1.0, .4, u), mix(2.8, 4.0, ease(0, 1, u)), mix(9.5, 14, ease(0, 1, u)))) + s_, V((0, mix(6, 10.2, u), -20)), 58, 32, 9)
@shot('4B', 'space', 'stars')
def _(t, u):
    space(); gate(1, .75); o = ease(.7, 1.0, t); prisoner().do(o * (1 - .9 * (3.1 < t < 3.2)), ease(1.0, 1.35, t), mouth=.12 + .8 * o * (.4 + .3 * abs(math.sin(t * 7))) * (1.4 < t), at=(0, 16.6, mix(-52, -43.5, ease(.5, 1.5, t)))); back = ease(1.0, 1.4, t); FINN.do((0, .4 * math.sin(PI * back), 1.6 * back), 0, 'idle', armL=(1.2, .9), armR=(1.2, .9), lean=.18 * back, emo='W'); lit((0, 2.4, 1), kp=50, front=PI, dist=6, k=(1, .4, .4), rp=0); PT[1].at(C0 + V((0, 3, 2)), None, (1, .15, .25), 5200 * o, 4); s_ = shk(t, hit(t, .75, .4, 3) + hit(t, 1.35, .6, 3) + .05); shoot(V((-.8, mix(3.0, 3.6, u), mix(11.5, 9, u))) + s_, V((0, mix(9.6, 10.4, u), -20)) + s_ * .5, 56, 34, 9)
@shot('5A', 'space', 'stars')
def _(t, u):
    space(); gate(1, .6 + .3 * ease(2, 3, t)); prisoner().do(1, 1, mouth=.2 + .6 * abs(math.sin(t * 8)) * (.5 < t < NOW['d'] - .5), at=(0, 16.4, -43.5)); a = ease(1.0, 3.2, t); h0 = V((.8, 7.0, -12)); q = h0.lerp(C0 + V((0, 0, 2.6)), a); z = mix(1.6, 4.3, a); MYKEY.put(0, TV(q) @ R(0, (1 - a) * 6, (1 - a) * 2.5), z, (1, .8, .3), 1.5 + .7 * ease(3, 3.4, t) * (.6 + .4 * math.sin(t * 12))); PT[0].at(q + V((0, z * .6, 2)), None, (1, .7, .25), 900, 1); PT[1].at(C0 + V((0, 3, 2)), None, (1, .15, .25), 2600, 4)
    shoot((mix(1.8, .3, a), mix(10, 13.5, a), mix(-6, -9.5, a)), C0 + V((0, .6, 0)), mix(52, 46, a), None, 6)
@shot('5B', 'space', 'stars')
def _(t, u):
    sw = NOW['d'] * .5; g = ease(.1, .5, t) * (1 - ease(sw - .1, sw + .3, t)); space(); c = V((-4.4, 14.5, 26)); sun(c, .95, 1 - g if t < sw else ease(sw - .1, sw + .5, t)); FINN.do((0, 0, 0), .0, 'idle', emo='w' if t < sw else 's', armL=(1.25, -.4), armR=(1.25, -.4), head=(.1 - .15 * ease(.2, .8, t), (.3 if t < sw else -.3) * ease(0, .5, t % sw), 0), look='l' if t < sw else 'r'); h = (FINN.hand('L') + FINN.hand('R')) / 2 + V((0, .12, -.35)); key_at(h, .62, .1 * math.sin(t * 3), 1.3, .3 * math.sin(t), 30)
    KEYL.at((-6, 6, -5), (0, 2.6, 0), (1, .72, .3) if t < sw + .1 else (.3, .4, 1), mix(160, 420, g), 4); RIML.at((5, 6, 5), (0, 2.6, 0), (1, .2, .35), 420, 3); PT[2].at((-5, 7, 6), None, (1, .65, .25), 1400 * g, 2); shoot((mix(-.7, .7, u), 2.5, mix(-7.6, -6.2, u)), (0, 3.3, 0), 50, None, 4)
@shot('6A', 'space', 'stars')
def _(t, u):
    space(); a = ease(1.0, 1.8, t); FINN.do((0, 0, 0), 0, 'idle', emo='s' if t < 1.2 else 'a', armL=(mix(1.25, .3, a), mix(-.4, .15, a)), armR=(mix(1.25, 1.7, a), mix(-.4, -.45, a)), head=(mix(.35, -.08, a), 0, 0), look='c'); h = FINN.hand('R') + V((0, .55, -.05)) if a > .5 else (FINN.hand('L') + FINN.hand('R')) / 2 + V((0, .6, -.1)); key_at((FINN.hand('L') + FINN.hand('R')) / 2 + V((0, .12, -.35)) if a <= 0 else ((FINN.hand('L') + FINN.hand('R')) / 2 + V((0, .12, -.35))).lerp(FINN.hand('R') + V((0, .6, 0)), a), .62, 0, 1.4, 0, 30)
    for i in range(18): q = (t * .12 + hash_(i)) % 1; KEYS.put(i, TV((math.sin(i * 2.4 + t * .6) * (3 + 2.5 * hash_(i, 2)), -1 + q * 9, 3.5 + 2.5 * math.cos(i * 2.4 + t * .6))) @ R(t + i, i), .55, COLS[i % 6], 1.0)
    lit((0, 2.6, 0), kp=100, front=0, dist=5, k=(1, .75, .45), rp=420, r_=(1, .2, .35)); shoot((mix(1.2, .3, u), mix(1.8, 2.3, u), mix(-6.4, -4.2, u)), (0, mix(3.0, 2.95, u), 0), 44, None, 2.6)
@shot('6B', 'space', 'stars')
def _(t, u):
    space(); j = ease(.35, 1.35, t); tn = ease(1.75, 2.2, t); lk = t > 2.2; fl = hit(t, 2.2, 1, 2.2); gate(1, .7 + 2.0 * fl, 1.0 if lk else 0); pr = prisoner(); pr.do(1 - .8 * ease(2.3, 2.7, t), 1 - ease(2.2, 2.6, t), mouth=.9 if t < 2.7 else .1, at=(0, 16.4, -43.5 - 14 * ease(2.25, 3.2, t))); S0 = C0 + V((0, 0, .4)); kp = V((.6, 3.5, -1)).lerp(C0 + V((0, 0, 2.8)), j) + V((0, 3 * math.sin(PI * j), 0)); kp = kp.lerp(S0, ease(1.35, 1.7, t)); MYKEY.put(0, TV(kp) @ R(0, 0, (1 - tn) * .0 + (1 - j) * 1.2), mix(1.2, 4.3, j), (.75, .9, 1) if lk else (1, .8, .3), 1.4 + 2 * fl)
    fp = kp + V((0, -1.6 + .3, 2.4)); back = ease(2.25, 3.4, t); fp = fp + V((0, 1.5 * math.sin(PI * back * .8), 9 * back)); FINN.do((0, 0, 0), M=TV(fp) @ R(-.35 * (1 - back) + .5 * back, 0, .15 * math.sin(t * 7)), emo='a', armL=(2.1, .05), armR=(2.1, .05), legL=(.3 * math.sin(t * 9), .2), legR=(-.3 * math.sin(t * 9), .2)); SPK.set(lambda i: (S0 + V((math.sin(i * 2.4), math.cos(i * 2.4), .6 * hash_(i))) * (t - 2.2) * (6 + 16 * hash_(i, 1)), 1.6 * max(0, 1 - (t - 2.2) / 1.5), i + t * 4) if 2.2 < t < 3.7 else None)
    PT[0].at(S0 + V((0, 0, 5)), None, (.7, .85, 1) if lk else (1, .7, .25), 1500 + 26000 * fl, 2); PT[1].at(C0 + V((0, 3, 2)), None, (1, .15, .25), 2600 * (1 - back), 4); lit(fp, kp=60, front=PI, dist=6, rp=80); s_ = shk(t, hit(t, 1.7, .4, 5) + hit(t, 2.2, 1.0, 2.6)); shoot(V((mix(7.5, 4, u), mix(8, 12, j), mix(3, 1.5, u))) + s_, V((0, mix(5.5, 13, j), -26)) + s_ * .5, 56, None, 9)
@shot('7A', 'vil')
def _(t, u):
    d = 1 - ease(.5, 2.4, t); vil(.24 * d); c = V((0, 40, -78)); sun(c, 3.0, mix(.72, 1.0, ease(.2, 2.0, t))); FINN.do((0, 0, -4), PI * ease(2.7, 3.2, t) * 0, 'idle', emo='s', head=(mix(-.35, .4, ease(2.4, 3.0, t)), 0, 0))
    for i, x in enumerate(crowd(6)): x.do(((i - 2.5) * 4.6, 0, -11 - 3 * (i % 2)), PI + .12 * (i - 3) if t > 9 else .1 * (i - 3), 'idle', scale=.72 + .1 * (i % 3), head=(-.35 + .6 * ease(2.2, 3, t), 0, 0)); FULL.put(i, TV(x.hand('R') + V((0, .1, -.6))) @ R(0, t + i, 0), .6, COLS[i % 6], .9); 
    KEYL.at((-7, 9, 6), (0, 2, -5), (.35, .45, 1), 460, 4); PT[2].at((0, 5, -13), None, (.8, .6, 1), 500, 2); shoot((mix(1.5, .3, u), mix(2.6, 3.0, u), mix(5.6, 4.4, u)), (0, mix(12, 6.5, ease(1.6, 3.6, t)), -20), 58, None, 7)
def thrown(i, t, a, x, z): q = (t - a) / 2.6; return V((x * (1 + q * 1.5), 4 + 42 * q - 6 * q * q, z - 26 * q)), q
@shot('8A', 'vil')
def _(t, u):
    vil(.05 + .1 * ease(3.5, 6, t)); W = [(BULLY, 1.5, .4, 1.1)] + [(e, (i - 2.5) * 3.0, 2.6 + 2.4 * (i % 2), 1.6 + .36 * i) for i, e in enumerate(crowd(6))]
    for i, (A, x, z, a) in enumerate(W):
        th = ease(a + .35, a + .6, t); c = COLS[(i + 0) % 6]; A.do((x, .5 * math.sin(PI * min(1, max(0, (t - a - .3) / .5))), z), -.08 * x, 'idle', emo='n' if t < a else 'a' if t < a + .4 else 'j', armL=(1.3, -.3), armR=(mix(1.3, 3.0, th), mix(-.35, .15, th)), head=(mix(.2, -.35, th), 0, 0), **({} if A is BULLY else dict(scale=.6 + .06 * (i % 3)))); m = TV(A.hand('L') + V((.0, .35 if A is BULLY else .7, -.4))) @ R(0, .3 * math.sin(t * 2 + i), 0); z_ = .8
        if t < a: FULL.put(i, m @ R(0, 0, .06 * math.sin(t * 40) * (t > a - .35)), z_, c, 1.0)
        else:
            REST_.put(i + 1, m, z_, c, 1.0)
            if t < a + .5: KEYS.put(60 + i, TV(A.hand('R') + V((0, .4, 0))), z_, c, 1.4)
            else: p, q = thrown(i, t, a + .5, A.hand('R').x, z); KEYS.put(60 + i, TV(p) @ R(t * 5, t * 4), z_ * (1 + q), c, 1.8)
    for i in range(46):       # the rest of the kingdom throws too
        a = 2.4 + 2.8 * hash_(i); p, q = thrown(i, t, a, mix(-11, 11, hash_(i, 1)), mix(4, 24, hash_(i, 2)))
        if t > a: KEYS.put(i, TV(p) @ R(t * 5 + i, t * 4), 1.5 + 1.6 * q, COLS[i % 6], 1.8)
    FINN.do((-1.4, 0, -.6), -.5 * (1 - ease(2.2, 2.8, t)), 'idle', emo='s' if t < 1.4 else 'W' if t < 3.8 else 'j', head=(-.4 * ease(1.8, 2.6, t), 0, 0), look='l' if t < 2 else 'c'); lit((0, 2.6, -1), kp=110, front=0, dist=7, k=(1, .8, .6), rp=200, r_=(.4, .5, 1)); PT[1].at((0, 9 + 4 * u, 0), None, (1, .8, .5), 1800 * ease(1.5, 5, t), 3); b = ease(2.4, 5.6, t); shoot((mix(-.6, .4, u), mix(2.6, 1.7, b), mix(-11.2, -12.4, b)), (0, mix(3.2, 8.6, b), 2), mix(46, 60, b), None, 5)
NEWSUN = [(math.sin(k * 2.39996) * math.sqrt(k / 95) * 15, math.cos(k * 2.39996) * math.sqrt(k / 95) * 15) for k in range(95)]
@shot('8B', 'vil')
def _(t, u):
    g = ease(0, 1.8, t); vil(.12 + .72 * g); G['vsun'].data.color = lin((1, .8, .5)); c = V((0, 37, 47))
    for i, (x, y) in enumerate(NEWSUN): w = ease(0, 1, g * 1.4 - .4 * hash_(i)); p = V((mix(-60, 60, hash_(i, 1)), mix(5, 80, hash_(i, 2)), 46)).lerp(c + V((x, y, 0)), w); KEYS.put(i, TV(p) @ R(0, 0, -math.atan2(x, y) + t * .3 * (1 - w)), 4.6, ((1, .74, .2), (1, .82, .34), (1, .62, .2), (1, .7, .5))[i % 4], 1.6)
    for i, e in enumerate(crowd(7)): x = (i - 3) * 3.0; y = abs(math.sin(t * 6 + i)) * .5; e.do((x, y, 4.6 + 1.7 * (i % 2)), 0, 'idle', emo='j', mouth='grin' if i % 2 else 'smile', scale=.6 + .05 * (i % 3), armR=(2.9 + .15 * math.sin(t * 5 + i), .15), armL=(.3, .3)); REST_.put(i + 1, TV(e.hand('R') + V((0, .95, 0))) @ R(0, .4 * math.sin(t * 2 + i), 0), .9, COLS[(i + 1) % 6], 1)
    a = ease(.9, 1.6, t); BULLY.do((mix(3.6, 1.45, ease(0, .7, t)), 0, 0), .35 * (1 - a) + .1, 'walk' if t < .7 else 'idle', emo='n' if t < 2 else 'j', armR=(mix(.3, 1.5, a), mix(.1, -.75, a)), armL=(1.2, -.1), head=(.05, .3, 0)); FULL.used = False; REST_.put(20, TV(BULLY.hand('L') + V((0, .3, -.45))) @ R(0, .3 * math.sin(t * 2), 0), .62, GOLDC, 1.1)
    FINN.do((-1.0, .0 + abs(math.sin(t * 7)) * .18 * (t > 2.6), -.2), -.12, 'idle', emo='w' if t < 1.6 else 'n' if t < 2.4 else 'j', mouth='smile' if t < 2.4 else 'grin', armL=(.35, .15), armR=(.35, .1), head=(-.05, -.3 * (1 - ease(2, 2.6, t)), 0)); lit((0, 2.6, 0), kp=110, front=0, dist=6, k=(1, .85, .65), rp=420, r_=(1, .7, .3)); b = ease(2.0, NOW['d'], t); shoot((mix(-.5, .3, u), mix(2.6, 2.2, b), mix(-7.6, -13, b)), (0, mix(3.1, 9.0, b), 2), mix(46, 58, b), mix(7.6, 13, b), 7)
@shot('9A', 'space', 'stars')
def _(t, u):
    space(); SC.view_settings.exposure = .3; gate(1, .16, 1); MYKEY.put(0, slot_pose(), 4.3, (.6, .85, 1), .22); o = ease(.45, .6, t); prisoner().do(o, 0, mouth=.75 * ease(1.6, 2.0, t) * (.7 + .3 * math.sin(t * 9)), at=(0, 13, mix(-49, -44, ease(.4, 3, t))), k=1.1, one=t < 1.3); PT[1].at(C0 + V((0, 3, 1)), None, (1, .12, .2), 3600 * o, 4); s_ = shk(t, hit(t, .5, .3, 4)); shoot(V((mix(2, 0, u), mix(11, 13.4, u), mix(3, -6, u))) + s_, C0 + V((0, .8, 0)), 54, None, 8)
@build('card2')
def _():
    X = 900; box((60, 90, 1), 'wall', (.05, .04, .12), 0, T(X, 0, -8)); box((17.5, 13.6, .6), 'plastic', (.11, .09, .24), .7, T(X, 1.6, -.8)); box((17.9, 14, .4), 'plastic', (1, .74, .2), .7, T(X, 1.6, -1.1)); [text(s_, z, 'card', c, T(X, y, 0), depth=.06) for s_, z, c, y in (('Would YOU', 2.55, (1, 1, 1), 5.2), ('open it to save', 2.05, (1, 1, 1), 2.1), ('the sun?', 3.0, (1, .8, .25), -1.7))]; box((16, 3.1, .6), 'plastic', (1, .74, .2), .6, T(X, -8.6, -.8)); text('Tell us in the comments', 1.32, 'card', (.05, .045, .11), T(X, -8.6, -.35), depth=.05); light('AREA', (1, .93, .85), 4500, aim((X + 16, 4, 22), (X, -3, 0)), 14)
MAT['card'] = glow('card', 1.0)
@shot('9B', 'card2')
def _(t, u): sky((.03, .03, .06), (.03, .03, .07), (.02, .02, .06)); SC.view_settings.exposure = .2; j = ease(.5, 1.1, t); REST_.put(0, T(900, 12.8, 0) @ R(0, .3 * math.sin(t * 1.6), 0), 2.8 * pop(.0, t + .25, .4), GOLDC, 1); MYKEY.put(0, T(900, mix(17, 12.8, j), .02) @ R(0, .3 * math.sin(t * 1.6), (1 - j) * 2), 2.8, (1, .85, .45), 1.3); shoot((900, 0, 36), (900, 0, 0), 52, 36, 11)

for _l in AUTO:            # no square glow of the face and rim lights in the haze
    for _o in _l.objs(): _o.type == 'LIGHT' and _o.data.type == 'AREA' and setattr(_o.data, 'volume_factor', 0)
ids = arg('--shots', '').split(','); at = arg('--at', ''); film(ids if ids != ['all'] else list(TL), (lambda N: [min(N - 1, int(N * float(x))) for x in at.split('/')]) if at else None)

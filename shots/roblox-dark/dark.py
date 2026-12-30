"""The Girl Who Was Afraid of Darkness. blender -b --factory-startup -P dark.py -- --shots 1A --out f [--at 0/0.5/0.9]   Uses the village and star shapes of ../roblox-stars/stars.py."""
import os, sys; HK = os.path.dirname(os.path.abspath(__file__)); _s = os.path.join(os.path.dirname(HK), 'roblox-stars', 'stars.py')
_src = open(_s).read().split("ids = arg('--shots'")[0].replace('os.path.abspath(__file__)', repr(_s)); exec(compile(_src, _s, 'exec'), globals())
TL.clear(); TL.update({s['id']: s for s in json.load(open(os.path.join(HK, 'timeline.json')))}); SHOT.clear(); import cast; cast.OUT = os.path.join(HK, arg('--out', 'frames'))
MAT['lit'] = glow('lit', 2.0); MAT['eyew'] = glow('eyew', 2.4); MAT['iron'] = plastic('iron', .4, .1, metal=.7); WARM = (1, .72, .3)
def mixc(a, b, x): return tuple(mix(p, q, x) for p, q in zip(a, b))
def tint(o, c, k=1.0): o.color = (*(v * k for v in lin(c)), 1)

# ------------------------------------------------ Nora, her grandmother, the town
def nora_dress(s):
    hc, wh, rd = (.13, .09, .12), (.95, .93, .97), (.9, .18, .24)
    for x, y, z, w, h, d, rz in ((-.36, -.04, -.62, .56, .42, .26, .12), (.36, -.04, -.62, .56, .42, .26, -.12), (.66, -.5, .05, .26, 1.5, 1.1, 0), (-.66, -.5, .05, .26, 1.5, 1.1, 0), (0, -.45, .66, 1.35, 1.5, .3, 0)): s.add('Hair', (w, h, d), (x, y, z), 'hair', hc, (0, 0, rz), .1)
    s.add('Hair', (.5, .42, .3), (.34, .42, -.3), 'cloth', rd, (0, 0, .4), .1); s.add('Hair', (.5, .42, .3), (-.2, .42, -.3), 'cloth', rd, (0, 0, -.4), .1); s.add('Hair', (.24, .26, .34), (.07, .4, -.32), 'cloth', rd, bevel=.06)
    s.add('Torso', (2.24, .95, 1.3), (0, -1.3, 0), 'cloth', wh, bevel=.12); s.add('Torso', (2.3, .14, 1.36), (0, -1.7, 0), 'cloth', (.62, .74, .95), bevel=.04); [s.add('Torso', (.74, 2.06, 1.12), (q * .68, .02, 0), 'cloth', (.32, .45, .78), bevel=.06) for q in (-1, 1)]; s.add('Torso', (1.4, .26, 1.16), (0, .96, 0), 'cloth', wh, bevel=.08); [s.add('Torso', (.14, .14, .08), (0, .4 - k * .45, -.52), 'metal', (1, .8, .35), bevel=.03) for k in range(3)]
    for n in ('ArmL', 'ArmR'): s.add(n, (1.07, .2, 1.07), (0, -.42, 0), 'cloth', wh, bevel=.05)
NORA = nochest(Actor('girl', 'NORA', .62, (.93, .72, .56), (.32, .45, .78), (.93, .72, .56), (.13, .09, .12), None, (.9, .18, .24), 'cloth', nora_dress))
GRAN = nochest(WREN); GRAN.voice = 'GRAN'
def crowd2(n):
    c = crowd(n); c[0].voice = 'KID'; return c

# ------------------------------------------------ the shades: tall, black, with white eyes, long arms and a place for a light in the chest
class Shade(Actor):
    def __init__(s, k):
        s.kk = k; bk = (.035, .03, .06); Actor.__init__(s, 'extra', None, 1.0 + .13 * (k % 3), bk, bk, bk, bk, None, bk, 'hollow'); nochest(s); r_ = random.Random(k); s.b = []; rb.ROOT = SETS['cast']
        for n in ('Head', 'Torso', 'ArmL', 'ArmR', 'LegL', 'LegR'):
            for _ in range({'Head': 16, 'Torso': 20}.get(n, 9)): q = r_.uniform(.3, .75); h = dict(Head=(.62, .62, .62), Torso=(1.0, 1.0, .5)).get(n, (.5, 1.0, .5)); v = [r_.uniform(-1, 1) for _ in range(3)]; ax = r_.randrange(3); v[ax] = r_.choice((-1, 1)); (n in ('Head', 'Torso') and v[2] < -.6 and abs(v[0]) < .85) or (n == 'Head' and v[2] < .1 and abs(v[1]) < .9) or s.add(n, (q,) * 3, [a * b for a, b in zip(v, h)], 'hollow', bk, (r_.uniform(0, 1), r_.uniform(0, 1), 0), .06)
        for q in (-1, 1): [s.add('Head', (.34 - .07 * j, .42, .34 - .07 * j), (q * (.5 + .14 * j), .78 + .34 * j, .1), 'hollow', bk, (0, 0, -q * .3), .06) for j in range(3)]; [s.add('Hand' + 'LR'[q > 0], (.2, .7, .2), (x, -.5, -.2), 'hollow', bk, (.25, 0, 0), .05) for x in (-.36, 0, .36)]
        s.e = [s.add('Head', (.36, .36, .1), (q * .29, .08, -.68), 'eyew', (1, 1, 1), bevel=.05) for q in (-1, 1)]; s.m = [s.add('Head', (.2, .1, .1), (x, y, -.68), 'eyew', (1, 1, 1), (0, 0, a), .03) for x, y, a in ((-.22, -.27, -.5), (0, -.33, 0), (.22, -.27, .5))]; s.h = s.add('Torso', (.56, .56, .3), (0, .25, -.52), 'lit', WARM, bevel=.1); s.td = [s.add('Head', (.12, .34, .1), (q * .29, -.24, -.7), 'lit', (.4, .75, 1), bevel=.04) for q in (-1, 1)]
        s.part['Hair'].matrix_basis = s.part['HairBack'].matrix_basis = Matrix.Diagonal((.001, .001, .001, 1)); s.body = [o for o in s.objs() if o.type == 'MESH' and o.data.materials[0].name == 'hollow']; s.lk = None
    def fface(s, k): return k
    def go(s, at, yaw=0.0, kind='idle', eye=1.0, tilt=0.0, smile=0.0, heart=0.0, hc=None, tears=False, soft=0.0, **k):
        t = NOW['t']; s.do(at, yaw, kind, **k); bl = .1 if (t + s.kk * 1.7) % 3.4 > 3.28 else 1
        for o, q in zip(s.e, (-1, 1)): e = max(.02, eye * bl); o.matrix_basis = T(q * .29, .08, -.68) @ R(0, 0, -q * tilt) @ Matrix.Diagonal((1 if eye > .02 else .01, e * (1.15 if eye > .02 else .01), 1, 1))
        for o, (x, y, a) in zip(s.m, ((-.22, -.27, -.5), (0, -.33, 0), (.22, -.27, .5))): z = max(.001, smile); o.matrix_basis = T(x, y, -.68) @ R(0, 0, a) @ Matrix.Diagonal((z, z, z, 1))
        z = max(.001, heart) * (1 + .06 * math.sin(t * 5 + s.kk)); s.h.matrix_basis = T(0, .25, -.52) @ Matrix.Diagonal((z, z, z, 1)); s.h.color = (*lin(hc or COLS[s.kk % 6]), 1)
        for o, q in zip(s.td, (-1, 1)): v = (t * .7 + .5 * (q > 0)) % 1; z = (1 if tears else .001) * (1 - .3 * v); o.matrix_basis = T(q * .29, -.2 - .5 * v, -.7) @ Matrix.Diagonal((z, z, z, 1))
        if s.lk != soft: s.lk = soft; [tint(o, mixc((.035, .03, .06), (.17, .2, .46), soft)) for o in s.body]
        return s
SHD = []
def shades(n):
    while len(SHD) < n: SHD.append(Shade(len(SHD)))
    return SHD[:n]
class Prop(Auto):
    def __init__(s, fn): Auto.__init__(s); rb.ROOT = SETS['cast']; s.r = empty(); s.k = fn(s.r)
    def objs(s): return s.k
    def at(s, m): s.used = True; s.r.matrix_world = UP @ m
CND = Prop(lambda r_: [box((.42, .9, .42), 'plastic', (.96, .93, .84), .08, T(0, 0, 0), r_), box((.9, .12, .9), 'metal', (.85, .65, .3), .04, T(0, -.48, 0), r_), box((.14, .3, .14), 'plastic', (.96, .93, .84), .04, T(.2, .32, -.1), r_)]); FLM = Prop(lambda r_: [box((.22, .42, .22), 'lamp', (1, .55, .16), .08, T(0, .2, 0), r_), box((.12, .3, .12), 'lamp', (1, .85, .5), .05, T(0, .42, 0), r_)])
def candle(p, on=1.0, power=60, z=1.0):
    t = NOW['t']; f = on * (1 + .12 * math.sin(t * 17) + .08 * math.sin(t * 29)); CND.at(TV(p) @ Matrix.Diagonal((z, z, z, 1)))
    if on > .02: FLM.at(TV(V(p) + V((0, .48 * z, 0))) @ R(0, 0, .12 * math.sin(t * 9)) @ Matrix.Diagonal((z * min(1, on * 1.4), z * f, z * min(1, on * 1.4), 1)))
    PT[0].at(V(p) + V((0, .9 * z, -.35)), None, (1, .58, .2), power * f, .25)
LIT = Swarm(240, 'lit', COLS, 1.0)

# ------------------------------------------------ the sun: a lamp in an iron ball
def _ball(r_):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1); me = bpy.data.meshes.new('sb'); bm.to_mesh(me); bm.free(); me.materials.append(MAT['sunm']); o = link(bpy.data.objects.new('sb', me)); o.parent = r_; K = [o]
    for m in [R(0, k * PI / 4, 0) for k in range(4)] + [R(PI / 2)]:
        for j in range(28): a = j * 2 * PI / 28; K.append(box((.238, .07, .10), 'iron', (.24, .22, .26), .012, m @ T(math.sin(a) * 1.03, math.cos(a) * 1.03, 0) @ R(0, 0, -a), r_))
    return K
BALL = Prop(_ball)
def ball(p, r, on=1.0, spin=0.0, bands=1.0, k=1.0): BALL.at(TV(p) @ R(.35, spin, .2) @ Matrix.Diagonal((r, r, r, 1))); BALL.k[0].color = (*lin(mixc((.05, .045, .07), (1, .66, .16), on)), 1) if on < 1 else (*(v * k for v in lin((1, .66, .16))), 1); BALL.show = bands
_ba = BALL.apply
def _bap():
    _ba()
    if BALL.used: [setattr(o, 'hide_render', i / len(BALL.k) > getattr(BALL, 'show', 1)) for i, o in enumerate(BALL.k) if i]
BALL.apply = _bap

# ------------------------------------------------ her bedroom
@build('room')
def _():
    r_ = random.Random(7); [box((1.5, .3, 17), 'wall', (.46 + .04 * (k % 3), .31 + .03 * (k % 2), .22), .04, T(-8.2 + k * 1.52, -.15, 0)) for k in range(12)]; box((19, 13, .6), 'wall', (.30, .36, .62), .05, T(0, 6.5, 8.2)); [box((.6, 13, 17), 'wall', (.27, .33, .58), .05, T(q * 9, 6.5, 0)) for q in (-1, 1)]; box((19, .6, .3), 'wall', (.85, .85, .92), .05, T(0, .4, 7.8)); [box((.5, .5, .1), 'soft', (.5, .56, .85), .02, T(r_.uniform(-8, 8), r_.uniform(3, 12), 7.86) @ R(0, 0, PI / 4)) for _ in range(30)]
    box((5.4, 1.2, 9), 'wall', (.55, .36, .24), .15, T(0, .8, 3)); box((5.6, 4.6, .6), 'wall', (.5, .32, .2), .2, T(0, 2.3, 7.5)); box((5, .9, 8.4), 'cloth', (.95, .95, .98), .3, T(0, 1.7, 3)); box((3.2, .9, 1.7), 'cloth', (.98, .98, 1), .35, T(0, 2.4, 6.3)); G['blk'] = box((5.4, .8, 5.6), 'cloth', (.75, .22, .34), .35, T(0, 2.05, 1.4)); [box((.8, .1, .8), 'cloth', (1, .8, .4), .05, T(x, 2.48, z)) for x in (-1.6, 0, 1.6) for z in (-.4, 1.4, 3.2)]
    box((2, 2.6, 2), 'wall', (.6, .4, .26), .12, T(4.3, 1.3, 5.6)); box((2.3, .24, 2.3), 'wall', (.7, .48, .3), .08, T(4.3, 2.7, 5.6)); box((3.8, 5.4, .3), 'soft', (.10, .13, .34), .05, T(-5.8, 7, 7.8)); [box(s_, 'wall', (.9, .9, .95), .06, T(-5.8 + x, 7 + y, 7.6)) for s_, x, y in (((4.4, .4, .4), 0, 2.8), ((4.4, .4, .4), 0, -2.8), ((.4, 5.8, .4), 2.1, 0), ((.4, 5.8, .4), -2.1, 0), ((3.8, .25, .3), 0, 0), ((.25, 5.4, .3), 0, 0))]; G['moon'] = box((1, 1, .2), 'eyew', (.8, .86, 1), .2, T(-5.1, 8.2, 7.6))
    box((4.4, .3, 1.4), 'wall', (.6, .4, .26), .06, T(5.6, 7.4, 7.4)); [box((.5, rnd.uniform(1, 1.6), 1), 'plastic', COLS[k % 6], .06, T(4 + k * .56, 8.2, 7.4)) for k in range(6)]; b = box((1.2, 1.3, .9), 'cloth', (.72, .5, .32), .25, T(-6.6, .8, 5.0)); box((1, .95, .9), 'cloth', (.76, .54, .35), .25, T(0, 1.05, -.05), b); [box((.36, .36, .3), 'cloth', (.76, .54, .35), .12, T(q * .42, 1.55, 0), b) for q in (-1, 1)]; [box((.12, .14, .06), 'plastic', (.05, .04, .05), .02, T(q * .2, 1.15, -.52), b) for q in (-1, 1)]
    box((3, .12, 3), 'knit', (.9, .7, .3), .05, T(-5, .05, 0)); [box((1.1,) * 3, 'plastic', c, .1, T(x, .55 + y, z) @ R(0, a)) for x, y, z, a, c in ((6, 0, 1, .3, (.9, .3, .3)), (7, 0, 2.2, .7, (.3, .6, .9)), (6.5, 1.1, 1.6, .1, (.95, .8, .3)))]
    G['rmoon'] = light('AREA', (.42, .55, 1), 900, aim((-7, 9, -7), (0, 2, 4)), 6); light('AREA', (.5, .45, 1), 260, aim((8, 10, -8), (0, 2, 3)), 8, False)
def room(m=1.0): sky((.03, .04, .11), (.02, .03, .09), (.01, .015, .05)); ev.volumetric_end = 60; SC.view_settings.exposure = .55; G['rmoon'].data.energy = 1100 * m

# ------------------------------------------------ the forest and the oldest tree
@build('forest')
def _():
    r_ = random.Random(11); box((240, 2, 240), 'leaf', (.06, .12, .12), 0, T(0, -1, 0)); G['glo'] = []
    for k in range(80):
        x = r_.choice((-1, 1)) * r_.uniform(5.5, 40); z = r_.uniform(-62, 40); w = r_.uniform(1.6, 3.6); h = r_.uniform(26, 44)
        if z < -36 and abs(x) < 17: continue
        [box((w * (1 - .12 * j), h / 3, w * (1 - .12 * j)), 'wall', (.13, .11, .17), .2, T(x + .5 * math.sin(k + j), h * (j + .5) / 3, z) @ R(0, k + j)) for j in range(3)]; [box((w * 1.2 + r_.uniform(1, 4), .7, .7), 'wall', (.12, .10, .16), .12, T(x + 1.5 * math.cos(j * 2.1 + k), h * (.4 + .14 * j), z + 1.5 * math.sin(j * 2.1 + k)) @ R(0, j * 2.1 + k, .35)) for j in range(3)]; [box((q, q * .7, q), 'leaf', (.05, .11, .15), .4, T(x + a, h + b, z)) for q, a, b in ((11, 0, 0), (8, 2, 5))]
    for k in range(130):        # small plants that only shine once her eyes are used to the dark
        x = r_.choice((-1, 1)) * r_.uniform(2.6, 15); z = r_.uniform(-42, 24); c = r_.choice(((.15, .9, .85), (.4, .5, 1), (.75, .4, 1), (.3, 1, .6))); h = r_.uniform(.5, 1.7); box((.16, h, .16), 'leaf', (.1, .25, .25), .03, T(x, h / 2, z)); o = box((h * .8, h * .3, h * .8), 'lit', c, .1, T(x, h, z)); G['glo'].append((o, c, r_.random()))
    box((13, 40, 11), 'wall', (.25, .19, .2), 1.2, T(0, 18, -50)); [box((4.5 - .6 * (k % 3), 9, 4.5), 'wall', (.22, .17, .19), .5, T(math.sin(a) * 8, 2, -50 + math.cos(a) * 7) @ R(.5 * math.cos(a), 0, -.6 * math.sin(a))) for k, a in enumerate([j * PI / 5 for j in range(10)]) if abs(math.sin(a)) > .4 or math.cos(a) < 0]; [box((q, q * .6, q), 'leaf', (.07, .16, .2), .8, T(a, b, -50 + c)) for q, a, b, c in ((40, 0, 42, 0), (28, -14, 36, 6), (28, 14, 37, 6), (26, 0, 54, 0))]
    G['tdoor'] = box((5, 8.4, .5), 'soft', (.08, .4, .42), .3, T(0, 4.2, -44.3)); [box((1.2, 9.4, 1.4), 'wall', (.32, .24, .24), .2, T(q * 3.1, 4.6, -44.2)) for q in (-1, 1)]; box((7.8, 1.4, 1.6), 'wall', (.32, .24, .24), .2, T(0, 9.6, -44.2))
    G['fm'] = light('AREA', (.36, .5, 1), 26000, aim((-34, 84, -20), (0, 0, -6)), 30); light('AREA', (.4, .3, .8), 3500, aim((24, 26, 20), (0, 2, -4)), 24, False); haze((160, 60, 150), T(0, 28, -12), .0035, (.5, .65, 1))
def forest(glow_=0.0, m=1.0):
    t = NOW['t']; sky(mixc((.05, .07, .16), (.10, .12, .32), glow_), mixc((.02, .03, .09), (.05, .07, .22), glow_), (.01, .014, .05)); ev.volumetric_end = 150; SC.view_settings.exposure = mix(.6, .75, glow_); G['fm'].data.energy = 26000 * m
    for o, c, h in G['glo']: tint(o, c, .015 + ease(h * .5, h * .5 + .5, glow_) * (.8 + .3 * math.sin(t * 2 + h * 9)))

# ------------------------------------------------ the old home under the ground
@build('under')
def _():
    r_ = random.Random(5); box((90, 2, 100), 'leaf', (.10, .20, .26), .2, T(0, -1, -10)); [box((r_.uniform(11, 16), r_.uniform(66, 84), r_.uniform(9, 14)), 'wall', (.12, .13, .24), .8, T(math.sin(a) * 40, 24, -14 + math.cos(a) * 40) @ R(0, a)) for a in [k * 2 * PI / 26 for k in range(26)]]; [box((q, q * 1.4, q), 'wall', (.11, .12, .22), .6, T(r_.uniform(-36, 36), 40 + r_.uniform(-6, 4), r_.uniform(-46, 20)) @ R(0, k)) for k, q in enumerate([r_.uniform(6, 13) for _ in range(36)])]
    for k in range(15):
        a = k * 2.4; d = 15 + 1.1 * k; x, z = math.sin(a) * d, -14 + math.cos(a) * d * .8
        if z > -13 and abs(x) < 18: continue
        h = r_.uniform(7, 15); w = r_.uniform(5, 9); c = r_.choice(((.2, .85, .8), (.45, .5, 1), (.8, .45, .95))); disc(.9, h, 'wall', (.72, .74, .85), T(x, h / 2, z), 10, .6); disc(w, 1.6, 'soft', tuple(v * .55 for v in c), T(x, h, z), 12, w * .7); disc(w * .68, 1.6, 'soft', tuple(v * .75 for v in c), T(x, h + 1.4, z), 12, w * .3); [box((.7, .2, .7), 'lit', c, .05, T(x + math.sin(j * 1.3) * w * .55, h + 1.0, z + math.cos(j * 1.3) * w * .55)) for j in range(5)]
    for x, z, h, w, c in ((-7.5, 17, 13, 5, (.2, .85, .8)), (8, 18, 10, 4.6, (.8, .45, .95)), (1.5, 20, 17, 5.4, (.45, .5, 1))): disc(.8, h, 'wall', (.72, .74, .85), T(x, h / 2, z), 10, .6); disc(w, 1.6, 'soft', tuple(v * .6 for v in c), T(x, h, z), 12, w * .7); disc(w * .68, 1.6, 'soft', tuple(v * .8 for v in c), T(x, h + 1.4, z), 12, w * .3)
    for x, z in ((-13, -20), (13, -22), (-7, -30), (8, -31)): disc(4.2, 5, 'wall', (.36, .3, .46), T(x, 2.5, z), 10, 3.6); disc(5, 3.4, 'cloth', (.26, .5, .55), T(x, 6.6, z), 10, .6); box((1.8, 3.2, .4), 'soft', (.9, .6, .25), .15, T(x, 1.7, z + 4)); box((1.1, 1.1, .3), 'soft', (.9, .6, .25), .1, T(x + 2, 3.2, z + 3.4))
    for k in range(70): x, z = r_.uniform(-28, 28), r_.uniform(-40, 14); box((.3, r_.uniform(.4, 1), .3), 'lit', r_.choice(((.2, .8, .8), (.4, .5, 1), (.7, .4, 1))), .05, T(x, .3, z)).color = (*(v * .5 for v in lin(r_.choice(((.2, .8, .8), (.4, .5, 1), (.7, .4, 1))))), 1)
    light('AREA', (.4, .65, 1), 6500, aim((-14, 32, 16), (0, 0, -10)), 24, False); light('AREA', (.75, .5, 1), 3600, aim((18, 22, 8), (0, 2, -10)), 18); haze((84, 44, 90), T(0, 20, -10), .005, (.6, .8, 1))
def under(k=1.0): sky((.04, .07, .14), (.03, .05, .12), (.01, .02, .06)); ev.volumetric_end = 110; SC.view_settings.exposure = .7 * k + .0

# ------------------------------------------------ inside the sun
@build('cage')
def _():
    RC = 24
    for m in [R(0, k * PI / 7, 0) for k in range(7)] + [T(0, y, 0) @ R(PI / 2) for y in (-14, 0, 13)]:
        y = m.translation.y; rr = math.sqrt(RC * RC - y * y)
        for j in range(30): a = j * 2 * PI / 30; box((rr * .215, 1.3, 1.7), 'iron', (.30, .27, .33), .15, m @ T(math.sin(a) * rr, math.cos(a) * rr, 0) @ R(0, 0, -a))
    disc(5, 1, 'iron', (.36, .33, .4), T(0, -.5, 0), 12); box((4, .8, 24), 'iron', (.33, .3, .37), .15, T(0, -.4, 13)); [box((.3, 1.6, 24), 'iron', (.4, .36, .44), .05, T(q * 1.9, .6, 13)) for q in (-1, 1)]
    G['gd'] = [box((4.6, 13, 1), 'iron', (.42, .36, .4), .15, T(0, 0, 0)) for _ in 'LR']; [box((1.4, 15, 2), 'iron', (.3, .27, .33), .2, T(q * 5.6, 6.6, -9)) for q in (-1, 1)]; box((12.6, 1.6, 2), 'iron', (.3, .27, .33), .2, T(0, 14, -9)); box((12, .8, 8), 'iron', (.33, .3, .37), .15, T(0, -.4, -6)); G['lk'] = [box((2.6, 2.4, 1.2), 'metal', (.9, .66, .25), .3, T(0, 5.4, -7.9)), box((.6, 1.0, .3), 'plastic', (.05, .04, .06), .05, T(0, 5.2, -7.2))]
    light('AREA', (.45, .5, 1), 3400, aim((-12, 18, 12), (0, 2, -6)), 14); light('AREA', (1, .5, .3), 900, aim((12, -8, 6), (0, 2, -6)), 10, False)
def cage(op=0.0, warm=0.0): sky((.03, .03, .08), (.025, .03, .08), (.01, .012, .04)); ev.volumetric_end = 60; SC.view_settings.exposure = .65; BARS.used = True; [o.__setattr__('matrix_world', UP @ T(q * 4.9, 6.5, -9) @ R(0, -q * 1.9 * op, 0) @ T(-4 + k * 2 - q * 4.9, 0, 0)) for k, o in enumerate(BARS.o) for q in ((-1,) if k < 2 else (1,))]; [o.__setattr__('hide_render', True) for o in G['gd']]; [o.__setattr__('hide_render', op > .02) for o in G['lk']]

# ================================================================ the shots
def nbed(**k): return NORA.do((0, 2.0, 4.6), 0, 'sit', legL=(1.5, .05), legR=(1.5, .05), **k)
def town(k=0.0): vil(k); G['vfill'].data.energy = mix(6500, 16000, k)
@shot('1A', 'room')
def _(t, u):
    room(1); c = .5 + .5 * ease(2.4, 4.4, t); nbed(emo='w' if t < 2.4 else 'W', armL=(.9, -.3), armR=(1.35, .22), head=(.05, .12 * math.sin(t * 1.5), 0), look='c' if t < 2.4 else 'l'); candle(NORA.hand('R') + V((0, .4, -.15)), 1, 90, .8); s = shades(1)[0]; s.go((-4.2 + 1.0 * c, .3, 6.3 - .6 * c), -.25, 'idle', eye=.95, tilt=-.35, armL=(.5 + .8 * c, .2), armR=(.6 + .9 * c, .1), head=(.1, .2, .15 * math.sin(t))); lit((0, 4, 4.6), kp=8, front=0, dist=5, rp=90, r_=(.4, .55, 1)); shoot((mix(-1.0, -1.3, u), 4.8, mix(-6.4, -5.4, u)), (-1.3, mix(4.9, 5.1, c), 5), 55, None, 4)
@shot('1B', 'room')
def _(t, u):
    room(.8); f = 1 - .75 * hit(t, 1.0, 1, 3) - .8 * hit(t, 2.2, 1, 2.4); nbed(emo='W', armL=(1.5, -.45), armR=(1.35, .2), head=(.12, .04 * math.sin(t * 20), 0)); candle(NORA.hand('R') + V((0, .42, -.15)), max(.12, f), 85, .85); s = shades(1)[0]; s.go((-.25, 1.2 + .9 * ease(.9, 2.4, t), 7.0), 0, 'idle', eye=.95 * ease(1.0, 1.25, t), tilt=-.4, armL=(1.5, -.2), armR=(1.6, -.3), head=(.15, 0, -.2)); lit((0, 4, 4.6), kp=6, front=0, dist=5, rp=90, r_=(.4, .55, 1)); shoot((mix(.5, .1, u), 4.6, mix(-2.0, -1.0, u)), (.15, mix(4.6, 5.1, ease(.9, 2.4, t)), 5), mix(44, 50, ease(.9, 2.4, t)), None, 3.4)
@shot('1C', 'vil')
def _(t, u):
    town(.95); SC.view_settings.exposure = -.05; L = TL['1C']['lines'][1]; C = crowd2(6)
    for i, e in enumerate(C): lf = t > L['at'] - .4; e.do((1.5 if i == 0 else (i - 3) * 2.9, .25 * abs(math.sin(t * 9 + i)) * lf, .2 if i == 0 else 5 + 1.6 * (i % 2)), .5 if i == 0 else .08 * i, 'idle', scale=.68 if i == 0 else .66, emo='j' if lf else 'n', mouth=None if i == 0 and lf else 'grin' if lf else None, armL=(1.45, .2) if i == 0 and lf else None, armR=(1.5, -.4) if i % 2 and lf else None, head=(.05, .3 if i == 0 else 0, .08 * math.sin(t * 7)))
    x = mix(-4.2, -1.35, ease(0, 1.5, t)); NORA.do((x, 0, -.2), -PI / 2 + (PI / 2 - .3) * ease(1.2, 1.8, t), 'walk' if t < 1.5 else 'idle', emo='w' if t < L['at'] else 's', armR=(1.35, .05), armL=(.3, .1), head=(.25 * ease(L['at'], L['at'] + .6, t), 0, 0)); candle(NORA.hand('R') + V((0, .4, -.15)), 1, 20, .8); lit((0, 2.6, 0), kp=80, front=0, dist=6, rp=200, r_=(1, .85, .6)); shoot((mix(-.5, .3, u), 2.9, mix(-10.6, -9.4, u)), (0, 3.0, 0), 46, None, 4)
def off(t, a): return 1 if t < a else .15 if t < a + .10 else .9 if t < a + .22 else .1 if t < a + .30 else .55 if t < a + .38 else 0
@shot('2A', 'vil')
def _(t, u):
    e = TL['2A']['lines'][0]['end']; k = off(t, e - .55); town(k * .95); c = V((0, 47, -80)); ball(c, 13, k, t * .1, 0 if k > .9 else 1, 1); PT[1].at(c + V((0, 0, 16)), None, (1, .75, .4), 40000 * k, 6)
    for i, x in enumerate(crowd2(5)): x.do(((i - 2) * 3.2, 0, -7 + 2.4 * (i % 2)), .2 * (i - 2) + PI * (i == 9), 'idle' if t < e - .4 else 'tip', scale=.8 + .1 * (i % 3), head=(-.35 * ease(e - .4, e, t), 0, 0))
    NORA.do((-.4, 0, -2.2), 0, 'idle', armR=(1.3, .05), head=(-.35, 0, 0)); candle(NORA.hand('R') + V((0, .4, 0)), 1, 30 + 60 * (1 - k), .8); shoot((mix(1.4, -.4, u), 2.3, mix(7.6, 5.6, u)), (0, mix(18, 22, u), -40), 62, 60, 9)
@shot('2B', 'stars')
def _(t, u):
    sky((.07, .06, .16), (.03, .035, .12), (.01, .012, .05)); SC.view_settings.exposure = .5; ev.volumetric_end = 60; h = .22 * hit(t, .35, 1, 5); ball((0, 0, 0), 10, h, .3 + t * .12, 1); KEYL.at((-22, 16, 24), (0, 0, 0), (.5, .6, 1), 26000, 9); RIML.at((22, 6, -8), (0, 0, 0), (1, .45, .25), 15000, 8); DUST.set(lambda i: (V((math.sin(i * 2.4) * (12 + 5 * hash_(i)), mix(-9, 9, hash_(i, 1)), math.cos(i * 2.4) * (12 + 5 * hash_(i)))), .25, i + t) if i < 60 else None); shoot((mix(5, -4, u), mix(-2, 3, u), mix(30, 34, u)), (0, 0, 0), 50, None, 9)
@shot('2C', 'vil')
def _(t, u):
    town(.03); S = shades(7)
    for i, s in enumerate(S): r_ = ease(.5 + .22 * i, 1.7 + .22 * i, t); x = (-1) ** i * (2.2 + 1.5 * i) if i else 0; s.go((x, -6.4 * (1 - r_), -13 - 1.8 * i if i else -9), PI, 'idle', eye=ease(.9 + .22 * i, 1.3 + .22 * i, t), tilt=-.4, armL=(.5, .4), armR=(.5, .4), head=(.1, 0, .12 * math.sin(t * 1.3 + i)))
    DUST.set(lambda i: (V(((-1) ** (i % 7) * (2.2 + 1.5 * (i % 7)) * (i % 7 > 0) + mix(-1.4, 1.4, hash_(i)), 2.2 * ((t * .9 + hash_(i, 1)) % 1), -11.5 - 1.8 * (i % 7) + mix(-1, 1, hash_(i, 2)))), .4 * (1 - (t * .9 + hash_(i, 1)) % 1), i + t) if t > .4 else None); [tint(o, (.05, .04, .09)) for o in DUST.o]
    NORA.do((-.3, 0, -.6 + .9 * ease(2.6, 3.6, t)), 0, 'idle' if t < 2.6 else 'walk', armR=(1.35, .05), rate=-.7, lean=.1); candle(NORA.hand('R') + V((0, .4, -.1)), 1, 130, .8); shoot((mix(1.8, .5, u), mix(2.6, 3.2, u), mix(6.6, 5.6, u)), (0, mix(3.2, 4.0, u), -9), 56, 10, 6)
@shot('2D', 'vil')
def _(t, u):
    town(.05); S = shades(6)
    for i, s in enumerate(S[:4]): x = (i - 1.5) * 4.2; s.go((x, 0, 15 - t * 5.0 - 2 * (i % 2)), 0, 'run', eye=1, tilt=-.4, rate=.7, armL=(1.5 + .3 * math.sin(t * 6 + i), .1), armR=(1.4 - .3 * math.sin(t * 6 + i), .1))
    for i, x in enumerate(crowd2(6)): x.do(((i - 2.5) * 2.3, 0, 7.5 - t * 4.9 - 1.8 * (i % 2)), 0, 'run', emo='W', scale=.75 + .1 * (i % 3), armL=(2.4, .4) if i % 2 else None, armR=(2.4, .4) if i % 2 else None, rate=1 + .05 * i)
    LIT.set(lambda i: (lambda q: (V((mix(-13, 13, hash_(i)), mix(2, 9, hash_(i, 1)), 14 - t * 5)).lerp(V(((i % 4 - 1.5) * 4.2, 5, 14 - t * 5.0)), q * q), .5 * (1 - q), i + t * 3))((t * .8 + hash_(i, 2)) % 1) if i < 70 else None); [tint(o, (1, .7, .3)) for o in LIT.o[:70]]
    PT[1].at((0, 6, 3 - t * 5), None, (1, .6, .3), 1500 * (1 - u), 2); KEYL.at((-9, 9, -4 - t * 5), (0, 2, 7 - t * 5), (.45, .55, 1), 1500, 5); s_ = shk(t, .12); shoot(V((mix(-1.5, 1, u), 2.4, -4.6 - t * 4.7)) + s_, V((0, 3.4, 8 - t * 4.8)) + s_, 54, None, 6)
@shot('2E', 'vil')
def _(t, u):
    town(.05); g = ease(TL['2E']['lines'][0]['end'] - .4, TL['2E']['lines'][0]['end'] + .2, t); GRAN.do((1.35, 0, .4), .45, 'idle', emo='W', scale=.86, armL=(1.5, .1), armR=(1.2, -.3), head=(.1, .3, 0), lean=-.08); NORA.do((-1.2 - 2.2 * g, 0, -.2 - 3 * g), -.55 + .2 * g, 'idle' if g < .05 else 'run', emo='W', armL=(.6, .2), armR=(1.35, .15), head=(0, -.4 * (1 - g), 0)); candle(NORA.hand('R') + V((0, .4, -.15)), 1, 150, .8)
    for i, s in enumerate(shades(5)): s.go(((i - 2) * 3.4, 0, 12 - t * 1.3 + 2 * (i % 2)), 0, 'walk', eye=1, tilt=-.4, rate=.5, armL=(1.3, .1), armR=(1.3, .1))
    lit((0, 3, 0), kp=20, front=0, dist=6, rp=260, r_=(.4, .5, 1)); s_ = shk(t, .05); shoot(V((mix(-.4, .2, u), 3.2, mix(-9.4, -8.2, u))) + s_, V((0, 3.4, 0)) + s_, 47, None, 4)
@shot('3A', 'forest')
def _(t, u):
    forest(0); z = 22 - t * 7; NORA.do((.7 * math.sin(t * 2), 0, z), .12 * math.cos(t * 2), 'run', emo='W', armR=(1.35, .05), rate=1.05, head=(0, .5 * (1.6 < t < 2.4), 0)); candle(NORA.hand('R') + V((0, .4, -.1)), .8 + .2 * math.sin(t * 23), 170, .85)
    for i, s in enumerate(shades(7)): x = (i - 3) * 2.9; s.go((x, .3 * abs(math.sin(t * 6 + i)), z + mix(10.5, 6.2, u) + 2.4 * ((i * 2) % 3)), 0, 'run', eye=1, tilt=-.45, rate=.75, armL=(1.6 + .3 * math.sin(t * 7 + i), .1), armR=(1.6 - .3 * math.sin(t * 7 + i), .1))
    lit((0, 3, z), kp=14, front=0, dist=6, rp=260, r_=(.35, .5, 1)); s_ = shk(t, .12); shoot(V((mix(2.2, -1.5, u), 2.0, z - 7.6)) + s_, V((0, 3.4, z)) + s_, 54, None, 4)
@shot('3B', 'forest')
def _(t, u):
    forest(0); f = ease(.25, .6, t); z = -6; bk = ease(1.2, 2.4, t)
    if t < .7: NORA.do((0, 0, 0), M=T(0, mix(1.9, .7, f), z + 2 - 2 * f) @ R(-1.3 * f), emo='W', armR=(1.6, .1), armL=(2.2, .3))
    else: NORA.do((0, .0, z - 1.0 * bk), PI, 'sit', emo='W', armR=(1.4, -.1), armL=(-.5, .4), head=(-.25, .1 * math.sin(t * 14), 0))
    candle(NORA.hand('R') + V((0, .35, .1)), .55 + .25 * math.sin(t * 19), 120, .85)
    for i, s in enumerate(shades(7)): a = (i - 3) * .42; d = mix(13, 6.4, ease(.6, 3.4, t)) + .8 * (i % 2); s.go((math.sin(a) * d, 0, z - 1 + math.cos(a) * d), a, 'idle' if t > 3.4 else 'walk', eye=1, tilt=-.45, rate=.5, armL=(1.2, .3), armR=(1.2, .3), head=(.35, 0, .1 * math.sin(t + i)))
    s_ = shk(t, hit(t, .6, .3, 5)); shoot(V((mix(-2.0, -.6, u), mix(2.3, 3.0, u), z - 8.6)) + s_, V((0, mix(2.6, 3.8, u), z + 3)) + s_, 54, None, 5)
@shot('3C', 'forest')
def _(t, u):
    forest(0); z = -7; r_ = ease(.3, 2.0, t); cr = t > 4.2; NORA.do((-1.7, 0, z), -PI / 2 + .75, 'sit', emo='W' if t < 3.4 else 'w', armL=(1.3, -.4), armR=(1.3, -.4), head=(-.2, 0, 0)); h = (NORA.hand('L') + NORA.hand('R')) / 2 + V((.15, .4, 0)); candle(h, .9, 170, .9)
    s = shades(1)[0]; s.go((2.3 - .3 * r_, 0, z + .3), PI / 2 - .75, 'kneel' if r_ > .35 else 'idle', eye=mix(1, .72, ease(2, 3, t)), tilt=mix(-.4, .5, ease(2.2, 3.2, t)), armL=(mix(.4, 1.25, r_), -.2), armR=(mix(.4, 1.25, r_), -.25), head=(mix(.1, .3, r_), 0, .05 * math.sin(t * 9) * cr), lean=-.1, tears=cr)
    for i, q in enumerate(shades(5)[1:]): q.go(((i - 1.5) * 3.6, 0, z + 9 + i % 2), 0, 'idle', eye=.9, tilt=.3 * ease(2.5, 3.5, t), head=(.2, 0, 0))
    lit((0, 2.6, z), kp=26, front=0, dist=6, k=(1, .75, .5), rp=220, r_=(.4, .55, 1)); shoot((mix(.2, 0, u), mix(3.0, 2.8, u), z - mix(12.2, 10.0, ease(0, 1, u))), (.15, 2.9, z), 47, None, 3.4)
@shot('3D', 'forest')
def _(t, u):
    forest(.05); z = -7; NORA.do((0, 0, z), .1, 'sit', emo='w' if t < 2.2 else 'n', mouth=None, armL=(.8, -.2), armR=(1.35, .25), head=(-.12, -.1 + .1 * math.sin(t * 1.4), .1)); h = NORA.hand('R') + V((0, .4, -.15)); candle(h, 1, 110, .9); lit((0, 2, z), kp=40, front=0, dist=5, k=(1, .75, .5), rp=200, r_=(.4, .55, 1)); [q.go(((i - 1) * 3.2 + .5, 0, z + 5.5), 0, 'kneel', eye=.8, tilt=.4, head=(.25, 0, 0)) for i, q in enumerate(shades(3))]; shoot((mix(.6, -.2, u), 2.5, z - mix(6.4, 5.2, u)), (0, 2.2, z), 44, None, 2.8)
@shot('3E', 'forest')
def _(t, u):
    forest(.05); z = -7; s = shades(1)[0]; h_ = ease(.8, 1.6, t); s.go((0, 0, z), .05, 'kneel', eye=.75, tilt=.5, tears=True, armR=(mix(.3, 1.5, h_), mix(.1, -.75, h_)), armL=(.4, .1), head=(.1, .1 * math.sin(t), .06)); CORE.at(UP.inverted() @ s.root.matrix_world @ T(0, .25, -.5)); PT[0].at((0, 4, z - 4), None, (1, .6, .25), 330, .5); lit((0, 4, z), kp=70, front=0, dist=6, k=(.7, .8, 1), rp=420, r_=(.4, .6, 1)); shoot((mix(-.8, .5, u), 3.9, z - mix(9.0, 7.4, u)), (0, 3.8, z), 46, None, 3.2)
CORE = Prop(lambda r_: [box((.7, .7, .1), 'plastic', (.004, .004, .008), .02, T(0, 0, -.07), r_)] + [box(s_, 'lit', (.55, .2, .05), .02, T(x, y, -.1), r_) for s_, x, y in (((.84, .09, .14), 0, .38), ((.84, .09, .14), 0, -.38), ((.09, .84, .14), .38, 0), ((.09, .84, .14), -.38, 0))])
@shot('4A', 'forest')
def _(t, u):
    forest(.12); z = -22 - t * 3.0; NORA.do((-1.4, 0, z), 0, 'walk', armR=(.55, .5), armL=(1.3, 0), rate=.9); s = shades(1)[0]; s.go((1.6, 0, z), 0, 'walk', armL=(.3, .5), rate=.55, eye=1); candle(NORA.hand('L') + V((0, .4, -.1)), 1, 120, .8); o_ = ease(.3, 3.5, t); tint(G['tdoor'], (.15, .85, .85), .3 + 1.2 * o_); PT[1].at((0, 5, -41), None, (.3, 1, .95), 900 + 4100 * o_, 2); KEYL.at((-9, 11, z + 9), (0, 3, z), (.45, .6, 1), 1500, 5); shoot((mix(-3, .6, u), mix(2.6, 4.0, u), z + mix(9.5, 12.5, u)), (0, mix(4.4, 8.5, u), z - 12), 58, 11, 6)
def oldtown(t, n=5, m=5, cheer=0.0, heart=1.0, soft=1.0, dance=1.0):
    P = crowd2(n); S = shades(m); K_ = n + m
    for i in range(K_):
        a = i * 2 * PI / K_ + t * .35 * dance; x, z = math.sin(a) * 6.4, -13 + math.cos(a) * 5.2; y = abs(math.sin(t * 5 + i)) * .35 * dance; w = math.atan2(math.sin(a), math.cos(a))
        if i % 2: S[i // 2].go((x, y, z), w, 'idle', scale=.95, eye=.9, smile=1, heart=heart, soft=soft, armL=(.8, .9), armR=(.8, .9))
        else: P[i // 2].do((x, y, z), w, 'idle', scale=.82, emo='j', armL=(.8, .8), armR=(.8, .8))
@shot('4B', 'under')
def _(t, u): under(); oldtown(t); LIT.set(lambda i: (V((mix(-16, 16, hash_(i)), 2 + 14 * hash_(i, 1) + math.sin(t + i), mix(-34, 2, hash_(i, 2)))), .22, i + t) if i < 90 else None); [tint(o, COLS[i % 6]) for i, o in enumerate(LIT.o)]; PT[1].at((0, 5, -13), None, (1, .75, .45), 1500, 2); shoot((mix(-7, 3, u), mix(11, 5.6, u), mix(9, 5, u)), (0, mix(5, 4.2, u), -14), 60, 18, 8)
@shot('4C', 'under')
def _(t, u):
    under(); s = shades(1)[0]; k = ease(.8, 1.8, t); e = crowd2(3); s.go((1.5, 0, -8), .35, 'kneel', eye=.85, smile=1, heart=1 - .25 * k, soft=1, armL=(1.35, -.15), armR=(1.2, -.4), head=(.3, .3, 0)); GIRL_ = e[1]; GIRL_.do((-1.6, 0, -8.2), -.5, 'idle', scale=.62, emo='W' if 1.4 < t < 2.4 else 'j' if t >= 2.4 else 'n', armL=(1.3, -.4), armR=(1.3, -.4), head=(-.2, 0, 0)); a = s.chest(); b = (GIRL_.hand('L') + GIRL_.hand('R')) / 2 + V((0, .55, -.1)); p = a.lerp(b, k) + V((0, 1.2 * math.sin(PI * k), -.5 * math.sin(PI * k))); LIT.set(lambda i: (p, .5 * ease(.6, .9, t), t) if i == 0 else (p + V((math.sin(i * 2.4 + t * 3), math.cos(i * 1.7 + t * 3), math.sin(i + t * 2))) * .7, .09, i + t * 4) if i < 18 and t > .8 else (V((mix(-9, 9, hash_(i)), 1 + 10 * hash_(i, 1), mix(-24, -3, hash_(i, 2)))), .16, i + t) if 18 <= i < 80 else None); [tint(o, COLS[0] if i < 18 else COLS[i % 6], 1.3) for i, o in enumerate(LIT.o)]; PT[0].at(p + V((0, .2, -.7)), None, (1, .72, .3), 120, .3); lit((0, 3, -8), kp=60, front=0, dist=6, k=(1, .85, .7), rp=300, r_=(.4, .8, 1)); shoot((mix(-.5, .3, u), 3.2, mix(-18.6, -17.4, u)), (0, 3.4, -8), 50, None, 3.4)
@shot('4D', 'under')
def _(t, u):
    under(1 - .3 * u); S = shades(5); P = crowd2(6); c = V((0, 10, -20)); lose = [ease(.8 + .45 * i, 1.5 + .45 * i, t) for i in range(5)]
    for i, s in enumerate(S): x = (i - 2) * 4.2; s.go((x, 0, -12 - 1.4 * (i % 2)), PI if False else 0, 'idle' if lose[i] < .5 else 'kneel', eye=.9, tilt=.5 * lose[i], smile=1 - lose[i], heart=1 - lose[i], soft=1 - lose[i], armL=(mix(.4, 1.6, lose[i]), .2), armR=(mix(.4, 1.6, lose[i]), .2), head=(-.2, 0, 0))
    for i, p in enumerate(P): x = (i - 2.5) * 4.0; p.do((x, 0, -8.6), PI + .1 * i, 'idle', scale=.8, armL=(2.6, .2), armR=(2.6 + .2 * math.sin(t * 9 + i), .2), emo='a')
    LIT.set(lambda i: (S[i].chest().lerp(c, lose[i]), .56 * (lose[i] > .01), t) if i < 5 else (lambda q: (V((mix(-22, 22, hash_(i)), 1 + 3 * hash_(i, 1), mix(-34, -4, hash_(i, 2)))).lerp(c, ease(0, 1, q)) + V((math.sin(i + q * 9), 0, math.cos(i + q * 9))) * 2 * math.sin(PI * q), .42 * (q < .99), i + t * 3))(min(1, max(0, (t - .6 - 2.8 * hash_(i, 3)) / 1.3)))); [tint(o, COLS[i % 6]) for i, o in enumerate(LIT.o)]; g = .4 + 3.4 * ease(1.0, 5.0, t); ball(c, g, 1, t, 0, 1.2); PT[1].at(c + V((0, 0, g + 2)), None, (1, .75, .35), 5000 * u, 2); shoot((mix(2.5, -1.5, u), mix(4.4, 3.2, u), mix(3.5, 1.4, u)), (0, mix(4.6, 7.4, u), -15), 56, 16, 7)
@shot('4E', 'vil', 'stars')
def _(t, u):
    r_ = ease(2.0, 5.0, t); d = ease(3.4, 5.2, t); town(.02 + .85 * d); c = V((0, mix(9, 50, r_), mix(-26, -80, r_))); b = ease(.2, 1.9, t); ball(c, mix(6.5, 13, r_), 1, .3 + t * .25, b * (1 - .95 * d) + .05, .8 + .5 * d); PT[1].at(c + V((0, 0, 14)), None, (1, .72, .35), 9000 + 60000 * d, 5)
    for i, x in enumerate(crowd2(6)): x.do(((i - 2.5) * 3.2, 0, -6 + 2.2 * (i % 2)), .1 * (i - 3), 'idle' if t < 3.4 else 'cheer', scale=.85, armL=(2.5, .2) if t < 3.4 else None, armR=(2.5, .2) if t < 3.4 else None, head=(-.35, 0, 0))
    s_ = shk(t, sum(hit(t, q, .2, 6) for q in (.4, .9, 1.4, 1.9))); shoot(V((mix(-1.5, .6, u), 2.6, mix(9, 7, u))) + s_, V((0, mix(8, 23, r_), -40)) + s_, 62, 50, 9)
@shot('4F', 'under')
def _(t, u):
    under(.8); NORA.do((0, 0, -8), 0, 'idle', emo='w' if t < 1.6 else 'W', armL=(.7, -.15), armR=(1.35, .22), head=(-.25 * (1 - ease(1.4, 2, t)), .06 * math.sin(t * 2), 0), tears=t > 2.6); h = NORA.hand('R') + V((0, .4, -.15)); candle(h, .8, 100, .8); LIT.set(lambda i: (V((mix(-8, 8, hash_(i)), .5 + 9 * hash_(i, 1) + .4 * math.sin(t + i), mix(-6, 8, hash_(i, 2)))), .14, i + t) if i < 50 else None); [tint(o, (.4, .6, .9), .5) for o in LIT.o]; lit((0, 2.6, -8), kp=46, front=0, dist=5, k=(1, .8, .6), rp=260, r_=(.4, .8, 1)); shoot((0, mix(2.9, 3.0, u), mix(-15.2, -12.6, ease(0, 1, u))), (0, 2.85, -8), 42, None, 2.6)
@shot('5A', 'vil', 'stars')
def _(t, u):
    town(.04); c = V((4, 44, -78)); k = .16 + .12 * math.sin(t * 9) * (math.sin(t * 3.1) > 0); ball(c, 13, max(0, k), .3 + t * .05, 1); s = shades(1)[0]; s.go((1.9, 0, -4.4), -.15, 'idle', eye=.8, tilt=.45, armR=(2.2, .15), armL=(.3, .1), head=(-.35, 0, 0)); NORA.do((-1.25, 0, -2.4), .1, 'idle', armR=(.4, .2), armL=(1.3, 0), head=(-.4, 0, 0)); candle(NORA.hand('L') + V((0, .4, -.1)), .8, 90, .8); LIT.set(lambda i: (lambda q: (c + V((mix(-7, 7, hash_(i)), -10 - q * 38, 10 + 10 * q)), 1.1 * (1 - q), i + t * 3))((t * .35 + hash_(i, 1)) % 1) if i < 26 else None); [tint(o, (.55, .6, .8), .6) for o in LIT.o[:26]]; KEYL.at((-8, 8, 7), (0, 3, -2), (.5, .6, 1), 1300, 4); shoot((mix(-.5, .3, u), mix(2.4, 2.8, u), mix(8.8, 7.6, u)), (.2, mix(9.5, 10.5, u), -14), 60, 10, 6)
@shot('5B', 'forest')
def _(t, u):
    forest(.05); L = TL['5B']['lines'][0]; NORA.do((0, 0, -6), 0, 'idle', emo='w' if t < .9 else 'a', armL=(.7, -.15), armR=(1.35, .22), head=(mix(.15, -.1, ease(.6, 1.2, t)), 0, 0)); h = NORA.hand('R') + V((0, .4, -.15)); candle(h, .9, 110, .8)
    for i, s in enumerate(shades(5)): s.go(((i - 2) * 2.9, 0, -.5 + 1.2 * (i % 2)), 0, 'idle', eye=.95, tilt=.3 * (1 - ease(1.5, 2.5, t)), head=(.15, 0, .1 * math.sin(t + i)))
    lit((0, 2.6, -6), kp=50, front=0, dist=5, k=(1, .8, .6), rp=260, r_=(.4, .55, 1)); shoot((mix(-.7, .2, u), mix(2.2, 2.6, u), mix(-13.4, -11.6, u)), (0, 3.2, -6), 45, None, 3)
STEP = Prop(lambda r_: []); STP = Auto(); rb.ROOT = SETS['cast']; STP.b = [box((4.6 - .02 * k, 1.1, 2.3), 'hollow', (.07, .065, .13), .2) for k in range(30)]; STP.e = [box((.42, .42, .1), 'eyew', (1, 1, 1), .06) for _ in range(60)]; STP.objs = lambda: STP.b + STP.e
def stairs(n, base, dz=-2.3, dy=1.35, eye=1.0, back=True, off_=lambda k: 0.0):
    t = NOW['t']; STP.used = True
    for k in range(30):
        g = min(1, max(0, n - k)); p = V(base) + V((off_(k), k * dy - 5 * (1 - g) ** 2 + .06 * math.sin(t * 2 + k), k * dz)); z = max(.001, g); STP.b[k].matrix_world = UP @ TV(p) @ Matrix.Diagonal((z, z, z, 1)); bl = .12 if (t + k * .77) % 3.1 > 2.98 else 1
        for q in (0, 1): STP.e[k * 2 + q].matrix_world = UP @ TV(p + V(((q - .5) * 1.5, .05, 1.2))) @ Matrix.Diagonal((z, max(.001, z * bl * eye), z, 1))
@shot('5C', 'forest')
def _(t, u):
    forest(.05, 2.2); tint(G['tdoor'], (.1, .08, .1), .3); SC.view_settings.exposure = .85; ap = ease(1.0, 2.2, t) * (1 - ease(3.4, 4.4, t)); stairs(9 * (1 - ap), (0, .2, -12)); st = 1.6 * ease(.6, 1.6, t); NORA.do((0, 0, -4 - st), 0, 'walk' if .6 < t < 1.6 else 'idle', armR=(1.4 + .1 * ap, 0), head=(-.1 + .3 * ease(3.2, 3.8, t), .3 * math.sin(t * 2.2) * ap, 0)); candle(NORA.hand('R') + V((0, .4, -.15)), 1, 170, .85); KEYL.at((-6, 9, 4), (0, 2, -6), (.45, .6, 1), 1700, 4); shoot((mix(2.4, 1.4, u), mix(3.0, 3.6, u), mix(5.4, 3.6, u)), (0, 4.2, -12), 54, 10, 6)
@shot('5D', 'forest')
def _(t, u):
    e = TL['5D']['lines'][0]['end']; bl = e - .55; on = 1 - ease(bl, bl + .16, t); forest(0, mix(.12, .5, on)); NORA.do((0, 0, -6), 0, 'idle', emo='W' if t < 1.6 else 'w' if t < bl - .9 else 'blink' if t < bl - .3 else 'n' if t < bl + .3 else 'sleep', mouth='o' if bl - .4 < t < bl + .25 else 'flat' if t < bl else 'flat', armL=(.95, -.42), armR=(.95, -.42), head=(.16 + .1 * ease(bl - .2, bl, t), 0, 0), still=True); h = (NORA.hand('L') + NORA.hand('R')) / 2 + V((0, .1, -.3)); candle(h, on * (1 - .5 * ease(bl - .25, bl, t)), 75, .7)
    WHT.set(lambda i: (h + V((.12 * math.sin(i + t * 3), .6 + .9 * ((t - bl) * .8 - i * .04), .1 * math.cos(i + t * 2))), .35 * max(0, 1 - (t - bl) / 1.6), i) if i < 14 and t > bl + i * .05 else None); [tint(o, (.4, .4, .5), .12) for o in WHT.o]; lit((0, 2.6, -6), kp=mix(9, 40, on), front=0, dist=5, k=mixc((.35, .5, 1), (1, .8, .6), on), rp=mix(60, 220, on), r_=(.35, .5, 1)); shoot((mix(.5, 0, u), 2.95, mix(-12.4, -10.6, ease(0, 1, u))), (0, 2.75, -6), 42, None, 2.6)
@shot('5E', 'forest', 'stars')
def _(t, u):
    g = ease(.9, 3.6, t); forest(g, .4 + .9 * g); NORA.do((0, 0, -6), .0, 'idle', emo='sleep' if t < .7 else 'W' if t < 2.4 else 'j' if t > 3.8 else 'n', still=True, armL=(.4 + .6 * g, .3 + .4 * g), armR=(.4 + .6 * g, .3 + .4 * g), head=(-.2 * g, .35 * math.sin(max(0, t - 1.2) * 1.6) * (t > 1.2), 0)); LIT.set(lambda i: (V((mix(-10, 10, hash_(i)) + math.sin(t * .8 + i), .8 + 10 * hash_(i, 1) + .5 * math.sin(t * 1.3 + i * 2), mix(-9, 12, hash_(i, 2)))), .15 * ease(hash_(i, 3), hash_(i, 3) + .4, g * 1.4), i + t) if i < 170 else None); [tint(o, ((.3, 1, .9), (.5, .6, 1), (.9, .6, 1), (1, .9, .5))[i % 4], 1.1) for i, o in enumerate(LIT.o)]
    for i, s in enumerate(shades(5)): s.go(((i - 2) * 3.0, 0, -.2 + 1.3 * (i % 2)), 0, 'idle', eye=.95 * ease(.7 + .15 * i, 1.1 + .15 * i, t), smile=ease(2.6, 3.4, t), soft=round(.6 * g, 2), armR=(2.5, .3 + .2 * math.sin(t * 7)) if i == 2 and t > 3 else None)
    lit((0, 2.6, -6), kp=60 * g + 6, front=0, dist=5, k=(.6, .8, 1), rp=260 * g + 40, r_=(.4, .9, 1)); shoot((mix(.2, -.5, u), mix(2.8, 3.6, g), mix(-10.8, -16.8, ease(.15, 1, u))), (0, mix(2.8, 5.0, g), -5), 48, None, mix(3, 7, g))
@shot('6A', 'vil', 'stars')
def _(t, u):
    town(.02); sky((.10, .10, .26), (.04, .05, .17), (.012, .016, .07)); SC.view_settings.exposure = .75; stairs(6 + 26 * ease(0, 2.6, t), (0, .2, -6), -2.3, 1.75, 1, True); k = 2.5 + t * 1.9; f = k - int(k); y = .2 + .55 + 1.75 * (int(k) + ease(.2, .8, f)); NORA.do((0, y, -6 - 2.3 * k), 0, 'walk', armL=(.4, .7), armR=(.4, .7), rate=1.2, head=(-.3, 0, 0)); c = V((0, 58, -78)); ball(c, 15, .05 + .04 * math.sin(t * 7), .3 + t * .05, 1); PT[1].at((0, y + 5, -2 - 2.3 * k), None, (.7, .8, 1), 900, 2); KEYL.at((-18, 34, 8), (0, 14, -24), (.5, .65, 1), 9000, 8); RIML.at((18, 60, -50), (0, 50, -80), (.7, .75, 1), 26000, 9); shoot((mix(6, 1.5, u), mix(6, 9, u), mix(12, 5, u)), (0, mix(14, 24, u), -34), 60, 26, 9)
def lights_in(t, op=0.0, out=0.0, warm=0.0):
    def f(i):
        a = i * 2.39996; h = (i + .5) / 240; r2 = 7 * math.sqrt(hash_(i)); p = V((math.sin(a) * r2 * .62, 1.2 + 10 * hash_(i, 1), -15 - 6.5 * hash_(i, 2))) + V((math.sin(t * 23 + i), math.cos(t * 27 + i * 2), 0)) * .05 * (1 - warm)
        if out > 0: q = max(0, out * .6 - 1.5 * hash_(i, 3)) * 1.1; p = p + V((math.sin(a) * 5 * q, 3 * q * hash_(i, 4), 26 * q))
        return p, .34 + .25 * hash_(i, 5), i + t * 2
    LIT.set(f); [tint(o, mixc((.42, .5, .72), COLS[i % 6], warm), mix(.35 + .15 * math.sin(t * 5 + i), 1.5, warm)) for i, o in enumerate(LIT.o)]
BARS = Auto(); rb.ROOT = SETS['cast']; BARS.o = [box((.45, 13, .45), 'iron', (.4, .36, .44), .08) for _ in range(5)]; BARS.objs = lambda: BARS.o
@shot('6B', 'cage')
def _(t, u): cage(.0); [o.__setattr__('hide_render', True) for o in G['lk']]; lights_in(t); z = mix(14, 1.5, ease(0, 4.4, t)); NORA.do((0, 0, z), 0, 'walk' if t < 4.0 else 'idle', rate=.8, armL=(.5, .4), armR=(.5, .4), head=(-.2, .2 * math.sin(t * 1.3), 0)); PT[1].at((0, 7, -12), None, (.5, .6, .95), 1400, 3); PT[0].at((0, 4, z + 3), None, (.6, .7, 1), 90, .8); shoot((mix(-2.0, .5, u), mix(2.6, 4.4, u), z + mix(7.4, 9.4, u)), (0, mix(4.6, 6.6, u), -12), 56, 14, 6)
@shot('6C', 'cage')
def _(t, u): cage(0); [o.__setattr__('hide_render', True) for o in G['lk']]; w = ease(1.2, 3.4, t); lights_in(t, warm=.45 * w); NORA.do((-1, 0, -6.2), 0, 'idle', emo='w', tears=t > 1.2, armR=(mix(.3, 1.55, ease(.4, 1.3, t)), -.1), armL=(.3, .1), head=(-.1, .1 * math.sin(t * 1.5), .06)); p = NORA.hand('R') + V((0, .75, -.25)) + V((0, .12 * math.sin(t * 3), 0)); STARL.used = True; STARL.o[0].matrix_world = UP @ TV(p) @ R(0, t) @ Matrix.Diagonal((.4,) * 3 + (1,)); tint(STARL.o[0], WARM, .4 + 1.2 * w); PT[0].at(p + V((0, .3, .8)), None, (1, .72, .35), 60 + 160 * w, .3); KEYL.at((3.5, 5, -11.5), (0, 2.6, -6.2), (.75, .82, 1), 260, 2.5); shoot((mix(-1.15, -.9, u), 3.0, mix(-12.9, -12.1, u)), (-1, 2.75, -6.2), 45, None, 3)
STARL = Auto(); rb.ROOT = SETS['cast']; STARL.o = [box((1, 1, 1), 'lit', WARM, .16)]; STARL.objs = lambda: STARL.o
@shot('6D', 'cage')
def _(t, u): L = TL['6D']['lines'][0]; a = L['at'] + .35; o_ = ease(a, a + .7, t); cage(o_); w = ease(a - .3, a + .5, t); lights_in(t, 0, max(0, t - a - .1), w); NORA.do((0, 0, mix(-6.4, -5.2, o_)), 0, 'idle', armL=(mix(1.5, 1.7, o_), mix(-.05, 1.0, o_)), armR=(mix(1.5, 1.7, o_), mix(-.05, 1.0, o_)), lean=mix(-.12, .12, o_), head=(-.2 * o_, 0, 0)); PT[1].at((0, 7, -12), None, (1, .82, .55), 1000 + 12000 * w, 3); s_ = shk(t, hit(t, a, .4, 3) + .05 * w); shoot(V((mix(1.6, 0, u), mix(3.0, 3.8, u), mix(4.6, 8.4, ease(0, 1, u)))) + s_, V((0, mix(5, 6.4, u), -10)) + s_, 56, 13, 6)
@shot('7A', 'vil', 'stars')
def _(t, u):
    g = ease(1.6, 4.2, t); town(.05); sky(mixc((.06, .05, .13), (.16, .13, .34), g), mixc((.02, .02, .07), (.06, .07, .22), g), (.012, .016, .07)); SC.view_settings.exposure = .7; S = shades(6)
    for i, s in enumerate(S): a = 1.5 + .36 * i; hz = pop(a, t, .4); x = 0 if i == 0 else (-1) ** i * (3.2 + 1.7 * ((i - 1) // 2)); z = -1 if i == 0 else 3 + 2.2 * ((i - 1) // 2); s.go((x, .3 * abs(math.sin(t * 6 + i)) * (t > a + 1), z), .05 * i, 'idle', eye=.85, tilt=.4 * (1 - ease(a, a + .5, t)), smile=ease(a + .4, a + .9, t), heart=hz, soft=round(ease(a, a + .8, t), 2), armL=(mix(1.2, .4, ease(a, a + .6, t)), -.2), armR=(1.4 if t < a + .8 else 2.6, -.3 if t < a + .8 else .3 + .2 * math.sin(t * 8)), head=(-.4 * (1 - ease(a - .1, a + .3, t)), 0, 0))
    def fall(i):
        if i < 6: a = 1.5 + .36 * i; q = min(1, max(0, (t - a + 1.4) / 1.4)); return (S[i].chest() + V((0, 26 * (1 - q), 6 * (1 - q))), .6 * (q < 1), t * 3) if q > 0 else None
        q = (t * .22 + hash_(i)) % 1; return V((mix(-26, 26, hash_(i, 1)), 46 * (1 - q), mix(2, 50, hash_(i, 2)))), .42 + .3 * hash_(i, 3), i + t * 3
    LIT.set(fall); [tint(o, COLS[i % 6], 1.4) for i, o in enumerate(LIT.o)]; PT[0].at((0, 4.6, -3.4), None, (1, .75, .4), 260 * ease(1.5, 2, t), .5); lit((0, 4, 0), kp=110, front=0, dist=8, k=(.65, .72, 1), rp=420, r_=(.6, .6, 1)); b = ease(3.0, NOW['d'], t); shoot((mix(-.9, .4, u), mix(4.0, 3.4, b), mix(-9.4, -14, b)), (0, mix(4.8, 7.2, b), 2), mix(48, 56, b), mix(9, 14, b), 6)
@shot('7B', 'vil', 'stars')
def _(t, u):
    town(.06); sky((.20, .15, .38), (.08, .08, .26), (.015, .02, .09)); SC.view_settings.exposure = .8; S = shades(5); P = crowd2(4); row = [S[1], P[0], S[2], P[1], S[3], P[2], S[4], P[3]]
    for i, q in enumerate(row):
        x = (i - 3.5) * 2.6; sw = .12 * math.sin(t * 2.2); y = .22 * abs(math.sin(t * 2.2 + .5 * i))
        q.go((x, y, 3), 0, 'idle', scale=.95, eye=.9, smile=1, heart=1, soft=1, armL=(.2, .75), armR=(.2, .75), roll=sw) if isinstance(q, Shade) else q.do((x, y, 3), 0, 'idle', scale=.8, emo='j', armL=(.2, .85), armR=(.2, .85), roll=sw)
    GRAN.do((-2.2, 0, -.6), -.4, 'idle', emo='j', scale=.8, armR=(1.4, -.2), armL=(1.0, -.2)); NORA.do((.3, .3 * abs(math.sin(t * 5)), -1.2), .1 * math.sin(t * 2), 'idle', emo='j', mouth='grin', armL=(2.6, .5), armR=(2.6, .5), head=(-.15, 0, .08 * math.sin(t * 3))); S[0].go((3.5, 0, .4), .35, 'idle', scale=1.05, eye=.9, smile=1, heart=1, soft=1, head=(.15, .2, 0), armL=(.2, .15), armR=(.2, .15)); LIT.set(lambda i: (V((mix(-34, 34, hash_(i)), 10 + 44 * hash_(i, 1) + .5 * math.sin(t + i), mix(10, 64, hash_(i, 2)))), .4 + .5 * hash_(i, 3), i + t * .5)); [tint(o, COLS[i % 6], 1.2 + .5 * math.sin(t * 3 + i)) for i, o in enumerate(LIT.o)]
    lit((0, 3, 0), kp=170, front=0, dist=8, k=(.9, .82, .9), rp=420, r_=(.6, .7, 1)); b = ease(1.5, NOW['d'], t); shoot((mix(-.6, .4, u), mix(3.0, 2.8, b), mix(-10, -15.5, b)), (0, mix(4.2, 9.4, b), 2), mix(48, 60, b), mix(9.5, 15, b), 7)
@shot('7C', 'room')
def _(t, u):
    L = TL['7C']['lines']; d = ease(L[1]['end'] - .1, L[1]['end'] + .8, t); room(mix(1.3, 1.0, d)); tk = L[0]['at'] < t < L[0]['end']; s = shades(1)[0]; s.go((3.9, 0, 1.6), .75, 'kneel', scale=.92, eye=.8, smile=(.7 + .3 * abs(math.sin(t * 13))) if tk else 1, heart=mix(1, .28, d), hc=mixc(WARM, (.6, .4, .2), d), soft=1, head=(.15, .35, .1), armL=(.7, -.2), armR=(.5, 0)); NORA.do((0, 0, 0), M=T(0, 3.05, 4.9) @ R(0, PI, 0) @ R(PI / 2 - .62) @ T(0, .25, 0) if False else T(0, 3.3, 5.1) @ R(.62), emo='n' if t < L[1]['end'] else 'sleep' if t > L[1]['end'] + 1.0 else 'j', armL=(.5, -.15), armR=(.5, -.15), legL=(.95, .05), legR=(.95, .05), head=(.25, .45 * (1 - d), 0)); G['blk'].matrix_world = UP @ T(0, 2.45, 1.2); PT[0].at((3.2, 3.6, 1.0), None, (1, .7, .35), 120 * (1 - d) + 5, .5); LIT.set(lambda i: (V((mix(-7.4, -4.2, hash_(i)), mix(4.6, 9.4, hash_(i, 1)), 7.6)), .10 + .1 * hash_(i, 2), i) if i < 26 else None); [tint(o, COLS[i % 6], 1.3) for i, o in enumerate(LIT.o[:26])]; lit((0, 4, 4), kp=24, front=0, dist=6, k=(.6, .72, 1), rp=120, r_=(.5, .6, 1)); shoot((mix(1.0, 1.7, u), mix(5.4, 5.8, u), mix(-10.2, -11.4, u)), (1.75, 4.2, 4), 50, None, 4)
@build('card4')
def _():
    X = 900; box((60, 90, 1), 'wall', (.05, .04, .12), 0, T(X, 0, -8)); box((17.5, 13.6, .6), 'plastic', (.11, .09, .24), .7, T(X, 1.6, -.8)); box((17.9, 14, .4), 'plastic', (1, .74, .2), .7, T(X, 1.6, -1.1)); [text(s_, z, 'card', c, T(X, y, 0), depth=.06) for s_, z, c, y in (('Do you sleep', 2.35, (1, 1, 1), 5.4), ('with the light', 2.35, (1, 1, 1), 2.4), ('ON or OFF?', 2.7, (1, .8, .25), -1.4))]; box((16, 3.1, .6), 'plastic', (1, .74, .2), .6, T(X, -8.6, -.8)); text('Tell us in the comments', 1.32, 'card', (.05, .045, .11), T(X, -8.6, -.35), depth=.05); light('AREA', (1, .93, .85), 4500, aim((X + 16, 4, 22), (X, -3, 0)), 14)
@shot('8A', 'card4')
def _(t, u): sky((.03, .03, .06), (.03, .03, .07), (.02, .02, .06)); SC.view_settings.exposure = .2; candle((900, 10.8, .4), 1, 60, 3.2); PT[0].at((900, 14.5, 3), None, (1, .6, .25), 300, .5); shoot((900, 0, 36), (900, 0, 0), 52, 36, 11)

ids = arg('--shots', '').split(','); at = arg('--at', ''); film(ids if ids != ['all'] else list(TL), (lambda N: [min(N - 1, int(N * float(x))) for x in at.split('/')]) if at else None)

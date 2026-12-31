"""I Wished For His Life (rich boy / poor boy body swap). blender -b --factory-startup -P swap.py -- --shots 1A --out f [--at 0/0.5/0.9]
Uses the toolkit of ../roblox-dream (rb.py, cast.py). Camera at -Z looking +Z, so +x is screen LEFT; yaw 0 faces the camera.
The glowing cube on each chest is the SOUL: Milo = yellow, Zane = blue. During the swap the cubes trade bodies."""
import os, sys; HZ = os.path.dirname(os.path.abspath(__file__)); D_ = os.path.join(os.path.dirname(HZ), 'roblox-dream'); sys.path.insert(0, D_)
import rb, cast
from cast import *
TL.clear(); TL.update({s['id']: s for s in json.load(open(os.path.join(HZ, 'timeline.json')))}); SHOT.clear(); cast.OUT = os.path.join(HZ, arg('--out', 'frames'))
GOLD, WHITE, SKYB, PINK, VIO, MINT, RED, ORA = (1, .8, .2), (1, 1, 1), (.45, .75, 1), (1, .45, .7), (.62, .42, 1), (.35, .95, .65), (1, .25, .2), (1, .55, .2)
SOUL_M, SOUL_Z = (1, .85, .2), (.25, .7, 1)
MAT['goldm'] = plastic('goldm', .22, .6, metal=1.0); MAT['marble'] = plastic('marble', .12, .9); MAT['water'] = plastic('water', .04, 1.0); MAT['flame'] = glow('flame', 9.0)
MAT['gold'] = glow('gold_', 2.6); MAT['bal'] = plastic('bal', .2, .9); MAT['scr'] = glow('scr', 1.4)
HX = 400.0          # the tiny house is built far away, so mansion and house can share one shot (1G)
def lerp(a, b, u): return V(a).lerp(V(b), u)
def cam(p0, p1, q0, q1=None, u=None, fov=48, fs=4.0, shake=0.0, roll=0.0):
    u = NOW['t'] / NOW['d'] if u is None else u; a = .75 * u + .25 * smooth(0, 1, u); s = shk(NOW['t'], shake) if shake else V((0, 0, 0))
    q = lerp(q0, q1 or q0, a); p = lerp(p0, p1, a) + s; shoot(p, q + s, fov, (q - p).length, fs, roll)
def TM(p, yaw=0.0, k=1.0, rz=0.0, rx=0.0): return T(*p) @ R(0, yaw, 0) @ R(rx, 0, rz) @ Matrix.Diagonal((k, k, k, 1))
class Prop(Auto):
    def __init__(s, fn): Auto.__init__(s); rb.ROOT = SETS['cast']; s.r = empty(); s.k = fn(s.r)
    def objs(s): return [o for o in s.k if o is not None]
    def at(s, m): s.used = True; s.r.matrix_world = UP @ m; return s
def H_(p): return V(p) + V((HX, 0, 0))       # a point in the tiny house
# ------------------------------------------------ people
def nochest(a): return a
def zane_dress(s):
    hc, nv = (.96, .8, .36), (.12, .15, .34)
    s.add('Hair', (1.42, .5, 1.42), (0, .32, 0), 'hair', hc, bevel=.12); s.add('Hair', (.9, .35, .5), (.25, .4, -.55), 'hair', hc, (0, 0, -.25), .1); [s.add('Hair', (.2, .6, .9), (q * .64, -.2, .1), 'hair', hc) for q in (-1, 1)]
    for q in (-1, 1): s.add('Torso', (.72, 2.02, 1.04), (q * .66, 0, 0), 'cloth', nv, bevel=.06); s.add('Torso', (.24, .9, .06), (q * .3, .45, -.53), 'cloth', nv, (0, 0, q * .35), .03)
    s.add('Torso', (.14, .16, .06), (.66, .55, -.56), 'goldm', GOLD, bevel=.03)
    for n in ('ArmL', 'ArmR'): s.add(n, (1.05, 1.7, 1.05), (0, -.4, 0), 'cloth', nv, bevel=.07); s.add(n, (1.07, .16, 1.07), (0, -1.22, 0), 'cloth', (.97, .97, 1), bevel=.04)
    for n in ('ShoeL', 'ShoeR'): s.add(n, (1.06, .3, 1.12), (0, .02, -.04), 'car', (.06, .05, .06), bevel=.08)
def milo_dress(s):
    hc = (.08, .06, .07)
    s.add('Hair', (1.42, .45, 1.42), (0, .3, 0), 'hair', hc, bevel=.1)
    for i, (x, z, r) in enumerate(((-.45, -.5, .3), (0, -.55, -.2), (.45, -.5, .35), (-.2, -.3, .5), (.3, -.25, -.45))): s.add('Hair', (.42, .36, .42), (x, .55, z + .3), 'hair', hc, (0, 0, r), .1)
    [s.add('Hair', (.22, .7, .9), (q * .64, -.25, .1), 'hair', hc) for q in (-1, 1)]
    s.add('Torso', (.5, .45, .06), (-.55, -.45, -.52), 'cloth', (.3, .55, .8), (0, 0, .2), .02); s.add('Torso', (.42, .36, .06), (.6, .55, -.52), 'cloth', (.4, .75, .4), (0, 0, -.15), .02)
    for n in ('LegL', 'LegR'): s.add(n, (1.06, .9, 1.06), (0, -.45, 0), 'cloth', (.5, .38, .26), bevel=.06)
    s.part['LegL'].color = s.part['LegR'].color = (*lin(s.col['skin']), 1)
    for n in ('ShoeL', 'ShoeR'): s.part[n].color = (*lin((.35, .3, .3)), 1); s.add(n, (1.06, .12, 1.1), (0, -.15, 0), 'plastic', (.2, .5, .9), bevel=.03)
def mum_dress(s):
    hc = (.07, .05, .06); s.add('Hair', (1.4, .5, 1.4), (0, .3, .02), 'hair', hc, bevel=.14); s.add('Hair', (.8, .8, .8), (0, .3, .85), 'hair', hc, bevel=.35)
    [s.add('Hair', (.24, .9, .9), (q * .64, -.35, .1), 'hair', hc) for q in (-1, 1)]
    s.add('Torso', (2.3, .5, 1.25), (0, .8, 0), 'cloth', (.98, .72, .2), (0, 0, .5), .1); s.add('Torso', (.6, 2.3, .1), (.55, -.2, -.55), 'cloth', (.98, .72, .2), (0, 0, -.5), .05)
    for n in ('LegL', 'LegR'): s.add(n, (1.2, 2.0, 1.2), (0, -.95, 0), 'cloth', (.75, .2, .45), bevel=.08)
def dad_dress(s):
    hc = (.45, .3, .16); s.add('Hair', (1.38, .4, 1.38), (0, .28, 0), 'hair', hc, bevel=.08); [s.add('Hair', (.2, .5, .9), (q * .64, -.15, .1), 'hair', hc) for q in (-1, 1)]
    dk = (.14, .15, .19)
    for q in (-1, 1): s.add('Torso', (.74, 2.02, 1.04), (q * .64, 0, 0), 'cloth', dk, bevel=.06)
    s.add('Torso', (.28, 1.3, .06), (0, .15, -.54), 'cloth', (.75, .12, .15), bevel=.03)
    for n in ('ArmL', 'ArmR'): s.add(n, (1.05, 1.75, 1.05), (0, -.38, 0), 'cloth', dk, bevel=.07)
def butler_dress(s):
    hc = (.93, .93, .95); s.add('Hair', (1.36, .32, 1.36), (0, .26, .05), 'hair', hc, bevel=.08); [s.add('Hair', (.2, .6, .9), (q * .64, -.2, .1), 'hair', hc) for q in (-1, 1)]
    s.add('Head', (.95, .12, .1), (0, -.1, -.66), 'plastic', (.3, .25, .28), bevel=.03)
    for q in (-1, 1): s.add('Torso', (.74, 2.02, 1.04), (q * .64, 0, 0), 'cloth', (.05, .05, .07), bevel=.06)
    s.add('Torso', (.5, .22, .08), (0, .82, -.55), 'plastic', (.05, .05, .07), bevel=.04)
    for n in ('ArmL', 'ArmR'): s.add(n, (1.05, 1.75, 1.05), (0, -.38, 0), 'cloth', (.05, .05, .07), bevel=.07); s.add(n, (1.08, .35, 1.08), (0, -1.2, 0), 'cloth', (.97, .97, 1), bevel=.05)
MSKIN, ZSKIN = (.66, .45, .3), (.97, .8, .66)
ZANE = Actor('brock', 'ZANE', .8, ZSKIN, (.97, .97, 1), (.12, .15, .34), (.96, .8, .36), SOUL_Z, (.06, .05, .06), 'cloth', zane_dress)
MILO = Actor('kael', 'MILO', .8, MSKIN, (1, .55, .22), (.5, .38, .26), (.08, .06, .07), SOUL_M, (.35, .3, .3), 'cloth', milo_dress)
MUM = Actor('girl', 'MUM', .98, (.7, .47, .31), (.25, .62, .62), (.75, .2, .45), (.07, .05, .06), None, (.4, .26, .18), 'cloth', mum_dress)
DAD = Actor('father', 'DAD', 1.0, ZSKIN, (.97, .97, 1), (.14, .15, .19), (.45, .3, .16), None, (.06, .05, .06), 'cloth', dad_dress)
BUTLER = Actor('wren', 'BUTLER', .96, (.95, .79, .68), (.97, .97, 1), (.05, .05, .07), (.93, .93, .95), None, (.05, .05, .06), 'cloth', butler_dress)
for a in (MUM, DAD, BUTLER): a.part['Dream'].matrix_basis = Matrix.Diagonal((.001, .001, .001, 1))
for a in (ZANE, MILO): a.part['Dream'].matrix_basis = T(0, .3, -.52) @ Matrix.Diagonal((.85, .85, 1, 1))
BRO = [Actor('extra', None, .52, (.62, .42, .28), c, (.3, .28, .3), (.08, .06, .07), None, (.4, .3, .3), dress=extra_dress(20 + k)) for k, c in enumerate(((.3, .6, 1), (.95, .3, .3), (.4, .8, .4)))]
for a in BRO: a.part['Dream'].matrix_basis = Matrix.Diagonal((.001, .001, .001, 1))
SWAPPED = [False]
def souls(sw):
    ZANE.cube(1, SOUL_M if sw else SOUL_Z); MILO.cube(1, SOUL_Z if sw else SOUL_M)
def lightface(p, k=1.0, rim=SKYB, front=0.0): lit(V(p), k=(1, .94, .86), kp=34 * k, r_=rim, rp=80 * k, front=front, dist=5)
def zane(at, yaw=0.0, kind='idle', emo='n', lt=True, **k):
    ZANE.do(V(at), yaw, kind, emo=emo, **k); return ZANE
def milo(at, yaw=0.0, kind='idle', emo='n', **k):
    MILO.do(V(at), yaw, kind, emo=emo, **k); return MILO
def kids(spots, kind='idle', emo='j', **k):
    E = extras(len(spots))
    for i, (a, (x, z, yaw)) in enumerate(zip(E, spots)): a.do((x, 0, z), yaw, kind, t=NOW['t'] + i * .37, emo=emo, scale=.62 + .06 * hash_(i), **k)
    return E
# ------------------------------------------------ props
def balloon_build(r_):
    q = random.Random(4); k = []; cols = (RED, (1, .8, .15), (.3, .6, 1), PINK, MINT, VIO, ORA)
    for i in range(14):
        a = i * 2.4; rr = .5 + .8 * q.random(); p = (math.sin(a) * rr, 3.6 + q.uniform(0, 1.8), math.cos(a) * rr * .6)
        k.append(box((.75, .9, .75), 'bal', cols[i % len(cols)], .36, T(*p), r_, 3)); k.append(box((.03, p[1], .03), 'plastic', (.95, .95, .95), 0, T(p[0] * .5, p[1] / 2, p[2] * .5) @ R(0, 0, -math.atan2(p[0] * .5, p[1])), r_))
    return k
BALLOONS = [Prop(balloon_build) for _ in range(2)]
def cart_build(r_):
    k = [box((3.2, 1.6, 1.8), 'wall', (.95, .55, .25), .12, T(0, 1.6, 0), r_), box((3.4, .2, 2.0), 'wall', (.5, .3, .18), .05, T(0, 2.5, 0), r_)]
    for q in (-1, 1): k.append(box((.25, .9, .9), 'plastic', (.15, .15, .18), .3, T(q * 1.4, .45, -.7), r_)); k.append(box((.1, 3.6, .1), 'metal', (.6, .6, .65), .02, T(q * 1.5, 3.4, .7), r_))
    k.append(box((3.6, .25, 2.3), 'cloth', (1, .35, .35), .1, T(0, 5.2, .3), r_)); [k.append(box((.6, .5, 2.4), 'cloth', (1, .95, .9), .05, T(-1.5 + i * 1.2, 5.0, .3), r_)) for i in range(3)]
    return k
CART = Prop(cart_build)
SIGN = Prop(lambda r_: [box((3.6, 1.1, .12), 'wall', (.15, .3, .7), .05, T(0, 0, 0), r_), text('WISH BALLOONS', .46, 'sign', (1, .9, .3), T(0, -.02, -.1) @ R(0, PI, 0), depth=.04)])
SIGN.k[1].parent = SIGN.r; SIGN.k[1].matrix_parent_inverse = Matrix(); SIGN.k[1].matrix_basis = T(0, -.02, -.1) @ R(0, PI, 0)
def car_build(r_):
    g = (1, .78, .25); k = [box((3.4, 1.3, 7.2), 'car', g, .45, T(0, 1.2, 0), r_), box((3.0, 1.1, 3.6), 'car', g, .4, T(0, 2.3, .4), r_), box((3.06, .8, 3.2), 'glass', (.2, .3, .4), .3, T(0, 2.35, .4), r_)]
    for x in (-1.6, 1.6):
        for z in (-2.3, 2.3): k.append(box((.5, 1.2, 1.2), 'plastic', (.08, .08, .1), .45, T(x, .6, z), r_))
    k += [box((.6, .35, .1), 'lamp', (1, 1, .85), .1, T(q * 1.1, 1.4, -3.62), r_) for q in (-1, 1)]
    return k
CAR = Prop(car_build)
def bus_build(r_):
    k = [box((5, 5, 14), 'car', (1, .75, .15), .4, T(0, 3.1, 0), r_), box((4.6, 1.8, .1), 'glass', (.25, .4, .5), .1, T(0, 4.3, -7.02), r_), box((1.6, 3.2, .12), 'glass', (.25, .4, .5), .1, T(-1.5, 2.6, -7.0), r_)]
    k += [box((.7, 1.6, 1.6), 'plastic', (.08, .08, .1), .5, T(x, .8, z), r_) for x in (-2.5, 2.5) for z in (-4.6, 4.6)] + [box((5.05, .5, 14.05), 'car', (.85, .2, .15), .1, T(0, 1.6, 0), r_)]
    return k
BUS = Prop(bus_build)
def cake_build(big):
    def f(r_):
        if big: return [box((3.2, 1.0, 3.2), 'plastic', (1, .92, .95), .2, T(0, .5, 0), r_), box((2.5, .9, 2.5), 'plastic', (1, .55, .75), .2, T(0, 1.45, 0), r_), box((1.8, .8, 1.8), 'plastic', (1, .92, .95), .2, T(0, 2.3, 0), r_), box((1.2, .7, 1.2), 'goldm', GOLD, .15, T(0, 3.0, 0), r_)] + [box((.1, .5, .1), 'plastic', c, .02, T(math.sin(i) * .45, 3.55, math.cos(i) * .45), r_) for i, c in enumerate((PINK, SKYB, MINT, GOLD, VIO))]
        return [box((.9, .45, .9), 'plastic', (.95, .75, .5), .12, T(0, .22, 0), r_), box((.92, .1, .92), 'plastic', (1, .95, .95), .05, T(0, .47, 0), r_), box((.08, .4, .08), 'plastic', (.3, .6, 1), .02, T(0, .7, 0), r_)]
    return f
BIGCAKE, SMALLCAKE = Prop(cake_build(True)), Prop(cake_build(False))
FLAMES = [Prop(lambda r_: [box((.14, .24, .14), 'flame', (1, .7, .25), .06, T(0, 0, 0), r_)]) for _ in range(6)]
def flames(spots, k=1.0):
    t = NOW['t']
    for i, f in enumerate(FLAMES):
        if i < len(spots) and k > .02: f.at(TM(spots[i], 0, k * (1 + .15 * math.sin(t * 23 + i))))
def phone_build(r_): return [box((.7, 1.3, .08), 'metal', (.1, .1, .12), .08, T(0, 0, 0), r_), box((.6, 1.15, .02), 'scr', (.55, .75, 1), .02, T(0, 0, -.045), r_)]
PHONE = Prop(phone_build)
MSG = Prop(lambda r_: [])
def tablet_build(r_):
    k = [box((2.6, 1.9, .15), 'metal', (.1, .1, .12), .1, T(0, 0, 0), r_), box((2.4, 1.7, .04), 'scr', (.3, .55, .9), .02, T(0, 0, -.06), r_)]
    hd = box((.9, .9, .9), 'skin', ZSKIN, .14, T(0, -.05, -.4), r_); k.append(hd); k.append(box((.95, .28, .95), 'hair', (.45, .3, .16), .08, T(0, .48, -.4), r_))
    k.append(box((1.5, .5, .4), 'cloth', (.14, .15, .19), .1, T(0, -.72, -.3), r_))
    for img in ('x_father_n_c', 'x_father_m_m2', 'x_father_m_smile'):
        o = face(hd, .9, img); k.append(o)
    return k
TABLET = Prop(tablet_build)
def tablet_talk(on):
    a, b = TABLET.k[-2], TABLET.k[-1]; a.hide_render = not on; b.hide_render = on
def forks_build(r_): return [box((.08, .02, .9), 'goldm', (.92, .9, .85), .01, T(-1.6 - i * .2, 0, 0), r_) for i in range(6)] + [box((.08, .02, .9), 'goldm', (.92, .9, .85), .01, T(1.6 + i * .2, 0, 0), r_) for i in range(5)] + [box((2.4, .08, 2.4), 'plastic', (1, 1, 1), .5, T(0, .02, 0), r_, 3), box((1.4, .3, 1.0), 'plastic', (.9, .55, .3), .2, T(0, .2, 0), r_)]
FORKS = Prop(forks_build)
PIZZA = Prop(lambda r_: [box((1.6, .16, 1.6), 'plastic', (.95, .7, .3) if i % 2 else (.9, .25, .15), .3, T(.06 * math.sin(i * 1.7), .2 + i * .19, .06 * math.cos(i)), r_, 3) for i in range(16)])
BUCKET = Prop(lambda r_: [box((1.0, 1.0, 1.0), 'plastic', (.3, .55, .9), .2, T(0, 0, 0), r_), box((.9, .1, .9), 'water', (.45, .75, 1), .04, T(0, .42, 0), r_)])
SPUD = Prop(lambda r_: [box((.42, .32, .36), 'plastic', (.72, .52, .3), .15, T(*((i % 5 - 2) * .4 + .12 * math.sin(i), .16 + (i // 10) * .26, ((i // 5) % 2 - .5) * .4 + .1 * math.cos(i * 3))), r_) for i in range(26)])
CARD_ = Prop(lambda r_: [box((.9, .56, .04), 'goldm', GOLD, .06, T(0, 0, 0), r_)])
COINS = Prop(lambda r_: [box((.55, .14, .55), 'goldm', GOLD, .06, T((i % 4 - 1.5) * .5 + .1 * math.sin(i * 3), .08 + (i // 16) * .15, ((i // 4) % 4 - 1.5) * .5), r_, 3) for i in range(40)] + [box((.9, .05, .5), 'plastic', (.45, .8, .45), .02, T(.3 * math.sin(i), .4 + i * .05, .3 * math.cos(i * 2)) @ R(0, i, 0), r_) for i in range(10)])
BALL = Prop(lambda r_: [box((.8, .8, .8), 'plastic', WHITE, .38, T(0, 0, 0), r_, 3), box((.82, .2, .2), 'plastic', (.1, .1, .1), .08, T(0, 0, 0), r_)])
PANCAKE = Prop(lambda r_: [box((1.0, .14, 1.0), 'plastic', (.92, .66, .35), .3, T(0, .08 + i * .15, 0), r_, 3) for i in range(6)] + [box((.4, .12, .4), 'plastic', (1, .95, .7), .1, T(0, 1.0, 0), r_)])
def tag_build(r_):
    k = [box((2.6, 1.2, .04), 'wall', (.82, .9, 1), .12, T(0, 0, 0), r_), box((.3, .3, .06), 'plastic', (.9, .9, .9), .14, T(-1.1, 0, 0), r_)]
    for s_, y, z in (('CITY HOSPITAL', .36, .26), ('BABY BOY', .02, .34), ('12 MAY  10:42 AM', -.34, .26)):
        o = text(s_, z, 'plastic', (.15, .2, .4), T(0, 0, 0), depth=.01); o.parent = r_; o.matrix_basis = T(.12, y, -.04) @ R(0, PI, 0); k.append(o)
    return k
TAGS = [Prop(tag_build) for _ in range(2)]
BOX_ = Prop(lambda r_: [box((3, 1.4, 2.2), 'wall', (.62, .45, .28), .08, T(0, .7, 0), r_), box((3.1, .2, 2.3), 'wall', (.55, .4, .25), .05, T(0, 1.9, 1.2) @ R(-1.1, 0, 0), r_)])
SPLASH = Swarm(140, 'soft', ((.75, .9, 1), WHITE, (.5, .8, 1)), .25)
CONF = Swarm(220, 'spark', ((1, .8, .25), PINK, (.4, .8, 1), MINT, VIO), .2)
SPK = Swarm(160, 'spark', ((1, .85, .3), WHITE, SKYB), .22)
def confetti(c, box_=(12, 10, 10), sp=-.12, z=1.0, n=220):
    t = NOW['t']; c = V(c); CONF.set(lambda i: (c + V(((hash_(i) - .5) * box_[0] + .4 * math.sin(t * 1.3 + i), ((hash_(i, 1) + t * sp * (.5 + hash_(i, 3))) % 1 - .5) * box_[1], (hash_(i, 2) - .5) * box_[2])), z * (.35 + .65 * hash_(i, 4)), i + t * 2) if i < n else None)
def swirl(c, r=6, k=1.0, n=160):
    t = NOW['t']; c = V(c); SPK.set(lambda i: (c + V((math.sin(i * 2.4 + t * 3) * r * (.4 + .6 * hash_(i)), (hash_(i, 1) - .5) * r * 1.4 + math.sin(t * 2 + i), math.cos(i * 2.4 + t * 3) * r * (.4 + .6 * hash_(i)))), .3 * k * (.5 + hash_(i, 2)), t * 4 + i) if i < n and k > .02 else None)
SHADOWS = Prop(lambda r_: [box((1.6, 1.1, .05), 'plastic', (.03, .03, .05), .3, T(0, 0, 0), r_), box((.35, 1.1, .05), 'plastic', (.03, .03, .05), .15, T(-.35, .95, 0) @ R(0, 0, .2), r_), box((.35, 1.1, .05), 'plastic', (.03, .03, .05), .15, T(.15, 1.0, 0) @ R(0, 0, -.15), r_),
                           box((2.2, .9, .05), 'plastic', (.03, .03, .05), .4, T(3.4, -.3, 0), r_), box((.9, .7, .05), 'plastic', (.03, .03, .05), .3, T(4.6, .25, 0), r_), box((.3, .6, .05), 'plastic', (.03, .03, .05), .1, T(4.8, .8, 0) @ R(0, 0, -.3), r_)])
# ------------------------------------------------ sets
def tree(x, z, k=1.0, col=(.25, .72, .3)):
    box((1 * k, 3 * k, 1 * k), 'wall', (.5, .32, .18), .12, T(x, 1.5 * k, z)); box((3.4 * k, 2.6 * k, 3.4 * k), 'plastic', col, .5 * k, T(x, 4 * k, z)); box((2.2 * k, 1.6 * k, 2.2 * k), 'plastic', tuple(min(1, c * 1.2) for c in col), .4 * k, T(x, 5.8 * k, z))
def clouds(r_, y0, y1, z0, z1, n=16, span=90):
    for i in range(n):
        x, y, z = r_.uniform(-span / 2, span / 2), r_.uniform(y0, y1), r_.uniform(z0, z1)
        for j in range(3): box((r_.uniform(5, 9), r_.uniform(1.6, 3), 3), 'soft', (.9, .93, .98), 1.2, T(x + (j - 1) * 3.5, y + r_.uniform(-.8, .8), z))
@build('street')
def _():
    r_ = random.Random(3); box((260, .4, 200), 'pave', (.45, .78, .36), 0, T(0, -.2, 40)); box((260, .1, 9), 'wall', (.32, .33, .38), 0, T(0, .02, -2)); [box((2.2, .02, .3), 'wall', (1, 1, 1), 0, T(-120 + i * 6, .08, -2)) for i in range(41)]
    box((260, .3, 4), 'wall', (.82, .78, .72), .05, T(0, .15, 4.5))
    for q in (-1, 1):
        box((1.6, 9, 1.6), 'goldm', GOLD, .1, T(q * 4.6, 4.5, 7)); box((2.0, .8, 2.0), 'goldm', GOLD, .1, T(q * 4.6, 9.3, 7)); box((40, 5, 1.2), 'wall', (.96, .94, .9), .1, T(q * 25, 2.5, 7)); box((40, .5, 1.5), 'goldm', GOLD, .05, T(q * 25, 5.2, 7))
    for i in range(13): x = -3.6 + i * .6; box((.16, 8.5, .16), 'goldm', GOLD, .03, T(x, 4.25, 7)); box((.3, .5, .3), 'goldm', GOLD, .1, T(x, 8.7, 7))
    box((8, .4, .3), 'goldm', GOLD, .05, T(0, 2.0, 7)); box((8, .4, .3), 'goldm', GOLD, .05, T(0, 7.6, 7))
    box((6, .1, 26), 'wall', (.85, .8, .7), 0, T(0, .06, 20))
    box((34, 14, 10), 'wall', (.98, .97, .94), .2, T(0, 7, 35)); box((36, 1.2, 12), 'goldm', GOLD, .1, T(0, 14.6, 35)); box((22, 4, 8), 'wall', (.98, .97, .94), .2, T(0, 17, 35)); box((24, .8, 10), 'goldm', GOLD, .1, T(0, 19.2, 35))
    for x in range(-14, 16, 4):
        for y in (3.5, 9.5): box((2.2, 3, .2), 'window', (1, .9, .6), .05, T(x, y, 29.9))
    for x in (-5, -1.7, 1.7, 5): box((1, 12, 1), 'wall', (1, 1, 1), .2, T(x, 6, 29.3))
    box((10, .5, 3), 'wall', (.98, .97, .94), .1, T(0, 7.4, 28.6)); box((10, 1.2, .2), 'goldm', GOLD, .05, T(0, 8.2, 27.2)); [box((.15, 1.2, .15), 'goldm', GOLD, .02, T(-4.8 + i * .8, 8.2, 27.2)) for i in range(13)]
    box((3, 4.4, .2), 'plastic', (.45, .25, .15), .05, T(0, 2.2, 29.85))
    for x, z, k in ((-12, 16, 1.2), (12, 16, 1.2), (-17, 25, 1.4), (17, 25, 1.4), (-22, 12, 1.1), (22, 12, 1.1)): tree(x, z, k)
    for i, x in enumerate((-58, -46, -34, 34, 46, 58)):
        c = ((1, .72, .42), (.55, .82, 1), (1, .9, .55), (.95, .62, .8), (.7, .95, .8), (1, .8, .6))[i]; box((9, 7, 8), 'wall', c, .25, T(x, 3.5, 18)); box((10, 1, 9), 'plastic', (.85, .35, .3), .2, T(x, 7.5, 18))
        [box((1.6, 1.6, .2), 'window', (1, .9, .6), .05, T(x + q * 2.5, 4.2, 13.9)) for q in (-1, 1)]
    clouds(r_, 30, 50, 90, 140, 14, 160); [box((40, r_.uniform(10, 22), 10), 'plastic', (.4, .7, .5), 4, T((i - 4) * 32, 0, 130)) for i in range(9)]
    light('SUN', (1, .95, .86), 3.2, aim((-18, 34, -22), (0, 0, 0)), .08)
def street(mood='day'):
    if mood == 'day': sky((.65, .87, 1.0), (.35, .68, 1.0), (.12, .4, .95), 1.0); SC.view_settings.exposure = -.3
    else: sky((.15, .15, .35), (.08, .08, .25), (.03, .03, .12), .6); SC.view_settings.exposure = .2
@build('mansion')
def _():
    for i in range(20):
        for j in range(16): box((4, .3, 4), 'marble', (.97, .96, .93) if (i + j) % 2 else (.85, .82, .78), .02, T(-40 + i * 4, -.15, -8 + j * 4))
    box((84, 16, .6), 'wall', (1, .95, .86), 0, T(0, 8, 46)); [box((.6, 16, 60), 'wall', (1, .95, .86), 0, T(q * 42, 8, 18)) for q in (-1, 1)]
    box((84, .5, .8), 'goldm', GOLD, .05, T(0, 15.6, 45.6)); box((84, .4, .8), 'goldm', GOLD, .05, T(0, 3.2, 45.6))
    for x in range(-36, 40, 8): box((1.2, 16, 1.2), 'wall', (1, 1, 1), .15, T(x, 8, 45.2)); box((5, 9, .2), 'window', (.75, .9, 1), .05, T(x + 4, 8.5, 45.6))
    # long table (dining zone at x 0)
    box((4.6, .3, 26), 'wall', (.45, .22, .12), .08, T(0, 2.6, 18)); box((4.8, .06, 26.2), 'cloth', (1, 1, 1), .02, T(0, 2.78, 18))
    for z in (6, 30): [box((.4, 2.5, .4), 'wall', (.4, .2, .1), .05, T(q * 2, 1.25, z)) for q in (-1, 1)]
    for k in range(10):
        for q in (-1, 1): z = 7 + k * 2.4; box((1.4, .25, 1.4), 'cloth', (.75, .12, .2), .08, T(q * 3.1, 1.5, z)); box((1.4, 3.2, .25), 'goldm', GOLD, .08, T(q * 3.8, 2.8, z) @ R(0, q * PI / 2, 0)); [box((.18, 1.5, .18), 'goldm', GOLD, .03, T(q * 3.1 + a, .75, z + b)) for a in (-.55, .55) for b in (-.55, .55)]
    box((1.6, .25, 1.6), 'cloth', (.75, .12, .2), .08, T(0, 1.5, 32.6)); box((1.6, 4.6, .3), 'goldm', GOLD, .1, T(0, 3.5, 33.5)); [box((.18, 1.5, .18), 'goldm', GOLD, .03, T(a, .75, 32.6 + b)) for a in (-.6, .6) for b in (-.6, .6)]
    for z in (12, 24):
        box((.1, 3, .1), 'goldm', GOLD, .02, T(0, 13.5, z)); box((3.4, .4, 3.4), 'goldm', GOLD, .1, T(0, 12, z)); [box((.3, .6, .3), 'lamp', (1, .9, .7), .1, T(math.sin(a) * 1.5, 12.5, z + math.cos(a) * 1.5)) for a in range(0, 628, 79) for a in (a / 100,)]
        light('POINT', (1, .88, .7), 2200, T(0, 10.5, z), 1.5)
    # bed zone (x -28)
    box((12, 2.2, 14), 'cloth', (.95, .93, .98), .5, T(-28, 1.1, 30)); box((12.4, 1.2, 14.4), 'goldm', GOLD, .2, T(-28, .5, 30)); box((12.6, 7, .8), 'cloth', (.5, .2, .55), .3, T(-28, 4.5, 37.4)); box((12, 1.2, 9), 'cloth', (.55, .25, .6), .4, T(-28, 2.4, 27))
    [box((3, 1, 1.6), 'cloth', (1, 1, 1), .4, T(-28 + q * 3.2, 2.6, 35.6)) for q in (-1, 1)]; [box((.4, 10, .4), 'goldm', GOLD, .08, T(-28 + a, 5, 30 + b)) for a in (-6, 6) for b in (-7, 7)]; box((13, .4, 15), 'cloth', (.5, .2, .55), .2, T(-28, 10, 30))
    for x, y, w, h in ((-16, 5.9, 4.0, .4), (-16, 1.3, 4.0, .4), (-17.8, 3.6, .4, 5.0), (-14.2, 3.6, .4, 5.0)): box((w, h, .4), 'goldm', GOLD, .1, T(x, y, 41))
    # office zone (x +28)
    box((10, .4, 4), 'wall', (.25, .15, .1), .08, T(28, 3.0, 30)); [box((.4, 3, 3.6), 'wall', (.2, .12, .08), .05, T(28 + q * 4.6, 1.5, 30)) for q in (-1, 1)]
    [box((2.4, 1.5, .1), 'scr', (.4, .7, 1), .05, T(28 + q * 2.6, 4.2, 31.2)) for q in (-1, 1)]; box((3.4, .3, 3.4), 'cloth', (.1, .1, .12), .1, T(28, 1.6, 33)); box((3.4, 4.6, .4), 'cloth', (.1, .1, .12), .2, T(28, 3.9, 34.8))
    [box((3, 12, 1), 'wall', (.45, .3, .2), .05, T(28 + q * 6, 6, 44)) for q in (-1, 1)]
    for q in (-1, 1):
        for y in (2, 5, 8, 11): x = 28 + q * 6 - 1.2; [box((.3, 1.6, .8), 'plastic', c, .05, T(x + i * .38, y + .8, 43.3)) for i, c in enumerate(((.8, .2, .2), (.2, .4, .8), (.9, .7, .2), (.3, .6, .3), (.5, .3, .6), (.8, .4, .2), (.2, .5, .5)))]
    light('AREA', (1, .92, .8), 2400, aim((0, 14, -6), (0, 2, 18)), 14, False); light('AREA', (1, .9, .8), 1400, aim((-28, 14, 16), (-28, 2, 30)), 10, False); light('AREA', (.9, .95, 1), 1400, aim((28, 14, 16), (28, 2, 30)), 10, False)
def mansion(mood='day'):
    if mood == 'day': sky((.8, .85, .95), (.7, .8, .95), (.6, .7, .9), .9); SC.view_settings.exposure = -.2
    else: sky((.1, .1, .2), (.06, .06, .15), (.02, .02, .08), .3); SC.view_settings.exposure = -.1
@build('pool')
def _():
    r_ = random.Random(9); box((120, .4, 120), 'marble', (.96, .95, .9), 0, T(0, -.2, 20)); box((14, .3, 22), 'water', (.25, .7, 1), .05, T(0, -.1, 18)); box((14.6, .4, 22.6), 'wall', (.9, .95, 1), .05, T(0, -.3, 18))
    [box((14, 1.2, .3), 'wall', (.4, .8, 1), .05, T(0, -.6, 18 + q * 11)) for q in (-1, 1)]
    for i in range(8): box((3, .5, 2), 'wall', (1, .4, .4) if i % 2 else (1, .85, .3), .1, T(10, .25 + i * .7, 30 - i * 1.6))
    box((2.2, .4, 14), 'plastic', (1, .4, .35), .2, T(10, 3.4, 18) @ R(-.32, 0, 0)); [box((.2, .8, 14), 'plastic', (1, .85, .3), .05, T(10 + q * 1.1, 3.8, 18) @ R(-.32, 0, 0)) for q in (-1, 1)]
    for x in (-12, -16): box((2.6, .6, 6), 'cloth', (1, 1, 1), .2, T(x, .9, 16)); box((2.6, 2.2, .5), 'cloth', (1, 1, 1), .2, T(x, 1.8, 19) @ R(-.4, 0, 0))
    box((4, .3, 4), 'wall', (.95, .9, .85), .1, T(-9, 2.6, 6)); box((.5, 2.6, .5), 'wall', (.9, .85, .8), .1, T(-9, 1.3, 6)); box((6, .2, 6), 'cloth', (1, .4, .4), 1, T(-9, 7, 6)); box((.2, 5, .2), 'metal', (.8, .8, .8), .02, T(-9, 4.5, 6))
    box((70, 14, 4), 'wall', (.98, .97, .94), .2, T(0, 7, 42)); [box((4, 6, .2), 'window', (.75, .9, 1), .05, T(x, 6, 39.9)) for x in range(-30, 34, 8)]
    for x, z in ((-22, 26), (22, 30), (-26, 8), (24, 6)):
        for i in range(6): box((1.2, 1.2, 1.2), 'wall', (.6, .45, .3), .2, T(x + i * .1, .6 + i * 1.2, z))
        [box((6, .4, 1.4), 'plastic', (.25, .75, .35), .2, T(x + .6 + math.sin(a) * 2.6, 7.4, z + math.cos(a) * 2.6) @ R(0, a, -.4)) for a in (0, 1.25, 2.5, 3.75, 5)]
    clouds(r_, 30, 48, 80, 130, 12, 140); light('SUN', (1, .95, .86), 3.4, aim((-16, 30, -20), (0, 0, 0)), .08)
def pool(): sky((.65, .87, 1.0), (.35, .68, 1.0), (.12, .4, .95), 1.0); SC.view_settings.exposure = -.35
@build('hut')
def _():
    o = V((HX, 0, 0)); B = lambda s, m, c, bv, p, r=None: box(s, m, c, bv, T(*(o + V(p))) @ (r or Matrix()))
    B((16, .3, 14), 'wall', (.72, .5, .32), 0, (0, -.15, 6)); B((16, 10, .4), 'wall', (.55, .8, .95), 0, (0, 5, 12)); [B((.4, 10, 14), 'wall', (.98, .85, .5), 0, (q * 8, 5, 6)) for q in (-1, 1)]; B((16.4, .4, 14.4), 'wall', (.6, .45, .3), .05, (0, 10, 6))
    B((16, .5, .3), 'wall', (.4, .65, .85), .03, (0, .25, 11.8)); B((3.4, 2.6, .3), 'window', (1, .95, .75), .05, (-3.5, 6, 11.85)); B((3.8, .3, .4), 'wall', (.55, .35, .2), .05, (-3.5, 4.6, 11.7))
    B((2.8, 6.4, .3), 'wall', (.45, .26, .16), .05, (5.6, 3.2, 11.85)); B((7.5, .6, 4.2), 'cloth', (.85, .3, .35), .3, (-3, .3, 6.5)); B((7.6, .2, 4.3), 'cloth', (1, .85, .5), .1, (-3, .65, 6.5)); [B((1.6, .5, 1), 'cloth', (1, 1, 1), .2, (-6 + i * 2, .9, 8.2)) for i in range(4)]
    B((10, .1, 6), 'knit', (.95, .55, .25), .02, (1, .05, 3)); B((3, 1.6, 1.4), 'wall', (.7, .7, .72), .1, (5.6, .8, 9.6)); [B((.7, .5, .7), 'metal', (.75, .75, .8), .15, (4.9 + i * 1.2, 1.85, 9.6)) for i in range(2)]
    B((5, .25, 1), 'wall', (.55, .35, .2), .05, (4.6, 5.2, 11.4)); [B((.8, .9, .7), 'plastic', c, .2, (2.8 + i * 1.1, 5.8, 11.4)) for i, c in enumerate(((.9, .3, .3), (.3, .6, .9), (.95, .8, .3), (.4, .8, .45)))]
    B((1.5, .3, 1.5), 'plastic', (.5, .5, .55), .1, (-6.2, .15, 2.5)); B((.9, .7, .9), 'plastic', (.3, .55, .9), .2, (-6.2, .5, 2.5))
    light('AREA', (1, .92, .8), 600, aim(o + V((0, 9.5, 2)), o + V((0, 0, 7))), 8, False); light('POINT', (1, .9, .7), 500, T(*(o + V((-3.5, 6, 10)))), 1.5)
def hut(mood='day'):
    if mood == 'day': sky((.8, .85, .95), (.7, .8, .95), (.6, .7, .9), .8); SC.view_settings.exposure = -.1
    else: sky((.05, .05, .1), (.03, .03, .07), (.01, .01, .04), .2); SC.view_settings.exposure = -.1
CANDLE = Prop(lambda r_: [box((.3, .7, .3), 'plastic', (1, .97, .9), .05, T(0, .35, 0), r_), box((.6, .08, .6), 'metal', (.7, .65, .55), .04, T(0, .04, 0), r_)])
CL = Lamp('POINT')
# ================================================ 1 two boys, one gate
@shot('0A', 'mansion', 'hut')
def _(t, u):
    souls(False)
    if u < .5:
        v = u / .5; hut('night'); milo(H_((0, 0, 4.5)), 0, 'sit', emo='blink' if v > .55 else 'n', lean=.25); SMALLCAKE.at(TM(H_((0, .1, 3.2)))); flames([H_((0, .98, 3.2))], 1)
        CL.at(H_((0, 1.6, 3.0)), None, (1, .7, .35), 280, .5); lightface(H_((0, 2, 4.5)), .8, ORA)
        cam(H_((0, 2.1, 2.2)), H_((0, 2.1, 2.9)), H_((0, 2.1, 4.4)), u=v, fov=34, fs=2.0)
    else:
        v = (u - .5) / .5; mansion(); zane((5.2, 0, 30.2), -.25, 'idle', emo='blink' if v > .55 else 'n'); BIGCAKE.at(TM((0, 2.8, 30.2))); flames([(math.sin(i) * .45, 6.45, 30.2 + math.cos(i) * .45) for i in range(5)], 1); lightface((5.2, 4.2, 30.2), 1.1, GOLD)
        cam((4.6, 3.75, 26.2), (4.7, 3.75, 27.2), (5.1, 3.55, 30.2), u=v, fov=34, fs=2.0)
@shot('1A', 'street')
def _(t, u):
    street(); souls(False); CART.at(TM((4.5, 0, 2.2), .2)); BALLOONS[0].at(TM((6.4, .6, 2.0), 0, 1.0, .05 * math.sin(t * 2)))
    milo((5.2, 0, .6), -.4, emo='j', armR=(2.8, .3)); lightface((5.2, 3.2, .6), front=-.4)
    kids([(-6, -1, .6), (-8, 1, .3)], 'walk', emo='n')
    cam((1, 3.2, -14), (2.5, 3.6, -10), (2, 5, 12), (3.5, 4.4, 6), fov=52)
@shot('1B', 'street')
def _(t, u):
    street(); souls(False); zane((0, 7.65, 28.2), 0, emo='n', head=(.1, 0, .2 + .05 * math.sin(t)), armR=(1.9, -.3), lean=.05); lightface((0, 10.8, 28.2), 1.4, GOLD)
    cam((0, 5.5, 14), (0, 7.5, 18.5), (0, 10.4, 28), (0, 10.6, 28), fov=44, fs=6)
@shot('1C', 'street')
def _(t, u):
    street(); souls(False); x = 30 - 30 * smooth(0, .75, u); CAR.at(TM((x, 0, -2.3), PI / 2 if u < .75 else PI / 2)); swirl((x, 3, -2.3), 3, .4, 30)
    milo((3.6, 0, 2.4), yaw_to((3.6, 0, 2.4), (x, 0, -2.3)), emo='W' if u < .6 else 'n', head=(-.05, 0, 0)); BALLOONS[0].at(TM((4.3, .6, 2.6), 0, 1.0)); lightface((3.6, 3.2, 2.4), front=yaw_to((3.6, 0, 2.4), (x, 0, -2.3)))
    cam((-1.5, 2.8, -10), (-1.0, 2.8, -9.2), (3.2, 2.6, 1.6), fov=50)
@shot('1D', 'street')
def _(t, u):
    street(); souls(False); zane((0, 7.65, 28.2), -.15, emo='n', head=(.4, 0, 0)); lightface((0, 10.8, 28.2), 1.4, GOLD)
    milo((3, 0, .5), PI * .1, 'cheer' if u > .3 else 'idle', emo='j'); kids([(1.2, 1.2, .3), (4.8, 1.4, -.2), (2.2, -.6, 0)], 'cheer', emo='j'); BALLOONS[0].at(TM((4.6, .6, 2.4), 0, 1.0)); CART.at(TM((5.5, 0, 3.0), .2))
    cam((-3.6, 1.0, -7.2), (-3.2, 1.2, -6.4), (.6, 8.6, 28), (.3, 9.2, 28), fov=54, fs=10)
@shot('1E', 'mansion')
def _(t, u):
    mansion(); souls(False); zane((0, 1.6, 32.6), 0, 'sit', emo='s', head=(.05, .15 * math.sin(t * .8), 0)); BIGCAKE.at(TM((2.4, 2.8, 30.2))); TABLET.at(TM((-1.9, 4.0, 30.4), -.35, .8)); tablet_talk(int(t * 6) % 2 == 0)
    flames([(2.4 + math.sin(i) * .45, 6.45, 30.2 + math.cos(i) * .45) for i in range(5)]); lightface((0, 4.2, 32.6), 1.0, GOLD)
    cam((0, 5.8, 21.0), (0, 5.4, 23.0), (0, 4.2, 31), fov=50)
@shot('1F', 'hut')
def _(t, u):
    hut('night'); souls(False); milo(H_((0, 0, 4.5)), 0, 'sit', emo='j'); SMALLCAKE.at(TM(H_((0, .1, 3.2)))); flames([H_((0, .98, 3.2))])
    MUM.do(H_((-2.4, 0, 5.4)), .4, 'cheer', emo='j', rate=.7, armL=(2.6 + .2 * math.sin(t * 6), .2), armR=(2.6 - .2 * math.sin(t * 6), .2))
    for i, (a, (x, z)) in enumerate(zip(BRO, ((2.1, 4.2), (2.9, 5.6), (-1.6, 3.3)))): a.do(H_((x, 0, z)), yaw_to((x, 0, z), (0, 0, 3.2)), 'cheer', t=t + i * .3, emo='j')
    CL.at(H_((0, 1.6, 3.0)), None, (1, .7, .35), 260, .5); lightface(H_((0, 2, 4.5)), .7, ORA)
    cam(H_((0, 3.8, -6.2)), H_((0, 3.4, -4.4)), H_((0, 2.0, 4.4)), fov=52)
@shot('1G', 'mansion', 'hut')
def _(t, u):
    souls(False); out = smooth(.55, .62, u); half = u < .5
    if half:
        mansion(); zane((0, 1.6, 32.6), 0, 'sit', emo='blink' if u > .15 else 'n', lean=.18 * smooth(.25, .45, u)); BIGCAKE.at(TM((0, 2.8, 30.2))); flames([(math.sin(i) * .45, 6.45, 30.2 + math.cos(i) * .45) for i in range(5)], 1 - smooth(.38, .46, u)); lightface((0, 4.2, 32.6), 1.0, GOLD)
        cam((0, 6.4, 25.6), (0, 6.2, 26.6), (0, 5.0, 31.4), fov=44, fs=2.4)
    else:
        hut('night'); milo(H_((0, 0, 4.5)), 0, 'sit', emo='blink' if u < .85 else 'n', lean=.25 * smooth(.6, .75, u)); SMALLCAKE.at(TM(H_((0, .1, 3.2)))); flames([H_((0, .98, 3.2))], 1 - smooth(.82, .9, u))
        CL.at(H_((0, 1.6, 3.0)), None, (1, .7, .35), 260 * (1 - smooth(.82, .9, u)) + 20, .5); lightface(H_((0, 2, 4.5)), .7, ORA)
        cam(H_((0, 2.2, 1.2)), H_((0, 2.1, 1.8)), H_((0, 2.0, 4.4)), fov=44, fs=2.4)
@shot('1H', 'street')
def _(t, u):
    street('night'); souls(u > .6); f = 1 if (int(t * 9) % 3) else 0; SC.view_settings.exposure = .2 - 2.2 * (1 - f) * (u < .7)
    swirl((0, 12, 30), 14 * (1 - .5 * u), 1.0, 160); confetti((0, 12, 25), (40, 20, 20), .2, .5 * u, 80)
    cam((0, 6, -16), (0, 9, -20), (0, 10, 30), fov=56, shake=.25 * smooth(.3, .6, u))
# ================================================ 2 Milo in the mansion
@shot('2A', 'mansion')
def _(t, u):
    mansion(); souls(True); up = smooth(.2, .4, u); zane((-28, 2.25, 30.5), PI if up < .5 else 0, 'lie' if up < .5 else 'sit', emo='sleep' if u < .2 else 'W', armL=(2.6, .4) if up > .5 else None, armR=(2.6, .4) if up > .5 else None)
    lightface((-28, 4.5, 30), 1.2, GOLD); cam((-28, 8.2, 21.5), (-28, 6.6, 24.0), (-28, 3.2, 30.2), fov=48, shake=.08 * smooth(.2, .3, u))
@shot('2B', 'mansion')
def _(t, u):
    mansion(); souls(True); scream = u < .5; zane((-16, 0, 39.4), PI, emo='W' if scream else 'j', mouth='o' if scream else 'grin', armL=(2.2, .3) if scream else None, armR=(2.2, .3) if scream else None)
    lightface((-16, 3.4, 39.4), 1.2, GOLD, PI); cam((-15.8, 3.6, 44.6), (-15.9, 3.5, 43.6), (-16, 3.4, 39.4), fov=40, fs=2.0, roll=.04 * math.sin(t * 3), shake=.06 if scream else 0)
@shot('2C', 'pool')
def _(t, u):
    pool(); souls(True); s = smooth(0, .45, u)
    if u < .45: p = V((10, 5.6, 24.5)).lerp(V((10, .6, 11.5)), s); zane(p, 0, 'sit', emo='W' if u < .2 else 'j', armL=(2.8, .4), armR=(2.8, .4), lean=-.3)
    else:
        zane((-8, 0, 4.2), .3, 'cheer', emo='j'); PIZZA.at(TM((-9, 2.75, 6.2), 0, .8))
    k = smooth(.42, .48, u) * (1 - smooth(.6, .8, u)); SPLASH.set(lambda i: (V((10 + math.sin(i * 2.4) * (1 + 4 * (u - .42)), .2 + 5 * k * hash_(i) * (1 - 4 * (u - .42) ** 2), 10.5 + math.cos(i * 2.4) * 2)), .4 * k, i) if i < 140 else None)
    if u < .45: cam((0, 6, -4), (2, 5, -3), (10, 3, 18), (10, 1.5, 12), fov=54)
    else: cam((-6, 4.4, -2), (-6.5, 4.0, -.6), (-8.5, 3.2, 5), fov=48)
@shot('2D', 'mansion')
def _(t, u):
    mansion(); souls(True); b = smooth(.1, .3, u); z = smooth(.4, .7, u)
    BUTLER.do((-16.8, 0, 14), PI * .5, emo='n', lean=.55 * b * (1 - smooth(.8, .95, u)), look='c'); zane((-11.2, 0, 14), -PI * .5, emo='j', lean=.45 * b + .75 * z, armL=(.6 * z, .1), armR=(.6 * z, .1))
    lightface((-14, 4, 14), 1.2, GOLD); cam((-14, 4.6, -2.5), (-14, 4.4, -1.0), (-14, 3.0, 14), fov=44)
@shot('2E', 'mansion')
def _(t, u):
    mansion(); souls(True); e = math.sin(t * 7); zane((0, 1.6, 32.6), 0, 'sit', emo='j', armR=(2.3 + .35 * e, -.2), armL=(1.3, -.1)); FORKS.at(TM((0, 2.82, 30.6)))
    BUTLER.do((-3.2, 0, 31.4), .5, emo='W', head=(-.1, 0, 0)); lightface((0, 4.2, 32.6), 1.0, GOLD)
    cam((.8, 6.2, 24.4), (.4, 5.8, 25.6), (-.6, 3.8, 31), fov=48)
# ================================================ 3 Zane in the tiny house
@shot('3A', 'hut')
def _(t, u):
    hut(); souls(True); up = smooth(.25, .4, u); milo(H_((-3, .9, 7.0)), PI if up < .5 else 0, 'lie' if up < .5 else 'sit', emo='sleep' if u < .25 else 'W', armL=(2.4, .2) if up > .5 else None)
    for i, (a, x) in enumerate(zip(BRO, (-5.4, -1.2, -.2))): a.do(H_((x, .9, 7.0)), PI, 'lie', t=t + i, emo='sleep', roll=.2 * math.sin(i))
    lightface(H_((-3, 3, 6.5)), .9); cam(H_((-3, 8.5, -.5)), H_((-3, 6.8, 1.5)), H_((-3, 1.2, 6.8)), fov=50)
@shot('3B', 'hut')
def _(t, u):
    hut(); souls(True); tip = smooth(.3, .5, u); milo(H_((-6, 0, 3.4)), .3, emo='W' if u > .45 else 'n', mouth='o' if u > .45 else None, armL=(3.0, .1), armR=(3.0, .1) if u < .5 else (.3, .5 + .2 * math.sin(t * 40)))
    BUCKET.at(TM(H_((-6, 5.3 - .2 * tip, 3.4)), 0, 1, 2.6 * tip)); n = 120 if .45 < u < .85 else 0
    SPLASH.set(lambda i: (H_((-6 + (hash_(i) - .5) * 1.6, 5 - ((hash_(i, 1) + t * 2.5) % 1) * 5, 3.4 + (hash_(i, 2) - .5) * 1.4)), .18, i) if i < n else None)
    lightface(H_((-6, 3, 3.4)), 1.0, front=.3); cam(H_((-3.6, 3.6, -3)), H_((-4.2, 3.6, -1.6)), H_((-6, 3.2, 3.4)), fov=48)
@shot('3C', 'hut')
def _(t, u):
    hut(); souls(True); milo(H_((0, 0, 3.6)), 0, 'sit', emo='s', armR=(1.4 + .25 * math.sin(t * 8), -.2), armL=(1.2, .1)); SPUD.at(TM(H_((-.3, .05, 2.2)), 0, 1.4))
    MUM.do(H_((2.6, 0, 4.4)), -.6, emo='j', armL=(1.4, -.1), look='c'); lightface(H_((0, 2, 3.6)))
    cam(H_((1.4, 4.4, -3.5)), H_((1.0, 3.8, -2.0)), H_((.6, 1.8, 3.4)), fov=48)
@shot('3D', 'street')
def _(t, u):
    street(); souls(True); BUS.at(TM((-60, 0, -3.5), 0)); milo((-58.2, 0, -11.6), PI * .15, emo='j' if u < .45 else 'W', armR=(2.0, -.25)); CARD_.at(TM(MILO.hand('R') + V((0, .2, -.2)), PI * .15, 1, .3))
    E = extras(4)[3]; E.do((-62.4, 0, -11.4), -.5, 'cheer' if u > .5 else 'idle', emo='j' if u > .5 else 'n', scale=.95); lightface((-58.2, 3.2, -11.6), 1.0, front=PI * .15)
    cam((-63, 3.6, -17), (-62, 3.4, -15.4), (-58.4, 3.2, -10), fov=48)
# ================================================ 4 the turn
@shot('4A', 'mansion')
def _(t, u):
    mansion('night'); souls(True); zane((0, 1.6, 32.6), 0, 'sit', emo='s', head=(.25, 0, 0)); lightface((0, 4, 32.6), .9, VIO)
    cam((0, 7.5, 1.5), (0, 6.4, 4.5), (0, 3.6, 32), fov=30, fs=10)
@shot('4B', 'mansion')
def _(t, u):
    mansion('night'); souls(True); zane((0, 1.6, 32.6), 0, 'sit', emo='s', armR=(1.5, -.3), head=(.35, 0, 0)); PHONE.at(TM(ZANE.hand('R') + V((0, .5, -.3)), 0, 1, 0, .5))
    lightface((0, 4, 32.6), .9, VIO); cam((.4, 5.4, 28.4), (.3, 5.2, 29.0), (0, 3.6, 32.2), fov=44, fs=2.0)
@shot('4C', 'hut')
def _(t, u):
    off = u > .35; hut('night'); souls(True); SC.view_settings.exposure = -.1 if not off else -3.0 + 1.2 * smooth(.5, 1, u)
    milo(H_((0, 0, 4.4)), 0, 'sit', emo='n' if not off else 'W'); MUM.do(H_((-2.4, 0, 5.4)), .4, 'sit', emo='n' if not off else 'W')
    for i, (a, (x, z)) in enumerate(zip(BRO, ((2.1, 4.2), (2.9, 5.6), (-1.2, 3.3)))): a.do(H_((x, 0, z)), yaw_to((x, 0, z), (0, 0, 4.4)), 'sit', t=t + i * .3, emo='n' if not off else 'W')
    lightface(H_((0, 2, 4.4)), .8 if not off else .05); cam(H_((0, 4.6, -4.4)), H_((0, 4.4, -3.6)), H_((0, 1.6, 4.4)), fov=52)
@shot('4D', 'hut')
def _(t, u):
    hut('night'); souls(True); SC.view_settings.exposure = -.6; CANDLE.at(TM(H_((0, 0, 2.6)))); flames([H_((0, .82, 2.6))]); CL.at(H_((0, 1.3, 2.4)), None, (1, .7, .35), 520, .3)
    milo(H_((.8, 0, 5.0)), PI, 'sit', emo='j', armL=(2.6, -.2), armR=(2.8, .1)); MUM.do(H_((-1.6, 0, 5.2)), PI + .2, 'sit', emo='j', armR=(2.6, .2), armL=(2.7 + .2 * math.sin(t * 3), .1))
    for i, (a, x) in enumerate(zip(BRO, (2.6, -3.2, -.4))): a.do(H_((x, 0, 4.6 + .4 * (i % 2))), PI, 'sit', t=t + i * .3, emo='j', armR=(2.8 + .3 * math.sin(t * 4 + i), .2))
    SHADOWS.at(TM(H_((-.8 + .3 * math.sin(t * 1.5), 6.6 + .3 * math.sin(t * 2.3), 11.75)), PI, 1.6, .1 * math.sin(t * 2)))
    cam(H_((0, 3.0, -3.4)), H_((0, 3.6, -4.2)), H_((0, 4.4, 9)), fov=54, fs=6)
@shot('4E', 'hut')
def _(t, u):
    hut('night'); souls(True); SC.view_settings.exposure = -.4; CANDLE.at(TM(H_((0, 0, 2.6)))); flames([H_((0, .82, 2.6))]); CL.at(H_((0, 1.3, 2.4)), None, (1, .72, .38), 520, .3)
    milo(H_((0, 0, 4.6)), 0, 'sit', emo='j', mouth='grin', lean=-.12 + .1 * math.sin(t * 14) * smooth(.15, .3, u), head=(-.15, 0, .1 * math.sin(t * 7)))
    for i, (a, (x, z)) in enumerate(zip(BRO, ((1.8, 4.4), (-1.8, 4.6), (2.8, 5.6)))): a.do(H_((x, 0, z)), yaw_to((x, 0, z), (0, 0, 2.6)), 'cheer', t=t + i * .3, emo='j')
    lightface(H_((0, 2.2, 4.6)), .6, ORA); cam(H_((0, 3.2, -1.4)), H_((0, 3.0, -.4)), H_((0, 2.0, 4.6)), fov=48, fs=2.6)
# ================================================ 5 fixing each other's lives
@shot('5A', 'mansion')
def _(t, u):
    mansion(); souls(True); x = 18 + 8 * smooth(0, .7, u); zane((x, 0, 22 + 3 * smooth(0, .7, u)), -PI / 2 + .6 if u < .7 else PI, 'walk' if u < .7 else 'idle', emo='n')
    DAD.do((28, 1.6, 33), 0, 'sit', emo='n', head=(.3, 0, 0), armL=(1.4, -.1), armR=(1.4, -.1)); lightface((28, 4.5, 32), 1.0, GOLD)
    cam((20, 6, 16), (22, 5.4, 18), (26, 3.4, 29), fov=50)
@shot('5B', 'mansion')
def _(t, u):
    mansion(); souls(True); zane((28, 0, 27.6), PI, emo='w', head=(-.2, 0, 0)); lightface((28, 3.4, 27.6), 1.2, GOLD, PI)
    cam((28.4, 4.2, 32.2), (28.3, 3.9, 31.0), (28, 3.4, 27.6), fov=40, fs=2.0)
@shot('5C', 'mansion')
def _(t, u):
    mansion(); souls(True); st = u > .55; DAD.do((28, 1.6 if not st else 0, 33 if not st else 31.6), 0, 'sit' if not st else 'idle', emo='W' if u < .4 else 'j', armR=(1.6, .2) if u < .55 else None)
    PHONE.at(TM((28.4, 3.25, 30.6), 0, 1, 0, PI / 2)) if u > .4 else PHONE.at(TM(DAD.hand('R') + V((0, .4, -.2)), PI, 1, 0, -.6))
    zane((25.6, 0, 28.2), .6, emo='j' if u > .6 else 'w'); lightface((28, 4.4, 31.5), 1.0, GOLD)
    cam((28.6, 4.8, 23.6), (28.3, 4.6, 24.8), (27.4, 4.0, 31.5), fov=50)
@shot('5D', 'street')
def _(t, u):
    street(); souls(True); CART.at(TM((4.5, 0, 2.2), .2)); BALLOONS[0].at(TM((6.4, .6, 2.0), 0, 1.0)); BALLOONS[1].at(TM((2.6, .6, 2.4), 0, .9)); SIGN.at(TM((4.5, 6.2, 1.2), .2))
    milo((5.0, 0, .2), -.4, emo='j', armR=(2.6, .3)); swirl((4.5, 6, 2), 4, .5, 50); kids([(1, -1.5, .4), (-1.5, -.8, .5), (-3, .4, .7)], 'walk', emo='j')
    lightface((5, 3.2, .2), 1.0, front=-.4); cam((0, 4.4, -12), (1.5, 4.8, -9), (4, 4.6, 2), fov=50)
@shot('5E', 'street')
def _(t, u):
    street(); souls(True); CART.at(TM((4.5, 0, 2.2), .2)); BALLOONS[0].at(TM((6.4, .6, 2.0), 0, 1.0)); SIGN.at(TM((4.5, 6.2, 1.2), .2)); milo((5.0, 0, .2), -.4, 'cheer', emo='j')
    kids([(2 - i * 2.1, -.8 + .3 * math.sin(i), -PI / 2) for i in range(12)], 'idle', emo='j')
    cam((10, 18, -14), (6, 22, -18), (-8, 0, 2), fov=58, fs=12)
# ================================================ 6 midnight
@shot('6A', 'street')
def _(t, u):
    street('night'); souls(u < .5); f = 1 if (int(t * 9) % 3) else 0; SC.view_settings.exposure = .2 - 2.2 * (1 - f) * (u < .7); swirl((0, 12, 30), 14, 1.0); cam((0, 9, -20), (0, 6, -16), (0, 10, 30), fov=56)
@shot('6B', 'mansion')
def _(t, u):
    mansion(); souls(False); zane((-2.7, 1.6, 29.6), yaw_to((-2.7, 0, 29.6), (1.5, 0, 26.0)), 'sit', emo='j'); DAD.do((0, 1.6, 32.6), 0, 'sit', emo='j', armR=(1.6 + .2 * math.sin(t * 3), -.2)); PANCAKE.at(TM((-1.4, 2.82, 29.8)))
    lightface((-1.5, 4.2, 30.5), 1.2, GOLD); cam((1.4, 6.0, 22.4), (1.0, 5.6, 23.8), (-2.0, 3.8, 30.4), fov=52)
@shot('6C', 'hut')
def _(t, u):
    hut(); souls(False); milo(H_((0, 0, 4.4)), 0, 'cheer', emo='j'); COINS.at(TM(H_((0, .05, 2.6)), .3, 1.1)); MUM.do(H_((-2.2, 0, 5.0)), .4, 'cheer', emo='j', rate=.8)
    for i, (a, (x, z)) in enumerate(zip(BRO, ((2.1, 4.0), (2.9, 5.6), (-3.4, 3.6)))): a.do(H_((x, 0, z)), 0, 'cheer', t=t + i * .3, emo='j')
    confetti(H_((0, 4, 5)), (10, 8, 6), .2, .7, 120); lightface(H_((0, 2, 4.4)), 1.0, ORA); cam(H_((0, 4.6, -4.6)), H_((0, 4.0, -3.0)), H_((0, 2.0, 4.4)), fov=52)
@shot('6D', 'street')
def _(t, u):
    street(); souls(False); z = 12 - 10 * smooth(0, .6, u); zane((0, 0, z), 0 if u < .6 else -.5, 'walk' if u < .6 else 'cheer', emo='j')
    milo((4.5, 0, 1.0), .6, 'cheer' if u > .5 else 'idle', emo='j'); kids([(6.5, .2, .5), (7.5, 2.2, .3), (3.0, -1.2, .2)], 'cheer' if u > .5 else 'idle', emo='j')
    BALL.at(TM((5.6, .4 + 3 * abs(math.sin(t * 3.2)), .2), t * 3)); lightface((1, 3.2, 2), 1.0)
    cam((2, 3.6, -11), (2.4, 3.4, -9), (1.6, 3.2, 4), fov=52)
# ================================================ 7 the twist
@shot('7A', 'hut')
def _(t, u):
    hut(); souls(False); BOX_.at(TM(H_((-.4, 0, 4.2)), .2)); milo(H_((-.4, 0, 2.6)), PI, 'kneel', emo='n', scale=.9, armR=(2.0 + .4 * smooth(.4, .7, u), -.2), head=(.35, 0, 0))
    if u > .5: TAGS[0].at(TM(MILO.hand('R') + V((0, .4, -.3)), PI, .5, 0, -.3))
    lightface(H_((-.4, 3, 2.6)), 1.0, front=PI); cam(H_((1.2, 4.6, 8.6)), H_((.8, 4.2, 7.8)), H_((-.4, 2.0, 2.8)), fov=48)
@shot('7B', 'hut')
def _(t, u):
    hut(); souls(False); TAGS[0].at(TM(H_((-1.45, .2, 3.0)), 0, 1, -.08, PI / 2)); TAGS[1].at(TM(H_((1.45, .2, 3.1)), 0, 1, .06, PI / 2)); BOX_.at(TM(H_((0, 0, 6.5)), .2))
    SPK.set(lambda i: (H_((math.sin(i * 2.4 + t) * 3, .8 + hash_(i) * 2, 3 + math.cos(i * 1.7 + t) * 2)), .06, i) if i < 60 else None)
    cam(H_((0, 7.8, 1.0)), H_((0, 7.0, 1.6)), H_((0, .2, 3.05)), fov=58, fs=3)
@shot('7C', 'street')
def _(t, u):
    street('day'); souls(False); zane((-1.3, 0, 1.2), .3 if u < .4 else 0, emo='W' if u < .4 else 'n', scale=.9); milo((1.3, 0, 1.2), -.3 if u < .4 else 0, emo='W' if u < .4 else 'n', scale=.9)
    lightface((0, 3.4, 1.2), 1.2); cam((0, 3.6, -9), (0, 3.6, -6.2), (0, 3.4, 2), fov=46)

SC.view_settings.view_transform = 'Standard'
film(arg('--shots', '1A').split(','), (lambda n: [min(n - 1, int(float(a) * n)) for a in arg('--at', '').split('/')]) if '--at' in argv else None)

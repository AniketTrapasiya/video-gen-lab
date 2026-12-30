"""Scene 2 "A City That Runs on Dreams" (19.5 s, 585 frames, vertical).   blender -b --factory-startup -P film_scene02.py -- --frames 0-584 --out frames-s02
2A 0-7 dive through the city | 2B 7-13 a dream becomes light | 2C 13-19.5 "Nobody ever does." """
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rb
from rb import *
VOICE = json.load(open(os.path.join(H, 'voice2', 'mouth.json'))); AT = dict(g1=13.15, f1=15.85)
def talk(n, t, rest='smile'):
    i = int((t - AT[n]) * 30); v = VOICE[n]; return ('smile', 'm1', 'm2', 'm3')[v[i]] if 0 <= i < len(v) else rest
CUT1, CUT2, CUT3, CUT4 = 7.0, 13.0, 15.75, 18.75
NEON = ((.1, .8, 1), (1, .25, .65), (.6, .35, 1), (1, .72, .25), (.2, 1, .65))

# ================================================= 2A  the city at dusk
use('city')
def tower(x, z, w, d, h, y0=-60):
    c = rnd.choice(((.20, .21, .34), (.27, .22, .38), (.16, .24, .38), (.32, .24, .34))); y = y0; ww, dd = w, d; n = rnd.randint(2, 4); hs = [h * q for q in ((.6, .4), (.5, .3, .2), (.42, .28, .18, .12))[n - 2]]
    for i, q in enumerate(hs):
        box((ww, q, dd), 'tower', c, .5, T(x, y + q / 2, z)); y += q
        box((ww + 1.6, 1.4, dd + 1.6), 'wall', tuple(v * .8 for v in c), .3, T(x, y, z))
        if rnd.random() < .7: box((ww + 1.9, .45, dd + 1.9), 'neon', rnd.choice(NEON), .1, T(x, y - 1.2, z))
        ww *= .78; dd *= .78
    box((ww * .5, 8, dd * .5), 'wall', c, .4, T(x, y + 4, z)); box((.7, 26, .7), 'metal', (.4, .42, .5), .05, T(x, y + 18, z)); box((1.8, 1.8, 1.8), 'neon', (1, .4, .2), .3, T(x, y + 31, z))
    s = 1 if x < 0 else -1; fx = x + s * (w / 2 + 1.2)                                     # lit block signs and a neon spine on the side facing the canyon
    if abs(x) < 90:
        col = rnd.choice(NEON); y1 = y0 + hs[0] * rnd.uniform(.45, .8); zz = z + d * rnd.uniform(-.25, .25); rows = rnd.randint(5, 9)
        box((1.4, rows * 4.4 + 3, 12), 'metal', (.08, .08, .13), .3, T(fx, y1, zz))
        for r_ in range(rows):
            for c_ in range(3):
                if rnd.random() < .7: box((1, 3.1, 2.9), 'sign', col, .25, T(fx + s * .8, y1 + (r_ - rows / 2 + .5) * 4.4, zz + (c_ - 1) * 3.6))
        box((.8, hs[0] * .95, .8), 'neon', rnd.choice(NEON), .1, T(x + s * (w / 2 + .3), y0 + hs[0] / 2, z + d / 2 - 1))
for side in (-1, 1):
    z = 130
    while z > -330:
        d = rnd.uniform(30, 44); tower(side * rnd.uniform(56, 62), z - d / 2, rnd.uniform(36, 44), d - 5, rnd.uniform(190, 330)); z -= d
    for k in range(9): tower(side * rnd.uniform(110, 210), 110 - k * 58 + rnd.uniform(-15, 15), rnd.uniform(36, 60), rnd.uniform(36, 50), rnd.uniform(200, 400))
# the title tower at the end of the canyon
box((66, 330, 50), 'wall', (.11, .10, .19), .6, T(0, 60, -330)); box((60, 118, 3), 'metal', (.05, .05, .09), .5, T(0, 116, -304)); [box((1, 122, 4), 'neon', (1, .25, .65), .2, T(q * 31, 116, -304)) for q in (-1, 1)]; [box((63, 1, 4), 'neon', (.1, .8, 1), .2, T(0, 116 + q * 61, -304)) for q in (-1, 1)]
MAT['title'] = glow('title', 2.6); TITLE = [text(b, s, 'title', c, T(0, y, -302), depth=1.0) for b, s, y, c in (('THE LAST', 13, 162, (1, .93, .8)), ('HUMAN', 18.5, 143, (1, .93, .8)), ('WHO', 11, 125, (1, .93, .8)), ("COULDN'T", 12.6, 108, (1, .93, .8)), ('DREAM', 19, 87, (1, .72, .15)))]
# clouds of blocks far below
box((700, 2, 900), 'wall', (.80, .58, .72), 0, T(0, -14, -100))
for k in range(70):
    cx, cz = rnd.uniform(-130, 130), rnd.uniform(-320, 120); y = rnd.uniform(-8, 18)
    for q in range(rnd.randint(3, 6)): a = rnd.uniform(8, 20); box((a * 1.5, a * .55, a), 'wall', (.95, .80, .92), 1.6, T(cx + rnd.uniform(-14, 14), y + rnd.uniform(-3, 4), cz + rnd.uniform(-9, 9)))
# hover train on its beam
TZ, TY = 6, 178
box((220, 2.4, 5), 'metal', (.34, .36, .46), .4, T(0, TY - 7.6, TZ)); [box((220, .5, .5), 'neon', (.1, .8, 1), .1, T(0, TY - 6, TZ + q * 2.6)) for q in (-1, 1)]
TRAIN = []
for k in range(7):
    c = box((21, 10, 10), 'car', (.93, .93, .97), 1.6, T(0, 0, 0)); TRAIN.append(c)
    for q in (-1, 1): box((18.5, 3.6, .3), 'neon', (1, .80, .5), .1, T(0, 1.2, q * 5.05), c); [box((.9, 3.8, .5), 'car', (.93, .93, .97), .1, T(x, 1.2, q * 5.1), c) for x in (-6, -2, 2, 6)]; box((21, .8, .3), 'neon', (1, .25, .65), .1, T(0, -2.2, q * 5.05), c)
    box((17, .8, 6), 'metal', (.5, .52, .6), .2, T(0, 5.2, 0), c); box((15, 1, 5), 'neon', (.1, .8, 1), .2, T(0, -5.4, 0), c)
# bridge with an arch, trees and lamps
BZ, BY = -62, 128
box((90, 4, 20), 'pave', (.62, .58, .72), .5, T(0, BY, BZ)); [box((90, 2.4, 1), 'wall', (.75, .70, .85), .2, T(0, BY + 3, BZ + q * 9.6)) for q in (-1, 1)]; [box((90, .6, .6), 'neon', (1, .72, .25), .1, T(0, BY - 1.8, BZ + q * 10.2)) for q in (-1, 1)]
for k in range(-5, 6): a = k / 5; box((8.6, 4, 14), 'wall', (.55, .5, .66), .4, T(k * 7.6, BY - 3 - 17 * a * a, BZ) @ R(0, 0, -a * .75))
for x in (-30, -14, 14, 30): box((1.6, 6, 1.6), 'wall', (.4, .27, .2), .2, T(x, BY + 5, BZ)); [box((q, q * .8, q), 'plastic', (.35, .75, .45), .7, T(x + a, BY + 9 + b, BZ + c)) for q, a, b, c in ((7, 0, 0, 0), (5, 1.5, 3, 1), (4.4, -2.4, 2, -1))]
# flying cars in two lanes
CARS = []
for k in range(40):
    c = box((4.6, 2, 9), 'car', rnd.choice(((.95, .6, .15), (.3, .6, .95), (.9, .35, .6), (.92, .92, .97), (.35, .8, .6))), .6, T(0, 0, 0)); box((3.8, 1.6, 4.6), 'glass', (.1, .14, .22), .4, T(0, 1.6, .5), c); d = rnd.choice((-1, 1))
    box((4, .5, .3), 'neon', (1, .95, .8), .1, T(0, .1, -4.6), c); box((4, .5, .3), 'neon', (1, .2, .12), .1, T(0, .1, 4.6), c); CARS.append((c, d, rnd.uniform(0, 460), d * rnd.uniform(20, 32), rnd.choice((rnd.uniform(40, 80), rnd.uniform(165, 215))), rnd.uniform(28, 46)))
# whale made of light cubes
MAT['holo'] = glow('holo', .8); WH = []
def whale():
    q = 2.7; body = (.10, .42, 1); L = 13
    for a in range(-L, L + 1):
        u = a / L; ry = 15 * math.sqrt(max(0, 1 - ((u + .35) / .66) ** 2)) if u < -.35 else 15 * (1 - smooth(-.35, 1.05, u)) + 1.5
        for i in range(-6, 7):
            for j in range(-6, 7):
                rr = math.hypot(i * q, j * q)
                if (ry - q * 1.05 < rr <= ry) or (a == -L and rr <= ry): WH.append((Vector((a * q, j * q, i * q)), (.75, .92, 1) if j * q < -ry * .45 else body))
    for s_ in (-1, 1):
        for k in range(7):
            for w_ in range(4 - k // 3): WH.append((Vector(((L + w_ + k * .6) * q, q * .4 * k, s_ * (k + .4) * q)), (.25, .55, 1)))        # tail flukes
        for k in range(7):
            for w_ in range(3): WH.append((Vector(((-5 + w_ + k * .75) * q, -8 - k * .9, s_ * (13 + k * q))), (.25, .55, 1)))                 # side fins
        for e_ in ((0, 0), (1, 0), (0, 1), (1, 1)): WH.append((Vector(((-9.4 + e_[0] * .8) * q, -1 + e_[1] * 2.1, s_ * 13.2)), (1, .75, .2)))      # eye
whale(); WHO = [(box((2.05,) * 3, 'holo', c, .3), p, rnd.uniform(0, 6)) for p, c in WH]
haze((420, 330, 560), T(0, 120, -100), .0011, (1, .82, .9))
light('SUN', (1, .62, .42), 2.6, aim((90, 70, -260), (0, 60, 0))); light('SUN', (.5, .55, 1), .8, aim((-40, 200, 120), (0, 0, 0)), shadow=False)
CAM_P = [(0, (4, 246, 118)), (1.5, (-3, 212, 62)), (2.6, (2, 162, 6)), (3.6, (0, 112, -46)), (4.7, (3, 104, -104)), (5.8, (0, 112, -162)), (7, (0, 116, -186))]
CAM_Q = [(0, (0, 178, 0)), (1.5, (0, 150, -10)), (2.6, (0, 112, -60)), (3.6, (0, 100, -130)), (4.7, (0, 108, -200)), (5.8, (0, 122, -300)), (7, (0, 124, -300))]
def city(t):
    for k, c in enumerate(TRAIN): c.matrix_world = UP @ T(-105 + 62 * t - k * 22.4, TY + math.sin(t * 3 + k) * .2, TZ)
    for c, d, z0, x, y, v in CARS: z = (z0 + v * t) % 460; c.matrix_world = UP @ T(x, y + math.sin(t * 2 + z0) * .8, 130 - z if d > 0 else z - 330) @ R(0, 0 if d > 0 else math.pi, 0)
    p, q = spline(CAM_P, t), spline(CAM_Q, t); base = T(20 - 6 * t, 104 + math.sin(t * 1.6) * 2, -132) @ R(0, .5, .08 * math.sin(t * 1.6))
    for o, a, ph in WHO:
        b = a.copy(); u = max(0, (a.x + 5) / 45); b.y += math.sin(t * 3.2 - a.x * .06) * 6 * u * u
        if a.x < 5 and abs(a.z) > 14: b.y += math.sin(t * 2.4) * (abs(a.z) - 13) * .4
        w_ = base @ b; d = w_ - p; l = d.length; push = max(0, 1 - l / 17) ** 1.5; w_ += d.normalized() * push * 15; o.matrix_world = UP @ Matrix.Translation(w_) @ R(push * 4 + ph * push, push * 5, 0)
    flick = 1 if t > 5.15 else .5 if 4.9 < t < 4.98 or 5.05 < t < 5.1 else .001
    for k, o in enumerate(TITLE): c = (1, .72, .15) if k == 4 else (1, .93, .8); o.color = (*(v * flick for v in lin(c)), 1)
    shoot(p, q, 62, 60, 11, roll=.12 * math.sin(t * 1.25) * (1 - smooth(5, 6, t)))

# ================================================= 2B and 2C  the bedroom, and the pipe under it
SKINS = ((.95, .76, .57), (.78, .53, .34), (.47, .31, .2)); FY = 30.0
def bed(x, y, z, cover, wood=(.62, .42, .28), s=1.0):
    box((7 * s, .8, 4.2 * s), 'plastic', wood, .12, T(x, y + .9, z)); box((.5, 3.4, 4.4 * s), 'plastic', wood, .15, T(x - 3.6 * s, y + 1.7, z)); box((.5, 2, 4.4 * s), 'plastic', wood, .15, T(x + 3.6 * s, y + 1, z))
    box((6.7 * s, .8, 3.9 * s), 'knit', (.94, .94, .98), .25, T(x, y + 1.6, z)); box((1.7, .7, 2.8), 'knit', (1, 1, 1), .3, T(x - 2.4 * s, y + 2.2, z))
    return box((4.6 * s, 1.5, 4.3 * s), 'knit', cover, .4, T(x + 1.1 * s, y + 2.15, z))
def girl_():
    a = Avatar('girl', SKINS[1], (.98, .62, .74), (.98, .62, .74), (.36, .2, .12), (1, .3, .68), cloth='cloth', shoe=SKINS[1])
    for q in (-1, 1):
        a.add('Hair', (.5, .5, .5), (q * .9, .0, .1), 'hair', (.36, .2, .12), bevel=.12); a.add('Hair', (.42, .8, .42), (q * 1.02, -.6, .1), 'hair', (.36, .2, .12), (0, 0, q * .15), .12); a.add('Hair', (.2, .3, .56), (q * .72, .0, .1), 'plastic', (1, .85, .3), bevel=.05)
        a.add('Hair', (.62, .34, .2), (q * .33, -.1, -.62), 'hair', (.36, .2, .12), (0, 0, q * .22), .07); a.add('Hair', (.2, .9, .9), (q * .62, -.35, .2), 'hair', (.36, .2, .12))
    a.add('Hair', (.4, .4, .5), (.1, .3, .2), 'hair', (.36, .2, .12), (.3, .2, .3), .1); a.add('Torso', (2.03, .16, 1.03), (0, -.9, 0), 'cloth', (.9, .45, .6), bevel=.04)
    for y in (-.25, -.6): a.add('Torso', (.14, .14, .08), (0, y, -.52), 'plastic', (1, 1, 1), bevel=.03)
    return a
def room(y, wall, floor=(.56, .38, .26), door=False, x0=-9, x1=9):
    box((18, .9, 11), 'pave' if False else 'plastic', floor, .05, T(0, y - .45, -1.5)); box((18.6, .35, .4), 'wall', (.32, .3, .42), .08, T(0, y - .45, 4.15))
    for k in range(-8, 9, 2): box((.05, .03, 11), 'plastic', tuple(v * .6 for v in floor), 0, T(k, y + .005, -1.5))
    if door:
        wx = -2.6                                                                       # back wall with a window (left) and a doorway (right)
        for w_, h_, x, yy in ((4.1, 10, -6.95, 5), (4.6, 3, -2.6, 1.5), (4.6, 2.6, -2.6, 8.7), (2.6, 10, 1.0, 5), (4.0, 2.6, 4.3, 8.7), (2.7, 10, 7.65, 5)): box((w_, h_, .6), 'wall', wall, .02, T(x, y + yy, -6.9))
        for a, b, w_, h_ in ((-2.6, 3, 5, .35), (-2.6, 7.4, 5, .35), (-2.6, 5.2, .22, 4.4), (-4.9, 5.2, .35, 4.6), (-.3, 5.2, .35, 4.6), (-2.6, 5.2, 4.5, .2)): box((w_, h_, .9), 'plastic', (.96, .95, .92), .06, T(a, y + b, -6.8))
        for a, b, w_, h_ in ((2.3, 3.7, .4, 7.6), (6.3, 3.7, .4, 7.6), (4.3, 7.5, 4.4, .4)): box((w_, h_, 1), 'plastic', (.96, .95, .92), .06, T(a, y + b, -6.8))
        box((3.6, 7.2, .25), 'plastic', (.95, .72, .45), .08, T(6.2, y + 3.6, -4.9) @ R(0, 1.45)); box((8, 10, .5), 'wall', (1, .88, .68), .02, T(5.9, y + 5, -13)); box((8, .9, 6), 'plastic', floor, .02, T(5.9, y - .45, -10)); box((.5, 10, 6), 'wall', (1, .88, .68), .02, T(1.9, y + 5, -10.2)); box((3, 3.6, .2), 'plastic', (.35, .6, .8), .1, T(3.4, y + 5.6, -12.7))
    else: box((18, 10, .6), 'wall', wall, .02, T(0, y + 5, -6.9))
    for q in (-1, 1): box((.7, 10, 11), 'wall', tuple(v * .92 for v in wall), .02, T(q * 9.1, y + 5, -1.5))
    box((18, .5, .25), 'plastic', (.94, .92, .96), .05, T(0, y + .25, -6.5)) if not door else None
use('home')
room(FY, (.60, .52, .80), door=True); COVER = bed(-4.4, FY, -2.2, (.98, .78, .35)); box((18.2, .6, 11), 'wall', (.4, .37, .5), .05, T(0, FY + 10.2, -1.5))
box((2, 2.4, 2), 'plastic', (.98, .97, .95), .12, T(.9, FY + 1.2, -4.2)); box((.9, .2, .9), 'plastic', (.98, .75, .3), .05, T(.9, FY + 2.5, -4.2)); NL = box((1, 1.1, 1), 'lamp', (1, .78, .45), .2, T(.9, FY + 3.4, -4.2))
box((5.6, .14, 4.6), 'knit', (.95, .5, .6), .05, T(3, FY + .07, 1)); [box((q, q, q), 'plastic', c, .1, T(x, FY + q / 2 + yy, z) @ R(0, a)) for q, c, x, yy, z, a in ((1, (.3, .7, 1), 5.8, 0, -1, .3), (1, (1, .75, .2), 6.9, 0, -.6, -.2), (.9, (.4, .85, .5), 6.3, 1, -.8, .5))]
for k, c in enumerate(((1, .85, .3), (.5, .85, 1), (1, .6, .75))): box((.9, .9, .15), 'plastic', c, .1, T(-7.6 + k * 1.3, FY + 7.4 - (k % 2) * .6, -6.5) @ R(0, 0, .785))
bear = box((1, 1.1, .8), 'knit', (.72, .5, .32), .25, T(5.2, FY + .6, 1.6) @ R(0, 2.8)); box((.95, .85, .8), 'knit', (.72, .5, .32), .22, T(0, .9, 0), bear); [box((.35, .35, .2), 'knit', (.6, .4, .25), .1, T(q * .38, 1.4, 0), bear) for q in (-1, 1)]; [box((.12, .14, .05), 'plastic', (.05, .04, .05), .02, T(q * .2, 1.0, -.41), bear) for q in (-1, 1)]
GIRL = girl_()
use('day')
FATHER = Avatar('father', SKINS[1], (.30, .52, .78), (.30, .28, .34), (.24, .14, .1), (1, .62, .2), cloth='cloth', shoe=(.4, .26, .18)); F = FATHER
for q in (-1, 1): F.add('Hair', (.22, .8, .9), (q * .62, -.3, .15), 'hair', (.24, .14, .1)); F.add('Torso', (.7, .3, .12), (q * .42, .86, -.5), 'cloth', (.92, .92, .95), (0, 0, q * .3), .05)
F.add('Hair', (1.2, .4, .5), (.05, .18, -.45), 'hair', (.24, .14, .1), (0, 0, .12), .12); F.add('Hair', (.9, .35, .6), (-.1, .36, .1), 'hair', (.24, .14, .1), (0, 0, -.1), .12); F.add('Torso', (2.04, .2, 1.04), (0, -.9, 0), 'plastic', (.3, .2, .14), bevel=.04)
MUG = F.add('HandR', (.7, .8, .7), (0, -.45, -.2), 'plastic', (.96, .94, .9), (-1.45, 0, 0), .1); box((.56, .06, .56), 'plastic', (.25, .13, .08), .02, T(0, .4, 0), MUG); box((.2, .5, .5), 'plastic', (.96, .94, .9), .08, T(.42, 0, 0), MUG)
box((40, 24, .5), 'sign', (.62, .82, 1), 0, T(-6, FY + 6, -40))                                # bright morning sky; far towers in front of it
for k in range(9): box((rnd.uniform(4, 7), rnd.uniform(6, 22), 4), 'wall', (.62, .60, .78), .2, T(-22 + k * 4.6, FY - 1, -30 - rnd.uniform(0, 6)))
SUNW = light('AREA', (1, .82, .56), 5200, aim((-6, FY + 13, -17), (-2.4, FY + 2, -1)), 3); light('AREA', (.72, .84, 1), 420, aim((-1, FY + 8, 13), (-1, FY + 3, -3)), 9, False); light('AREA', (1, .86, .66), 1100, aim((4.5, FY + 9, -9), (4.4, FY + 3, -7)), 3); light('AREA', (1, .9, .76), 240, aim((1.5, FY + 7, 2), (4.4, FY + 4, -6.4)), 3)
use('night')
box((40, 24, .5), 'wall', (.05, .06, .16), 0, T(-6, FY + 6, -40)); [box((5, rnd.uniform(8, 22), 4), 'tower', (.16, .17, .3), .2, T(-22 + k * 5, FY - 1, -30)) for k in range(9)]
light('AREA', (1, .62, .72), 90, aim((-6, FY + 7, 1.5), (-5, FY + 2.6, -2.2)), 2); NLL = light('POINT', (1, .72, .42), 260, T(.9, FY + 4.6, -3), .8); light('AREA', (.42, .5, 1), 260, aim((-2.6, FY + 7, -9), (-2.5, FY + 2, 0)), 4); light('AREA', (.5, .5, 1), 200, aim((-1, FY + 7, 13), (-2, FY + 2, -3)), 8, False)
# neighbours below, each asleep with a dream of their own colour
OTH = [((.35, .62, .66), (.30, .68, 1), (.25, .62, .5)), ((.74, .52, .42), (.35, 1, .62), (.85, .4, .3))]; PIPES, NB = [], []
for i, (wc, dc, cc) in enumerate(OTH):
    y = FY - 10.4 * (i + 1); room(y, wc); bed(-4.4, y, -2.2, cc); a = Avatar('extra', SKINS[(i * 2) % 3], cc, (.3, .3, .4), ((.15, .1, .1), (.85, .7, .35))[i], dc); a.pose(T(-3.7, y + 2.6, -2.2) @ R(0, -math.pi / 2) @ R(math.pi / 2), 1, 'sleep', 'sleep'); box((1.6, 2.2, 1.6), 'plastic', (.9, .88, .84), .1, T(1, y + 1.1, -4)); box((.8, 1, .8), 'lamp', (1, .8, .5), .15, T(1, y + 2.8, -4)); NB.append(a)
    light('POINT', (1, .76, .5), 300, T(1.5, y + 6, -1.5), 1); box((3, 5, .3), 'plastic', (.4, .28, .2), .1, T(6.4, y + 2.6, -6.4)); [box((.5, .9 + rnd.random() * .4, .2), 'plastic', rnd.choice(NEON), .03, T(5.3 + k * .55, y + yy, -6.2)) for k in range(5) for yy in (1, 2.6, 4.2)]
    PIPES.append((dc, [Vector(v) for v in ((-3.7, y + 3.6, -2.2), (-1, y + 5, -.5), (3, y + 4.4, 2.5), (6.6, y + 3.4, 4.9), (6.6, y, 4.9))]))
box((18.6, 9.4, 11), 'wall', (.2, .19, .3), .1, T(0, FY - 20.8 - 5.6, -1.5)); [box((4.6, 5.4, .4), 'window', (1, .84, .58), .05, T(x, 4.0, 4.1)) for x in (-5.6, 0)]; box((13, .5, 3), 'plastic', (.9, .3, .55), .1, T(-2.8, 7.4, 5.2) @ R(.16))
for q in (-1, 1): box((26, 80, 11), 'tower', (.2, .19, .32), .2, T(q * 22.6, 38, -1.5))
box((90, 1, 60), 'road', (0, 0, 0), 0, T(0, -.52, 42)); box((90, 1.1, 9), 'pave', (.42, .42, .55), .1, T(0, -.35, 8.5)); [box((5, .06, .6), 'plastic', (.85, .86, .95), 0, T(x, .02, 24)) for x in range(-40, 41, 11)]
# glass pipe with the pink light in it, and the street light it feeds
P0 = Vector((-3.55, FY + 3.5, -2.2)); PATH = [P0, P0 + Vector((.7, 1.3, .8)), Vector((0, FY + 4.4, 1.6)), Vector((4, FY + 2.6, 3.8)), Vector((6.6, FY + .6, 4.9)), Vector((6.6, FY - 1, 4.9)), Vector((6.6, .7, 4.9)), Vector((6.6, .45, 10.6)), Vector((3.2, .45, 11.6)), Vector((3.2, 1.2, 11.6)), Vector((3.2, 13.2, 11.6))]
def sample(path, step):
    out = []
    for a, b in zip(path, path[1:]):
        n = max(1, int((b - a).length / step)); out += [a.lerp(b, k / n) for k in range(n)]
    return out + [path[-1]]
def soften(p, n):
    for _ in range(n): p = [p[0]] + [(p[k - 1] + p[k] * 2 + p[k + 1]) / 4 for k in range(1, len(p) - 1)] + [p[-1]]
    return p
MAIN = soften(sample(PATH, .5), 6); DIST = [0.0]
for a, b in zip(MAIN, MAIN[1:]): DIST.append(DIST[-1] + (b - a).length)
def seg(a, b, w_, mat, col): d = b - a; return box((w_, w_, d.length + .05), mat, col, w_ * .2, Matrix.Translation((a + b) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4())
MAT['tube'] = glow('tube', 2.6); PINK = (1, .3, .68); THREAD = [seg(a, b, .26, 'tube', PINK) for a, b in zip(MAIN, MAIN[1:])]; HEAD = [box((.62, .62, .62), 'tube', (1, .55, .82), .1) for _ in range(14)]
mg = bpy.data.materials.new('pipeglass'); mg.use_nodes = True; pg = mg.node_tree.nodes['Principled BSDF']; pg.inputs['Alpha'].default_value = .16; pg.inputs['Roughness'].default_value = .08; pg.inputs['Base Color'].default_value = (.7, .85, 1, 1); mg.surface_render_method = 'BLENDED'; MAT['pipeglass'] = mg
for a, b, w_ in ((Vector((6.6, FY + 1.2, 4.9)), Vector((6.6, .4, 4.9)), 1.1),): o = seg(a, b, w_, 'pipeglass', (1, 1, 1)); o.visible_shadow = False
for y in (FY + 1.2, FY - 4, FY - 9.6, FY - 14.6, FY - 20, 5, 1.0): box((1.6, .5, 1.6), 'metal', (.75, .6, .35), .1, T(6.6, y, 4.9)); 
SIDE = [(dc, soften(sample(p, .5), 5)) for dc, p in PIPES]; STH = [(seg(a, b, .2, 'tube', dc), k) for dc, p in SIDE for k, (a, b) in enumerate(zip(p, p[1:]))]
box((.7, 13.4, .7), 'metal', (.45, .47, .58), .1, T(3.2, 6.9, 11.6)); box((1.6, 1.2, 1.6), 'metal', (.35, .36, .46), .15, T(3.2, .8, 11.6)); box((4.4, .5, 1), 'metal', (.45, .47, .58), .1, T(1.6, 13.7, 11.6)); BULB = box((3, .8, 1.7), 'lamp', (.05, .05, .07), .15, T(.4, 13.2, 11.6))
LAMP = light('SPOT', (1, .42, .72), 0, aim((.4, 12.6, 11.6), (.2, 0, 12.4)), .6); LAMP.data.spot_size = math.radians(120); LAMP.data.spot_blend = .7; LAMP2 = light('POINT', (1, .42, .72), 0, T(.4, 11.4, 13), 1.2, False)
RUNL = light('POINT', (1, .35, .7), 0, T(0, 0, 0), .5, False); light('SUN', (.5, .55, 1), .5, aim((30, 60, 60), (0, 0, 0)))
haze((60, 34, 50), T(0, 16.8, 30.5), .006, (.75, .75, 1))
GIRLBED = T(-4.2, FY + 2.42, -2.2) @ R(0, -math.pi / 2) @ R(math.pi / 2)
def night(t):
    u = t - CUT1; br = math.sin(t * 2.2); g = smooth(0.0, 4.65, u); total = DIST[-1]
    head = total * (0 if u < .7 else (smooth(.7, 4.6, u) * .35 + .65 * min(1, (u - .7) / 3.9)))
    GIRL.pose(GIRLBED, .7, 'sleep', 'sleep', head=(.12, .1, .08), armL=(.1, .35), armR=(.2, .3)); GIRL.part['Dream'].color = (*(v * (1.1 + .9 * max(0, math.sin(u * 5))) * (1 - .45 * smooth(3, 5, u)) for v in lin(PINK)), 1)
    COVER.matrix_world = UP @ T(-1.65, FY + 2.32 + br * .04, -2.2)
    for o, d in zip(THREAD, DIST): o.hide_render = d > head; w_ = 1 + .35 * math.sin(d * 1.1 - t * 14); o.scale = (w_, w_, 1)
    def at(d):
        k = next((i for i in range(len(DIST) - 1) if DIST[i + 1] >= d), len(DIST) - 2); return MAIN[k].lerp(MAIN[k + 1], min(1, (d - DIST[k]) / max(1e-6, DIST[k + 1] - DIST[k])))
    for k, o in enumerate(HEAD):
        d = head - k * .75; o.hide_render = d <= 0 or head >= total - .01; p = at(max(0, d)); s_ = max(.2, 1 - k * .055); o.matrix_world = UP @ Matrix.Translation(p + Vector((math.sin(k * 2.4 + t * 9) * .22, math.cos(k * 1.7 + t * 8) * .22, .1)) * (k > 0)) @ R(t * 6 + k, t * 5) @ Matrix.Diagonal((s_, s_, s_, 1))
    p = at(head); RUNL.matrix_world = UP @ Matrix.Translation(p + Vector((0, .2, 1))); RUNL.data.energy = 130 * (u > .7) * (head < total - .01)
    for o, k in STH: w_ = 1 + .5 * math.sin(k * .9 - t * 13); o.scale = (w_, w_, 1)
    on = smooth(4.62, 4.72, u) * (1 - .8 * (4.78 < u < 4.84)); BULB.color = (*(.002 + v * on for v in lin((1, .55, .8))), 1); LAMP.data.energy = 16000 * on; LAMP2.data.energy = 900 * on
    # camera: beside the bed, down past the neighbours, out to the street
    foll = smooth(.9, 1.9, u); end = smooth(2.9, 4.5, u); py = at(min(total, head)).y if u < 3.8 else 0
    a = Vector((-3.9 + .2 * u, FY + 8.3, 2.6)); b = Vector((2.6, max(9, py + 1.5), 28)); c = Vector((-2.5, 5.2, 36)); q0 = Vector((-4.35, FY + 2.4, -2.0)); q1 = Vector((1.5, max(6, py - .5), 1)); q2 = Vector((1.2, 8.2, 11))
    pos = a.lerp(b, foll).lerp(c, end); tgt = q0.lerp(q1, foll).lerp(q2, end); shoot(pos, tgt, mix(mix(46, 52, foll), 44, end), None if u < 1.3 else (pos - p).length if u < 4 else (pos - Vector((3, 8, 11.6))).length, 2.2 if u < 1 else 5.6)
def day(t):
    COVER.matrix_world = UP @ T(-2.2, FY + 2.2, -2.2) @ R(0, 0, 0)
    br = math.sin(t * 2.4) * .015; blink = t % 2.6 > 2.5; scr = math.sin(t * 17) * .13 * (13.3 < t < 15.4)
    up = smooth(12.8, 13.35, t); tof = smooth(14.3, 14.9, t); yaw = mix(-2.85, -2.65, tof) if t < CUT4 else -2.0; droop = smooth(18.4, 19.2, t)
    GIRL.pose(T(-5.35, FY + 2.95 + br, -2.0) @ R(0, yaw + .35) @ R(-.12 * (1 - up)), .7, 'blink' if blink else 'l' if t < 14.2 else 'r', talk('g1', t, 'smile' if t < 17.9 else 'sad'), head=(.05 + .1 * math.sin(t * 1.4) - .22 * droop, -.1 + .5 * tof * (t < CUT3), .14 * math.sin(t * 1.1 + 1)), armR=(2.95 + scr * .5, -.34 + scr) if t < CUT3 else (.5, .05), armL=(.55, .05), legL=(1.45, .05), legR=(1.45, .05))
    GIRL.part['Dream'].color = (*(v * .55 for v in lin(PINK)), 1); sip = smooth(18.0, 18.6, t)
    nod = .05 + .05 * math.sin(t * 4) * (AT['f1'] < t < 18.9); FATHER.pose(T(4.2, FY + 3 + br, -6.6) @ R(0, math.pi - .5) @ R(0, 0, .07), 1, 'blink' if (t + 1) % 2.9 > 2.8 else 'l' if t < 17.6 else 'c', talk('f1', t), head=(-.12 + nod, -.1, .1), armR=(1.35 + .1 * math.sin(t * 2), -.2), armL=(.12, .12), legL=(.1, 0), legR=(-.06, .04))
    if t < CUT3: x = (t - CUT2) / 2.75; shoot((-1.3 - .5 * x, FY + 4.6, 5.2 - .9 * x), (-5.0, FY + 3.75, -2.0), 40, None, 2.4)
    elif t < CUT4: x = (t - CUT3) / 3; shoot((1.6 + .3 * x, FY + 4.9, 2.6 - 1.2 * x), (4.15, FY + 4.05, -6.6), 40, None, 2.8)
    else: x = (t - CUT4) / .75; shoot((-8.1, FY + 5.0 , 2.7 - .3 * x), (-1.4, FY + 3.4, -5), 58, 5.6, 4)
def show(f):
    t = f / 30
    if t < CUT1: only('city'); sky((1.0, .40, .30), (.48, .20, .42), (.07, .09, .32)); ev.volumetric_end = 420; city(t)
    elif t < CUT2: only('home', 'night'); sky((.10, .07, .22), (.05, .05, .16), (.01, .012, .05)); ev.volumetric_end = 90; NL.color = (*lin((1, .78, .45)), 1); night(t)
    else: only('home', 'day'); sky((.75, .85, 1), (.55, .72, 1), (.35, .55, .95), .55); NL.color = (.5, .4, .3, 1) if False else (.04, .035, .03, 1); day(t)
if __name__ == '__main__': run(show)

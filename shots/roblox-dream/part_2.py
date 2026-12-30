# ================================================================ the shaft and the Dream Engine (scenes 9, 14, 15, 16, 19)
@build('heap')
def _():
    r_ = random.Random(9); [box((r_.uniform(3, 5), r_.uniform(1.2, 1.8), r_.uniform(3, 4)), 'knit', r_.choice(((.95, .9, .85), (.8, .7, .9), (.7, .82, .92), (.95, .8, .7))), .5, T(r_.uniform(-9, 9), -166 + r_.uniform(0, 3), r_.uniform(-9, 9)) @ R(r_.uniform(-.3, .3), r_.uniform(0, 6), r_.uniform(-.3, .3))) for _ in range(70)]; box((50, 2, 50), 'pave', (.3, .3, .38), 0, T(0, -168, 0)); [box((.5, 5, .5), 'metal', (.8, .6, .3), .05, T(8 + a, -52, -13 + b)) for a in (-2, 2) for b in (-1, 1)]; box((5, .5, 3), 'plastic', (.95, .7, .25), .1, T(8, -49.6, -13)); box((2, 8, .5), 'plastic', (.3, .7, .9), .1, T(-9, -54, -13) @ R(.6)); [box((1.4, .3, 1), 'plastic', (.9, .4, .5), .1, T(x, -55, -14)) for x in (-3, 3)]
@shot('9A', 'hole', 'heap')
def _(t, u):
    sky((.012, .008, .025), (.02, .02, .05), (.01, .01, .03)); [o.__setattr__('hide_render', True) for o, *_ in G['disc']]; ct = 2.3; q1 = min(t, ct); y = -20 - 34 * q1 - (6 * ease(ct, ct + .5, t) if t < 3.8 else 6 + 90 * (t - 3.8) + 20 * (t - 3.8) ** 2); y = max(y, -162.4); sw = math.sin((t - ct) * 3.4) * .5 * ease(ct, ct + .5, t) * (t < 3.8); land = y <= -162.4
    if t < ct or t > 3.8: K_.do((0, 0, 0), M=T(1.7, y + 2, 0) @ R(t * 1.3, t, 0) if not land else T(1.8, -161.6, 0) @ R(0, PI, 0) @ R(PI / 2.4), kind='fall', emo='W'); LYRA.do((0, 0, 0), M=T(-1.8, y, 0) @ R(-t * 1.2, -t, 0) if not land else T(-1.9, -161.4, .5) @ R(0, PI, 0) @ R(PI / 2.4), kind='fall', emo='W')
    else: K_.do((0, 0, 0), M=T(.8 + sw * 2, y + 4, 0) @ R(0, PI, sw * .4), emo='W', armR=(3.0, .05), armL=(.4, .1), legL=(.4 * math.sin(t * 6), .1)); LYRA.do((0, 0, 0), M=T(.2 + sw * 6, y - 3.4, 0) @ R(0, PI, sw), emo='W', armR=(2.9, .1), armL=(1.2, .9), legR=(.4 * math.sin(t * 6), .1)); CABLE.set([K_.hand('R'), (1.4, y + 14, 0), (4, y + 40, -3)])
    K_.windw = V((.2, 1, .1)) if t < ct else None; scarf_link(.1); rl = t * .35; e_ = hit(t, NOW['d'] - .3, .6); PT[0].at((0, y + 7, 8), None, (.75, .8, 1), 900, 1.5); PT[1].at((0, y - 18, 0), None, (.5, .7, 1), 3000, 2); WHT.set(lambda i: (V((mix(-16, 16, hash_(i)), y - 20 + ((hash_(i, 1) * 40 + t * 60) % 40), mix(-16, 4, hash_(i, 2)))), .35, i) if i < 60 and not land else None); shoot(V((math.sin(rl) * 11, y + 5, math.cos(rl) * 11)) + shk(t, .08 + e_), (0, y + .6, 0), 62, None, 5, roll=.25 * math.sin(t * 1.4))
CABLE = Rope(12, .5, .5, (.86, .88, .95), 'plastic')
ENG = {}
@build('engine')
def _():
    r_ = random.Random(10); G['tiles'] = []
    for x in range(-9, 10):
        for z in range(-9, 8): o = box((5.7, 1, 5.7), 'hcube', (.09, .10, .15), .12, T(x * 5.9, -.5, z * 5.9)); G['tiles'].append((o, V((x * 5.9, 0, z * 5.9))))
    RC = V((0, 33, -62)); G['ringL'] = []
    for a in range(56):
        q = a / 56 * 2 * PI
        for R_, w_, c, m, zz in ((30, 5.5, (.42, .44, .54), 'metal', 0), (34.5, 3.4, (.24, .25, .34), 'metal', -1.4), (26.2, 1.0, (.8, .92, 1), 'neon', 1.6)):
            o = box((R_ * 2 * PI / 56 * 1.03, w_, 7 if m == 'metal' else 2), m, c, .25, T(RC.x, RC.y, RC.z + zz) @ R(0, 0, q) @ T(0, R_, 0))
            if m == 'neon': G['ringL'].append((o, q))
        if a % 4 == 0: box((3.4, 9, 9), 'metal', (.6, .45, .3), .3, T(*RC) @ R(0, 0, q) @ T(0, 33, 0))
    G['port'] = disc(25.5, .3, 'portal', (1, 1, 1), T(RC.x, RC.y, RC.z), 40); box((34, 7, 16), 'metal', (.3, .31, .4), .4, T(0, 1.5, -62)); [box((22 - k * 3, 1.2, 3), 'pave', (.5, .5, .6), .1, T(0, .4 + k * 1.1, -48 - k * 2.6)) for k in range(4)]
    G['gate'] = [box((3.2, 9, .8), 'car', (.55, .58, .7), .2, T(q * 1.65, 4.6, -36)) for q in (-1, 1)]; [box((1.6, 11, 2), 'metal', (.4, .42, .52), .2, T(q * 4.3, 5.4, -36)) for q in (-1, 1)]; box((10.4, 1.8, 2), 'metal', (.4, .42, .52), .2, T(0, 11.4, -36)); G['gl'] = box((6, .5, 2.2), 'neon', (.5, .85, 1), .1, T(0, 10.2, -36))
    for k in range(34): a = r_.uniform(-1.25, 1.25); x, y = math.sin(a) * r_.uniform(40, 70), 36 + math.cos(a) * r_.uniform(34, 56); p0 = V((math.sin(a) * 34, 33 + math.cos(a) * 34, -63)); pts = [p0, V((x * .8, y * .95, -60 + r_.uniform(-6, 10))), V((x * 1.3, y + 16, -40 + r_.uniform(-25, 40)))]; P = [pts[0].lerp(pts[1], j / 5).lerp(pts[1].lerp(pts[2], j / 5), j / 5) for j in range(6)]; [seg_(P[j], P[j + 1], r_.uniform(1.4, 2.2), 'plastic', r_.choice(((.86, .88, .94), (.75, .78, .86), (.5, .36, .28)))) for j in range(5)]
    for s_ in (-1, 1): [box((9, r_.uniform(30, 80), 12), 'wall', r_.choice(((.2, .2, .28), (.24, .2, .26))), .5, T(s_ * (60 + r_.uniform(-3, 5)), 20, z)) for z in range(-90, 50, 12)]; box((3, 1, 110), 'metal', (.5, .36, .26), .1, T(s_ * 42, 16, -20)); [box((.5, 17, .5), 'metal', (.45, .32, .24), .05, T(s_ * 42, 8, z)) for z in range(-70, 40, 14)]
    [box((14, r_.uniform(30, 90), 8), 'wall', (.18, .18, .26), .5, T(x, 30, -100)) for x in range(-70, 71, 14)]; G['ceil'] = []
    for x in range(-5, 6):
        for z in range(-6, 4): o = box((13.6, r_.uniform(8, 14), 13.6), 'wall', (.2, .19, .27), .4); G['ceil'].append((o, V((x * 13.4, 84 + r_.uniform(-3, 3), z * 13.4)), r_.random()))
    G['plate'] = disc(3.6, 1.0, 'metal', (.78, .8, .9), T(0, .5, -14)); G['pring'] = disc(3.9, .5, 'neon', (.6, .88, 1), T(0, .35, -14)); G['sock'] = box((1.4, .1, 1.4), 'glass', (.02, .02, .03), .04, T(0, 1.02, -14)); box((1.9, .08, 1.9), 'metal', (.35, .36, .44), .02, T(0, 1.01, -14)); G['beam2'] = disc(2.7, 84, 'beam', (1, 1, 1), T(0, 42, -14), 32); G['beam2'].visible_shadow = False
    G['el'] = light('AREA', (.75, .88, 1), 0, aim((0, 34, -56), (0, 4, 0)), 40); light('AREA', (.5, .6, 1), 9000, aim((-30, 60, 30), (0, 0, -20)), 40); light('AREA', (1, .7, .45), 5200, aim((40, 30, 20), (0, 0, -20)), 26); G['al'] = light('SPOT', (1, .6, .15), 0, aim((0, 60, 0), (0, 0, -20)), 1); G['al'].data.spot_size = 1.0; haze((130, 110, 150), T(0, 46, -30), .0035, (.8, .88, 1))
def GA():
    if 'ga' not in G: q = UP.inverted(); G['ga'] = [o for o in SETS['engine'].objects if abs((q @ o.matrix_basis).translation.z + 36) < .3 and abs((q @ o.matrix_basis).translation.x) < 6 and (q @ o.matrix_basis).translation.y < 14 and o.type == 'MESH']
    return G['ga']
ghost_('beam', (.8, .92, 1), .22, .05); MAT['beam'].surface_render_method = 'BLENDED'; ghost_('ray', (1, 1, 1), 1.2, .07); MAT['ray'].surface_render_method = 'BLENDED'
def engine(power=.5, port=0.0, near=None, alarm=0.0, gate=0.0, beam=0.0, crumble=None, plate=1.0):
    t = NOW['t']; [o.__setattr__('hide_render', NOW['id'] not in ('9B', '9C', '9D')) for o in GA()]; sky((.03, .03, .05), (.03, .03, .06), (.02, .02, .05)); ev.volumetric_end = 160
    for o, p in G['tiles']: d = (p - V(near)).length if near is not None else 99; k = max(0, 1 - d / 11) if near is not None else 0; o.color = (*[mix(a, b, min(1, k * 1.5)) for a, b in zip((.009, .011, .02), (.45, .75, 1))], k * .8)
    for o, q in G['ringL']: on = (q / (2 * PI)) < power; fl = 1 if on else .02; o.color = (*(v * fl * (1 - .75 * alarm * (math.sin(t * 9) > .2)) for v in lin((.75, .9, 1))), 1)
    G['port'].hide_render = port <= .01; G['port'].scale = (max(.01, port),) * 2 + (1,); PORTAL.inputs['Location'].default_value = (t * .8, t * .5, t * .3); PORTAL.inputs['Rotation'].default_value = (0, 0, t * .5); G['el'].data.energy = 9000 * power + 60000 * port; G['al'].data.energy = 160000 * alarm; G['al'].matrix_world = UP @ aim((0, 60, 0), (math.sin(t * 4) * 40, 0, -20 + math.cos(t * 4) * 40))
    for o, k in zip(G['gate'], (-1, 1)): o.matrix_world = UP @ T(k * (1.65 + 2.9 * gate), 4.6, -36)
    G['beam2'].hide_render = beam <= 0; G['beam2'].scale = (max(.01, beam),) * 2 + (1,); y = -1.6 * (1 - plate)
    for o, yy in ((G['plate'], .5), (G['pring'], .35), (G['sock'], 1.02)): m = o.matrix_basis.copy(); m.translation = UP @ V((0, yy + y, -14)); o.matrix_world = m
    for o, p, r_ in G['ceil']: q = max(0, (crumble or 0) - r_ * 2.2 - (0 if abs(p.x) < 30 and abs(p.z + 20) < 45 else 50)) if crumble is not None else 0; o.matrix_world = UP @ T(p.x, max(-20, p.y - 26 * q * q), p.z) @ R(q * r_ * 2, 0, q * (r_ - .5) * 2)
def dust(n=80, y0=70, at=(0, 0, -20), sp=30, k=1.0): t = NOW['t']; DUST.set(lambda i: (V((at[0] + mix(-22, 22, hash_(i)), y0 - ((t * sp + hash_(i, 1) * y0) % y0), at[2] + mix(-22, 22, hash_(i, 2)))), k * (.4 + hash_(i, 3)), i + t * 4) if i < n else None)
@shot('9B', 'engine')
def _(t, u):
    a = ease(2.0, 4.2, t); engine(.45); up = ease(.2, .9, t); K_.do((1.5, 0, 6), 0, 'sit', emo='w' if t < 1.6 else 'W', M=None, armL=(-.5, .3), armR=(-.5, .3), head=(-.15 * a, 0, 0)); LYRA.do((-1.6, 0, 6), 0, 'sit', emo='w' if t < 1.6 else 'W', armL=(-.5, .3), armR=(-.5, .3), head=(-.15 * a, 0, 0)); scarf_link(.6); lit((0, 2.4, 6), kp=230 * (1 - .6 * a), k=(.8, .92, 1), front=0, dist=6); PIL.used = True; ang = mix(0, PI, a); rd = mix(11.5, 13, a); shoot((math.sin(ang) * rd, mix(2.8, 4.6, a), 6 - math.cos(ang) * rd), (0, mix(2.0, 15, a), mix(6, -30, a)), mix(44, 62, a), None if a < .5 else 40, 5)
PIL = Auto(); rb.ROOT = SETS['cast']; PIL.o = [box((3.6, 1.5, 3.2), 'knit', c, .5, T(x, .4, z) @ R(.1, y, .1)) for x, z, y, c in ((3.6, 8, .4, (.95, .9, .85)), (-4, 8.6, 1, (.8, .7, .9)), (0, 9.4, .2, (.7, .82, .92)), (6, 5.5, 2, (.95, .8, .7)), (-6.2, 5, .7, (.95, .9, .85)))]; PIL.objs = lambda: PIL.o
@shot('9C', 'engine')
def _(t, u):
    z = mix(14, -14, min(1, t / 2.6)); g = ease(2.4, 3.3, t); engine(.5, 0, (0, 0, z - 2), gate=g); K_.do((0, 0, z), 0, 'walk' if t < 2.6 else 'idle', emo='W', head=(-.2, 0, 0)); PT[0].at((0, 5, -40), None, (.7, .9, 1), 3000 * g, 2); lit((0, 3, z), kp=120, front=PI, dist=7); shoot((mix(5, 2, u), 3.4, mix(26, 6, ease(0, .8, u))), (0, mix(20, 10, ease(0, .8, u)), -44), mix(62, 54, u), None, 9)
@shot('9D', 'engine')
def _(t, u):
    engine(.5); e = TL['9D']['lines'][0]['end']; s2 = t > e + .25; LYRA.do((-1.5, 0, 0), PI - .3 - .5 * ease(0, .6, t) * 0, 'idle', emo='W' if t < 1 else 'w', head=(0, .75 * ease(.1, .8, t), 0), look='r'); K_.do((1.7, 0, -.4), PI + .15, 'idle', emo='W' if not s2 else 'w', head=(0, -.3, 0), armL=(.5 + .5 * ease(e, e + .6, t), .1), armR=(.5 + .5 * ease(e, e + .6, t), .1)); K_.wind = V((.15, -.25, .5)); tx = LYRA if not s2 else K_; p = V((-1.5, 3.3, 0)) if not s2 else V((1.7, 3.3, -.4)); lit(p, kp=130, front=PI, k=(.95, .92, 1)); q = t if not s2 else t - e; shoot((p.x + .5, 3.5, 6.4 - .5 * q), p - V((0, .15, 0)), 40, None, 2.2)
@shot('9E', 'engine')
def _(t, u):
    L = TL['9E']['lines'][1]; op = pop(.8, t, 1.2); jt = L['end'] + .05; engine(1, op, (0, 0, -20), alarm=.0); dust(70, 80, (0, 0, -30), 34); r_ = ease(jt, jt + 1.3, t); z = mix(-32, -58, r_); y = 5.2 * min(1, r_ * 1.2) + 16 * math.sin(PI * min(1, r_)) * .9
    for A, x, e_ in ((K_, 1.6, 'a'), (LYRA, -1.6, 'j' if t > L['at'] else 'W')): r_ < .98 and A.do((x, y, z), (.5 if x > 0 else -.5) * (1 - r_) * (t < L['at'] - .3 or t > 0) * (1 if t < jt else 0) + (PI if t < jt - .2 else 0) * 0 + (PI * (1 - ease(jt - .4, jt, t))), 'idle' if t < jt else 'cheer', emo=e_, armL=(1.2, .1) if x > 0 and t > jt - .7 else None, armR=(1.2, .1) if x < 0 and t > jt - .7 else (2.4 + .2 * math.sin(t * 14), .4) if x < 0 and t > L['at'] else None)
    scarf_link(.5) if r_ < .98 else None; SPK.set(lambda i: (V((0, 33, -58)) + V((math.sin(i * 2.4) * (4 + 40 * (t - jt - 1.1) * hash_(i)), math.cos(i * 2.4) * (4 + 40 * (t - jt - 1.1) * hash_(i, 1)), 30 * (t - jt - 1.1) * hash_(i, 2))), 3, i + t * 5) if t > jt + 1.1 else None); lit((0, 3, -32), kp=200, front=PI, dist=7); c = ease(jt - .5, jt + .3, t); shoot((mix(3.5, 5, c), mix(3.4, 3.2, c), mix(-22.5, -14, c)), (0, mix(4.4, 17, c), mix(-34, -50, c)), mix(48, 64, c), None if t < jt else 40, 6)

# ================================================================ the place where dreams go (scenes 10-13)
def grass(x, y, z, r_, seed=1, trees=True):
    q = random.Random(seed); box((r_ * 2, 2.4, r_ * 1.8), 'pave', (.42, .85, .5), .6, T(x, y - 1.2, z)); [box((r_ * (1.7 - k * .45), 4, r_ * (1.5 - k * .4)), 'wall', ((.62, .44, .34), (.52, .36, .3), (.42, .3, .28))[k], .7, T(x + q.uniform(-1, 1), y - 4 - k * 3.6, z)) for k in range(3)]
    for k in range(int(r_ / 2.2) if trees else 0): a, d = q.uniform(0, 6.28), r_ * .75; tx, tz = x + math.sin(a) * d, z + math.cos(a) * d * .85; box((.9, 4, .9), 'wall', (.5, .34, .24), .1, T(tx, y + 2, tz)); [box((s_, s_ * .8, s_), 'plastic', q.choice(((1, .6, .78), (.7, .6, 1), (.5, .9, .8))), .6, T(tx + a_, y + 5 + b, tz)) for s_, a_, b in ((4, 0, 0), (2.8, .9, 2))]
CAST_ = []
@build('dream')
def _():
    r_ = random.Random(12); n0 = set(SETS['dream'].objects); box((66, 5, 44), 'knit', (.98, .97, 1), 2, T(0, -2.5, 0)); box((60, 3, 28), 'knit', (.55, .75, 1), 1.4, T(0, .3, 9)); [box((56, .3, 1.6), 'knit', c, .1, T(0, 1.9, z)) for z, c in ((1, (1, .8, .4)), (7, (1, .6, .75)), (13, (.6, .95, .8)))]; [box((20, 5, 9), 'knit', (1, .98, .96), 2.2, T(q * 14, 2, -15)) for q in (-1, 1)]; box((70, 22, 3), 'plastic', (.72, .5, .36), .8, T(0, 5, -23)); [disc(2.6, 7, 'plastic', (.62, .42, .3), T(q * 30, -9, s_ * 18), 14) for q in (-1, 1) for s_ in (-1, 1)]
    G['bed'] = [o for o in SETS['dream'].objects if o not in n0]; G['isl'] = []
    for x, y, z, r0 in ((-46, -16, -52, 13), (52, -8, -44, 15), (-84, 14, -130, 20), (22, -30, -92, 12), (96, 24, -120, 18), (-60, 30, -200, 24), (70, -26, 20, 12), (-66, -20, 30, 11), (10, 40, -210, 20), (130, 0, -200, 26)): n1 = set(SETS['dream'].objects); grass(x, y, z, r0, int(x + 200)); G['isl'] += [(o, z) for o in SETS['dream'].objects if o not in n1]
    # toast castle
    tc, cr = (.86, .62, .34), (.6, .36, .18); bx = -26; bz = -120; box((60, 6, 50), 'pave', (.96, .9, .72), .8, T(bx, -9, bz))
    def toast(w_, h_, d_, x, y, z): o = box((w_, h_, d_), 'wall', tc, .8, T(x, y, z)); CAST_.append((o, V((x, y, z)))); q = box((w_ + 1.2, 2.4, d_ + 1.2), 'wall', cr, .7, T(x, y + h_ / 2, z)); CAST_.append((q, V((x, y + h_ / 2, z))))
    [toast(9, 16, 9, bx + x, 2 + 8 * k + 0, bz + z) for x, z, n in ((-24, 18, 3), (24, 18, 3), (-24, -18, 4), (24, -18, 4), (0, -6, 5)) for k in range(n)]; [toast(12, 14, 5, bx + x, 1, bz + 20) for x in (-13, 13)]; [CAST_.append((box((3, 3, 1), 'soft', (1, .85, .3), .3, T(bx + x, y, bz + 21)), V((bx + x, y, bz + 21)))) for x, y in ((-13, 4), (13, 4), (0, 20))]; [(CAST_.append((box((.5, 9, .5), 'metal', (.7, .6, .4), .05, T(bx + x, 50, bz)), V((bx + x, 50, bz)))), CAST_.append((box((5, 3, .3), 'knit', (1, .85, .3), .1, T(bx + x + 2.6, 53, bz)), V((bx + x + 2.6, 53, bz))))) for x in (0,)]
    # rainbow with a train on it
    for k, c in enumerate(((1, .45, .55), (1, .7, .3), (1, .92, .4), (.45, .92, .55), (.4, .72, 1), (.68, .5, 1))): [box((3.0, 1.3, 7.4), 'soft', c, .1, T(70, -30, -120) @ R(0, .3, 0) @ R(0, 0, PI / 2 - a / 34 * PI) @ T(0, 74 - k * 1.3, 0) @ R(0, 0, 0) @ Matrix.Diagonal((2.45, 1, 1, 1))) for a in range(35)]
    G['dtr'] = [box((9, 5, 5), 'car', c, .8, T(0, 0, 0)) for c in ((1, .75, .3), (1, 1, 1), (.6, .85, 1), (1, 1, 1))]; [[box((1.6, 2, .2), 'neon', (1, .85, .5), .1, T(x, .6, q * 2.5), o) for x in (-2.6, 0, 2.6) for q in (-1, 1)] for o in G['dtr']]
    G['umb'] = [(disc(3.4, 3, 'plastic', c, T(0, 0, 0), 10, .2), V((40 + r_.uniform(-26, 26), r_.uniform(6, 44), -70 + r_.uniform(-22, 22))), r_.uniform(0, 6)) for c in [r_.choice(((1, .6, .75), (.6, .85, 1), (1, .85, .45), (.75, .6, 1), (.5, .95, .8))) for _ in range(16)]]; G['sea'] = []
    for x in range(-11, 12):
        for z in range(-11, 5): o = box((19.6, 8, 19.6), 'car', (.12, .5 + .06 * ((x + z) % 3), .85), .8); G['sea'].append((o, x * 19.6, z * 19.6 - 40))
    for k in range(40): a = r_.uniform(7, 16); box((a * 1.6, a * .6, a), 'wall', (1, .92, .97), 1.4, T(r_.uniform(-170, 170), r_.uniform(-70, -36), r_.uniform(-260, 60)))
    G['dl'] = [light('SUN', (1, .86, .74), 2.6, aim((60, 90, 70), (0, 0, 0))), light('SUN', (.8, .6, 1), 1.0, aim((-60, 40, -40), (0, 0, 0)), shadow=False), light('AREA', (1, .9, 1), 26000, aim((0, 70, 60), (0, 0, -10)), 60, False)]; haze((420, 210, 400), T(0, 20, -90), .0008, (1, .85, .95))
class Whale(Auto):
    def __init__(s):
        Auto.__init__(s); rb.ROOT = SETS['cast']; q = 2.2; s.c = []; n = 11
        for a in range(-n, n + 1):
            u = a / n; ry = 9.6 * math.sqrt(max(0, 1 - ((u + .3) / .72) ** 2)) if u < -.3 else 9.6 * (1 - smooth(-.3, 1.05, u)) + 1.2
            for i in range(-4, 5):
                for j in range(-4, 5):
                    rr = math.hypot(i * q, j * q)
                    if (ry - q < rr <= ry) or (abs(a) == n and rr <= ry): s.c.append((box((q * .96,) * 3, 'plastic', (.86, .93, 1) if j * q < -ry * .4 else (.28 + .05 * hash_(a * 9 + i, j), .5, .92), .3), V((a * q, j * q, i * q))))
        for g in (-1, 1): [s.c.append((box((q,) * 3, 'plastic', (.25, .45, .85), .3), V(((n + .6 + k * .7 + w_) * q, .3 * k * q, g * (k + .4) * q)))) for k in range(4) for w_ in range(2)]; [s.c.append((box((q,) * 3, 'plastic', (.25, .45, .85), .3), V(((-3 + k * .7 + w_) * q, -4 - k, g * (9 + k * q))))) for k in range(4) for w_ in range(2)]; s.c.append((box((1.5, 1.9, .8), 'plastic', (.05, .05, .1), .3), V((-14.5, .6, g * 8.7)))); s.c.append((box((.6, .6, .4), 'soft', (1, 1, 1), .1), V((-14.9, 1.1, g * 9.1))))
    def objs(s): return [o for o, _ in s.c]
    def do(s, M):
        s.used = True; t = NOW['t']
        for o, p in s.c: q = p.copy(); w = max(0, (p.x + 2) / 26); q.y += math.sin(t * 3 - p.x * .08) * 4 * w * w; q.y += math.sin(t * 2.4) * (abs(p.z) - 8.5) * .3 if abs(p.z) > 8.9 and p.x < 6 else 0; o.matrix_world = UP @ M @ Matrix.Translation(q)
_W = [None]
def whale_(M):
    if _W[0] is None: _W[0] = Whale()
    _W[0].do(M)
def rbow(a, lift=3.6): return T(70, -30, -120) @ R(0, .3, 0) @ R(0, 0, PI / 2 - a * PI) @ T(0, 74 + lift, 0)
def dream(dark_=0.0, tr=True, castle=None, bed=None, fight=None):
    t = NOW['t']; bed = (dark_ < 1) if bed is None else bed; fight = (dark_ >= 1) if fight is None else fight; [o.__setattr__('hide_render', not bed) for o in G['bed']]; [o.__setattr__('hide_render', False) for o, *_ in G['umb']]; [o.__setattr__('hide_render', fight and -150 < z < 0) for o, z in G['isl']]; [o.__setattr__('hide_render', fight and castle is None) for o, _ in CAST_]; k = 1 - dark_; sky(*[tuple(mix(a, b, dark_) for a, b in zip(c, d)) for c, d in (((1, .72, .80), (.16, .10, .22)), ((.62, .62, 1), (.08, .06, .16)), ((.22, .36, .95), (.02, .02, .07)))], strength=mix(.8, 1, dark_)); ev.volumetric_end = 360; SC.view_settings.exposure = mix(.2, .5, dark_)
    for l, e_ in zip(G['dl'], (2.6, 1.0, 26000)): l.data.energy = e_ * mix(1, .22, dark_); l.data.color = lin((1, mix(.86, .7, dark_), mix(.74, 1, dark_)))
    for o, x, z in G['sea']: o.matrix_world = UP @ T(x, 118 + math.sin(x * .05 + t * 1.3) * 3 + math.cos(z * .06 + t) * 3, z)
    for o, p, ph in G['umb']: s_ = .75 + .3 * math.sin(t * 2.6 + ph); o.matrix_world = UP @ T(p.x, p.y + 2.4 * math.sin(t * 1.3 + ph), p.z) @ Matrix.Diagonal((s_, 1.7 - s_, s_, 1)) @ R(-PI / 2)
    for i, o in enumerate(G['dtr']): o.hide_render = not tr; [c.__setattr__('hide_render', not tr) for c in o.children]; o.matrix_world = UP @ rbow((.18 + t * .05 - i * .043) % 1)
    for i, (o, p) in enumerate(CAST_): q = max(0, castle(p)) if castle else 0; o.matrix_world = UP @ T(p.x + 14 * q * (hash_(i) - .5), p.y - 16 * q * q, p.z + 12 * q * hash_(i, 1)) @ R(q * (hash_(i, 2) - .3), q * .6, q * (hash_(i, 3) - .5) * 2)
CLD = Swarm(120, 'wall', ((1, .92, .97), (.95, .85, 1), (.85, .92, 1)), 3.0)
@shot('10A', 'dream')
def _(t, u):
    dream(); whale_(T(-30 + t * 5, 92, -70) @ R(PI, .3, 0)); f = 3.4
    if t < f:
        q = t / f; y = mix(104, 34, q * q * .6 + q * .4); K_.do((0, 0, 0), M=T(0, y - 1.4, 52 - 6 * q) @ R(-.6) @ T(0, 0, -.55), armL=(1.6 + .3 * math.sin(t * 11), -.4), armR=(1.6 - .3 * math.sin(t * 11), -.4)); FP(); CLD.set(lambda i: (V((mix(-26, 26, hash_(i)), y - 6 - ((hash_(i, 1) * 90 - t * 46) % 90) if t < 1.7 else -900, 52 - mix(4, 60, hash_(i, 2)))), 1.2, i) if t < 1.7 else None); shoot(V((0, y, 52 - 6 * q)) + shk(t, .12), (mix(-8, 0, q), y - 26 + 14 * math.sin(q * 3), -20), 88, 30, 8, roll=.2 * math.sin(t * 2)); PT[0].at((0, y + 2, 50), None, (1, .9, .85), 60, 1)
    else:
        q = t - f; b = lambda ph: 2.0 + (24 * (1 - min(1, q / .7) ** 2) if q < .7 else abs(math.sin((q - .7) * 4.2)) * 7 * math.exp(-(q - .7) * .8)); K_.do((3, b(0), 9), .3 + q, 'cheer' if q > 1 else 'fall', emo='W' if q < 1.4 else 'j', mouth='o' if q < 1.4 else 'grin'); LYRA.do((-3.4, b(0) if q < .8 else 2 + abs(math.sin((q - .7) * 4.6)) * 7 * math.exp(-(q - .7) * .7), 9), PI - q, 'cheer' if q > 1 else 'fall', emo='j', mouth='grin'); scarf_link(.5); a = mix(-.6, .5, u); shoot((math.sin(a) * mix(30, 62, u) - 6, mix(16, 30, u), 12 + math.cos(a) * mix(30, 62, u)), (-4, mix(10, 24, u), -20), 62, None, 11)
@shot('10B', 'dream')
def _(t, u):
    dream(); c = DREAMS[int(t * 1.2) % 5]; w = ease(3.6, 4.2, t) * (1 - ease(4.8, 5, t)); K_.do((3, 2, 12), .25, 'idle', emo='W' if t < 1.0 else 'j' if t > 2.4 else 'n', mouth='o' if t < 1.0 else 'grin' if t > TL['10B']['lines'][0]['end'] else None, head=(-.32 + .2 * w, 0, 0), armR=(mix(.05, 2.4, w), mix(.08, -.55, w)), tears=t > 2.2); lit((3, 5.2, 12), kp=110, front=.25, k=(1, .9, .85)); PT[0].at((.4, 6, 9), None, c, 170, 1); shoot((mix(1.2, 1.7, u), 5.2, mix(5.4, 6.2, u)), (3, 5.0, 12), 40, None, 2)
DP = [(0, (1, .7, .35)), (13, (.8, .5, 1)), (26, (.62, .35, .85))]
@build('doors')
def _():
    for x, c in DP:
        box((9, 2, 9), 'pave', (.5, .88, .6), .5, T(x, -1, 3)); [box((1.0, 11, 1.2), 'plastic', c, .1, T(x + q * 3.9, 5.5, 0)) for q in (-1, 1)]; box((8.8, 1.2, 1.2), 'plastic', c, .1, T(x, 11.2, 0)); G.setdefault('dleaf', []).append(box((6.8, 10.4, .5), 'plastic', c, .12, T(x, 5.4, 0)))
        box((14, .8, 14), 'plastic', tuple(v * .8 for v in c), .05, T(x, -.4, -7.6)); box((14, 16, .5), 'soft', tuple(mix(v, 1, .35) for v in c), 0, T(x, 7, -14)); [box((.5, 16, 14), 'wall', c, 0, T(x + q * 6.6, 7, -7.6)) for q in (-1, 1)]; light('POINT', tuple(mix(v, 1, .6) for v in c), 700, T(x, 9, -4), 1)
def small_actors(t):
    ex = extras(8); ex[3].do((0, 0, 0), M=T(math.sin(t * 1.6) * 1.6, 6 + math.sin(t * 2.4), -7) @ R(0, PI, .2 * math.cos(t * 1.6)) @ R(-.9), emo='j', armL=(2.8, .5), armR=(2.8, .5), mouth='grin'); a = t * 1.5; ex[4].do((13 + math.sin(a) * 1.1, 0, -6.5 + math.cos(a) * 1.1), a + 0, 'idle', emo='j', armL=(1.3, -.1), armR=(1.4, .1)); ex[5].do((13 - math.sin(a) * 1.1, 0, -6.5 - math.cos(a) * 1.1), a + PI, 'idle', emo='j', armL=(1.3, -.1), armR=(1.4, .1)); FATHER.do((27.3, 0, -7), PI + .7, 'idle', emo='s', head=(.5, .3, 0)); YBROCK.do((25.4, 0, -6.2), -PI / 2 - .7, 'idle', emo='s', tears=True, armL=(1.45, -.35), armR=(1.45, -.35), head=(-.2, -1.0 + .15 * math.sin(t * 9), 0), lean=-.2)
@shot('10C', 'dream', 'doors')
def _(t, u):
    dream(bed=False); small_actors(t); [o.__setattr__('matrix_world', UP @ T(x - 3.4, 5.4, 0) @ R(0, -1.9 * ease(.1 + k * 1.1, .7 + k * 1.1, t) * 1, 0) @ T(3.4, 0, 0)) for k, (o, (x, c)) in enumerate(zip(G['dleaf'], DP))]; q = min(2, t / 1.5); k = int(min(1.999, q)); f = q - k; x = mix(DP[k][0], DP[min(2, k + 1)][0], ease(.35, .95, f)); y = 4.6 * math.sin(PI * min(1, max(0, (f - .35) / .6))); st = t >= 3.0; K_.do((x + 2.2, y, 4.2), -PI / 2 if not st else .35, 'run' if not st else 'idle', emo='n' if not st else 'w'); LYRA.do((x - 2.4 if not st else 23, y, 5.0), -PI / 2 if not st else -.4, 'run' if not st else 'idle', emo='j' if not st else 's'); K_.windw = V((-1, 0, .2)) if not st else None; scarf_link(.4); c = ease(3, 4.2, t); lit((x, 3, 4), kp=130, front=PI, dist=7); shoot((mix(x, 26, c), mix(6.5, 4.6, c), mix(20, 11, c)), (mix(x, 26, c), mix(5, 3.6, c), mix(0, -4, c)), 50, None, 5)
@shot('10D', 'dream', 'doors')
def _(t, u):
    dream(bed=False); FATHER.do((23.0, 0, -8.2), 0, 'idle', emo='s'); a = ease(2.0, 4.0, t); G['dleaf'][2].matrix_world = UP @ T(26 - 3.4, 5.4, 0) @ R(0, 1.9 * (1 - a), 0) @ T(3.4, 0, 0); K_.do((26.4, 0, 2.2), 0, 'idle', emo='s', look='l', head=(.12, 0, .05), armR=(1.3, -.1) if t > 1.6 else None); lit((26.4, 3, 2), kp=100, front=0, dist=5, k=(.85, .7, 1)); shoot((26.6, 3.4, mix(-8, -7.2, u)), (26.2, 3.4, 2), 44, None, 3)
@shot('10E', 'dream')
def _(t, u):
    dream(bed=False); x0, z0 = 46, -20; push = .7; fall = max(0, t - push); wt = 2.6
    if t < wt: y = 7 - 11 * fall ** 2 * .9; K_.do((0, 0, 0), M=T(x0 + min(1, fall * 2) * 3, y + 2.4, z0) @ R(0, -PI / 2, 0) @ R(-fall * 1.3), kind='fall' if fall else 'idle', emo='W', mouth='o'); LYRA.do((x0 - 2.4 + .8 * ease(.4, .7, t), 7, z0), -PI / 2, 'idle', emo='j', armL=(1.6 * ease(.35, .65, t) , .1), armR=(1.6 * ease(.35, .65, t), .1)); IS.used = True; IS.o[0].matrix_world = UP @ T(x0 - 6, 5.8, z0); shoot((x0 + 12, y + 7, z0 + 9), (x0 + 1, y + 2, z0), 56, None, 5); lit((x0 + 2, y + 3, z0), kp=200, front=PI, dist=8)
    else:
        q = t - wt; wx = x0 + 6 - q * 15; wy = -38 + 26 * (1 - math.exp(-q * .9)) + 2 * math.sin(q * 1.5); wz = -12 - q * 3; M = T(wx, wy, wz) @ R(0, -.15, .16 * math.cos(q * 1.4)); whale_(M); g = ease(.4, 1.6, q); p = M @ V((-6, 10.4, 0)); pr = q < .8; K_.do(p, PI / 2 - .15, 'prone' if pr else 'idle', emo='W' if q < 1.3 else 'j', mouth='o' if q < 1.3 else None if t < TL['10E']['lines'][0]['end'] else 'grin', armL=(.2, 1.5 * g), armR=(.2, 1.5 * g), lean=.05); K_.windw = V((1, .15, .1)); lit(p + V((0, 3, 0)), kp=240, front=PI / 2 + .9, dist=8); a = mix(.5, -.35, ease(0, 5, q)); shoot(p + V((-13 + 3 * a, 4.5 - a * 3, 13 * math.cos(a))), p + V((1.0, 1.6, 0)), 52, None, 5)
IS = Auto(); rb.ROOT = SETS['cast']; IS.o = [box((12, 2.4, 10), 'pave', (.42, .85, .5), .6, T(0, 0, 0))]; IS.o += [box((9, 5, 8), 'wall', (.62, .44, .34), .7, T(0, -3.4, 0), IS.o[0])]; IS.objs = lambda: IS.o
@build('teal')
def _():
    box((22, 3, 18), 'pave', (.4, .84, .6), .7, T(200, -1.5, 0)); box((15, 6, 12), 'wall', (.6, .43, .34), .8, T(200, -5.4, 0)); c = (.08, .72, .7); [box((.8, 7.4, 1), 'plastic', c, .1, T(200 + q * 2.6, 3.7, -3)) for q in (-1, 1)]; box((6, .9, 1), 'plastic', c, .1, T(200, 7.6, -3)); G['td'] = box((4.4, 7, .4), 'plastic', (.12, .82, .8), .1); disc(.28, .5, 'metal', (1, .8, .3), T(1.7, -.2, .4), 12).parent = G['td']; box((9, .3, 9), 'pave', (.42, .38, .46), .1, T(200, .1, -8.4)); box((9, 10, .4), 'soft', (1, .55, .4), 0, T(200, 5, -13)); [box((.3, 10, 9), 'wall', (.9, .5, .45), 0, T(200 + q * 4.4, 5, -8.6)) for q in (-1, 1)]; light('POINT', (1, .7, .45), 500, T(200, 6, -7), .8)
    for x, hc, sc in ((-1, (.93, .45, .12), (1, .8, .14)), (1, (.11, .086, .094), (.47, .478, .518))):
        b = box((1.1, 1.1, .6), 'cloth', sc, .06, T(200 + x, 1.2, -8.6) @ R(0, PI, 0)); h = box((.75,) * 3, 'skin', (.78, .58, .4), .1, T(0, .95, 0), b, 4); box((.82, .3, .82), 'hair', hc, .06, T(0, .35, 0), h); face(h, .75, 'x_lyra_j_c' if x < 0 else 'x_kael_j_c'); face(h, .75, 'x_lyra_m_grin' if x < 0 else 'x_kael_m_smile'); [box((.5, 1, .5), 'plastic', (.3, .3, .45), .05, T(q * .28, -.55, -.5) @ R(PI / 2), b) for q in (-1, 1)]
        if x > 0: box((.9, .28, .9), 'knit', (.84, .118, .149), .08, T(0, .52, 0), b)
        else: [box((.34,) * 3, 'hair', hc, .06, T(q * .34, .55, 0), h) for q in (-1, 1)]
    grass(216, 8, -30, 10, 5); grass(184, 14, -44, 12, 8)
@shot('10F', 'dream', 'teal')
def _(t, u):
    dream(); L = TL['10F']['lines']; op = ease(.9, 1.5, t) * (1 - ease(3.1, 3.4, t)); G['td'].matrix_world = UP @ T(200 - 2.2, 3.7, -2.9) @ R(0, -1.5 * op, 0) @ T(2.2, 0, 0); pk = 1 - ease(3.4, 3.9, t); LYRA.do((201.8, 0, mix(1.6, .2, ease(0, .7, t))), mix(PI + .3, .45, pk), 'idle', emo='W' if .9 < t < 3.2 else 'w' if t < L[1]['at'] else 'j', mouth='smile' if t < 3.2 else None, head=(0, -.1, 0), armL=(1.3 * pk + .4, .1), armR=(.3 if pk > .5 else -.5, .1), look='l'); K_.do((mix(207, 204.4, ease(3.3, 4.1, t)), 0, 2.4), mix(PI / 2, PI - .5, ease(4, 4.4, t)), 'walk' if 3.3 < t < 4.1 else 'idle', emo='n') if t > 3.2 else None; scarf_link(.5) if t > 3.4 else None; PT[0].at((200, 3, -1), None, (1, .7, .4), 170 * op, .5); lit((202, 3, 1), kp=130, front=PI, dist=6); c = ease(1.3, 2.2, t) * (1 - ease(3.2, 3.7, t)); shoot((mix(201.6, 200.5, c), mix(3.6, 3.2, c), mix(11, -.8, c)), (mix(202.0, 200, c), mix(3.0, 2.2, c), mix(0, -8, c)), mix(44, 36, c), None, 3.4)
@build('white')
def _():
    grass(300, 0, 0, 13, 3, False); [box((.8, 7.4, 1), 'plastic', (.97, .97, 1), .1, T(300 + q * 2.6, 3.7, -4)) for q in (-1, 1)]; box((6, .9, 1), 'plastic', (.97, .97, 1), .1, T(300, 7.6, -4)); G['wd'] = box((4.4, 7, .4), 'plastic', (.93, .94, .98), .1); [box((.16, .16, .7), 'knit', (.84, .118, .149), .04, T(1.7, -.1 + .1 * k, .4) @ R(0, 0, .5 * k), G['wd']) for k in (-1, 0, 1)]; [box((.12, 1.6, .06), 'knit', (.84, .118, .149), .02, T(1.6 + .2 * k, -1.0, .34), G['wd']) for k in (0, 1)]; box((9, 11, .4), 'white', (.85, .95, 1), 0, T(300, 5, -5.2))
@shot('11A', 'dream', 'white')
def _(t, u):
    dream(.25); op = ease(3.7, 4.8, t); G['wd'].matrix_world = UP @ T(300 - 2.2, 3.7, -3.9) @ R(0, .0 + 1.5 * op, 0) @ T(2.2, 0, 0); K_.do((299.6, 0, mix(4.6, .4, ease(0, 2.2, t))), 0, 'walk' if t < 2 else 'idle', emo='w', head=(.45 * ease(2.2, 2.6, t) * (1 - ease(3.1, 3.4, t)), 0, 0), armR=(1.35 * ease(3.2, 3.6, t), .1), armL=(.9 * ease(2.2, 2.6, t) * (1 - ease(3.1, 3.4, t)), -.5)); K_.windw = V((.3, .1, 1)); PT[0].at((300, 5, -1), None, (.85, .95, 1), 800 * op, 1); lit((300, 3, 2), kp=100, front=PI, dist=6); shoot((mix(302.6, 301.4, u), 4.4, mix(14, 8.6, u)), (300.2, 3.6, -3), mix(46, 42, u), None, 4)
@build('lab')
def _():
    X = 400; box((40, 1, 34), 'car', (.82, .86, .92), 0, T(X, -.5, 0)); [box((40, .03, .12), 'plastic', (.6, .7, .8), 0, T(X, .02, z)) for z in range(-14, 16, 5)]; box((40, 20, 1), 'wall', (.72, .8, .88), 0, T(X, 10, -13)); [box((1, 20, 34), 'wall', (.68, .76, .86), 0, T(X + q * 19, 10, 0)) for q in (-1, 1)]; [box((6, 4.4, .3), 'screen', (.3, .75, .85), .1, T(X + x, 9, -12.2)) for x in (-12, 0, 12)]; [box((.3, rnd.uniform(.6, 2.6), .1), 'neon', (.8, 1, 1), .02, T(X + x + k * .55 - 2, 8.4, -12)) for x in (-12, 0, 12) for k in range(8)]
    disc(2.6, 1.2, 'metal', (.6, .65, .75), T(X, .6, -3), 24); disc(2.75, .3, 'neon', (.4, .9, 1), T(X, 1.2, -3), 24); g = disc(2.3, 6.6, 'glassy', (1, 1, 1), T(X, 4.5, -3), 32); g.visible_shadow = False; disc(2.6, 1, 'metal', (.6, .65, .75), T(X, 8.2, -3), 24); [seg_((X + a, 8.4, -3 + b), (X + a * 3.4, 18, -8 + b), .4, 'plastic', (.9, .92, .96)) for a, b in ((-1.4, 0), (1.4, 0), (0, -1.2))]; box((7, 3.6, 3), 'plastic', (.9, .92, .96), .15, T(X + 9, 1.8, -8)); box((1.4, .9, .9), 'metal', (.3, .32, .4), .1, T(X + 8, 4, -7.6)); G['rec'] = box((.3, .3, .1), 'neon', (.4, 1, .6), .04, T(X + 8.3, 4.2, -7.1)); [box((.9, 1.3, .9), 'glass', c, .2, T(X + 9.6 + k * 1.2, 4.2, -8)) for k, c in enumerate(((.4, .9, .7), (.6, .5, 1)))]
    light('AREA', (.85, .95, 1), 2600, aim((X + 4, 18, 8), (X, 2, -3)), 14); light('AREA', (1, .8, .6), 1300, aim((X - 14, 10, 8), (X, 3, -2)), 8); light('POINT', (.5, .9, 1), 260, T(X, 7.4, -2.6), .6); haze((38, 19, 32), T(X, 9.6, 0), .008, (.9, .95, 1))
def lab(): sky((.6, .75, .9), (.5, .65, .85), (.4, .55, .8), .3); SC.view_settings.exposure = .25; ev.volumetric_end = 60
def pod(emo='sleep', **k): PODK.do((400, 1.25, -3), PI, 'idle', emo=emo, scale=.62, still=emo == 'sleep', **k); PODK.scarf = False
@shot('11B', 'lab')
def _(t, u):
    lab(); pod(head=(.2, 0, .1)); kn = math.sin(t * 11); WRENY.do((403.4, 0, -.4), mix(PI * .5 + .25, PI * .82, .5 + .5 * math.sin(t * .8)), 'idle', emo='s' if t > 4 else 'n', armL=(1.25 + .12 * kn, -.42), armR=(1.25 - .12 * kn, -.42), head=(.12, .1, 0)); a, b = WRENY.hand('L'), WRENY.hand('R'); SCARF.set([a.lerp(b, .5) + V((0, .25, .1)), a.lerp(b, .5) + V((.1 + .06 * kn, -.6, .35)), a.lerp(b, .5) + V((.1, -1.8, .3)), a.lerp(b, .5) + V((.5, -2.9, .5))]); NED.used = True; [o.__setattr__('matrix_world', UP @ T(*(p + V((0, .3, 0)))) @ R(.5, 0, s_ * (.7 + .15 * kn))) for o, p, s_ in zip(NED.o, (a, b), (-1, 1))]; an = mix(.55, -.1, u); shoot((401.4 + math.sin(an) * 12, 4.6, -1 + math.cos(an) * 12), (401.6, 3.7, -1.4), 42, None, 3.2)
NED = Auto(); rb.ROOT = SETS['cast']; NED.o = [box((.12, 2.2, .12), 'metal', (.85, .85, .9), .03) for _ in 'ab']; NED.objs = lambda: NED.o
@shot('11C', 'lab')
def _(t, u):
    lab(); bk = ease(.4, 1.0, t); x = mix(405, 407.0, bk); K_.do((x, 0, 7), PI / 2 + .3, 'walk' if .4 < t < 1 else 'idle', emo='W' if t < 1.5 else 's', head=(.25 * ease(1.2, 1.6, t), 0, 0), armL=(1.15 * ease(1, 1.5, t), -.62), armR=(1.15 * ease(1, 1.5, t), -.62), tears=t > 3); pod(); WALL.used = True; lit((x, 3.2, 7), kp=130, front=PI / 2 + .3, k=(.75, .95, 1), rp=60); shoot((mix(400.4, 401, u), 3.5, mix(8.4, 8.2, u)), (x, 3.0, 7), 40, None, 2.2)
WALL = Auto(); rb.ROOT = SETS['cast']; WALL.o = [box((1, 16, 14), 'wall', (.68, .76, .86), .1, T(408.4, 8, 7))]; WALL.objs = lambda: WALL.o
@shot('11D', 'lab')
def _(t, u):
    lab(); h = ease(1.2, 1.9, t); w = ease(2.6, 3.4, t); pod('n' if t > .9 else 'sleep', armR=(1.45 * h, .0), armL=(1.45 * h, 0) if False else None, head=(-.05, 0, 0), mouth='smile' if t > 5 else 'flat'); WRENY.do((403.2 if t < 2.4 else 396.6, 0, 1.5), .1, 'idle', emo='s', armL=(1.5 * w, -.15), armR=(.2, .1), head=(.2, .12, 0), tears=True); LYRA.used = False; c = t < 2.2 or t > 6.2
    if t < 2.4: shoot((398.6, 3.9, 4.8 - .3 * t), (400, 3.6, -3), 36, None, 2.6)
    elif t < 6.6: WRENY.do((400.8, 0, .9), .1, 'idle', emo='s', armL=(mix(1.15, 1.5, ease(2.4, 3.6, t)) + .03 * math.sin(t * 2.2), -.15), head=(mix(.26, .08, ease(3.4, 5.6, t)) + .025 * math.sin(t * 2.6), .05 * math.sin(t * 1.3), mix(0, .12, ease(4.2, 5.8, t))), lean=.02 * math.sin(t * 1.9), tears=True); pod('n', armR=(1.45 + .04 * math.sin(t * 2.7), 0)); lit((400.8, 4.4, .9), kp=80, front=0, k=(.8, .95, 1), dist=4); g = (t - 2.4) / 4.2; shoot((mix(396.8, 398.3, g), mix(4.9, 4.8, g), mix(-6.7, -4.2, g)), (400.6, mix(4.4, 4.7, g), 1), 42, None, 2.8)
    else: shoot((403.6, 4.4, 5.2), (400.2, 3.9, -2), 40, None, 3)
@shot('11E', 'dream', 'white')
def _(t, u):
    e = TL['11E']['lines'][0]['end']; q = ease(e + .1, e + .7, t); dream(.25 + .75 * q); G['wd'].matrix_world = UP @ T(300, 3.7, -3.9); pl = ease(.2, .6, t); s_ = shk(t, .5 * hit(t, e + .2, 1, 2)); K_.do((301.4 - .25 * pl, 0, 2), PI / 2 + .3, 'idle', emo='s' if t < e else 'W', tears=t < e, head=(.35 * (1 - pl), 0, 0), armL=(.8, .1)); LYRA.do((298.6, 0, 2), -PI / 2 - .3, 'idle', emo='n' if t < e else 'W', armR=(1.0 + .3 * pl, .05), armL=(.6 + .3 * math.sin(t * 5), .3), mouth=None); scarf_link(.5 - .45 * pl); lit((300, 3, 2), kp=170 * (1 - .5 * q), front=PI, dist=6); shoot(V((mix(300.6, 300, u), 3.5, 10.4)) + s_, V((300, 2.9, 2)) + s_, 42, None, 2.6)
# ---------------------------------------------------------------- the fight
HB = V((-10, -70, -110))
def clear_view(h, cam_, tgt, near=9, rad=3.5):
    """Hide the giant's cubes that touch the camera or stand between it and the subject."""
    pts = [V(cam_).lerp(V(tgt), i / 14) for i in range(13)]
    for o in [c[0] for c in h.c] + list(h.core.values()):
        if o.hide_render: continue
        mw = o.matrix_world; inv = mw.inverted(); sc = mw.to_scale(); bb = o.bound_box; lo = [min(p[k] for p in bb) for k in range(3)]; hi = [max(p[k] for p in bb) for k in range(3)]
        for i, p in enumerate(pts):
            q = inv @ (UP @ p); d = math.sqrt(sum((max(lo[k] - q[k], 0, q[k] - hi[k]) * sc[k]) ** 2 for k in range(3)))
            if d < mix(near, rad, min(1, i / 5)): o.hide_render = True; break
def boss(k=2.0, **kw): h = hollow(); h.do(kw.pop('at', HB), kw.pop('yaw', 0), k, **kw); GOLDL.at(h.HD @ V((0, 0, 30)), h.HD @ V((0, -40, 90)), (1, .6, .15), 14000 * kw.get('eye', 1), 30); return h
@shot('12A', 'dream')
def _(t, u):
    dream(1, castle=lambda p: 0, bed=True); [o.__setattr__('hide_render', True) for o in G['bed'] if (UP.inverted() @ o.matrix_basis).translation.z < -20]; q = ease(.6, 3.4, t); h = boss(2.6, at=(0, mix(-230, -52, q), -190), hL=(-70, mix(-40, 6, ease(0, .6, t)), -110), hR=(74, mix(-60, 4, ease(.7, 1.2, t)), -112), eye=1, nod=.2); s_ = shk(t, .25 + hit(t, .6, 1.4, 3) + hit(t, 1.2, 1.2, 3)); K_.do((2.4, 2, 12), 0, 'idle', emo='W', head=(-.3, 0, 0)); LYRA.do((-2, 2, 12), 0, 'idle', emo='W', head=(-.3, 0, 0)); scarf_link(.6); BACKL.at((0, 60, -260), (0, 20, -190), (.7, .3, 1), 900000, 90); lit((0, 5, 12), kp=130, front=PI, dist=7); DUST.set(lambda i: (V((mix(-90, 90, hash_(i)), -10 + 60 * hash_(i, 1) * q - 20 * hash_(i, 3), mix(-130, -60, hash_(i, 2)))), 3 * hash_(i, 3) + 1, i + t * 2)); shoot(V((mix(4, -3, u), 7, 27)) + s_, V((0, mix(18, 30, u), -90)) + s_, 66, None, 12)
def helix(h, a, r_=13): p0, p1 = h.A['R'][2], h.A['R'][0]; u_ = a; p = p0.lerp(p1, u_) + (h.A['R'][1] - (p0 + p1) / 2) * 2 * u_ * (1 - u_); an = a * 13; return p + V((math.sin(an) * r_, 0, math.cos(an) * r_)), an
TRC = Auto(); rb.ROOT = SETS['cast']; TRC.o = [box((5, 5, 9), 'car', c, .8) for c in ((1, .75, .3), (1, 1, 1), (.6, .85, 1), (1, 1, 1))]; [[box((.2, 2, 1.6), 'neon', (1, .85, .5), .1, T(q * 2.5, .6, z), o) for z in (-2.6, 0, 2.6) for q in (-1, 1)] for o in TRC.o]; TRC.t = [box((3.4, .5, 6), 'soft', c, .1) for k in range(12) for c in ((1, .45, .55), (1, .85, .35), (.45, .92, .55), (.4, .72, 1), (.68, .5, 1))]; TRC.objs = lambda: TRC.o + [c for o in TRC.o for c in o.children] + TRC.t
@shot('12B', 'dream')
def _(t, u):
    dream(1, tr=False); h = boss(2, eye=1, nod=.35, hR=(30, -10, -40), hL=(-60, -20, -60), turn=.4); a0 = .06 + t * .08; TRC.used = True; F = []
    def fr(a): p, an = helix(h, a, 27); p2, _ = helix(h, a + .006, 27); d = (p2 - p).normalized(); x = d.cross(V((0, 1, 0))).normalized(); return Matrix.Translation(p) @ Matrix((-x if False else x, x.cross(d), -d)).transposed().to_4x4()
    for i, o in enumerate(TRC.o): o.matrix_world = UP @ fr(a0 - i * .052)
    for i, o in enumerate(TRC.t): k = i // 5; o.matrix_world = UP @ fr(a0 + .1 - k * .034) @ T(0, -3.0 - (i % 5) * .5, 0)
    M = fr(a0); K_.do((0, 0, 0), M=fr(a0 - .052) @ T(0, 4.6, 1) @ R(-.25), emo='W', armL=(.4, 1.1 + .2 * math.sin(t * 9)), armR=(.4, 1.1 - .2 * math.sin(t * 9)), legL=(.5, .1), legR=(-.4, .1)); LYRA.do((0, 0, 0), M=M @ T(0, 3.8, -1.2), emo='a', armL=(1.4, -.1), armR=(1.4 + .4 * math.sin(t * 8), 0), mouth=None, head=(-.05, .6 if 1 < t < 2.4 else 0, 0)); K_.windw = -(M.to_3x3() @ V((0, 0, -1))) + V((0, .2, 0)); scarf_link(.3); BLK.set(lambda i: (lambda q: (M @ V((mix(-16, 16, hash_(i)), 3 + 18 * (1 - q), -34 * (1 - q) + 6)), 1.4, i + t * 6))((t * 1.1 + hash_(i, 1)) % 1) if i < 26 else None); SPK.set(lambda i: (M @ V((2.6 * (1 if i % 2 else -1) * (1 + 3 * ((t * 2 + hash_(i)) % 1)), hash_(i, 1) * 4 - 2, 4 + 26 * ((t * 1.6 + hash_(i, 2)) % 1))), .8, i + t * 5) if i < 60 else None)
    p = M @ V((0, 4, 0)); lit(p, kp=300, front=0, dist=9); ax = h.A['R'][2].lerp(h.A['R'][0], a0); ou = M.translation - ax; ou.y = 0; ou.normalize(); fw = M.to_3x3() @ V((0, 0, -1)); pc = M.translation + ou * 13 + fw * 14 + V((0, 8, 0)); s_ = shk(t, .25); clear_view(h, pc, M @ V((0, 4.5, 0))); shoot(pc + s_, M @ V((0, 3.2, 1)) + s_, 58, None, 6)
@shot('12C', 'dream')
def _(t, u):
    dream(1, tr=False); sw = 3.3; h = boss(2, eye=1, nod=.3, turn=.5, hR=(34, -6, -40), hL=(-60, -20, -60), noarm='R' if t > sw else ''); A = h.A['R']; bz = lambda u_: A[2] * (1 - u_) ** 2 + A[1] * 2 * u_ * (1 - u_) + A[0] * u_ * u_
    if t < 2.2:
        a = .12 + .3 * t; p = bz(a) + V((0, 8.6, 1)); d = (bz(a + .05) - bz(a)).normalized(); up_ = abs(math.sin(t * 13)) * .5; yw = math.atan2(-d.x, -d.z); e = p + V((0, 3.4 + up_, 0)); K_.do((0, 0, 0), M=Matrix.Translation(p + V((0, 2.4 + up_, 0))) @ R(0, yw, 0), kind='run', emo='a', mouth='grit'); K_.windw = V((-d.x, .3, -d.z)); BLK.set(lambda i: (bz(min(1, .1 + hash_(i) * .9)) + V((mix(-6, 6, hash_(i, 1)), 7.5 + 2.5 * abs(math.sin(t * 7 + i)), mix(-4, 6, hash_(i, 2)))), 1.3, i + t * 5) if i < 60 else None); lit(e, kp=420, front=.5, dist=10, rp=500); shoot(e + d * 9 + V((3, 5, 17)) + shk(t, .2), e + V((0, -1.6, 0)), 52, None, 6)
    else:
        q = t - 2.2; s0 = A[0]; j = ease(0, 1.1, q); p = s0 + V((mix(20, 9, j), mix(16, 11, j) + 12 * math.sin(PI * min(1, q / 1.1)), 12)); sw_ = mix(-2.6, .5, ease(.6, 1.12, q)); K_.do((0, 0, 0), M=Matrix.Translation(p) @ R(0, PI / 2 + .5, 0) @ R(-.2), emo='a', mouth='grit', armL=(1.6 - sw_ * .7, -.3), armR=(1.6 - sw_ * .7, -.3), legL=(.7, .1), legR=(-.6, .1), scale=1.4); K_.windw = V((.6, .8, .3)); PO.used = True; hd = (K_.hand('L') + K_.hand('R')) / 2; PO.o[0].matrix_world = UP @ Matrix.Translation(hd) @ R(0, PI / 2 + .5, 0) @ R(1.6 - sw_ * 1.25 - PI / 2) @ T(0, 8, 0); w = max(0, t - sw); BLK.set(lambda i: (s0 + V((6 * hash_(i) + 26 * w * (hash_(i, 1) - .2), 22 * w * hash_(i, 2) - 14 * w * w, 24 * w * (hash_(i, 3) - .3))), 2.2, i + w * 6) if w and w < 2.4 else None); g = ease(sw + .9, sw + 2.2, t); SARM.set(lambda i: (lambda s_, v: (s0 + (V((26 + 6 * s_, 12 * s_ - 4, 26)) * v + V((0, 12 * s_ * math.sin(PI * v), 0))) * g + V((math.sin(i * 2.4), math.cos(i * 2.4), math.sin(i))) * 2.0, 1.4 * min(1, g * 3), i + t))(1 if i % 2 else -1, (i // 2) / 45) if g > .02 else None); s_ = shk(t, hit(t, sw, 1.6, 3)); lit(p, kp=360, front=.6, dist=12, rp=500); shoot(s0 + V((mix(34, 40, ease(1.1, 4, q)), mix(10, 6, u), mix(48, 58, ease(1.1, 4, q)))) + s_, s0 + V((6, mix(13, 5, ease(.5, 1.3, q)), 6)) + s_, 48, None, 9)
PO = Auto(); rb.ROOT = SETS['cast']; PO.o = [box((.8, 18, .8), 'metal', (.4, .42, .52), .1)]; PO.o += [box((4.4, .8, 2), 'lamp', (.75, .92, 1), .15, T(1.4, 9.2, 0), PO.o[0])]; PO.objs = lambda: PO.o
SARM = Swarm(90, 'hollow', ((.05, .05, .08), (.09, .09, .13)), 2.4)
@shot('12D', 'dream')
def _(t, u):
    sm = 1.0; dream(1, tr=False, castle=lambda p: (t - sm - (60 - p.y) * .012 - .5 * hash_(p.x, 2))); lf = ease(0, .6, t); dn = ease(.72, sm, t); hy = mix(20, 100, lf) - 74 * dn; h = boss(2, at=(-26, -70, -178), eye=1, nod=.5, hL=(-46, hy, -122), hR=(-6, hy, -122)); s_ = shk(t, .15 + hit(t, sm, 2.2, 1.6)); ph = t - 1.7
    if t < 1.9: shoot(V((-26 + 10 * u, 4, -52)) + s_, V((-26, 44, -130)) + s_, 66, None, 14)
    else:
        z = -92 + ph * 11; k = int(ph * 1.5); f = ph * 1.5 - k; y = 12 - ph * 1.2 + 3.4 * math.sin(PI * f); x = -26 + 2.4 * math.sin(k * 2.1); ro = ease(4.0, 4.5, ph) if ph > 4 else 0; K_.do((0, 0, 0), M=T(x, y + 2.4, z) @ R(0, PI, 0) @ R(-.25 - 2 * PI * ease(3.4, 4.1, ph)), kind='run', emo='W' if ph < 3.6 else 'a'); K_.windw = V((0, .5, -1)); CHK.set(lambda i: (lambda zz: (V((-26 + 2.4 * math.sin(i * 2.1) if i < 14 else -26 + (14 + 14 * hash_(i)) * (1 if i % 2 else -1), (9 - i * .8 if i < 14 else mix(-14, 40, hash_(i, 1)) - 9 * ph) - max(0, ph * 1.5 - i - 1) ** 2 * 5 * (i < 14), -92 + i * 7.3 + 1 if i < 14 else mix(-110, -40, hash_(i, 2)))), 1 if i < 14 else 1.3, (.1 * math.sin(i) if i < 14 else i + ph)))(0)); DUST.set(lambda i: (V((-26 + mix(-24, 24, hash_(i)), 44 - ((ph * 26 + 60 * hash_(i, 1)) % 60), z + mix(-44, -8, hash_(i, 2)))), 1.6, i + t * 3)); lit((x, y + 2, z), kp=280, front=PI, dist=8); shoot(V((-26 + 3 * math.sin(ph), y + 3.4, z + 12.5)) + s_, V((x * .5 - 13, y + 6.5, z)) + s_, 58, None, 6)
CHK = Swarm(44, 'wall', ((.86, .62, .34), (.8, .56, .3), (.6, .36, .18)), 6.0)
def cp(h, x, y, z=9.0): return h.M @ V((x, y, z))
@shot('12E', 'dream')
def _(t, u):
    im = 1.7; dream(1, tr=False); st = hit(t, im, 1, .8) * ease(im, im + .4, t) if t > im else 0; ld = 3.8; fl = ease(5.2, 7.2, t); h = boss(2, eye=1 if t < ld else mix(.55, .8, ease(ld, 6, t)), turn=-.3 * st, tilt=-.35 * st, lean=.0 - .28 * fl - .06 * st, nod=.25 - .2 * fl, hL=(-70, 0 - 20 * st, -70), hR=(48, 10, -64)); wx = mix(150, 34, min(1, t / im) ** 1.4) + 34 * ease(im, im + 1.6, t); whale_(T(wx, -2 + 6 * ease(im, 3.4, t), -100) @ R(0, 0, .1 * math.sin(t * 2) - .4 * ease(im, 3, t)) @ Matrix.Scale(1.7, 4)); eyep = h.HD @ V((0, -3, 11)); a = ease(2.4, ld, t); p0 = V((34, 14, -84)); p = p0.lerp(eyep + V((0, 0, 2.4)), a) + V((0, 22 * math.sin(PI * a) * (a < 1), 6 * math.sin(PI * a))); face_ = t > ld
    if t > 2.0: K_.do((0, 0, 0), M=Matrix.Translation(p) @ R(0, .3 if not face_ else .15, 0) @ R(.5 * (1 - ease(ld + .3, ld + 1, t)) if a > .5 else -.3), emo='a' if t < ld + 1.1 else 's', mouth='grit' if t < ld + .8 else 'sad', legL=(1.2 if a > .5 and t < ld + .3 else .3, .1), legR=(1.2 if a > .5 and t < ld + .3 else -.1, .1), armR=(mix(2.6, .2, ease(ld + 1.0, ld + 1.9, t)), .1), armL=(.4, .5), scale=1.5)
    K_.windw = V((.2, .6, .6)); BLK.set(lambda i: (V((22, 10, -84)) + V((-30 * (t - im) * hash_(i), 34 * (t - im) * (hash_(i, 1) - .3) - 10 * (t - im) ** 2, 30 * (t - im) * (hash_(i, 2) - .3))), 2.2, i + t * 4) if im < t < 3.6 else None); SPK.set(lambda i: (eyep + V((math.sin(i * 2.4) * (1 + 16 * (t - ld) * hash_(i)), math.cos(i * 2.4) * (1 + 16 * (t - ld) * hash_(i, 1)), 2 + 9 * (t - ld) * hash_(i, 2))), 1.6 * max(0, 1 - (t - ld) / 1.6), i + t) if ld < t < ld + 1.6 else None); CRK.used = t > ld; [o.__setattr__('matrix_world', UP @ h.HD @ T((k % 6 - 2.5) * (1.1 + .5 * (k // 6)), -3.2 + 1.4 * math.sin(k * 2.2), 7.9) @ R(0, 0, k * 1.1) @ Matrix.Diagonal((ease(ld, ld + .5, t), 1, 1, 1))) for k, o in enumerate(CRK.o)] if t > ld else None
    s_ = shk(t, .1 + hit(t, im, 2, 2) + hit(t, ld, 1.2, 3)); lit(p, kp=420, front=PI, dist=12, rp=600) if t > 2 else None; c = ease(2.0, 3.6, t); hd = h.HD @ V((0, 0, 8)); shoot(V((mix(20, 10, c), mix(-30, 12, c), mix(12, hd.z + 62, c))) + s_, V((8, 18, -90)).lerp(hd + V((0, -3, 0)), c) + s_, mix(66, 42, c), None, 12)
CRK = Auto(); rb.ROOT = SETS['cast']; CRK.o = [box((3.4, .3, .3), 'spark', (1, .7, .15), .05) for _ in range(16)]; CRK.objs = lambda: CRK.o
def down_boss(**k): return boss(2, at=(0, 0, 0), lean=-PI / 2, nod=k.pop('nod', .9), **k)      # flat on its back: the chest is a floor at y about 18, the head lies toward -Z
LED = Auto(); rb.ROOT = SETS['cast']; LED.o = [box((10.5, 5, 9), 'hcube', (.05, .05, .08), .4)]; LED.objs = lambda: LED.o
def edge(t, h, reach=0.0):
    p = cp(h, 15.6, 34, 9.6); LED.used = True; LED.o[0].matrix_world = UP @ T(p.x - 5.2, p.y - 2.3, p.z) @ R(.05, .1, 0); K_.do((0, 0, 0), M=T(p.x - 2.2, p.y + .9, p.z) @ R(0, -PI / 2, 0) @ R(-PI / 2), emo='W' if t % 3 < 2 else 'a', mouth='grit', armR=(3.0, .05), armL=(2.0, 1.2), head=(-.8, 0, 0)); return p
@shot('12F', 'dream')
def _(t, u):
    dream(1, tr=False); [o.__setattr__('hide_render', True) for o, *_ in G['umb']]; h = down_boss(hL=(-60, 10, -30), hR=(mix(64, 50, ease(0, 1, t)), 38 - 6 * ease(.4, 1, t), -108), eye=.8, noarm='R' if t > 1.6 else ''); fo = ease(.5, 1.3, t); TRC.used = True; c = V((40, 32 - 30 * max(0, t - 1.6) ** 2 * .5, -104)); [o.__setattr__('matrix_world', UP @ T(c.x + (i - 1.5) * 8.6 * (1 - .35 * fo), c.y + abs(i - 1.5) * 5 * fo, c.z) @ R(0, PI / 2, 0) @ R((i - 1.5) * .6 * fo)) for i, o in enumerate(TRC.o)]; [o.__setattr__('matrix_world', UP @ T(0, -900, 0)) for o in TRC.t]; p = edge(t, h); q = min(1, t / 1.6); lp = V((40, 36, -100)).lerp(p + V((2.6, -9, 0)), q ** 1.3) + V((0, 14 * math.sin(PI * q), 0)); sw = math.sin(t * 2.2) * .25 * (q >= 1)
    LYRA.do((0, 0, 0), M=Matrix.Translation(lp + V((0, 0, sw * 3))) @ R(0, -PI / 2 + (4 * (1 - q)), 0) @ R(4 * (1 - q), 0, sw), emo='W', armR=(3.0, .05) if q >= 1 else None, armL=(.9, .8), kind='fall' if q < 1 else 'idle', tears=t > 2.6, head=(-.5 if q >= 1 else 0, 0, 0)); SCARF.set([K_.hand('R'), V((p.x + .8, p.y + .2, p.z)), LYRA.hand('R')]) if q > .6 else None; lit(p + V((3, -3, 0)), kp=420, front=PI / 2 + PI, dist=11, rp=500); s_ = shk(t, .08 + hit(t, 1.6, .5)); a = ease(1.5, 2.5, t); shoot(V((p.x + mix(24, 13, a), p.y + mix(9, -1.5, a), p.z + mix(26, 11, a))) + s_, p + V((mix(4, 1.6, a), mix(2, -5, a), 0)) + s_, mix(58, 50, a), None, 6)
@shot('12G', 'thread')
def _(t, u):
    sky((.05, .03, .08), (.05, .04, .1), (.02, .02, .05)); b1, b2 = 1.2, 2.6
    for k, (o, x) in enumerate(THR): cut = {2: b1, 5: b2}.get(k); q = max(0, t - cut) if cut else 0; tr = .02 * math.sin(t * 40 + k) * (1 if t < b2 else 2); [s_.__setattr__('matrix_world', UP @ T(x + tr + (sg * .0) + (q > 0) * math.sin(q * 14 + j) * .05 * j * math.exp(-q * 2), (sg * (j * .3 + .15 + min(.8, q * 5) * (.25 if q else 0))), .1 * (q > 0) * j * min(1, q * 4)) @ R(0, 0, sg * min(1, q * 4) * .12 * j)) for sg, L in zip((-1, 1), o) for j, s_ in enumerate(L)]
    SPK.set(lambda i: (V((THR[2 if t < b2 else 5][1] + math.sin(i * 2.4) * .8 * (t - (b1 if t < b2 else b2)), math.cos(i * 2.4) * .8 * (t - (b1 if t < b2 else b2)), .4)), .1 * max(0, 1 - 2 * (t - (b1 if t < b2 else b2))), i) if i < 26 and t > b1 else None); shoot((mix(.6, .2, u), .2, mix(8.4, 6.6, u)), (0, 0, 0), 34, None, 2.8)
THR = []
@build('thread')
def _():
    for k in range(9): THR.append(([[box((.26, .31, .26), 'knit', (.84, .118 + .02 * (k % 2), .149), .06) for j in range(14)] for sg in 'ab'], (k - 4) * .29))
    light('AREA', (1, .85, .75), 520, aim((3, 3, 5), (0, 0, 0)), 2); light('AREA', (.4, .6, 1), 120, aim((-4, 1, -3), (0, 0, 0)), 3); box((60, 60, 1), 'wall', (.1, .08, .18), 0, T(0, 0, -14))
def mem(i, t):
    """A memory inside the black cubes: small bright objects floating up around his hand."""
@shot('13A', 'dream')
def _(t, u):
    dream(1, tr=False); rr = mix(0, 21, ease(.7, 4.5, t)); pk = V((0, 0, 0)); h = down_boss(eye=.7, near=(V((0, 18, -66)), rr), nod=.8, jit=.6); p = cp(h, 0, 32, 9.2); h.do((0, 0, 0), 0, 2, lean=-PI / 2, eye=.7, near=(p, rr), nod=.8, jit=.6); K_.do((0, 0, 0), M=T(p.x + .6, p.y + 1.9, p.z + 2.4) @ R(-.5), kind='kneel', emo='W' if t < 3 else 'w', armR=(1.0, -.1), armL=(.5, .4), head=(.4, 0, 0)); PT[0].at(p + V((0, 2.2, -1)), None, (1, .8, .5), 1400 * ease(.7, 3, t), 1); SPK.set(lambda i: (p + V((math.sin(i * 2.4) * rr * .8 * hash_(i), 1 + ((t * 2 + 7 * hash_(i, 1)) % 7), math.cos(i * 2.4) * rr * .8 * hash_(i))), .9, i + t) if i < 80 and t > 1.4 and rr > 3 else None); lit(p + V((0, 3, 2)), kp=130, front=0, dist=6, rp=150); a = ease(1.6, 5, t); shoot(p + V((mix(3.4, 7, a), mix(4.4, 8.5, a), mix(-8, -16, a))), p + V((0, mix(1.4, 1, a), 1)), mix(44, 56, a), None, 5)
FLP = Auto(); rb.ROOT = SETS['cast']; FLP.o = [box((2.4,) * 3, 'hcube', (.05, .05, .08), .16)]; FLP.o += [box((2.0, 2.0, .1), 'screen', c, .04, T(*p) @ R(*r_), FLP.o[0]) for c, p, r_ in (((1, .7, .35), (0, 0, 1.2), (0, 0, 0)), ((.5, .85, 1), (1.2, 0, 0), (0, PI / 2, 0)), ((1, .5, .75), (0, 0, -1.2), (0, 0, 0)), ((.6, 1, .6), (-1.2, 0, 0), (0, PI / 2, 0)))]
for _q in (0,): [box((.3, .7, .12), 'plastic', c, .03, T(x, y, 1.28), FLP.o[0]) for c, x, y in (((1, 1, 1), -.4, -.3), ((.3, .4, .9), .4, -.3))]; [box((.42, .4, .12), 'plastic', (.9, .7, .5), .03, T(x, .25, 1.28), FLP.o[0]) for x in (-.4, .4)]
FLP.objs = lambda: FLP.o + [c for c in FLP.o[0].children if c not in FLP.o]
@shot('13B', 'dream')
def _(t, u):
    dream(1, tr=False); h = down_boss(eye=.7, nod=.8, jit=.6, reveal=.45); p = cp(h, 0, 32, 9.2); K_.do(p + V((0, 0, 2)), 0, 'idle', emo='W' if t < 1 else 'w', tears=t > 3.6, head=(-.05, 0, 0), look='l' if t < 2 else 'c'); K_.windw = V((.3, .2, 1)); q = p + V((-3.0, 5.4 + .3 * math.sin(t * 1.4), -1.2)); FLP.used = True; FLP.o[0].matrix_world = UP @ Matrix.Translation(q) @ R(0, PI + .6 + t * .8, 0) @ R(.1); FLP.o[0].color = (*lin((.05, .05, .08)), 0); PT[0].at(q + V((1.2, 0, 1)), None, (1, .8, .55), 160, .6); SPK.set(lambda i: (p + V((mix(-13, 13, hash_(i)), 1 + ((t * 1.6 + 12 * hash_(i, 1)) % 12), mix(3, 18, hash_(i, 2)))), .8, i + t) if i < 70 else None); lit(p + V((0, 3, 2)), kp=130, front=0, dist=5, rp=200); shoot(p + V((-1.5, 3.8, mix(-11.4, -10.4, u))), p + V((-1.3, 3.7, 2)), 42, 12, 3)
@shot('13C', 'dream')
def _(t, u):
    dream(1, tr=False); h = hollow(); h.do((0, -88, -40), 0, 2, eye=.8 + .05 * math.sin(t * 2), nod=0, reveal=.35, jit=.5, eyecol=(1, .5, 0)); ep = h.HD @ V((4.8, .3, 8.7)); st = ep + V((-1.5, -8.6, 13)); IS.used = True; IS.o[0].matrix_world = UP @ T(st.x, st.y - 1.2, st.z); IS.o[0].color = (*lin((.12, .11, .18)), 1); IS.o[1].color = (*lin((.08, .08, .13)), 1); K_.do(st, .05, 'idle', emo='s', head=(-.35, 0, 0), armR=(1.6 * ease(4.2, 5, t), 0)); q = max(0, t - 2.6); GT.used = 2.6 < t < 4.6; GT.o[0].matrix_world = UP @ T(ep.x + 1.5, ep.y - 3.6 - 3.6 * q * q, ep.z + 1.6) @ R(q, q * .6); GOLDL.at(ep + V((0, 0, 10)), ep + V((0, -10, 26)), (1, .62, .15), 9000, 10); lit(st + V((0, 3, 0)), kp=40, front=PI, dist=7, rp=70); shoot(st + V((mix(3.5, 1.5, u), 3.2, mix(15, 12, u))), ep + V((-1.2, -3.4, 0)), 52, 14, 5)
GT = Auto(); rb.ROOT = SETS['cast']; GT.o = [box((1.5,) * 3, 'spark', (1, .6, .1), .15)]; GT.objs = lambda: GT.o
@shot('13D', 'dream')
def _(t, u):
    dream(1, tr=False); r_ = ease(.2, 2.6, t); h = down_boss(eye=.8, nod=.95, reveal=.55, jit=.5, hR=(mix(30, 14, ease(2, 3.2, t)), mix(-6, 16, r_) - 16 * ease(3.3, 4.2, t), -68), hL=(-60, 4, -40)); p = cp(h, 0, 32, 9.2); hd = h.A['R'][2]; dn = ease(3.0, 3.6, t); lp = (hd + V((0, 9.5, 2))).lerp(p + V((3.4, 0, 1)), dn); LYRA.do(lp, mix(PI / 2, PI - .45, dn), 'sit' if t < 3.1 else 'idle', emo='W' if t < 4 else 'w'); K_.do(p + V((-1, 0, 1)), mix(-PI / 2, -PI + .45, dn), 'idle', emo='W' if t < 3.4 else 'n', armL=(1.2, .1) if t < 3.4 else None); scarf_link(1); lit(p + V((1, 3, 1)), kp=260, front=0, dist=9, rp=300); SPK.set(lambda i: (p + V((mix(-20, 20, hash_(i)), 1 + ((t * 1.2 + 16 * hash_(i, 1)) % 16), mix(-6, 24, hash_(i, 2)))), .8, i + t) if i < 80 else None); shoot(p + V((mix(3, 1.4, u), 6.5, mix(19, 15, u))), p + V((mix(2.4, 1.2, dn), 4.2, 0)), mix(56, 48, dn), None, 5)

# ================================================================ back in the Engine (scenes 14-16)
SCRN = []
@build('screens')
def _():
    for k, (x, y) in enumerate(((-9, 21), (0, 21), (9, 21), (-9, 11.5), (0, 11.5), (9, 11.5))): box((8.6, 9, 1), 'metal', (.25, .26, .34), .3, T(500 + x, y, -10)); SCRN.append(box((7.8, 8.2, .2), 'screen', (.35, .55, .8), .05, T(500 + x, y, -9.4)))
    box((60, 1, 40), 'pave', (.2, .2, .28), 0, T(500, -.5, 0)); box((80, 60, 2), 'wall', (.13, .13, .19), 0, T(500, 20, -12)); light('AREA', (.5, .7, 1), 1600, aim((500, 30, 14), (500, 14, -8)), 16); light('AREA', (1, .7, .4), 900, aim((484, 20, 10), (500, 14, -8)), 10); [seg_((500 + x, 34, -9), (500 + x + 2, 26, -10), .7, 'plastic', (.8, .82, .9)) for x in (-12, -4, 3, 10)]
def screens(g):
    """Sleepers on the screens; g 0..1 fades them to grey."""
    ex = extras(4); P_ = [(FATHER, -10.4, 21, 1), (GIRL, -7.6, 21, 1), (BROCK, 0, 21, 1), (ex[1], 9, 21, 1), (ex[2], -9, 11.5, 1), (WREN, 0, 11.5, 1), (ex[3], 9, 11.5, 1)]
    for k, (A, x, y, _) in enumerate(P_): A.do((0, 0, 0), M=T(500 + x, y - 1.2, -8.6) @ R(0, PI, 0), emo='sleep', head=(.2, 0, .25 * (-1) ** k), armL=(1.1, -.5) if A is BROCK else None, armR=(1.1, -.5) if A is BROCK else None, scale=1.15 if A is not GIRL else .85); A.cube(.5 * (1 - g))
    for k, o in enumerate(SCRN): q = max(0, min(1, g * 7 - k)); o.color = (*lin(tuple(mix(a, b, q) for a, b in zip((.35, .55, .8), (.16, .16, .17)))), 1)
@shot('14A', 'engine', 'screens')
def _(t, u):
    c1 = 2.4; s_ = shk(t, .2)
    if t < c1:
        only('cast', 'engine'); engine(.2, pop(0, .5) * (1 - .3 * u), (0, 0, -20), alarm=1, crumble=t * .5); f = ease(0, .9, t)
        for A, x in ((K_, 1.7), (LYRA, -1.7)): A.do((0, 0, 0), M=T(x, mix(24, .6, f * f), mix(-56, -24, f)) @ R(0, PI, 0) @ R(-PI / 2 * f if f < 1 else -PI / 2 + .9 * ease(1.3, 2, t)), kind='fall' if f < 1 else 'idle', emo='W', armL=(2.2, .4), armR=(2.2, .4), head=(-.7, 0, 0))
        scarf_link(.4); dust(110, 80, (0, 0, -44), 44, 1.6); lit((0, 3, -24), kp=260, front=PI, dist=8); shoot(V((3, 3, -10)) + s_, V((0, mix(9, 3.4, f), -30)) + s_, 58, None, 6)
    else: only('cast', 'screens'); screens(ease(c1 + .2, NOW['d'], t)); sky((.02, .02, .04), (.02, .02, .05), (.01, .01, .03)); shoot(V((500 + mix(1.5, 0, u), 12.5, 22)) + s_ * .5, V((500, 16, -10)) + s_ * .5, 50, None, 7)
def plate_pair(k={}, l={}): K_.do((k.pop('x', 1.5), k.pop('y', 0), k.pop('z', -8.5)), k.pop('yaw', PI / 2), k.pop('kind', 'idle'), **k); LYRA.do((l.pop('x', -1.5), 0, l.pop('z', -8.5)), l.pop('yaw', -PI / 2), l.pop('kind', 'idle'), **l)
@shot('14B', 'engine')
def _(t, u):
    L = TL['14B']['lines']; engine(.15, .5, (0, 0, -14), alarm=.5, plate=ease(L[0]['end'] - .6, L[0]['end'] + .6, t), crumble=-1); dust(50, 80, (0, 0, -34), 40); K_.do((1.0, 0, -8.6), .15 if t > L[0]['end'] else PI - .5, 'idle', emo='a' if t < L[0]['end'] else 'w', head=(-.12 if t < L[0]['end'] else .3, 0, 0)); LYRA.do((-2.4, 0, -7.6), PI - .2 if t < L[0]['end'] else -.3, 'idle', emo='w'); scarf_link(.8)
    if t < L[0]['end'] + .1: lit((1, 3, -8.6), kp=170, front=PI, dist=6); shoot((mix(2.4, 1.8, u), 3.6, mix(-.6, -1.4, u)), (.4, 3.1, -8.6), 42, None, 3)
    else: lit((0, 3, -12), kp=170, front=PI, dist=8); shoot((mix(3.4, 2.4, u), mix(9, 8.2, u), mix(1, -1.5, u)), (0, .8, -13), 46, None, 5)
@shot('14C', 'engine')
def _(t, u):
    engine(.15, .4, None, alarm=.6, crumble=-1); K_.do((0, 0, -8.6), PI, 'idle', emo='n' if t < 2.6 else 'W' if t < 4.8 else 's', mouth='flat' if t < 4.8 else 'sad', head=(-.1 + .25 * ease(4.8, 5.8, t), 0, 0), still=t > 2.6); b = .5 + .5 * math.sin(t * 5); PT[0].at((-2.5, 4.5, -4.8), None, (1, .62, .2), 130 * b, .6); PT[1].at((2.8, 3.6, -5), None, (.6, .85, 1), 110 * (1 - b), .6); lit((0, 3.2, -8.6), kp=80, front=PI, dist=5); shoot((0, 3.6, mix(-.4, -4.0, u)), (0, 3.35, -8.6), 42, None, 2.4)
@shot('14D', 'engine')
def _(t, u):
    engine(.15, .4, None, alarm=.5, crumble=-1); dust(30, 80, (0, 0, -34), 40); pl = math.sin(t * 6) * .12; K_.do((1.9, 0, -8.8), PI / 2 + .55, 'idle', emo='s', armL=(1.2, .1), head=(.1, .1, 0)); LYRA.do((-1.5 + pl, 0, -8.0), PI - .35, 'idle', emo='s', tears=True, head=(0, .35 * math.sin(t * 7) * (t < 2.6), 0), armR=(1.25 + .15 * math.sin(t * 6), .05), armL=(1.3 + .5 * math.sin(t * 5), .4), lean=.12, look='c'); scarf_link(.05); lit((-1.3, 3.2, -8), kp=170, front=PI, dist=5, k=(1, .9, .82)); shoot((-.5, 3.5, mix(-.2, -1.6, u)), (-.75, 3.1, -8.2), 40, None, 2.6)
@shot('14E', 'screens')
def _(t, u):
    screens(.55); sky((.02, .02, .04), (.02, .02, .05), (.01, .01, .03)); K_.do((501.2, 6, 6), PI + .0 if t > 1.6 else 0, 'idle', emo='n', head=(0, 0, 0)); IS.used = True; IS.o[0].matrix_world = UP @ T(501, 4.8, 6); IS.o[0].color = (*lin((.2, .2, .28)), 1); IS.o[1].color = (*lin((.15, .15, .2)), 1); lit((501.2, 9, 6), kp=130, front=PI if t > 1.6 else 0, k=(.85, .92, 1), dist=5); [None]
    if t < 1.6: k = int(t / .54); x, y = ((-9, 21), (0, 21), (0, 11.5))[min(2, k)]; shoot((500 + x, y + .6, 3.5 - (t % .54)), (500 + x, y + .2, -9), 40, None, 5)
    else: shoot((500.4, 9.4, mix(13.6, 12.8, u)), (501, 9.1, 6), 40, None, 2.4)
@shot('14F', 'engine')
def _(t, u):
    cr = 1.4; en = ease(1.3, 2.4, t); fall_ = t if t < cr else cr - .35 * ease(cr, cr + .8, t); engine(.12, 1, None, alarm=.6, crumble=-1); h = hollow(); sh = .5 * math.sin(t * 23) * en
    for o, p, r_ in G['ceil']: lo = 26 * min(1, max(0, t - .3) / 1.6) ** 2 * (abs(p.x) < 34 and abs(p.z + 20) < 40); o.matrix_world = UP @ T(p.x, p.y - lo + sh * .5 + r_ * 2, p.z) @ R(.2 * (r_ - .5) * (lo > 0), 0, .2 * (r_ - .5) * (lo > 0))
    h.do((0, mix(-24, 0, en), mix(-84, -44, en)), 0, .92, hL=(-22, mix(20, 54, en) + sh, mix(-50, -22, en)), hR=(22, mix(20, 54, en) - sh, mix(-50, -22, en)), eye=1, nod=.55, lean=.12, reveal=.3 * ease(3, 6, t), bend=1.4); dust(140, 56, (0, 0, -18), 30, 1.3); K_.do((1.8, 0, -5), 0, 'idle', emo='W', head=(-.5, 0, 0)); LYRA.do((-1.8, 0, -5), 0, 'idle', emo='W', head=(-.5, 0, 0)); scarf_link(.8); GOLDL.at((0, 44, -26), (0, 0, -6), (1, .7, .2), 26000 * en, 12); BACKL.at((0, 30, 16), (0, 34, -44), (.6, .65, 1), 30000, 30); s_ = shk(t, .15 + hit(t, 2.2, 1.4, 2.5)); shoot(V((mix(3, 0, u), 1.6, 9)) + s_, V((0, mix(9, 24, ease(1, 3, t)), -30)) + s_, 66, None, 10)
def calm(p=.2): engine(p, .55, None, crumble=-1); G['al'].data.energy = 0; PT[2].at((0, 9, -16), None, (.8, .92, 1), 700, 2)
@shot('15A', 'engine')
def _(t, u):
    calm(); L = TL['15A']['lines']; hd = ease(1.0, 1.6, t); K_.do((1.35, 0, -8.5), PI / 2 + .75, 'kneel', emo='s' if t < L[1]['at'] else 'w', mouth=None if t > L[1]['at'] else 'sad', armL=(1.5, -.1), armR=(1.45, -.35), head=(.1 if t < L[1]['at'] else -.25, 0, 0)); LYRA.do((-1.35, 0, -8.5), -PI / 2 - .75, 'idle', emo='s', tears=True, armR=(1.0, -.1), armL=(1.05 * hd, -.45 * hd), head=(.22, 0, 0)); h1, h2 = K_.hand('L'), LYRA.hand('R'); SCARF.set([h2 + V((0, .28 * math.cos(q * 1.57), .42 * math.sin(q * 1.57 + .8))) for q in range(5)] + [h2.lerp(h1, k / 6) - V((0, 3.2 * k / 6 * (1 - k / 6), 0)) for k in range(1, 7)]); lit((0, 3, -8.5), kp=120, front=PI, dist=6, k=(1, .9, .8), rp=330); shoot((mix(.4, 0, u), 3.4, mix(4.4, 3.4, u)), (0, 2.6, -8.5), 42, None, 3)
@shot('15B', 'engine')
def _(t, u):
    calm(); LYRA.do((-1.35, 0, -8.5), -PI / 2 - .75, 'idle', emo='s', tears=True, head=(.08, -.12, .05 * math.sin(t * 2)), mouth='sad' if t < 1.2 or t > TL['15B']['lines'][0]['end'] else None); K_.do((1.35, 0, -8.7), PI / 2, 'kneel', emo='s'); lit((-1.35, 3.3, -8.5), kp=110, front=-PI / 2 - .75, dist=4.5, k=(1, .88, .78), rp=230, side=-1); shoot((mix(1.5, 1.1, u), 3.7, mix(-3.4, -4.1, u)), (-1.35, 3.25, -8.5), 38, None, 2)
@shot('15C', 'engine')
def _(t, u):
    calm(); L = TL['15C']['lines']; e = L[1]['end']; lf = math.sin(t * 15) * .03 * (t > e); K_.do((1.2, 0, -8.5), PI / 2 + .8, 'idle', emo='s' if t < e else 'j', mouth='grin' if t > e else None, tears=True, head=(.12 + lf, -.1, -.0), armL=(.35, .1), armR=(.9, .0), lean=-.06); LYRA.do((-1.2, 0, -8.5), -PI / 2 - .8, 'idle', emo='s' if t < e else 'j', mouth='grin' if t > e else None, tears=True, head=(.12 - lf, .1, 0), armL=(.9, .0), armR=(.35, .1), lean=-.06); scarf_link(.8); lit((0, 3.3, -8.5), kp=110, front=PI, dist=5, k=(1, .88, .78), rp=330); shoot((mix(.6, -.4, u), 3.5, mix(2.6, 1.6, u)), (0, 2.95, -8.5), 38, None, 2.6)
@shot('15D', 'engine')
def _(t, u):
    calm(); g = ease(.6, 1.0, t); tr = ease(1.3, 2.0, t); bk = ease(4.6, 5.3, t); yw = PI + .5 - PI * .9 * tr + PI * .9 * bk; up = ease(2.1, 2.7, t) * (1 - ease(4.4, 4.9, t)); K_.do((1.1, 0, -7.6), yw, 'idle', emo='w', armL=(1.1 + .9 * up, -.55), armR=(1.1 + .9 * up, -.55), head=(.15 * up, 0, 0)); LYRA.do((-1.6, 0, -8.4), PI - .8, 'idle', emo='s', tears=True, armR=(1.2 * (1 - ease(1.0, 1.4, t)) * g + .1, 0), head=(0, .15, 0)); pk = LYRA.pt('ArmL', (0, 0, 0)) * 0 + LYRA.M @ V((.55, -.45, -.75)); h = (K_.hand('L') + K_.hand('R')) / 2 + V((0, .3, 0)); p = LYRA.hand('R').lerp(h, ease(.8, 1.3, t)).lerp(pk, ease(5.4, 6.2, t)); star_(p, .4, t * .4, .6 + 5 * ease(3.0, 3.6, t) * (1 - ease(6.4, 7, t))); PT[0].at(p + V((0, .4, .5)), None, (1, .7, .2), 150 * ease(3.0, 3.6, t), .3); lit((0, 3, -8), kp=110, front=PI, dist=6, k=(1, .9, .8), rp=300); shoot((mix(-.2, -.6, u), 3.5, mix(3.8, 2.6, u)), (-.25, 2.8, -8), 42, None, 3)
@shot('15E', 'engine')
def _(t, u):
    calm(); un = ease(1.2, 1.8, t); L = TL['15E']['lines'][0]; fa = ease(L['at'] + .9, L['end'] + .3, t)
    if t < 2.4: K_.do((1.35, 0, -8.5), PI / 2 + .6, 'idle', emo='s', armL=(1.2, -.1), armR=(1.25, -.3), head=(.35, 0, 0)); LYRA.do((-1.35, 0, -8.5), -PI / 2 - .6, 'idle', emo='s', armR=(1.2, -.1), head=(.35, 0, 0), tears=True); h1, h2 = K_.hand('L'), LYRA.hand('R'); e_ = h1.lerp(h2 + V((.7, -1.7, 0)), un); SCARF.set([h2 + V((0, .28 * math.cos(q * 1.57), .42 * math.sin(q * 1.57 + .8))) for q in range(5)] + [h2.lerp(e_, k / 6) - V((0, 2.2 * (1 - un) * k / 6 * (1 - k / 6), 0)) for k in range(1, 7)]); lit((0, 3, -8.5), kp=130, front=PI, k=(1, .88, .78), dist=5); shoot((.4, 4.4, 2.2), (0, 2.6, -8.5), 38, None, 2.4)
    else: K_.do((1.0, 0, -9.4), PI + .5, 'kneel', emo='s', tears=True, armL=(1.1, .15), armR=(1.0, .1), head=(.4, .15, 0)); LYRA.do((0, 0, 0), M=T(mix(-.9, -.7, fa), mix(2.3, .75, fa), mix(-8.5, -8.0, fa)) @ R(0, PI + .3, 0) @ R(.0 + 1.25 * fa, 0, .2 * fa), emo='s' if t < L['at'] + 1.2 else 'sleep', tears=t < L['at'] + 1.4, head=(.15 + .25 * fa, 0, .1), mouth=None if t < L['end'] else 'sleep', armR=(.5, .2), legL=(.3 * fa, 0), legR=(.2 * fa, 0)); LYRA.cube(mix(1, .1, fa)); PILL.used = True; PILL.o[0].matrix_world = UP @ T(-.2, .3, -10.4) @ R(0, .3, 0); lit((-.6, 2.4, -8.5), kp=120, front=PI, k=(1, .88, .78), dist=5, rp=260); shoot((mix(-.9, -.5, u), mix(4.4, 4.8, u), mix(-1.6, -2.0, u)), (-.1, mix(2.6, 1.7, fa), -8.6), 40, None, 2.8)
PILL = Auto(); rb.ROOT = SETS['cast']; PILL.o = [box((2.6, .6, 1.4), 'knit', (.84, .118, .149), .2)]; PILL.o += [box((1.9, .16, .5), 'knit', (.84, .118, .149), .05, T(1.7, -.2, .3) @ R(0, .4), PILL.o[0])]; PILL.objs = lambda: PILL.o
def lyra_asleep(x=-4.6, z=-8.2, c=.1): LYRA.do((x, 0, z), 0, 'lie', emo='sleep', scale=.8, armL=(.1, .3), armR=(.1, .4), head=(.2, 0, .1)); LYRA.cube(c); PILL.used = True; PILL.o[0].matrix_world = UP @ T(x, .25, z + 2.3) @ R(0, .1)
@shot('15F', 'engine')
def _(t, u):
    calm(.15); lyra_asleep(-4.4, -7); st = ease(.6, 1.6, t); w = ease(2.0, 3.8, t); K_.scarf = False; K_.do((0, .95 * ease(3.0, 3.5, t), mix(-6.5, -14, w)), 0, 'walk' if 2.0 < t < 3.8 else 'idle', emo='a', lean=-.16 * (1 - st), head=(.35 * (1 - st), 0, 0)); lit((0, 3, -8), kp=60, front=PI, dist=8, rp=420); h = hollow(); h.do((0, 0, -44), 0, .92, hL=(-22, 54 + .4 * math.sin(t * 23), -22), hR=(22, 54, -22), eye=1, nod=.55, lean=.12, reveal=.03, bend=1.4); BACKL.at((0, 30, 16), (0, 34, -44), (.6, .65, 1), 24000, 30); shoot((0, 2.4, mix(9, 7, u)), (0, 12, -22), 62, None, 7)
def chestlight(k): PT[0].at(K_.chest() + V((0, .1, 0)) + (K_.M.to_3x3() @ V((0, 0, -1))) * 1.0, None, (.95, .97, 1), 700 * k, .4); K_.part['Dream'].color = (*(mix(.0025, 1, k),) * 3, 1)
@shot('16A', 'engine')
def _(t, u):
    L = TL['16A']['lines']; op = ease(L[1]['end'] - .4, L[1]['end'] + .5, t); engine(.3 + .7 * op, .4, (0, 0, -14), beam=ease(.2, .7, t), crumble=-1); K_.scarf = False; K_.do((0, 1, -14), 0, 'idle', emo='n' if t < 2 else 'a', mouth='smile' if t > L[1]['end'] else None, head=(-.05, 0, 0)); LB.used = op > .01; LB.o[0].matrix_world = UP @ K_.M @ T(0, .25, -.6) @ Matrix.Diagonal((.9 * op + .01, .9 * op + .01, 1, 1)); RAYS.used = op > .01; [o.__setattr__('matrix_world', UP @ K_.M @ T(0, .25, -.6) @ R(0, 0, k * .7 + t) @ R(PI / 2 - .35 - .3 * hash_(k), 0, 0) @ T(0, 12 * op, 0) @ Matrix.Diagonal((1, op, 1, 1))) for k, o in enumerate(RAYS.o)]; chestlight(op); lit((0, 4, -14), kp=120, front=0, dist=6, rp=200); a = PI + .5 + 1.9 * u ** 1.7 * 1.6; a = mix(-.55, 5.9, u ** 1.8) + PI; shoot((math.sin(a) * mix(9, 7.4, u), 3.6 + 1.0 * u, -14 + math.cos(a) * mix(9, 7.4, u)), (0, 3.9, -14), 44, None, 3.4)
LB = Auto(); rb.ROOT = SETS['cast']; LB.o = [box((1, 1, .2), 'white', (1, 1, 1), .05)]; LB.objs = lambda: LB.o
RAYS = Auto(); RAYS.o = [box((.5, 24, .5), 'ray', (1, 1, 1), 0) for _ in range(9)]; RAYS.objs = lambda: RAYS.o
for _o in RAYS.o: _o.visible_shadow = False
def fade(A, a, d, seed=0):
    t = NOW['t']; q = min(1, max(0, (t - a) / d)); A.cut = q; c = A.M.translation; WHT.set(lambda i: (c + V((mix(-1.3, 1.3, hash_(i, seed)), mix(-2.4, 2.4, hash_(i, seed + 1)) + 5 * max(0, q * 1.5 - hash_(i, 2)) ** 1.2, mix(-.8, .8, hash_(i, seed + 3)))), max(0, .8 - max(0, q * 1.5 - hash_(i, 2))) * (q * 1.5 > hash_(i, 2)), i + t * 3) if q > 0 else None)
@shot('16B', 'lower', 'lower_night', 'hall', 'roof', 'roof_dusk')
def _(t, u):
    w = NOW['d'] / 4; k = min(3, int(t / w)); q = t - k * w; NOW['t'] = q
    if k == 0: only('cast', 'lower', 'lower_night'); lnight(); K_.do((35, 2.05, -.4), PI - .6, 'sit', emo='n'); WREN.do((35.6, .1, -5.3), PI + .1, 'idle', emo='n'); BOWL((35.4, 3.68, -2.6)); fade(K_, .3, 1.1); lit((35, 4, -1), kp=100, k=(1, .75, .5), front=PI, rp=150); shoot((37.2, 4.6, 7.6), (35.2, 4.0, -2), 44, None, 4)
    elif k == 1: only('cast', 'hall'); hall(.6); [m.put(at=(0, -60, 0)) for m in G['kids']]; lit((0, 3, -20), kp=330, front=PI, dist=7, rp=420); G['beam'].hide_render = True; K_.do((0, .85, -20), PI, 'idle', emo='j', scale=.6); fade(K_, .3, 1.1, 5); shoot((1.6, 4.6, -11.6), (0, 2.6, -20), 44, None, 4)
    elif k == 2: only('cast', 'lower', 'lower_night'); lnight(); BROCK.do((-1.6, 0, -.6), PI - .35, 'idle', emo='j' if q < 1.2 else 'n', mouth='grin' if q < 1.2 else 'flat', armR=(1.45, .1)); [CRT(j, T((1.2, 3.2, 3.6)[j], .8, (-3, -3.6, -1.8)[j]) @ R(0, j)) for j in range(3)]; K_.do((0, 0, 0), M=T(1.7, .6, .2) @ R(0, PI, 0) @ R(-PI / 2), emo='s', head=(-.95, 0, 0), armL=(2.4, .5), armR=(2.2, .6)); fade(K_, .3, 1.1, 9); lit((0, 3, 0), kp=170, front=PI, dist=7); shoot((.4, 2.4, 11.6), (.1, 2.5, 0), 44, None, 4)
    else: only('cast', 'roof', 'roof_dusk'); dusk(); sit2('n', 'j', dict(yaw=.15), dict(yaw=-.4 + .0, head=(0, -.3, 0))); fade(K_, .3, 1.1, 13); lit((0, 2.6, -10), kp=130, k=(1, .84, .7), front=0, dist=6); shoot((0, 3.2, -20.6), (0, 2.2, -10), 40, None, 3.4)
@build('tunnel')
def _():
    G['tun'] = []
    for k in range(46): z = -k * 9; [box((7.6, 1.4, 8.8), 'metal', ((.5, .36, .28), (.36, .38, .48))[k % 2], .2, T(600, 0, z) @ R(0, 0, a * PI / 4) @ T(0, 9.2, 0)) for a in range(8)]; G['tun'] += [(box((3, .5, 1), 'neon', DREAMS[(k + a) % 6], .1, T(600, 0, z) @ R(0, 0, a * PI / 2 + PI / 4) @ T(0, 8.2, 0)), z, DREAMS[(k + a) % 6]) for a in range(4)]
    X = 700; box((26, 40, 2), 'metal', (.36, .3, .28), .4, T(X, 0, -2)); disc(8, 1, 'metal', (.62, .5, .32), T(X, 0, -.8) @ R(PI / 2), 40); disc(7.2, .6, 'plastic', (.95, .92, .82), T(X, 0, -.3) @ R(PI / 2), 40); [box((.3, 1.2 if k % 3 == 0 else .7, .2), 'plastic', (.2, .18, .2), .02, T(X, 0, .1) @ R(0, 0, -k * .28 + 1.4) @ T(0, 6.2, 0)) for k in range(11)]; text('TAKE', 1.7, 'plastic', (.2, .18, .22), T(X - 3.3, 1.2, .1), depth=.05); text('RETURN', 1.35, 'plastic', (.1, .5, .3), T(X + 3.5, 1.2, .1), depth=.05); G['ndl'] = box((.5, 6.4, .3), 'plastic', (1, .6, .1), .08); disc(.9, .7, 'metal', (.5, .4, .3), T(X, 0, .4) @ R(PI / 2), 20); G['ndlight'] = [box((1.6, 1.6, .5), 'neon', c, .3, T(X + x, -10.5, -.6)) for x, c in ((-4, (1, .6, .2)), (4, (.3, 1, .55)))]; light('AREA', (1, .85, .7), 900, aim((X + 6, 9, 14), (X, 0, 0)), 6); light('AREA', (.5, .7, 1), 700, aim((X - 10, 4, 10), (X, 0, 0)), 6); [seg_((X + x, 20, -.5), (X + x * .8, 9, -.5), 1.2, 'plastic', (.8, .82, .9)) for x in (-9, -5, 5, 9)]
@shot('16C', 'tunnel')
def _(t, u):
    sky((.02, .02, .05), (.02, .02, .05), (.01, .01, .03)); c = NOW['d'] * .62
    if t < c:
        z = -t * t * 11 - t * 40; f = z - 26; [o.__setattr__('color', (*(v * (1.2 if zz > f else .02) for v in lin(cc)), 1)) for o, zz, cc in G['tun']]; WHT.set(lambda i: (V((600 + math.sin(i * 2.4 + t * 6) * (2 + 4 * hash_(i)), math.cos(i * 2.4 + t * 6) * (2 + 4 * hash_(i)), f - 10 * hash_(i, 1) * (1 if i < 90 else -3))), 1.6 if i < 90 else .8, i + t * 9)); PT[0].at((600, 0, f), None, (.95, .97, 1), 9000, 2); PT[1].at((600, 2, z - 3), None, (.7, .8, 1), 900, 2); shoot(V((600 + 1.5 * math.sin(t * 3), 1.2 * math.cos(t * 2.4), z)) + shk(t, .15), (600, 0, z - 30), 82, 20, 9, roll=t * .9)
    else: q = t - c; a = mix(1.05, -1.0, pop(.45, q, .7) if q > .45 else 0); G['ndl'].matrix_world = UP @ T(700, 0, .3) @ R(0, 0, a) @ T(0, 2.6, 0); on = q > .8; [o.__setattr__('color', (*(v * (1 if (k == 1) == on else .03) for v in lin(cc)), 1)) for k, (o, cc) in enumerate(zip(G['ndlight'], ((1, .6, .2), (.3, 1, .55))))]; shoot(V((700 + 1, 1, mix(41, 37, q / 2.4))) + shk(t, .1 + hit(q, .8, .4)), (700, -1.6, 0), 46, None, 5)
@shot('16D', 'roof', 'roof_night')
def _(t, u):
    b0 = 4.6; br = 1 - math.exp(-max(0, t - b0) * 1.1); on = ease(b0, b0 + 2.5, t); night(lambda p: on); sky(*[tuple(mix(a, b, on) for a, b in zip(c, d)) for c, d in (((.16, .09, .22), (.9, .45, .5)), ((.07, .06, .18), (.4, .25, .6)), ((.012, .015, .06), (.08, .1, .4)))]); h = hollow(); C = V((20, -118, -150)); op = ease(.6, 2.6, t); h.do(C, 0, 3.0, eye=1, nod=-.35 * op, hL=C + V((-mix(66, 110, op), mix(20, 150, op), 30)), hR=C + V((mix(66, 110, op), mix(20, 150, op), 30)), reveal=ease(1.4, 4.4, t), burst=br * 1.7, jit=.8, eyecol=(1, .6, .1)); m = C + V((0, 90, 0)); WHT.set(lambda i: (C + V((math.sin(i * 2.4) * 16, ((t * 90 + 200 * hash_(i)) % 200) - 20, math.cos(i * 2.4) * 16)), 9, i + t) if 1.0 < t < b0 else None); SPK.set(lambda i: (m + V((mix(-190, 190, hash_(i)), 130 * hash_(i, 1) + 60 * min(1, t - b0) - 26 * (t - b0) ** 1.4, mix(-110, 150, hash_(i, 2)))), 9 * min(1, (t - b0) * 2), i + t * 2) if t > b0 else None); CONF.set(lambda i: (V((mix(-34, 60, hash_(i)), 60 - ((t - b0) * 16 + 50 * hash_(i, 1)) % 70 + 6, mix(-60, 10, hash_(i, 2)))), 3, i + t * 2) if t > b0 + 1.2 else None); BACKL.at((20, 120, -330), m, (.6, .5, 1), 1500000, 120); GOLDL.at(m + V((0, 60, 120)), m, (1, .9, .8), 900000 * ease(1, 4, t), 80); s_ = shk(t, .3 * (t < b0)); shoot(V((20, mix(64, 78, u), mix(44, 60, u))) + s_, V((20, mix(-4, 14, u), -150)) + s_, 62, 220, 12)
@shot('16E', 'engine')
def _(t, u):
    engine(1, .8, (0, 0, -14), beam=1, crumble=-1); K_.scarf = False; L = TL['16E']['lines'][0]; K_.do((0, 1, -14), PI + .45, 'idle', emo='n', mouth=None if t < L['end'] else 'smile', head=(.12, .15, 0), tears=t > 1); lyra_asleep(-5, -6.5, .4); q0 = L['end'] - .9; K_.last = 'ShoeL'; fade(K_, q0 - .6, NOW['d'] - q0 + .35); chestlight(.6); lit((0, 4, -14), kp=130, front=PI, dist=6, rp=300); up = ease(0, 1, u); shoot((mix(-1.6, -1, u), mix(3.4, 3.0, u), mix(-5.6, -4.8, u)), (0, mix(3.6, 3.2, up), -14), 42, None, 3)

# ================================================================ morning, star, first dream (scenes 17-19)
def wrist(t=0):
    h = LYRA.hand('R'); q = LYRA.M.to_quaternion(); SCARF.set([h + q @ V((.52 * math.cos(a * 1.57), .15, .52 * math.sin(a * 1.57))) for a in range(6)] + [h + V((.1 + .16 * k, -.35 * k, .1 + .1 * math.sin(NOW['t'] * 3 + k))) for k in range(1, 6)])
WK = Swarm(8, 'dream', None, .55)
@shot('17A', 'ave', 'ave_day')
def _(t, u):
    ave(day=True); ex = extras(8); z0 = -6; c = ease(3.6, 4.4, t); P_ = [(-7, 2), (6.5, -1), (-5, -10), (7.4, -12), (-9.5, -20), (3.4, -22), (-3.4, -29), (9, -30)]
    for k, (A, (x, z)) in enumerate(zip(ex, P_)): a = .7 + k * .28; up = ease(a + .5, a + 1.3, t); s_ = A.full; A.do((0, 0, 0), M=T(x, mix(.55, 1.0, up), z) @ R(0, PI + .4 * math.sin(k), 0) @ R(PI / 2 * (1 - up)), emo='sleep' if t < a + .3 else 'W' if t < a + 1.7 else 'j', legL=(1.5 * up, .05), legR=(1.5 * up, .05), armR=(2.0 * up, -.4) if k % 2 else None, armL=(1.9 * up, -.4) if k % 3 == 0 else None, head=(0, .5 * math.sin(t * 1.6 + k) * up, 0)); A.cube(1.5 if t > a else .03)
    WK.set(lambda i: (V((P_[i][0], 1.1 + 26 * max(0, (.7 + i * .28 - t) / 1.2), P_[i][1])), 1, t * 4 + i) if t < .7 + i * .28 else None); SPK.set(lambda i: (V((mix(-20, 20, hash_(i)), 40 - ((t * 7 + 40 * hash_(i, 1)) % 40), mix(-60, 6, hash_(i, 2)))), .8, i + t * 2) if i < 90 else None); q = ease(3.6, 5.0, t); FATHER.do((2.4, 0, -4.4), PI / 2 + .55, 'kneel' if t > 4.4 else 'idle', emo='W' if t < 5 else 'j', armL=(1.3, .5) if t > 4 else None, armR=(1.3, .5) if t > 4 else None) if t > 3.0 else None; GIRL.do((mix(-7, -.4, q), 0, mix(-9, -4.0, q)), PI + .95 if t > 5 else -PI / 2 - .8, 'run' if t < 4.95 else 'idle', emo='j' if t < 5.4 else 'n', mouth=None if talking('GIRL', t) else 'grin', armL=(2.2 + .5 * math.sin(t * 9), .6) if t > 5 else None, armR=(2.2 - .5 * math.sin(t * 9), .6) if t > 5 else None) if t > 3.3 else None; lit((1, 3, -4), kp=170, front=PI, dist=7, k=(1, .85, .65), r_=(1, .75, .4)); shoot((mix(mix(-3, 2, t / 4), 1.4, c), mix(6.5, 3.6, c), mix(24 - t * 2.6, 5.4, c)), (mix(0, .9, c), mix(4.4, 2.8, c), mix(-20, -4.4, c)), mix(54, 44, c), None, 4)
@shot('17B', 'ave', 'ave_day')
def _(t, u):
    ave(day=True); w = NOW['d'] / 3; k = min(2, int(t / w)); q = t - k * w; ex = extras(8); GLOW = lambda p: lit(p, kp=170, front=PI, dist=7, k=(1, .85, .65), r_=(1, .75, .4))
    if k == 0: a = t * 1.7; ex[4].do((math.sin(a) * .9, 0, -5 + math.cos(a) * .9), a + PI * .9, 'walk', emo='j', armL=(1.35, -.15), armR=(1.5, .25), rate=.7, amp=.5); SPK.set(lambda i: (V((math.sin(a + PI) * 1.2 + mix(-1.2, 1.2, hash_(i)), 5.4 * hash_(i, 1), -5 + math.cos(a + PI) * 1.2 + mix(-.8, .8, hash_(i, 2)))), .35, i + t) if i < 46 else None); GLOW((0, 3, -5)); shoot((1.5, 3.6, 7.2), (0, 2.9, -5), 44, None, 3.4)
    elif k == 1: BROCK.do((0, .6, -8), PI - .2, 'sit', emo='s', mouth='smile', tears=True, armL=(1.1, -.4), armR=(1.1, -.4), head=(-.05, 0, .08 * math.sin(t * 2))); box_k(T(0, .1, -8.4)); GLOW((0, 3, -8)); shoot((-1.0, 3.2, mix(2.4, 1.6, q)), (0, 2.7, -8), 42, None, 2.8)
    else: [A.do((x, 0, -6 + z), y, 'idle', emo='j', tears=k_ % 2 == 0, armL=(1.35, -.35), armR=(1.35, -.35), lean=-.08) for k_, (A, x, z, y) in enumerate(((ex[1], -1.1, 0, -PI / 2), (ex[2], .7, 0, PI / 2), (ex[6], 3.6, -4, -PI / 2), (ex[3], 5.4, -4, PI / 2)))]; GLOW((0, 3, -6)); shoot((mix(-.6, .8, q / w), 3.6, 5.6), (.4, 3.0, -6), 44, None, 3.4)
def box_k(m): KB.used = True; KB.o[0].matrix_world = UP @ m
KB = Auto(); rb.ROOT = SETS['cast']; KB.o = [box((9, 1.1, 2.4), 'pave', (.5, .5, .6), .1)]; KB.objs = lambda: KB.o
def lday(): sky((1, .78, .55), (.7, .75, .85), (.3, .5, .9), .9); ev.volumetric_end = 60; SC.view_settings.exposure = .25
@shot('17C', 'lower', 'lower_day')
def _(t, u):
    lday(); kid = extras(1)[0]; dr = .7; kid.do((2.6, 0, -.6), PI + .5 if t > 1 else PI / 2 + .3, 'idle', scale=.6, emo='W' if t < 3.4 else 'j' if t > 5.6 else 'w', head=(-.25, .2, 0), armL=(1.2, -.1) if t < dr else (.3, .3) if t < 6 else (1.3, -.1), armR=(1.2, -.1) if t < dr else (.3, .3) if t < 6 else (1.3, -.1)); f = max(0, t - dr); kick = ease(1.7, 2.2, t) * (1 - ease(2.9, 3.4, t)); bd = ease(3.5, 4.0, t) * (1 - ease(4.2, 4.6, t)); L = TL['17C']['lines'][0]; BROCK.do((-1.9, 0, -.2), PI + .0 - 1.2 * (1 if t < 5.2 else .75), 'idle', emo='a' if t < 2.7 else 's' if t < 4.2 else 'n', mouth='flat' if t < 4 else None if t < L['end'] else 'smile', legR=(-.9 * kick, 0), lean=-.75 * bd, armL=(1.2 * bd + 1.25 * ease(4.3, 4.9, t), -.2), armR=(1.2 * bd + 1.25 * ease(4.3, 4.9, t), -.2), head=(.2 * (t > 2.6), 0, 0)); h = (BROCK.hand('L') + BROCK.hand('R')) / 2
    for k in range(3): x = (0.0, 1.0, 3.8)[k]; CRT(k, (T(2.2, 1.9 + k * 1.5, .3) if t < dr else T(x, max(.78, 1.9 + k * 1.5 - 14 * f * f), (.9, -1.2, 1.0)[k]) @ R(0, k + min(1, f), 0)) if not (k == 0 and t > 3.9) else Matrix.Translation(V((0, .78, .9)).lerp(h + V((.5, .3, .2)), ease(3.9, 4.5, t))) @ R(0, .2))
    lit((0, 3, 0), kp=130, front=PI, dist=7, k=(1, .9, .75), r_=(1, .8, .5)); shoot((mix(.7, .3, u), 3.3, 15), (.35, 2.5, 0), 42, None, 4)
@shot('17D', 'lower', 'lower_day')
def _(t, u): lday(); SC.view_settings.exposure = .05; lit((35, 2.6, 0), kp=90, front=PI, dist=5, k=(1, .85, .65)); SPK.set(lambda i: (V((mix(33, 37, hash_(i)), 2 + 3 * ((hash_(i, 1) + t * .05) % 1), mix(-1.5, 2, hash_(i, 2)))), .08, i) if i < 24 else None); shoot((35.9, 3.8, mix(8.4, 6.4, u)), (35, 2.6, -.4), 38, None, 2.4)
@shot('17E', 'lower', 'lower_day')
def _(t, u):
    lday(); sl = ease(2.6, 3.4, t); L = TL['17E']['lines'][0]; egg = ease(1.2, 1.9, t); WREN.do((35.2, .1, -5.3), PI, 'idle', emo='j' if t < 3.3 else 'w' if t < L['end'] else 's', mouth='smile' if t < 3.4 else None if t < L['end'] else 'flat', armR=(1.3 + .15 * egg * math.sin(t * 6) * (t < 2) if t < 3.8 else .4, -.15), armL=(1.2 if t < 1 else .3, -.1), head=(-.06 + .15 * math.sin(t * 4) * (t < 3) * .3, 0, .22 * ease(3.6, 4.2, t)), lean=-.16 * sl * (1 - ease(3.8, 4.4, t))); BOWL((35.0, 3.68, mix(-3.4, -1.9, sl))); STEAM.set(lambda i: (V((35 + .3 * math.sin(i * 2 + t), 4.4 + ((t * .6 + hash_(i)) % 1) * 1.6, mix(-3.9, -2.3, sl) + .2 * math.cos(i + t))), .7 * (1 - (t * .6 + hash_(i)) % 1), i)); lit((35.2, 4.6, -5), kp=90, front=PI, dist=5, k=(1, .88, .7)); shoot((35, 6.6, 4.8), (35, 4.3, -4), 42, None, 4)
STEAM = Swarm(10, 'soft', ((.5, .48, .46),), .22)
@shot('17F', 'ave', 'ave_day', 'lower', 'lower_day')
def _(t, u):
    L = TL['17F']['lines'][0]; w = NOW['d'] / 3; k = min(2, int(t / w)); ex = extras(8); A = (ex[7], ex[2], ex[5])[k]
    if k == 0: only('cast', 'lower', 'lower_day'); lday(); x, z = 20, 0
    else: only('cast', 'ave', 'ave_day'); ave(day=True); x, z = (0, -8) if k == 1 else (6, -30); sky((1, mix(.74, .5, k / 2), .3), (.75, .5, .6), (.25, .3, .7))
    LYRA.do((x - 1.7, 0, z), -PI / 2 - .5, 'idle', emo='w' if k < 2 else 's', armR=(1.4 + .08 * math.sin(t * 5), -.05), armL=(.3, .2), head=(-.1, 0, 0)); wrist(); A.do((x + 1.9, 0, z), PI / 2 + .5, 'idle', emo='n' if t % w < .6 else 's', mouth='flat', head=(.1, .4 * math.sin((t % w) * 7) * (t % w > .8), 0)); A.cube(1.2); lit((x, 3, z), kp=170, front=PI, dist=7, k=(1, .85, .65), r_=(1, .7, .4)); shoot((x + mix(-.5, .5, u), 3.6, z + 10.6), (x, 3.0, z), 44, None, 3.2)
def starry(): sky((.10, .09, .22), (.035, .045, .14), (.008, .012, .05)); ev.volumetric_end = 420; city_on(lambda p: .55 if hash_(p.x, 3) > .5 else 0)
def lsit(**k): LYRA.do((-1.5, .27, -9.9), k.pop('yaw', 0), 'sit', legL=(1.15 + .15 * math.sin(NOW['t'] * 2), .05), legR=(1.15 - .15 * math.sin(NOW['t'] * 2), .05), **k)
@shot('18A', 'roof', 'roof_night', 'stars')
def _(t, u): starry(); lsit(emo='s', head=(-.2, 0, 0)); wrist(); c = .8 * ease(0, 3.2, t) + .2 * u; KEYL.at((-10, 12, -2), (0, 2, -10), (.6, .7, 1), 700, 5); shoot((mix(-2, 0, c), mix(-2, 5.6, c), mix(4.5, 2.6, c)) if False else (mix(2.4, 0, c), mix(3.2, 5.2, c), mix(6, 4, c)), (mix(-1, 0, c), mix(2.4, 7.2, c), -14), 58, None, 7)
@shot('18B', 'roof', 'roof_night', 'stars')
def _(t, u): starry(); lsit(emo='s', yaw=.1, tears=t > 1, head=(.32 * (1 - ease(3.4, 4, t)), 0, 0), armR=(1.15, -.5), armL=(1.2 + .06 * math.sin(t * 9), -.55)); wrist(); lit((-1.5, 2.8, -10), kp=130, front=.1, k=(.85, .88, 1), rp=200); shoot((mix(-1.0, -1.4, u), 3.0, mix(-17, -16, u)), (-1.5, 2.1, -10), 38, None, 2.4)
@shot('18C', 'roof', 'roof_night', 'stars')
def _(t, u):
    starry(); o = ease(.6, 1.6, t); un = ease(2.8, 4.2, t); lsit(emo='W', yaw=.1, head=(.35, 0, 0), armR=(mix(.4, 1.15, o), -.5), armL=(mix(.3, 1.15, o), -.5)); p = (LYRA.M @ V((.55, -.5, -.8))).lerp((LYRA.hand('L') + LYRA.hand('R')) / 2 + V((0, .6, -.3)), o); star_(p, .45 * (1 + .3 * un), t * .7, 1 + 1.5 * o + 1.5 * un) if un < .95 else None; PT[0].at(p + V((0, .2, -.7)), None, (1, .7, .2), 34 * (.4 + o + un), .3); GSW.set(lambda i: (p + V((math.sin(i * 2.4 + t * 2) * (.3 + 2.4 * un * hash_(i)), 3.4 * un * hash_(i, 1), math.cos(i * 2.4 + t * 2) * (.3 + 1.2 * un * hash_(i)))), .34, i + t * 2) if un > .03 else None); lit((-1.5, 2.8, -10), kp=70, front=.1, k=(.85, .88, 1), rp=200); shoot((mix(-1.3, -1.6, u), 3.7, mix(-14.6, -14.2, u)), (-1.5, mix(1.6, 2.2, un), -10.6), 36, None, 2.6)
GSW = Swarm(110, 'spark', ((1, .62, .1), (1, .75, .25), (1, .5, .05)), .22); GOLD2 = Swarm(60, 'spark', ((1, .62, .1), (1, .75, .25)), .16)
KG = Actor('kael', 'KAEL', .8, (.855, .643, .455), (.47, .478, .518), (.36, .26, .18), (.11, .086, .094), None, (.84, .118, .149), 'cloth', kael_dress); ghost_('gold', (1, .42, .04), .5, .72); KG.dress_all('gold')
for _o in KG.tail.o: _o.data = _o.data.copy(); _o.data.materials.clear(); _o.data.materials.append(MAT['gold'])
PODK = Actor('kael', None, .62, (.855, .643, .455), (.92, .94, .97), (.92, .94, .97), (.11, .086, .094), None, (.92, .94, .97)); PODK.scarf = False
def ghost(yaw=0, **k): KG.do((1.5, .27, -9.9), yaw, 'sit', legL=(1.2, .05), legR=(1.2, .05), **k); t = NOW['t']; GOLD2.set(lambda i: (KG.M.translation + V((mix(-1.4, 1.4, hash_(i)), -1.4 + ((t * .8 + 4.5 * hash_(i, 1)) % 4.5), mix(-.8, .8, hash_(i, 2)))), .8, i + t)); PT[1].at(KG.M.translation + V((-1.4, 1.4, -1.6)), None, (1, .65, .2), 90, .8)
@shot('18D', 'roof', 'roof_night', 'stars')
def _(t, u):
    starry(); b = ease(.2, 1.9, t); L = TL['18D']['lines'][0]; wv = 2.1 < t < 4.2; wr = t < 3.0; lsit(emo='W' if t < 5 else 'w', yaw=-.3, head=(0, -.6 * ease(.6, 1.2, t), 0), armR=(.4, .1), look='l' if t > 1 else 'c'); wrist()
    if t < 1.9: GSW.set(lambda i: (V((-1.5, 2.4, -11)).lerp(V((1.5 + mix(-1.2, 1.2, hash_(i)), .5 + 4 * hash_(i, 1), -10 + mix(-.6, .6, hash_(i, 2)))), ease(0, 1, b * 1.4 - hash_(i, 3) * .4)) + V((0, 2.4 * math.sin(PI * b) * hash_(i, 2), 0)), .9, i + t * 3))
    if t > 1.2: ghost(yaw=(-.7 if wr else .5) * 1.0 * ease(1.6, 2, t) , emo='n' if t < 7 else 'w', head=(0, .25 if not wr else 0, 0), armR=(2.5, .35 + .3 * math.sin(t * 11)) if wv else (.5, .1), armL=(.5, .1)); KG.cut = 1 - ease(1.2, 2.0, t); KG.cut = max(0, KG.cut)
    lit((-1.5, 2.8, -10), kp=80, front=0, k=(.85, .88, 1), rp=160); a = mix(-.35, .3, u); shoot((math.sin(a) * 11.4, 3.3, -10 - math.cos(a) * 11.4), (0, 2.5, -10), 40, None, 4)
@shot('18E', 'roof', 'roof_night', 'stars')
def _(t, u):
    starry(); a = 3.6; b = 6.6; lsit(emo='s', yaw=-.35, tears=True, head=(0, -.35, 0), armR=(.5 + 1.6 * ease(6.8, 7.4, t), .1 - .75 * ease(6.8, 7.4, t)), armL=(.5, .1), look='l'); ghost(yaw=.45, emo='n' if t < 7.4 else 'j', head=(0, .2, 0), armL=(.6 + .4 * math.sin(t * 3), .1), armR=(.6, .1)); K_.do((0, -300, 0)); K_.used = False
    if 2.2 < t < 7.6: q = t - 2.2; x = mix(-5, .6, min(1, q / 1.6)); rot = ease(.8, 1.6, q) * 2 * PI; LG.do((0, 0, 0), M=T(x, 6.6 + (.8 * math.sin(PI * min(1, max(0, (q - .8) / .8)))) - 1.9 * ease(1.8, 2.1, q), -3) @ R(0, 0, rot) @ R(PI / 2 * ease(1.8, 2.1, q)), emo='j', mouth='grin', armL=(.1, 1.5 + .8 * ease(.6, .9, q)), armR=(.1, 1.5 + .8 * ease(.6, .9, q)), legL=(.3 * math.sin(t * 13) * (q > 2), .3), legR=(-.3 * math.sin(t * 13) * (q > 2), .3), head=(.7 * ease(1.8, 2.1, q), 0, 0), tears=False)
    if t < a: p, q_, fv = (.3, 3.2, -18.2), (1.1, 2.5, -10), 42
    elif t < b: p, q_, fv = (0, 4.0, -21), (0, 4.0, -8), 44
    else: p, q_, fv = (-.4, 3.1, -16.4), (-1.5, 2.5, -10), 40
    lit((-1.5, 2.8, -10), kp=90, front=-.3, k=(1, .86, .65), rp=160); shoot(p, q_, fv, None, 3)
LG = Actor('lyra', None, .8, (.62, .41, .27), (1, .8, .14), (.26, .3, .46), (.93, .45, .12), (.1, .95, .9), dress=lyra_dress); LG.dress_all('gold')
@shot('18F', 'roof', 'roof_night', 'stars')
def _(t, u):
    starry(); L = TL['18F']['lines'][0]; d0 = 2.0; r_ = ease(2.6, 3.2, t); lsit(emo='s' if t < L['at'] - .3 else 'w', yaw=-.35 + .3 * ease(4.4, 5.2, t), tears=True, head=(-.05 + .03 * math.sin(t * 1.7) + .16 * ease(L['end'] + .5, L['end'] + 1.7, t), -.3 + .3 * ease(4.4, 5.2, t), .07 * ease(L['end'] + .3, L['end'] + 1.6, t)), armR=(1.35 * r_ * (1 - ease(4.6, 5.4, t)) + .3, .1), armL=(.4, .1), mouth='smile' if t > L['end'] + .3 else None, look='l' if t < 4.6 else 'c'); wrist()
    if t < 4.2: ghost(yaw=.3, emo='j', mouth='smile', armR=(2.75, .1), head=(-.3, 0, 0)); KG.cut = ease(d0, 4.0, t)
    q = max(0, t - d0); GSW.set(lambda i: (V((1.5 + mix(-1.2, 1.2, hash_(i)), .6 + 4 * hash_(i, 1), -10)) + V((math.sin(i) * 1.2, 3.4, 0)) * max(0, q - 1.6 * hash_(i, 2)) ** 1.3, .9 * max(0, 1 - .3 * max(0, q - 1.6 * hash_(i, 2))), i + t * 2) if q > 1.6 * hash_(i, 2) else None); c = ease(4.0, 5.2, t); pu = max(0, t - 4.6) / 4.9; lit((-1.5, 2.8, -10), kp=110, front=-.1, k=(1, .9, .8), rp=200); shoot((mix(0, -1.2, c) - .12 * pu, mix(3.2, 2.7, c) + .1 * pu, mix(-20, -15.6, c) + 1.7 * pu), (mix(0, -1.5, c), mix(2.6, 3.2, c) - .45 * pu, -10), mix(40, 42, c), None, 2.8)
@shot('19A', 'hole', 'heap', 'engine')
def _(t, u):
    c = 2.6
    if t < c: only('cast', 'hole', 'heap'); sky((.012, .008, .025), (.02, .02, .05), (.01, .01, .03)); [o.__setattr__('hide_render', True) for o, *_ in G['disc']]; y = 24 - 14 * t - 22 * t * t; GOLD2.set(lambda i: (V((math.sin(i * .5 + t * 3) * 2.4, y - 20 - i * .25, math.cos(i * .5 + t * 3) * 2.4)), 2, i + t)); PT[0].at((0, y - 22, 0), None, (1, .7, .25), 5000, 1.5); shoot((0, y, .5), (0, y - 30, 0), 74, 24, 8, roll=t * .6)
    else:
        only('cast', 'engine'); q = t - c; engine(0, 0); G['ringL'][30][0].color = (*(v * ease(1.0, 1.2, q) * (.8 + .2 * math.sin(t * 9)) for v in lin((1, .72, .2))), 1); G['ringL'][30][0].scale = (1, 1, 1); p = V(tuple((UP.inverted() @ G['ringL'][30][0].matrix_world).translation)); PT[0].at(p + V((0, 0, 4)), None, (1, .7, .25), 5000 * ease(1.0, 1.2, q), 1); RIP.used = q < 1.6; [o.__setattr__('matrix_world', UP @ Matrix.Translation(p + V((0, 0, 3))) @ R(0, 0, k * PI / 12) @ T(0, 1 + 26 * q * (1 - .0), 0) @ Matrix.Diagonal((1 + 7 * q, max(.05, 1 - q * .6), 1, 1))) for k, o in enumerate(RIP.o)]; shoot((mix(2, 1, u), 12, mix(26, 14, ease(0, 3.4, q))), (p.x * .5, mix(26, 18, ease(0, 3, q)), -60), 60, None, 9)
RIP = Auto(); rb.ROOT = SETS['cast']; RIP.o = [box((1, .3, .2), 'spark', (1, .7, .2), .05) for _ in range(24)]; RIP.objs = lambda: RIP.o
@build('panel')
def _():
    X = 800; box((34, 40, 2), 'metal', (.2, .21, .29), .5, T(X, 0, -2)); box((19, 14, 1.4), 'metal', (.34, .35, .44), .5, T(X, 4, -1.2)); box((17, 12, .4), 'glass', (.01, .03, .04), .2, T(X, 4, -.4)); G['wave'] = [box((.22, .3, .1), 'neon', (.25, 1, .85), .02) for _ in range(74)]; G['ltr'] = [text(c, 3.4, 'sign', (1, .8, .3), T(X - 5.4 + k * 3.6, 1.2, .1), depth=.06) for k, c in enumerate('KAEL')]
    box((17, 6, 1.4), 'metal', (.34, .35, .44), .4, T(X, -8, -1.2)); box((4.6, 5, .3), 'glass', (.01, .01, .02), .1, T(X + 5, -8, -.4)); text('DREAMS', 2.1, 'sign', (.75, .9, 1), T(X - 3.1, -8, -.3), depth=.06); G['num'] = [text(c, 4.2, 'sign', q, T(X + 5, -8, 0), depth=.06) for c, q in (('0', (.75, .9, 1)), ('1', (1, .75, .15)))]; box((5, 3, .6), 'metal', (.2, .21, .29), .1, T(X + 5, -4.2, .1)); box((5, 3, .6), 'metal', (.2, .21, .29), .1, T(X + 5, -11.8, .1)); [box((.7, .7, .4), 'neon', NEON[k % 5], .1, T(X - 13, 8 - k * 2.4, -.8)) for k in range(6)]; [box((2.4, .8, .5), 'plastic', (.5, .52, .62), .1, T(X + 13, 8 - k * 2, -.8)) for k in range(8)]; light('AREA', (.6, .75, 1), 4200, aim((X - 8, 14, 16), (X, 0, 0)), 8); light('AREA', (1, .7, .35), 2400, aim((X + 12, -6, 14), (X, 0, 0)), 6); [seg_((X + x, 20, -1), (X + x * .9, 12, -1), 1, 'plastic', (.8, .82, .9)) for x in (-10, -4, 6, 11)]
def panel(): sky((.02, .02, .04), (.02, .02, .05), (.01, .01, .03)); SC.view_settings.exposure = .4
@shot('19B', 'panel')
def _(t, u):
    panel(); b1 = [1.6, 2.9, 3.9, 4.8, 5.6, 6.4, 7.2]; pulse = lambda q: 0 if q < 0 or q > .5 else (3.4 * math.sin(q * 26) * math.exp(-q * 7)); [o.__setattr__('matrix_world', UP @ T(800 - 8 + k * .22, 7 + sum(pulse(t - b - (1 - k / 74) * 0 - (74 - k) / 74 * .9 + .45) for b in b1), 0) @ Matrix.Diagonal((1, 1.6, 1, 1))) for k, o in enumerate(G['wave'])]; n0 = TL['19B']['lines'][0]['end']; [o.__setattr__('hide_render', t < n0 + .25 + k * .42) for k, o in enumerate(G['ltr'])]; [o.__setattr__('hide_render', k == 1) for k, o in enumerate(G['num'])]; shoot((800 + mix(2, .4, u), mix(1, 1, u), mix(42, 34, u)), (800, mix(0, .6, u), 0), 46, None, 5)
@shot('19C', 'panel')
def _(t, u):
    panel(); r0 = 2.6; q = ease(r0, r0 + .6, t); sh = .08 * math.sin(t * 60) * (1.2 < t < r0 + .7); a, b = G['num']; a.matrix_world = UP @ T(805 + sh, -8 + 4 * q, 0) @ Matrix.Diagonal((1, max(.02, 1 - q), 1, 1)); b.matrix_world = UP @ T(805 + sh, -12 + 4 * q, 0) @ Matrix.Diagonal((1, max(.02, q), 1, 1)); a.hide_render = q > .98; b.hide_render = q < .02; [o.__setattr__('matrix_world', UP @ T(800 - 8 + k * .22, 7, 0)) for k, o in enumerate(G['wave'])]; PT[0].at((805, -8, 5), None, (1, .7, .2), 260 * q, .5); shoot((mix(800, 800.6, u), -5.6, mix(41, 37, u)), (800.3, -5, 0), 42, None, 5)
@build('dreamroof')
def _():
    [box((.8, 7.4, 1), 'plastic', (.97, .97, 1), .1, T(q * 2.6, 3.7, -2)) for q in (-1, 1)]; box((6, .9, 1), 'plastic', (.97, .97, 1), .1, T(0, 7.6, -2)); G['dd'] = box((4.4, 7, .4), 'plastic', (.93, .94, .98), .1, T(0, 3.7, -2)); G['knob'] = box((.9, .28, .3), 'metal', (1, .8, .3), .08, T(1.4, 3.5, -1.5)); box((4.3, .12, .5), 'white', (1, .95, .85), 0, T(0, .16, -1.8)); light('AREA', (1, .75, .4), 1500, aim((8, 18, 12), (0, 1, 0)), 10); light('AREA', (.6, .5, 1), 1500, aim((-14, 12, -6), (0, 1, 0)), 10); G['one'] = [box(s_, 'white', (1, .85, .5), 0, T(4, 60, -140) @ R(0, 0, a)) for s_, a in (((1.6, 9, 1.6), 0), ((1.6, 9, 1.6), PI / 2), ((3.4, 3.4, 1.6), .785))]; haze((300, 120, 300), T(0, 30, 0), .0022, (1, .85, .7))
def droof(): sky((.75, .42, .28), (.3, .17, .36), (.05, .05, .2)); ev.volumetric_end = 260; city_on(lambda p: .35)
GC = Auto(); rb.ROOT = SETS['cast']; GC.o = [box((.62, .62, .3), 'spark', (1, .66, .12), .06)]; GC.objs = lambda: GC.o
def goldcube(k=1.0): GC.used = True; GC.o[0].matrix_world = UP @ K_.M @ T(0, .25, -.56); GC.o[0].color = (*(v * k for v in lin((1, .66, .12))), 1); PT[0].at(K_.M @ V((0, .3, -1.6)), None, (1, .68, .2), 60 * k, .4)
@shot('19D', 'roof', 'dreamroof')
def _(t, u):
    droof(); K_.scarf = False; wake = ease(.5, 1.4, t); dn = ease(4.2, 4.9, t) * (1 - ease(6.2, 6.9, t)); e = V((0, 3.75, 8)); b = max(0, 1 - ease(.4, 1.3, t) + .8 * math.exp(-((t - 1.7) * 7) ** 2)); K_.do((0, 0, 0), M=T(0, 2.4, 8) @ T(0, 0, -.55 if dn < .5 else -.1), armL=(mix(.4, 1.45, ease(1.4, 2.4, t)) - .7 * dn, -.6 + .7 * dn), armR=(mix(.4, 1.45, ease(1.4, 2.4, t)) - .7 * dn, -.6 + .7 * dn))
    if 4.2 < t < 6.8:
        K_.do((0, 0, 8), 0, 'idle', emo='W' if t < 5.8 else 'j', head=(.42 * ease(4.2, 4.7, t) * (1 - ease(5.7, 6.2, t)), 0, 0), armL=(.95, -.3), armR=(.95, -.3)); goldcube(1.3); K_.nohead = False; SC.view_settings.exposure = .45; lit((0, 3, 8), kp=110, front=0, k=(1, .8, .55), dist=5, rp=260); q_ = (t - 4.2) / 2.6; shoot((.5 - .3 * q_, 3.5, 1.4 + .6 * q_), (0, 3.0, 8), 42, None, 2.6); return
    dn = 0; FP()
    goldcube(1.2) if dn > .02 else None; K_.nohead = dn >= .3; up_ = ease(2.8, 3.6, t) * (1 - ease(4.0, 4.5, t)); tgt = e + V((0, -.6 + 6 * up_ - 13 * dn, -10 + 3.6 * dn)); SC.view_settings.exposure = mix(.45, -9, min(1, b)); lit(e + V((0, -1, -2)), kp=70, front=PI, k=(1, .85, .6), rp=60, dist=5); shoot(e + V((0, .35 * dn, .5 * dn)), tgt, mix(80, 70, dn), 9 if t > 1.2 else 1.2, mix(1.2, 5, wake))
@shot('19E', 'roof', 'dreamroof')
def _(t, u):
    droof(); [o.__setattr__('hide_render', True) for o in SETS['roof'].objects if o.type == 'MESH' and (lambda p: abs(p.x) < 7 and 2 < p.z < 17 and p.y > .5)((UP.inverted() @ o.matrix_basis).translation)]; K_.scarf = False; kn = [.7, 1.1, 1.5]; j = sum(hit(t, a, .06, 9) for a in kn); G['dd'].matrix_world = UP @ T(j * math.sin(t * 90), 3.7, -2 + j); K_.do((-.9, 0, mix(4.6, 2.0, ease(1.6, 5, t))), -.1, 'walk' if 1.6 < t < 4.6 else 'idle', emo='w', rate=.6, amp=.6, armR=(1.35 * ease(5.2, 6.4, t), -.05)); goldcube(1); sl = ease(2.0, 3.2, t); SCARF.set([V((.5, .2, -1.9)), V((.6 + .2 * math.sin(t * 2), .14, -1.9 + 1.4 * sl)), V((.2, .14, -1.8 + 3.0 * sl)), V((.7, .14, -1.7 + 4.2 * sl))]); PT[1].at((0, .6, -.6), None, (1, .9, .7), 90, .5); lit((-.6, 3, 2), kp=110, front=PI, k=(1, .8, .55), dist=6, rp=240); shoot((mix(2.4, 1.8, u), mix(4.6, 4.3, u), mix(15, 11.5, u)), (mix(-.3, -.1, u), mix(3.0, 3.1, u), -1), 44, None, 4)
@shot('19F', 'roof', 'dreamroof')
def _(t, u): droof(); K_.scarf = False; c = .75; tr = ease(.25, c, t); g_ = ease(0, .22, t); K_.do((.32, 0, mix(.6, .25, g_)), 0, 'idle', armR=(mix(1.55, 1.93, g_) - .1 * tr, .02)); G['knob'].matrix_world = UP @ T(1.4, 3.5, -1.5) @ R(0, 0, -.9 * tr); shoot((3.0, 4.6, 3.2), (1.4, 3.4, -1.6), 40, None, 2.4); SC.view_settings.exposure = .4 if t < c else -20
@build('card')
def _():
    X = 900; box((60, 90, 1), 'wall', (.05, .045, .11), 0, T(X, 0, -8)); box((17.5, 14.5, .6), 'plastic', (.10, .09, .2), .7, T(X, 2.2, -.8)); box((17.9, 14.9, .4), 'plastic', (1, .74, .2), .7, T(X, 2.2, -1.1)); [text(s_, z, 'card', c, T(X, y, 0), depth=.06) for s_, z, c, y in (('You still', 2.5, (1, 1, 1), 6.6), ('remember him.', 2.35, (1, 1, 1), 3.9), ('What was', 2.5, (1, .8, .25), .6), ('his name?', 2.5, (1, .8, .25), -2.1))]; box((16, 3.1, .6), 'plastic', (1, .74, .2), .6, T(X, -8.6, -.8)); text('Tell us in the comments', 1.32, 'card', (.05, .045, .11), T(X, -8.6, -.35), depth=.05); light('AREA', (1, .93, .85), 4500, aim((X + 16, 4, 22), (X, -3, 0)), 14)
MAT['card'] = glow('card', 1.0)
@shot('19G', 'card')
def _(t, u): sky((.03, .03, .06), (.03, .03, .07), (.02, .02, .06)); SC.view_settings.exposure = .2; star_((900, 13.6, 0), 2.4 * pop(.2, t, .5) + .01, t * 1.3, 1.2); GOLD2.set(lambda i: (V((900 + mix(-10, 10, hash_(i)), -18 + ((t * 2 + 40 * hash_(i, 1)) % 40), mix(-6, -2, hash_(i, 2)))), 1.2, i + t)); shoot((900, 0, 36), (900, 0, 0), 52, 36, 11)
_k2 = K_.apply
def _k3():
    _k2()
    if K_.used: K_.wrap.hide_render = not K_.scarf or getattr(K_, 'fp', False) or K_.wrap.parent.hide_render
    if K_.used and K_.wrap.parent.hide_render: [o.__setattr__('hide_render', True) for o in K_.tail.o]
    if getattr(K_, 'nohead', False):
        for o in [K_.part['Head']] + list(K_.part['Head'].children_recursive): o.hide_render = True
        K_.vis = None; K_.nohead = False
K_.apply = _k3

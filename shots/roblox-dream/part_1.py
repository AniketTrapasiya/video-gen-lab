# ================================================================ shared set pieces
NEON = ((.1, .8, 1), (1, .25, .65), (.6, .35, 1), (1, .72, .25), (.2, 1, .65))
G = {}                                                                       # moving props of the sets
def disc(r_, h, mat, col, m, n=32, r2=None):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r_, radius2=r_ if r2 is None else r2, depth=h); me = bpy.data.meshes.new('d'); bm.to_mesh(me); bm.free(); me.materials.append(MAT[mat]); o = link(bpy.data.objects.new('d', me)); o.color = (*lin(col), 1); o.matrix_world = UP @ m @ R(-PI / 2); return o
class Mini:
    """Background person made of a few blocks; pose 'stand' or 'lie'."""
    def __init__(s, x, y, z, yaw, k, face_='n', scale=1.0, cheer=False):
        c, sk, hc = SH_[(k * 5 + k // 6) % 6], SK[k % 4], HC[(k * 3 + k // 4) % 4]; s.o = box((2, 2, 1), 'plastic', c, .09); s.p = (x, y, z, yaw); s.k = k; s.sc = scale; s.f = face_
        hd = box((1.25,) * 3, 'skin', sk, .16, T(0, 1.63, 0), s.o, 4); box((1.38, .42, 1.38), 'hair', hc, .09, T(0, .6, .03), hd); box((1.38, .9, .3), 'hair', hc, .09, T(0, .15, .56), hd); box((.9, .3, .3), 'hair', hc, .06, T(.1, .55, -.6), hd)
        if k % 3 == 0: [box((.24, 1, .9), 'hair', hc, .06, T(q * .64, .05, .15), hd) for q in (-1, 1)]
        face(hd, 1.25, 'x_extra_sleep_c' if face_ == 'sleep' else f'x_extra_{face_}_c'); face(hd, 1.25, 'x_extra_m_' + ('sleep' if face_ == 'sleep' else REST.get(face_, 'smile')))
        s.cube = box((.55, .55, .2), 'dream', DREAMS[k % 5], .06, T(0, .25, -.5), s.o); pc = ((.16, .17, .28), (.27, .235, .2), (.2, .2, .22))[k % 3]
        for q in (-1, 1): box((1, 2, 1), 'plastic', pc, .09, T(q * .5, -2, 0), s.o); a = box((1, 2, 1), 'plastic', c, .09, T(q * 1.5, 1.7 if cheer else 0, 0) @ R(0, 0, q * .2), s.o); box((1.02, .45, 1.02), 'skin', sk, .09, T(0, .8 if cheer else -.8, 0), a)
        s.put()
    def put(s, dy=0.0, yaw=None, at=None):
        x, y, z, a = s.p; x, y, z = at or (x, y, z); s.o.matrix_world = UP @ T(x, y + dy + (.55 if s.f == 'sleep' else 3) * s.sc, z) @ R(0, a if yaw is None else yaw, 0) @ (R(PI / 2) if s.f == 'sleep' else Matrix()) @ Matrix.Diagonal((s.sc,) * 3 + (1,))
    def lit(s, k): s.cube.color = (*(v * k for v in lin(DREAMS[s.k % 5])), 1)
def tower(x, z, w, d, h, y0=-60, store=None, signs=True):
    c = rnd.choice(((.20, .21, .34), (.27, .22, .38), (.16, .24, .38), (.32, .24, .34))); y = y0; ww, dd = w, d; n = rnd.randint(2, 4); hs = [h * q for q in ((.6, .4), (.5, .3, .2), (.42, .28, .18, .12))[n - 2]]; L = []
    for i, q in enumerate(hs):
        L.append(box((ww, q, dd), 'tower', c, .5, T(x, y + q / 2, z))); y += q; box((ww + 1.6, 1.4, dd + 1.6), 'wall', tuple(v * .8 for v in c), .3, T(x, y, z))
        if rnd.random() < .7: L.append(box((ww + 1.9, .45, dd + 1.9), 'neon', rnd.choice(NEON), .1, T(x, y - 1.2, z)))
        ww *= .78; dd *= .78
    box((ww * .5, 8, dd * .5), 'wall', c, .4, T(x, y + 4, z)); box((.7, 26, .7), 'metal', (.4, .42, .5), .05, T(x, y + 18, z))
    if store is not None: store.append((V((x, y0 + h / 2, z)), L, [tuple(o.color) for o in L]))
    return L
def dark(store, i, on):
    for o, c in zip(store[i][1], store[i][2]): o.color = (*c[:3], on) if o.data.materials[0].name.startswith('tower') else (*(v * max(on, .004) for v in c[:3]), 1)
def bowl(p, egg=True):
    m = T(*p); a = disc(.55, .5, 'plastic', (.95, .93, .9), m @ T(0, .25, 0), 16, .8); disc(.7, .06, 'plastic', (.93, .72, .35), m @ T(0, .5, 0), 16); [box((.12, .1, 1.1), 'plastic', (1, .87, .55), .04, m @ T(k * .16 - .3, .55, 0) @ R(0, k * .5)) for k in range(5)]; box((.5, .14, .5), 'plastic', (1, 1, 1), .06, m @ T(.15, .6, .1)); box((.24, .12, .24), 'soft', (1, .66, .1), .06, m @ T(.15, .68, .1)); return a
def crate(m, s=1.7): o = box((s,) * 3, 'plastic', (.66, .46, .27), .06, m); [box((s + .06, .22, s + .06), 'plastic', (.5, .33, .19), .04, T(0, q * s * .42, 0), o) for q in (-1, 1)]; box((.22, s, s + .06), 'plastic', (.5, .33, .19), .04, T(0, 0, 0), o); return o
CONF = Swarm(160, 'soft', None, .28); SPK = Swarm(170, 'spark', None, .32); DUST = Swarm(150, 'wall', ((.3, .3, .36), (.22, .22, .28), (.4, .38, .42)), 1.0); BLK = Swarm(130, 'hollow', ((.05, .05, .08), (.09, .09, .13)), 1.0); WHT = Swarm(150, 'white', ((1, .97, .9),), .3)

# ================================================================ the Dream Hall (scene 3)
@build('hall')
def _():
    box((60, 1, 130), 'car', (.86, .87, .93), 0, T(0, -.5, 0)); [box((.12, .03, 130), 'plastic', (.6, .64, .75), 0, T(x, .02, 0)) for x in range(-28, 29, 7)]; [box((60, .03, .12), 'plastic', (.6, .64, .75), 0, T(0, .02, z)) for z in range(-60, 61, 7)]
    box((3.6, .06, 60), 'knit', (.3, .5, .9), .02, T(0, .05, 14))
    for side in (-1, 1):
        for z in range(-36, 50, 12):
            box((3, 46, 3), 'wall', (.93, .93, .98), .3, T(side * 17, 23, z)); box((4.4, 2, 4.4), 'wall', (.84, .85, .95), .3, T(side * 17, 1, z)); box((4.4, 2, 4.4), 'wall', (.84, .85, .95), .3, T(side * 17, 34, z)); box((.4, 26, 1), 'neon', (.45, .75, 1), .1, T(side * 15.3, 17, z))
        box((12, 1.4, 96), 'wall', (.9, .9, .97), .2, T(side * 23, 11, 5)); box((.5, 2.6, 96), 'glassy', (1, 1, 1), 0, T(side * 17.3, 13, 5)); box((.8, .5, 96), 'metal', (.8, .75, .55), .1, T(side * 17.3, 14.4, 5)); box((1, 50, 130), 'wall', (.8, .82, .93), 0, T(side * 29.5, 25, 0))
        for z in range(-36, 50, 12): box((.6, 20, 6), 'soft', (.75, .86, 1), .1, T(side * 28.8, 30, z + 6))
    box((60, 60, 2), 'wall', (.84, .86, .95), 0, T(0, 30, -42)); [box((2.2, 44, 1), 'soft', c, .1, T(x, 25, -40.6)) for x, c in ((-20, (1, .72, .85)), (-15, (.8, .75, 1)), (15, (.75, .9, 1)), (20, (.78, 1, .86)))]; box((60, 1, 130), 'wall', (.75, .78, .9), 0, T(0, 50, 0))
    disc(4.6, .7, 'car', (.75, .78, .9), T(0, .35, -20)); disc(3.9, .8, 'metal', (.8, .82, .9), T(0, .45, -20)); G['ring'] = disc(4.75, .3, 'neon', (.35, .8, 1), T(0, .3, -20)); disc(5.5, 5, 'metal', (.7, .72, .82), T(0, 43, -20), 24, 3); disc(3, .4, 'white', (.8, .92, 1), T(0, 40.4, -20)); G['beam'] = disc(3.4, 40, 'glassb', (1, 1, 1), T(0, 20.8, -20), 32, 2.6); G['beam'].visible_shadow = False
    G['zero'] = [text('0', 22, 'soft', (1, .28, .3), T(0, 14.5, -40), depth=.6)]; G['crowd'] = [Mini(side * (18.6 + 2.7 * (k % 2)), 11.7, -26 + k * 3.1 / 2 + rnd.uniform(-.3, .3), side * PI / 2, k + (side > 0) * 7, 'n', rnd.choice((1, 1, .95)), True) for side in (-1, 1) for k in range(20)]
    G['kids'] = [Mini(0, 0, -7 + k * 3.4, 0, k + 3, 'n', .6) for k in range(1, 8)]
    light('AREA', (1, .95, .88), 9000, aim((0, 47, 5), (0, 0, 0)), 34, False); light('AREA', (.8, .88, 1), 6000, aim((0, 30, 45), (0, 5, -20)), 22); light('SUN', (1, .95, .9), .7, aim((-20, 50, 30), (0, 0, 0))); G['bl'] = light('SPOT', (.8, .92, 1), 0, aim((0, 40, -20), (0, 0, -20)), 1); G['bl'].data.spot_size = .35
ghost_('glassb', (.8, .93, 1), .45, .05); MAT['glassb'].surface_render_method = 'BLENDED'
def hall(beam, zero=0.0, cheer=0.0):
    t = NOW['t']; sky((.8, .85, 1), (.6, .7, .95), (.4, .5, .8), .35); SC.view_settings.exposure = .1; G['beam'].hide_render = beam <= 0; G['beam'].scale = (max(.02, beam),) * 2 + (1,); G['bl'].data.energy = 60000 * beam
    for o in G['zero']: o.hide_render = zero <= 0; o.color = (*(v * zero for v in lin((1, .28, .3))), 1)
    for m in G['crowd']: m.put(abs(math.sin(t * 9 + m.k)) * .9 * cheer)
@shot('3A', 'hall')
def _(t, u):
    b = ease(2.2, 2.6, t) * (1 - ease(4.6, 5.2, t)); hall(b, 0, ease(3.9, 4.3, t)); got = t > 3.7; ex = extras(1)[0]; w = min(1, t / 1.9); z = mix(-7, -20, w); y = .85 * ease(1.2, 1.5, t)
    ex.do((0, y, z), PI if t > 1.9 else 0, 'walk' if t < 1.9 else 'cheer' if t > 4.1 else 'idle', scale=.6, emo='j' if t > 3.9 else 'n', head=(-.25 * b, 0, 0), rate=1.5); ex.cube(1.4 * pop(3.7, t) if got else 0, (.27, .67, 1)); [m.put(abs(math.sin(t * 6 + m.k)) * .15, at=(0, 0, m.p[2] - min(1, t / 2) * 3)) for m in G['kids']]
    p = V((0, 2.9, -20.6)); SPK.set(lambda i: (p + V((math.sin(i * 2.4) * 3, 1 + i % 9 * .9, math.cos(i * 2.4) * 3)) * (1 - ease(2.4 + hash_(i) * .6, 3.7, t)), .5, t * 4 + i) if i < 60 and 2.4 < t < 3.7 else None)
    CONF.set(lambda i: (V((hash_(i) * 22 - 11, 26 - (t - 4) * (5 + 3 * hash_(i, 1)), -30 + hash_(i, 2) * 26)), 1, t * 3 + i) if t > 4 + hash_(i, 3) * .8 else None)
    c = ease(.6, 3.0, t); cam_p = V((7.5, 3.4, 13)).lerp(V((1.0, 3.6, -31 if False else -10)), c) if False else V((mix(8.5, 3.4, c), mix(3.2, 2.7, c), mix(9, -10.5, c))); shoot(cam_p, V((0, mix(2.2, 3.4, c), mix(-2, -19.6, c))), mix(48, 50, ease(3.8, 6, t)), None, 4)
@shot('3B', 'hall')
def _(t, u):
    fl = .0 if t < 1.3 else 1 if t < 2.0 or 2.25 < t < 2.5 or 2.7 < t < 4 else .08; hall(fl, 0, 0); [m.put(at=(0, 0, m.p[2] + 6)) for m in G['kids']]
    K_.do((0, .85, mix(-16.4, -20, min(1, t / .9))), 0 if t < .9 else PI, 'walk' if t < .9 else 'idle', scale=.6, emo='j' if t > 1.2 else 'n', head=(-.35 * ease(1, 1.6, t), 0, 0)); a = ease(0, .8, u); shoot((mix(5, 1.8, a), mix(14, 7.4, a), mix(-6, -11.4, a)), (0, 1.8, -19.6), 42, None, 5)
@shot('3C', 'hall')
def _(t, u):
    e2 = TL['3C']['lines'][1]['at'] - .25; hall(0, 1 if t > .5 else 0); K_.do((0, .85, -20), PI, 'idle', scale=.6, emo='n' if t < 2.2 else 'w' if t < e2 else 's', mouth='smile' if t < 2.4 else 'sad', head=(.25 * ease(2.2, 3, t) , .5 * math.sin(max(0, t - e2) * 1.2) * .6, 0)); [m.put(yaw=m.p[3], at=(m.p[0] + (1 if m.p[0] > 0 else -1) * 2.2 * ease(e2, e2 + .8, t), m.p[1], m.p[2])) for m in G['crowd']]; [m.put(at=(0, 0, m.p[2] + 9)) for m in G['kids']]
    y = mix(2.7, 3.55, ease(1.3, 2.6, t)); shoot((0, y + .1, mix(-13.5, -15.6, ease(0, 1.4, t)) if t < e2 else -9.5), (0, y + (0 if t < e2 else .8), -20), 34 if t < e2 else 46, None, 2.2 if t < e2 else 5); lit((0, 2.6, -20), kp=60, front=PI, rp=60)
@shot('3D', 'hall')
def _(t, u):
    hall(0, .25); SC.view_settings.exposure = -.35; [m.put(at=(0, -60, 0)) for m in G['crowd'] + G['kids']]; a = ease(1.0, 2.2, t); up = ease(1.6, 2.6, t)
    K_.do((0, .85, -18.6), PI - .25, 'sit', scale=.6, emo='s' if t < 2.4 else 'w' if t < 4.4 else 'n', mouth='sad' if t < 2.4 else 'o' if t < 4.4 else 'smile', head=(.35 - .75 * up, .55 * up, 0), armL=(1.2, -.5), armR=(1.2, -.5)); x = mix(9, 3.3, a); WREN.do((x, 0, -18.4), PI / 2, 'walk' if t < 2.1 else 'idle', emo='n', lean=-.28 * ease(2, 2.6, t), armR=(1.15, -.25), armL=(1.15, -.25), head=(-.1, 0, 0)); h = (WREN.hand('R') + WREN.hand('L')) / 2; BOWL(h + V((0, -.1, 0))); lit((.5, 2.4, -18), kp=110, front=PI, rp=160, k=(1, .8, .55)); shoot((mix(-.6, .6, u), 2.3, -8.4 - u), (mix(.2, 1.5, a), mix(2.0, 2.7, a), -18.4), 46, None, 3)
_bw = Auto(); rb.ROOT = SETS['cast']; _bw.root = empty(); _n = len(SETS['cast'].objects); bowl((0, 0, 0)); _bw.kids = list(SETS['cast'].objects)[_n:]
for _o in _bw.kids: _m = _o.matrix_world.copy() if False else None
bpy.context.view_layer.update()
for _o in _bw.kids: _mw = _o.matrix_world.copy(); _o.parent = _bw.root; _o.matrix_basis = _mw
_bw.objs = lambda: _bw.kids
def BOWL(p, k=1.0): _bw.used = True; _bw.root.matrix_world = Matrix.Translation((UP @ V((*p, 1)).to_4d() if False else UP @ V(p))) @ Matrix.Diagonal((k, k, k, 1))

# ================================================================ the lower city and Wren's stall (scenes 4, 7B, 16B, 17)
RUST = ((.42, .27, .22), (.36, .3, .34), (.3, .33, .4), (.45, .33, .25))
@build('lower')
def _():
    box((150, 1, 30), 'road', (0, 0, 0), 0, T(10, -.5, 6)); box((150, 1.1, 6), 'pave', (.4, .38, .42), .1, T(10, -.4, -6.4)); G['doors'] = []
    x = -52
    while x < 84:
        w_ = rnd.uniform(9, 13); h = rnd.uniform(16, 26); c = rnd.choice(RUST); box((w_ - .2, h, 8), 'wall', c, .2, T(x + w_ / 2, h / 2, -13)); [box((w_ * .9, .8, .6), 'wall', tuple(v * .75 for v in c), .1, T(x + w_ / 2, y, -8.9)) for y in range(9, int(h), 7)]
        if not 27 < x + w_ / 2 < 43:
            dx = x + w_ / 2; box((4.4, 7.4, .6), 'metal', (.3, .3, .36), .1, T(dx, 3.8, -8.9)); d = [box((1.75, 6.6, .4), 'plastic', (.55, .62, .68), .08, T(dx + q * .9, 3.5, -8.5)) for q in (-1, 1)]; lamp_ = box((.9, .9, .4), 'neon', (1, .15, .12), .1, T(dx + 2.9, 4.2, -8.7)); G['doors'].append((dx, d, lamp_))
        for k in range(rnd.randint(1, 3)): box((2.4, 2, .3), 'window', (1, .74, .4), .05, T(x + rnd.uniform(2, w_ - 2), 11 + 5 * k, -8.9))
        if rnd.random() < .7: cc = rnd.choice(NEON); box((.8, 5, 2.4), 'metal', (.1, .1, .14), .1, T(x + .6, 11.5, -7.8)); [box((.9, 1, 1.4), 'sign', cc, .1, T(x + .6, 10 + k * 1.5, -7.8)) for k in range(3)]
        for k in range(2): px = x + rnd.uniform(1, w_ - 1); disc(.32, h, 'metal', (.5, .36, .26), T(px, h / 2, -8.6), 10)
        x += w_
    for k in range(9): y = 13 + k * .8; [seg_((-50 + q * 14, y + math.sin(k + q) * 1.4, -7 + k * 1.6), (-36 + q * 14, y + math.sin(k + q + 1) * 1.4, -7 + k * 1.6), .16) for q in range(9)]
    for k in range(26): xx = rnd.choice((rnd.uniform(-48, 25), rnd.uniform(46, 80))); crate(T(xx, .9, rnd.uniform(-7.4, -6.6)) @ R(0, rnd.uniform(-.4, .4)), rnd.uniform(1.2, 1.9))
    # the stall, x 28..42
    box((13, .5, 6), 'plastic', (.86, .28, .24), .15, T(35, 9.4, -5) @ R(.12)); [box((1.4, .54, 6.05), 'plastic', (.96, .92, .84), .1, T(29.8 + k * 2.6, 9.42, -5) @ R(.12)) for k in range(5)]; [box((.5, 9.4, .5), 'plastic', (.5, .32, .2), .06, T(35 + q * 5.8, 4.7, -2.6)) for q in (-1, 1)]; box((12, 3.4, 1.6), 'plastic', (.62, .4, .24), .1, T(35, 1.7, -3.2)); box((12.6, .35, 2.6), 'plastic', (.8, .56, .34), .08, T(35, 3.5, -3)); [box((.12, 3, .05), 'plastic', (.45, .28, .16), 0, T(29.6 + k * 1.2, 1.7, -2.37)) for k in range(10)]
    box((12, 9, .5), 'plastic', (.5, .34, .24), .05, T(35, 4.5, -8.4)); [box((11, .25, 1.2), 'plastic', (.72, .5, .3), .04, T(35, y, -7.7)) for y in (4.6, 6.6)]; [box((.7, rnd.uniform(.6, 1.2), .7), 'plastic', rnd.choice(((.9, .5, .3), (.4, .7, .6), (.95, .85, .6), (.7, .4, .5))), .1, T(30.4 + k * 1.05, y + .6, -7.6)) for k in range(10) for y in (4.6, 6.6)]
    disc(1.1, 1.6, 'metal', (.6, .6, .66), T(39.4, 4.4, -4), 20); [box((.9, 1.3, .9), 'lamp', (1, .55, .25), .25, T(35 + q * 4.4, 7.6, -2.2)) for q in (-1, 0, 1)]; [disc(.75, .4, 'plastic', (.75, .25, .22), T(x, 2.4, -.2), 16) and disc(.16, 2.2, 'metal', (.6, .6, .66), T(x, 1.2, -.2), 8) for x in (32.4, 35, 37.6)]; box((1.8, 1, .8), 'plastic', (.75, .3, .25), .12, T(31, 4.2, -3.4)); text('NOODLES', 1.7, 'sign', (1, .8, .3), T(35, 10.6, -2), depth=.12)
    G['bowlset'] = []; [light('POINT', (1, .62, .3), 260, T(35 + q * 3.4, 7, -1.2), .7) for q in (-1, 1)]
def seg_(a, b, w_, mat='plastic', col=(.12, .12, .15)): a, b = V(a), V(b); d = b - a; return box((w_, w_, d.length + .02), mat, col, w_ * .2, Matrix.Translation((a + b) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4())
@build('lower_night')
def _():
    light('AREA', (.4, .55, 1), 9000, aim((10, 34, 26), (10, 0, -6)), 40); [light('POINT', c, 700, T(x, 9, -3), 1, False) for x, c in ((-40, (1, .3, .6)), (-20, (.2, .8, 1)), (2, (1, .6, .25)), (18, (.6, .4, 1)), (52, (.2, .9, .8)))]; haze((170, 40, 60), T(10, 18, 6), .006, (.7, .75, 1))
@build('lower_day')
def _(): light('SUN', (1, .82, .6), 3.2, aim((60, 50, 40), (30, 0, -5))); light('AREA', (.7, .82, 1), 12000, aim((20, 40, 40), (25, 0, -5)), 44, False)
RAIN = Swarm(170, 'glassy', ((.7, .85, 1),), 1.0)
for _o in RAIN.o: _o.data = mesh((.035, 1.1, .035), 0, 'soft'); _o.color = (.12, .17, .28, 1)
def rain(cx, cz=2): t = NOW['t']; RAIN.set(lambda i: (V((cx - 14 + 28 * hash_(i), 22 - ((t * 26 + 23 * hash_(i, 1)) % 22), cz - 8 + 14 * hash_(i, 2))), 1, 0))
def lnight(): sky((.16, .11, .24), (.09, .08, .2), (.03, .035, .1)); ev.volumetric_end = 90
@shot('4A', 'lower', 'lower_night')
def _(t, u):
    lnight(); rain(-20 + t * 5); x = -34 + t * 5.2; cs = extras(4)
    for dx, d, lm in G['doors']:
        o_ = 0
        for k, e in enumerate(cs[1:3]): ex_ = -30 + k * 13; o_ = max(o_, ease(3.4, 2.6, 0) if False else (1 if abs(dx - ex_) < 7 and dx == min((q[0] for q in G['doors']), key=lambda q: abs(q - ex_)) else 0))
        buzz = abs(dx - x) < 3.2 and not o_; lm.color = (*lin((.2, 1, .4) if o_ else (1, .12, .1)), 1) if not buzz or int(t * 14) % 2 else (.02, .01, .01, 1)
        for q, k in zip(d, (-1, 1)): q.matrix_world = UP @ T(dx + k * (.9 + 1.6 * o_ * ease(.2 + (dx + 34) / 9, .8 + (dx + 34) / 9, t)), 3.5, -8.5 - .02 * k)
    for k, e in enumerate(cs[1:3]): dx = min((q[0] for q in G['doors']), key=lambda q: abs(q + 30 - k * 13)); g = min(1, max(0, (t - .3 - k * 1.7) / 1.6)); e.do((dx + (1 - g) * 1.5, .1, mix(-3.2, -10, g)), 0 if g > 0 else 0, 'walk' if g < 1 else 'idle'); e.cube(1.2)
    K_.do((x, 0, 0), -PI / 2, 'walk', emo='s', armL=(1.35, -.1), armR=(1.35, -.1), head=(.05, 0, 0), rate=1.1, look='l' if t > 2 else 'c'); K_.windw = V((-1, -.35, .2)); w = math.sin(t * 8.8) * .05
    for k, c in enumerate(CRATES[:4]): CRT(k, T(x + 1.75 + w * k * .6, 2.15 + k * 1.52, 0) @ R(0, .1 * k, w * .5))
    lit((x, 3.4, 0), kp=170, side=-1, front=PI); shoot((x + 1.6, 3.6, 11.5), (x + 1.2, 4.1, 0), 46, None, 3.2)
CRATES = []
_cr = Auto(); rb.ROOT = SETS['cast']; CRATES += [crate(T(0, 0, 0), 1.5) for _ in range(5)]; _cr.mask = set(); _cr.objs = lambda: []
def _capply():
    for k, c in enumerate(CRATES):
        for o in [c] + list(c.children): o.hide_render = k not in _cr.mask
    _cr.mask = set()
_cr.apply = _capply
def CRT(k, m): _cr.mask.add(k); CRATES[k].matrix_world = UP @ m
@shot('4B', 'lower', 'lower_night')
def _(t, u):
    lnight(); rain(4, 0); hit_ = .75; f = max(0, t - hit_); K_.do((2.4 if t > 1.2 else 1.8, 0, -3), 2.6, 'prone' if t > 1.15 else 'idle', emo='W' if t < 1.6 else 's', M=(T(2.2, .5, .6) @ R(0, PI - .15, 0) @ R(-PI / 2)) if t > 1.15 else None, lean=-.5 * ease(.75, 1.15, t), armL=(1.35, 0) if t < 1.15 else (2.4, .5), armR=(1.35, 0) if t < 1.15 else (2.2, .6), head=(-.95 if t > 1.2 else 0, 0, 0))
    for k in range(5): g = max(0, 2.1 + k * 1.5 - 9 * max(0, f - k * .03) ** 2 * 1.4); m = T(.6 - f * 0 - min(f, .7) * (1.2 + k * 1.1) * (-1 if k % 2 else .9), max(.8, g), -3.4 + min(f, .7) * (1.6 + k * .5)) @ R(min(f, .6) * (3 + k), k, min(f, .6) * 4) if t > hit_ else T(.9, 2.1 + 1.5 * k, -3.6 + .02 * k); CRT(k, m)
    kick = 1.35 * math.exp(-((t - hit_) * 5) ** 2); lb = ease(1.0, 1.8, t); BROCK.do((-2.4 + lb * 1.0, 0, -1.2 + lb * 1.4), mix(-PI / 2 - .5, PI + .12, lb) if t < 1.9 else PI + .12, 'idle', emo='a' if t < 1.2 or t > 5 else 'j' if t > TL['4B']['lines'][0]['end'] else 'a', legR=(kick, 0), lean=-.16 * lb, armR=(1.5 + .3 * math.sin(t * 9), -.75) if 2.2 < t < 4 else (.35, .3), armL=(.3, .35), head=(.1, .06 * math.sin(t * 6), .06 * math.sin(t * 3)), mouth='grin' if t > TL['4B']['lines'][0]['end'] else None); BROCK.cube(1.3 + .9 * (2.4 < t < 4.2) * abs(math.sin(t * 6))); PT[0].at(BROCK.chest() + V((0, 0, 1)), None, (.72, .3, 1), 170, .5)
    for k, e in enumerate(extras(5)[2:5]): e.do((-5.2 + k * 1.2 + 5.8 * (k == 2), 0, -4.4 - .5 * k), PI + .3 - .5 * (k == 2), 'idle', scale=.84, emo='j' if t > 1 else 'n', armR=(1.45, .1 + .1 * math.sin(t * 9 + k)) if t > 1 else None, lean=-.1 * abs(math.sin(t * 8 + k))); e.cube(1)
    lit((0, 3.6, 1), kp=150, front=PI, r_=(.3, .75, 1)); s_ = shk(t, hit(t, hit_, .3)); shoot(V((.5, 1.7, 13)) + s_, V((.4, 2.9, 0)) + s_, mix(48, 42, ease(1, 3, t)), 12.6, 5)
def stall_wren(kind='idle', **k): WREN.do((35.6, .1, -5.3), PI + .12, kind, **k)
@shot('4C', 'lower', 'lower_night')
def _(t, u):
    lnight(); rain(35, 9); a = ease(.3, 1.1, t); e = TL['4C']['lines'][0]['end']; b = ease(e - .1, e + .7, t); K_.do((35, 2.05, -.4), -.35, 'sit', emo='s' if t < 2.6 else 'w' if t < e else 'n', head=(-.05, -.5, 0), armL=(.7, -.1), armR=(.9 - .5 * a, .1)); K_.cutx = 0
    stall_wren(emo='n' if t < 5 else 'j', armR=(mix(.6, 1.45, a) if t < e - .3 else 1.6, -.15), armL=(.4 + 1.1 * b, .1 - .2 * b), lean=-.2 * a - .1 * b, head=(.12, .1 * math.sin(t), .05)); BOWL((35.4, 3.68, mix(-4.0, -2.4, ease(.3, 1.0, t)) + .25 * ease(2, 2.4, t))); lit((35.2, 4.4, -3), kp=60, k=(1, .72, .42), front=PI, rp=140); shoot((mix(40.6, 40.0, u), 5.2, 5.6), (35.0, 4.3, -2.9), 42, None, 3.4)
@shot('4D', 'lower', 'lower_night')
def _(t, u):
    lnight(); K_.do((35, 2.05, -.4), 0, 'sit', emo='j', head=(.15 + .1 * math.sin(t * 7), 0, 0), armR=(1.7 + .15 * math.sin(t * 7), -.4), armL=(1.0, -.2)); BOWL((35, 3.68, -2.3)); tn = ease(1.7, 2.2, t); WREN.do((36.6, .1, -5.3), PI + .5 - 1.0 * tn, 'idle', emo='n' if t < .7 else 's', look='l' if t < 1.7 else 'r', head=(.12, .25 - .5 * tn, 0), armR=(.4 + 1 * tn, .1 + .35 * math.sin(t * 9) * tn), armL=(.2, .1)); lit((36.6, 4.6, -5), kp=80, k=(1, .72, .42), front=PI, rp=120, side=-1); shoot((37.9, 5.3, 4.6), (35.7, 4.5, -5.3), mix(40, 36, u), None, 2.4)

# ================================================================ the rooftop (scenes 5, 6, 18, 19)
ROOFC = []
@build('roof')
def _():
    box((30, 3, 22), 'wall', (.36, .31, .4), .15, T(0, -1.55, 0)); box((30, .1, 22), 'pave', (.42, .38, .46), 0, T(0, 0, 0)); [box((.9, 1, 22), 'wall', (.48, .42, .52), .1, T(q * 14.6, .4, 0)) for q in (-1, 1)]; box((30, 1, .9), 'wall', (.48, .42, .52), .1, T(0, .4, 10.6)); box((30.6, .5, 1.6), 'wall', (.52, .46, .56), .1, T(0, .02, -10.4)); box((30, 80, 21), 'tower', (.24, .22, .34), .2, T(0, -43, 0))
    box((6, 7.6, 5), 'wall', (.4, .36, .46), .15, T(-9.6, 3.8, 6)); box((2.6, 5.6, .3), 'plastic', (.3, .5, .55), .08, T(-9.6, 2.8, 3.4)); box((6.6, .5, 5.6), 'wall', (.3, .27, .36), .1, T(-9.6, 7.7, 6)); disc(2.6, 4.6, 'plastic', (.62, .4, .3), T(9.4, 5.6, 6), 14); disc(2.9, 1.8, 'plastic', (.45, .28, .22), T(9.4, 8.7, 6), 14, .3); [box((.4, 3.4, .4), 'metal', (.4, .4, .46), .05, T(9.4 + a, 1.7, 6 + b)) for a in (-1.7, 1.7) for b in (-1.7, 1.7)]
    [box((2.4, 1.6, 1.8), 'metal', (.55, .56, .62), .12, T(x, .85, z)) for x, z in ((2.4, 8), (5.2, 7.2))]; [box((.14, 5, .14), 'metal', (.4, .4, .46), .02, T(x, 2.5, 9.4)) for x in (-4, 1)]; seg_((-4, 4.7, 9.4), (1, 4.7, 9.4), .08); [box((1.0, 1.5, .1), 'knit', c, .03, T(-3.2 + k * 1.3, 3.9, 9.4)) for k, c in enumerate(((.9, .5, .4), (.95, .9, .8), (.4, .6, .8)))]; box((.2, 9, .2), 'metal', (.5, .5, .56), .03, T(12.6, 4.5, 8)); [box((3 - k * .7, .14, .14), 'metal', (.5, .5, .56), .03, T(12.6, 6 + k * 1.1, 8)) for k in range(3)]
    st = rnd.getstate(); rnd.seed(21)
    for k in range(64):
        a = k * 2.399; d = 62 + 190 * hash_(k); x, z = math.sin(a) * d, math.cos(a) * d; tower(x, z, rnd.uniform(24, 40), rnd.uniform(24, 40), 118 + rnd.uniform(-18, 34) * (1 + d / 260) - (26 if z < 0 and d < 120 else 0), -120, ROOFC)
    rnd.setstate(st); box((900, 2, 900), 'soft', (.16, .10, .2), 0, T(0, -118, 0))
def city_on(fn):
    for k in range(len(ROOFC)): dark(ROOFC, k, fn(ROOFC[k][0]))
@build('roof_dusk')
def _(): light('SUN', (1, .55, .32), 2.2, aim((-70, 34, -120), (0, 0, 0))); light('AREA', (.6, .5, 1), 3000, aim((8, 26, 26), (0, 0, -8)), 26, False); haze((500, 160, 500), T(0, 20, 0), .0009, (1, .75, .7))
@build('roof_night')
def _(): light('AREA', (.45, .55, 1), 3600, aim((-14, 26, -14), (0, 0, -4)), 18); light('AREA', (.9, .4, .7), 900, aim((22, 10, -20), (0, 1, -8)), 14, False); haze((500, 160, 500), T(0, 20, 0), .0009, (.6, .65, 1))
@build('stars')
def _():
    r_ = random.Random(8)
    for k in range(620): a, e_ = r_.uniform(0, 6.28), r_.uniform(.05, 1.45); q = r_.choice((.8, 1, 1.3, 2.4)); d = 520; box((q,) * 3, 'white', r_.choice(((1, 1, 1), (1, .9, .7), (.75, .85, 1))), 0, T(math.sin(a) * math.cos(e_) * d, math.sin(e_) * d, math.cos(a) * math.cos(e_) * d) @ R(a, e_))
def dusk(): sky((1, .42, .22), (.62, .22, .36), (.12, .1, .34), 1.0); ev.volumetric_end = 420; city_on(lambda p: .8)
def night(on=1.0): sky((.16, .09, .22), (.07, .06, .18), (.012, .015, .06)); ev.volumetric_end = 420; city_on(on if callable(on) else (lambda p: on))
SEAT = dict(k=(1.5, .27, -9.9), l=(-1.5, .27, -9.9))
def sit2(kemo='n', lemo='n', kk={}, ll={}): K_.do(SEAT['k'], kk.pop('yaw', .0), 'sit', emo=kemo, legL=(1.15 + .25 * math.sin(NOW['t'] * 2), .05), legR=(1.15 - .25 * math.sin(NOW['t'] * 2), .05), **kk); LYRA.do(SEAT['l'], ll.pop('yaw', .0), 'sit', emo=lemo, legL=(1.15 + .3 * math.sin(NOW['t'] * 3), .05), legR=(1.15 - .3 * math.sin(NOW['t'] * 3), .05), **ll)
def cartwheel(A, t, x0, x1, y=.27, z=-9.4, dance=None):
    """Balance along the edge, cartwheel, fall on the back, laugh. t in seconds, about 3.6 long."""
    if t < 1.3: A.do((mix(x0, x0 + 3, t / 1.3), y, z), -PI / 2, 'walk', t, armL=(0, 1.45 + .2 * math.sin(t * 7)), armR=(0, 1.45 - .2 * math.sin(t * 7)), roll=.1 * math.sin(t * 6), emo='n')
    elif t < 2.2: g = (t - 1.3) / .9; A.do((0, 0, 0), M=T(mix(x0 + 3, x1, g), y + 3 * A.scale + .7 * math.sin(PI * g), z + g * 1.4) @ R(0, 0, g * 2 * PI), t=t, armL=(0, 2.7), armR=(0, 2.7), legL=(0, .5), legR=(0, .5), emo='j', mouth='grin')
    else: g = ease(2.2, 2.5, t); A.do((0, 0, 0), M=T(x1 + .2, mix(3 * A.scale, .5 * A.scale, g) + .12 + .5 * hit(t, 2.5, .3, 6) * abs(math.sin(t * 20)), z + 1.6) @ R(PI / 2 * g), t=t, armL=(.2, 1.2), armR=(.2, 1.2), legL=(.3 + .2 * math.sin(t * 14), .1), legR=(.3 - .2 * math.sin(t * 14), .1), emo='j', mouth='grin', head=(.75 + .12 * math.sin(t * 16), 0, 0))
@shot('5A', 'roof', 'roof_dusk')
def _(t, u):
    dusk(); K_.do((3.9, .27, -9.2), .9, 'sit', emo='s' if t < 2.8 else 'n', look='l', head=(0, .5, 0), mouth='sad' if t < 2.8 else 'smile'); cartwheel(LYRA, t, -6.4, .8); c = ease(0, 2.2, t); shoot((mix(-5, .6, c), mix(2, 5.0, c), mix(-22, -23, c)), (mix(-5, 2.0, c), mix(2.2, 2.0, c), -8.6), 42, None, 5); KEYL.at((-6, 9, -20), (0, 2, -9), (1, .75, .55), 900, 5)
@shot('5B', 'roof', 'roof_dusk')
def _(t, u):
    dusk(); e = TL['5B']['lines'][0]['end']; sit2('n', 'n', dict(head=(-.25 if t < e else .1, .5 if t > e + .4 else .1, 0)), dict(head=(-.35 * (t < e), -.6 * ease(e, e + .7, t), 0), armR=(2.5 - .2 * math.sin(t * 5), .1) if t < e else (.9 + .3 * math.sin(t * 5), .3))); shoot((mix(-1.6, 1.2, u), mix(4.6, 4.2, u), 1.2), (0, 4.4, -12), 48, None, 5); KEYL.at((-9, 9, -4), (0, 2, -10), (1, .7, .5), 500, 5)
def star_hand(t, k=1.0): star_((K_.hand('L') + K_.hand('R')) / 2 + V((0, .3, -.3)), .42 * k, t * .6, .6)
@shot('5C', 'roof', 'roof_dusk')
def _(t, u):
    dusk(); f = ease(2.1, 2.7, t); K_.do(SEAT['k'], .25, 'sit', emo='n' if t > 2.4 else 's', head=(.32 * (1 - f) if t < 6.4 else 0, 0, 0), armL=(1.0 + .25 * f + .1 * math.sin(t * 10) * (1 - f), -.6), armR=(1.0 + .25 * f, -.6), mouth=None if t > 2.4 else 'flat', legL=(1.3, .05), legR=(1.3, .05)); star_hand(t, .35 + .65 * f); lit((1.5, 2.6, -10), kp=110, k=(1, .84, .7), front=.25, rp=160, side=-1); shoot((mix(-.4, .3, u), 2.8, mix(-17, -15.8, u)), (1.5, mix(1.9, 2.0, u), -10), 36, None, 2.2)
@shot('5D', 'roof', 'roof_dusk')
def _(t, u):
    dusk(); p = ease(.7, 1.3, t); LYRA.do(SEAT['l'], -.2, 'sit', emo='n', mouth=None if t > .9 else 'o', head=(.22 * (1 - p), 0, .1 * p), armR=(1.1 + .15 * p, -.6 - .1 * p), armL=(.9, -.3)); LYRA.cube(1 + .8 * p); star_(LYRA.hand('R').lerp(LYRA.chest() + V((.35, .55, -.25)), p) + V((0, .35, -.25)) * (1 - p), .42, -.2, .8); PT[0].at(LYRA.chest() + V((0, 0, -1)), None, (.1, .95, .9), 60 * p, .4); lit((-1.5, 2.6, -10), kp=110, k=(1, .84, .7), front=-.2, rp=160); shoot((-.6, 2.9, mix(-16.4, -15.6, u)), (-1.5, 2.0, -10), 36, None, 2.2)
@shot('5E', 'roof', 'roof_dusk')
def _(t, u):
    dusk(); L = TL['5E']['lines']; e = L[0]['end']; kn = math.sin((t - e - .1) * 16) * .25 if e + .1 < t < e + .9 else 0; ln = ease(e + .1, e + .5, t); sit2('s' if t < L[1]['at'] else 'n', 'w' if t < e else 'n', dict(yaw=.12, armR=(1.35, -.9), head=(.3 - .3 * ln, .45 * ln, 0), look='l'), dict(yaw=-.7 * ln, armR=(1.35 + kn, -.05) if ln > 0 else None, lean=0, head=(.1, -.35, -.35 * ease(e + .9, e + 1.3, t)))); K_.windw = V((.9, .05, .5)); lit((0, 2.8, -10), kp=130, k=(1, .84, .7), front=0, rp=180, dist=6); shoot((0, 3.0, mix(-22, -20.4, u)), (0, 2.1, -10), 40, None, 3)
@shot('6A', 'roof', 'roof_night')
def _(t, u):
    f = lambda p: 1.0 if (p.x + p.z * .35 + 190) / 380 > (t - 1.6) / 2.2 else 0.0; night(f if t > 1.4 else 1); up = ease(.2, .9, t); K_.do((1.4, .1, -7.6), PI * .5, 'idle', emo='n' if t < 2 else 'W', head=(0, -1.1 * ease(1.8, 2.3, t), 0), armR=(.9, 0) if False else None, armL=(1.1, -.1), look='c'); LYRA.do((-1.6, .1, -7.6), -PI * .5, 'idle', emo='j' if t < 1.6 else 'W', head=(0, 1.1 * ease(1.9, 2.4, t), 0), armR=(1.1, -.1)); shoot((mix(1.5, -1, u), 5.6, 7.5), (0, 5.8, -12), 54, None, 7); lit((0, 3, -7.6), kp=330, front=PI, dist=7, rp=320)
@shot('6C', 'roof', 'roof_night')
def _(t, u):
    night(0.0); f1, c1 = 1.0, 1.75; fall = ease(f1, 1.6, t) * (1 - ease(c1 + .3, 2.5, t)); aw = t > c1 + .15; lx = mix(-1.4, -3.0, ease(.2, .9, t)); LYRA.do((lx, .1, -5), PI - .5 if t < f1 else PI - .3, 'walk' if t < .8 else 'idle', emo='n' if t < .7 else 'W' if aw else 'sleep', look='l', lean=.55 * fall, legL=(-.7 * fall, 0) if fall > .01 else None, legR=(-.7 * fall, 0) if fall > .01 else None, head=(.5 * fall, .3, .3 * fall), M=None); LYRA.cube(mix(1, .08, ease(1, 1.7, t)) if t < c1 + .2 else 1.2)
    dv = ease(1.35, 1.8, t); K_.do((mix(1.5, -1.0, dv), .1, -5), PI / 2 + (PI / 2 - .3) * ease(2.6, 3.2, t) * .45, 'run' if 1.35 < t < 1.75 else 'idle', emo='n' if t < 1 else 'W' if t < 3 else 'w', armL=(1.35, -.1) if t > 1.5 else None, armR=(1.3, -.1) if t > 1.5 else None); s_ = shk(t, .05, .12); lit((-1.5, 3.3, -5), kp=190, front=PI, dist=6); shoot(V((-1.4, 3.6, mix(6, 4.6, u))) + s_, V((-1.6, 3.1, -5)) + s_, 40, None, 2.8)
def tie(a, b, n=1): SCARF.hang(a, b, .35)
@shot('6D', 'roof', 'roof_night')
def _(t, u):
    night(0.0); K_.scarf = True; pull = ease(2.6, 3.2, t); a = .1 * math.sin(t * 12) * (t < 2.6); K_.do((1.35 + .15 * pull, .1, -5), PI / 2, 'idle', emo='a', armL=(1.25 + a, -.1), armR=(1.3, -.25), head=(.35, 0, 0)); LYRA.do((-1.35 - .15 * pull, .1, -5), -PI / 2, 'idle', emo='w', armR=(1.25, -.1), armL=(.3, .1), head=(.35, 0, 0)); h1, h2 = K_.hand('L'), LYRA.hand('R')
    SCARF.set([h2 + V((0, .28 * math.cos(q * 1.57), .42 * math.sin(q * 1.57 + .8))) for q in range(5)] + [h2.lerp(h1, k / 8) - V((0, (.9 - .85 * pull) * 4 * k / 8 * (1 - k / 8), 0)) for k in range(1, 8)] + [h1 + V((0, .28 * math.cos(q * 1.57), .42 * math.sin(q * 1.57 + .8))) for q in range(5)]); lit((0, 3, -5), kp=170, front=PI, k=(1, .85, .7), dist=5); shoot((mix(.8, .3, u), 4.4, mix(2.4, 1.6, u)), (0, 2.75, -5), 36, None, 2.4)

# ---------------------------------------------------------------- 6B: six people fall, about a second each
@build('cuts')
def _():
    box((300, 1, 40), 'pave', (.4, .4, .5), .05, T(0, -.5, 0)); [box((40, 26, 2), 'tower', c, .1, T(x, 13, -12)) for x, c in ((0, (.3, .22, .34)), (100, (.24, .3, .4)))]; box((40, 20, 1), 'wall', (.9, .82, .7), 0, T(50, 10, -8)); [box((3, 4, .4), 'plastic', c, .1, T(41 + k * 4.4, 9, -7.3)) for k, c in enumerate(((.8, .4, .3), (.3, .6, .5), (.9, .7, .3), (.4, .5, .8), (.8, .5, .6)))]; box((9, 3.4, 4), 'plastic', (.85, .85, .9), .12, T(50, 1.7, 2)); G['cake'] = [disc(1.9 - .5 * k, .9, 'plastic', c, T(50, 3.9 + k * .9, 2), 20) for k, c in enumerate(((1, .8, .85), (1, .95, .9), (1, .6, .7)))]
    for x in (0, 50, 100): light('AREA', (1, .85, .7), 900, aim((x + 4, 11, 13), (x, 2, 0)), 5); light('AREA', (.4, .6, 1), 900, aim((x - 6, 12, -5), (x, 2, 1)), 5)
    # the train on its track over the edge
    [box((60, 1.4, 6), 'metal', (.35, .37, .46), .1, T(150, 9, 0)) and box((60, .5, .4), 'neon', (.1, .8, 1), .05, T(150, 9.4, 3.1))]; G['tr'] = [box((15, 7, 7), 'car', (.93, .93, .97), 1.1, T(0, 0, 0)) for _ in range(4)]; [(box((13, 2.6, .3), 'neon', (1, .8, .5), .1, T(0, .9, 3.5), o), [face(box((1.25,) * 3, 'skin', SK[q % 4], .16, T(-4.5 + q * 3, .3, 3.75) @ R(0, PI, .3), o), 1.25, 'x_extra_sleep_c') for q in range(4)]) for o in G['tr']]; st = []; [tower(150 + x, -60 - 20 * (k % 2), 26, 24, 90 + 30 * hash_(k), -60, st) for k, x in enumerate(range(-90, 91, 30))]; [dark(st, k, .25 * (k % 2)) for k in range(len(st))]; light('AREA', (.5, .6, 1), 9000, aim((150, 40, 40), (150, 8, 0)), 30)
@shot('6B', 'cuts')
def _(t, u):
    sky((.12, .08, .2), (.06, .05, .15), (.02, .02, .06)); ex = extras(8); w = NOW['d'] / 5; k = min(4, int(t / w)); q = t - k * w; [setattr(o, 'matrix_world', UP @ T(150, -500, 0)) for o in G['tr']]; fl = ease(.3, .62, q); bounce = hit(q, .62, .12, 7) * abs(math.sin(q * 25)); s_ = shk(t, hit(q, .62, .25, 7))
    def down(A, x, z, yaw, d=1, **kw): A.do((0, 0, 0), M=T(x, mix(3, .5, fl) * A.scale + bounce, z - 0) @ R(0, yaw, 0) @ R(-d * PI / 2 * fl), emo='sleep' if q > .22 else 'n', **kw); A.cube(1.2 - 1.1 * ease(.4, w, q))
    if k == 0:
        down(ex[1], 0, 0, PI, 1, armL=(1.4 - fl, .5), armR=(1.4 - fl, .5)); CONF.set(lambda i: (V((math.sin(q * 5 + i * 1.26) * 2.2 * (1 + fl), max(.3, 5.2 + 1.8 * math.cos(q * 5 + i * 1.26) - 16 * max(0, q - .25) ** 2), 1.4 + (i - 2) * .4)), 3, q * 5) if i < 5 else None); shoot(V((.6, 3.2, 11)) + s_, V((0, 2.9, 0)) + s_, 44, None, 4)
    elif k == 1:
        d = ease(.25, .55, q); A = ex[7]; A.do((50, .1, -1.3), PI, 'idle', emo='sleep' if q > .2 else 'j', lean=-1.05 * d, armL=(.6, .4), armR=(.6, .4), head=(.2 * d, 0, 0)); [setattr(o, 'matrix_world', UP @ T(50, 2.6 + i * .9 * (1 - .75 * d * (i + 1) / 2), 2) @ R(-PI / 2) @ Matrix.Diagonal((1 + .35 * d, 1 + .35 * d, 1 - .55 * d, 1))) for i, o in enumerate(G['cake'])]; CONF.set(lambda i: (V((50, 4.6, 1.6)) + V((math.sin(i * 2.4) * 4, 4 * hash_(i) + 1.5, math.cos(i * 2.4) * 3)) * (q - .5) * 1.6 - V((0, 9 * (q - .5) ** 2, 0)), 1.3, i) if i < 50 and q > .5 else None); shoot(V((51.4, 5.4, 12)) + s_, V((50, 4.4, 0)) + s_, 42, None, 4)
    elif k == 2:
        for j in range(6): g = ease(.15 + j * .11, .45 + j * .11, q); A = ex[2 + j % 6] if j < 6 else None; A.do((0, 0, 0), M=T(95.5 + j * 1.9 + 1.2 * g, .1 + mix(3, .8 + .1 * j, g), 0) @ R(0, PI, 0) @ R(0, 0, 1.25 * g), emo='sleep' if g > .2 else 'n', armL=(0, .03), armR=(2.4 * (1 - g), .5)); A.cube(1.2 * (1 - g) + .05)
        shoot(V((100, 3.6, 14)) + s_, V((100.4, 2.8, 0)) + s_, 46, None, 5)
    else:
        q = t - 3 * w; T_ = 2 * w; g = 1 - (1 - min(1, q / (T_ * .72))) ** 2; tilt = ease(T_ * .62, T_ * .85, q); [setattr(o, 'matrix_world', UP @ T(mix(120, 184, g) - 15.6 * j, 13.4 - (2.6 * tilt if j == 0 else 0), 0) @ R(0, 0, -.32 * tilt * (j == 0))) for j, o in enumerate(G['tr'])]; hx = mix(120, 184, g); SPK.set(lambda i: (V((hx - 6 - 40 * hash_(i) * .7, 10, 3.2)) + V((-6 * hash_(i, 1), 5 * hash_(i, 2) - 6 * (q * 3 + hash_(i, 3)) % 1, 3 * hash_(i, 4))), .7, i) if g < .97 else None); shoot(V((mix(150, 180, g), 16, 46)) + shk(t, .3 * (1 - g)), V((mix(142, 182, g), 11.5, 0)), 46, None, 9)

# ================================================================ the avenue (scenes 7, 8, 17)
AV_T, SLP, AVN = [], [], []
@build('ave')
def _():
    box((44, 1, 420), 'road', (0, 0, 0), 0, T(0, -.5, -40)); [(box((16, 1.4, 420), 'pave', (.36, .376, .455), .15, T(s_ * 30, -.3, -40)), AVN.append(box((.5, .3, 420), 'neon', (0, .75, 1), .05, T(s_ * 21.8, .35, -40)))) for s_ in (-1, 1)]; [box((.6, .06, 7), 'plastic', (.8, .82, .9), 0, T(0, .03, z)) for z in range(-240, 161, 16)]; st = rnd.getstate(); rnd.seed(12)
    for s_ in (-1, 1):
        z = -230
        while z < 160: d = rnd.uniform(22, 32); tower(s_ * 51, z + d / 2, 26, d - 1.5, rnd.uniform(60, 140), 0, AV_T); c = rnd.choice(NEON); AVN.append(box((.5, 5.4, d * .6), 'window', (1, .84, .58), .05, T(s_ * 37.8, 3.6, z + d / 2))); box((3.4, .5, d * .7), 'plastic', c, .1, T(s_ * 36.4, 7.3, z + d / 2) @ R(0, 0, s_ * -.18)); z += d
    for z in range(-220, 141, 24):
        for s_ in (-1, 1): box((.6, 15, .6), 'metal', (.3, .32, .4), .05, T(s_ * 24, 7.5, z)); AVN.append(box((3.4, .6, 1.6), 'lamp', (.75, .92, 1), .1, T(s_ * 22.6, 15, z)))
    for x, z, a, c in ((12, 3, .2, (.94, .67, .16)), (-15, 20, 1.2, (.27, .59, .9)), (14, 48, -1, (.9, .35, .63)), (-12, 66, -.35, (.92, .92, .96)), (11, -52, 2.8, (.35, .78, .59)), (-13, -34, .4, (.94, .67, .16)), (13, -92, .3, (.5, .4, .9))): car_(T(x, 2.1, z) @ R(0, a), c)
    rnd.setstate(st); G['avc'] = [tuple(o.color) for o in AVN]
def car_(m, c, hover=False):
    o = box((6, 1.8, 13), 'car', c, .45, m); box((5.2, 1.8, 6.5), 'glass', (.12, .16, .23), .35, T(0, 1.7, .6), o); box((4.6, .25, 6), 'car', c, .1, T(0, 2.68, .6), o)
    for q in (-1, 1): box((1.3, .55, .3), 'neon', (1, .95, .8), .05, T(q * 2, .1, -6.5), o); box((1.4, .4, .3), 'neon', (1, .55, .1), .05, T(q * 2, .2, 6.5), o); box((.4, .4, 11), 'neon', (0, .8, 1), .05, T(q * 3, -.9, 0), o)
    return o
@build('sleepers')
def _():
    r_ = random.Random(4)
    for k in range(64):
        x, z = r_.uniform(-19, 19), 40 - k * 2.3
        if abs(x) < 4.2: x = 5 * (1 if x > 0 else -1) + x
        SLP.append(Mini(x, 0, z, r_.uniform(0, 6.28), k, 'sleep', r_.choice((1, 1, .8))))
@build('ave_night')
def _():
    for z in range(-150, 111, 30):
        for s_ in (-1, 1): c = rnd.choice(((.05, .75, 1), (1, .2, .62), (.55, .3, 1))); light('AREA', c, 4200, aim((s_ * 34, 13, z), (0, 0, z)), 12, False)
    light('SUN', (.5, .6, 1), .9, aim((40, 90, 60), (0, 0, 0))); haze((76, 150, 420), T(0, 74.6, -40), .0018)
@build('ave_day')
def _(): light('SUN', (1, .78, .5), 4.2, aim((30, 40, -150), (0, 0, 0))); light('AREA', (.6, .75, 1), 60000, aim((0, 110, 60), (0, 0, -20)), 90, False); haze((76, 150, 420), T(0, 74.6, -40), .0009, (1, .85, .65))
def ave(on=1.0, day=False):
    if day: sky((1, .74, .45), (.75, .72, .8), (.25, .48, .9), 1.0); on = .12
    else: sky((.085, .045, .17), (.035, .026, .105), (.004, .006, .022))
    ev.volumetric_end = 300
    for k in range(len(AV_T)): dark(AV_T, k, on)
    for o, c in zip(AVN, G['avc']): o.color = (*(v * max(.01, on) for v in c[:3]), 1)
def flow(z0=0, n=170, sp=1.0):
    t = NOW['t']; SPK.set(lambda i: (V((mix(-13, 13, hash_(i)) + math.sin(t * 3 + i) * .4, .5 + .3 * math.sin(i + t * 5), z0 + 30 - ((t * (12 + 9 * hash_(i, 1)) * sp + 90 * hash_(i, 2)) % 90))), 1, i) if i < n else None)
def scarf_link(sag=1.0): SCARF.hang(K_.hand('L'), LYRA.hand('R'), sag, .12)
@shot('7A', 'ave', 'sleepers', 'ave_night')
def _(t, u):
    ave(.35); flow(-10); [m.lit(.25 + .2 * math.sin(t * 3 + m.k)) for m in SLP]; z = 26 - t * 2.6; K_.do((1.7, 0, z), .12, 'tip', emo='w', look='l' if t % 3 < 1.5 else 'r', armL=(.7, .3), rate=1.1); LYRA.do((-1.7, 0, z + .8), -.1, 'tip', emo='w', armR=(.7, .3), rate=1.15, head=(.15, .3 * math.sin(t), 0)); scarf_link(.7); lit((0, 3, z), kp=170, front=0, dist=7, r_=(.6, .4, 1)); shoot((mix(-1, 1, u), 3.2, z - 11), (0, 2.6, z), 48, None, 3)
@shot('7B', 'lower', 'lower_night')
def _(t, u):
    lnight(); K_.do((34.2, 0, mix(4, -.6, ease(0, 1, t))), 0 if t < 1 else -.35, 'run' if t < .8 else 'idle', emo='W' if t < 1.3 else 's', armR=(1.45, -.1) if t > 1 else None, head=(.2, -.2, 0), tears=t > 3); LYRA.do((30.6, 0, mix(5, 1.0, ease(0, 1.2, t))), -.5, 'run' if t < .9 else 'idle', emo='w'); scarf_link(.8); WREN.do((0, 0, 0), M=T(35.6, 3.1, -5.0) @ R(0, PI, 0) @ R(-.6, 0, .12), emo='sleep', armL=(1.5, .5), armR=(1.4, .55), head=(-.1, .1, .5), scale=.95); WREN.cube(1.2 * (1 - ease(.8, 2.4, t))); BOWL((38.4, 3.68, -2.8)); lit((35, 4, -2), kp=80, k=(1, .75, .5), front=0, rp=120, dist=5); c = ease(2.4, 3.0, t); shoot((mix(38.2, 37.2, u), 5.9, mix(6.6, 5.6, u)), (35.7, 3.9, -3), 42, None, 3)
@shot('7C', 'ave', 'sleepers', 'ave_night')
def _(t, u):
    ave(.3 * (1 - .8 * ease(2, 4, t))); flow(-60); [m.lit(.05) for m in SLP]; st = ease(.15, .55, t); h = hollow(); z = -46; h.do((-9, 30 * (1 - st) ** 2 if t < .55 else 0, z), 0, 1, eye=ease(3.6, 4.1, t), eyecol=(1, .6, 0), hL=(-30, 30 + 4 * math.sin(t), z + 8), hR=(14, 22 + 3 * math.sin(t * .8), z + 10), nod=.35 * ease(3, 4.5, t)); g = ease(1.0, 4.2, t); s_ = shk(t, hit(t, .55, 1.0, 3.5)); K_.do((1.8, 0, -4), 0, 'idle', emo='W', head=(-.55 * g, 0, 0)); LYRA.do((-1.8, 0, -4), 0, 'idle', emo='W', head=(-.55 * g, 0, 0)); scarf_link(.8); DUST.set(lambda i: (V((-6 + math.sin(i * 2.4) * (4 + 16 * (t - .55) * hash_(i)), .4 + 4 * hash_(i, 1) * math.sin(min(PI, (t - .55) * 2)), z + 6 + math.cos(i * 2.4) * (4 + 12 * (t - .55)))), .8, i + t * 3) if .55 < t < 2.1 else None); BACKL.at((0, 80, z - 60), (0, 30, z), (.45, .3, 1), 260000 * ease(.5, 3, t), 60); lit((0, 3, -4), kp=110, front=PI, dist=7); shoot(V((1.4, 1.2, 9)) + s_, V((0, mix(5, 30, g), mix(-20, -42, g))) + s_, mix(48, 64, g), None, 8)
BACKL = Lamp(shadow=False); GOLDL = Lamp(shadow=False)
@shot('7D', 'ave', 'sleepers', 'ave_night')
def _(t, u):
    ave(.05); SC.view_settings.exposure = -.1; sky((.05, .05, .06), (.03, .03, .04), (.01, .01, .015)); [m.lit(2.5) for m in SLP]; K_.do((2.0, 0, -4), PI, 'idle', emo='W', head=(-.7, 0, 0)); LYRA.do((-2.0, 0, -4), PI, 'idle', emo='W', head=(-.7, 0, 0)); LYRA.cube(6); scarf_link(.8); PT[0].at((-2, 4, -3), None, (.1, .95, .9), 500, .5); w = ease(.6, 1.6, t); w2 = ease(1.9, 2.4, t); x = mix(-9, 6, w) - 8 * w2; s_ = shk(t, .25, .1); shoot(V((0, 46, 24)) + s_, V((x, 0, -4)) + s_, mix(40, 15, ease(2.3, 3.4, t)), None, 9)
@shot('7E', 'ave', 'sleepers', 'ave_night')
def _(t, u):
    ave(.25); [m.lit(.05) for m in SLP]; r_ = ease(0, .7, t); CARM = G.setdefault('bus', None)
    K_.do((0, 0, 0), M=T(2.0, .5, -9.5 + 2 * (1 - r_)) @ R(0, PI - .15, 0) @ R(-PI / 2) @ R(0, 0, (1 - r_) * 5), emo='W', look='l' if t > 3 else 'c', armL=(2.7, -.35), armR=(2.5, .2), head=(-1.05, 0, 0)); LYRA.do((0, 0, 0), M=T(-1.5, .5, -9.3 + 2 * (1 - r_)) @ R(0, PI + .15, 0) @ R(-PI / 2) @ R(0, 0, -(1 - r_) * 5), emo='W', look='r', armL=(2.6, .2), armR=(2.5, .2), head=(-1.0, 0, 0)); gl = ease(3.0, 4.0, t); LYRA.cube(1 + 3 * gl); PT[0].at((-1.4, .9, -7.6), None, (.1, .95, .9), 60 * gl * (1 - .8 * ease(4.8, 5.4, t)), .3); BUS(T(0, 4.3, -10.5)); hx = mix(15, 4.4, ease(.8, 3.4, t)) - .9 * ease(5.2, 6.2, t); h = hollow(); PT[1].at((.6, 1.3, -3.6), None, (.6, .7, 1), 90, .5); h.do((22, -8, -30), 0, .5, hL=(hx, 2.1 + .5 * abs(math.sin(t * 2.4)), -4.2), hR=(40, 20, -20), eye=0, skip=('head', 'torso', 'hips', 'legL', 'legR'), jit=1.3); lit((0, 1.2, -8.6), kp=260, k=(.7, .85, 1), front=PI, dist=4, rp=160); s_ = shk(t, .05 + hit(t, 6.0, .3)); shoot(V((.2, 1.0, 5.2)) + s_, V((.5, 1.15, -9)) + s_, 40, None, 6)
_bs = Auto(); rb.ROOT = SETS['cast']; _bso = box((12, 5, 26), 'car', (.95, .6, .2), .7); [box((12.1, 1.8, 3), 'glass', (.12, .16, .23), .2, T(0, .8, -10 + k * 4), _bso) for k in range(6)]; [box((.5, .5, 24), 'neon', (0, .8, 1), .1, T(q * 5, -2.5, 0), _bso) for q in (-1, 1)]; _bs.objs = lambda: [_bso] + list(_bso.children)
def BUS(m): _bs.used = True; _bso.matrix_world = UP @ m
@build('cart')
def _(): m = T(0, 1.2, -42); box((7, 1.4, 3), 'plastic', (.6, .4, .24), .1, m); [disc(1.1, .4, 'plastic', (.35, .24, .16), m @ T(q * 2.4, -.4, 1.6) @ R(PI / 2), 14) for q in (-1, 1)]; [box((1.1,) * 3, 'plastic', c, .3, T(x, .55, -40 + z)) for x, z, c in ((-3, 1, (1, .5, .2)), (2, 2, (.4, .8, .3)), (4, .5, (1, .3, .3)))]
@shot('8A', 'ave', 'sleepers', 'ave_night', 'cart')
def _(t, u):
    ave(.4); z = 10 - t * 21; jy = lambda z_: 3.4 * math.sin(PI * min(1, max(0, (-34 - z_) / 16))) if -50 < z_ < -34 else 0; j2 = lambda z_: 5.6 * math.sin(PI * min(1, max(0, (-78 - z_) / 22))) if -100 < z_ < -78 else 0; sl = -100 < z < -80
    K_.do((2, jy(z) + j2(z), z), 0, 'run', emo='W', armL=(-.6, .5) if sl else None, roll=0); LYRA.do((-2, jy(z + 1), z + 1), 0, 'run', emo='W', M=(T(-2, .7, z + 1) @ R(1.15, 0, 0)) if sl else None, legL=(.2, 0) if sl else None, legR=(.1, 0) if sl else None); K_.windw = V((.1, .1, 1)); scarf_link(.3 if not sl else .1); car_z = -90
    HC_ = G.get('hov') or G.setdefault('hov', None); HOV(T(0, 3.6 if True else 0, car_z) @ R(0, PI / 2)); sm = [1.15, 2.7, 4.6]; h = hollow(); k = 0 if t < 1.9 else 1 if t < 3.6 else 2; q = t - sm[k]; hz = 10 - sm[k] * 21 + 15; hy = 1.5 if q > 0 else 1.5 + 30 * (-q / .7) ** 1.5; h.do((0, 0, z + 62), PI, 1, eye=1, hL=(3 - 6 * k * .5, hy, hz), hR=(-22, 26, z + 40), nod=.3); s_ = shk(t, .12 + sum(hit(t, a, 1.0, 4) for a in sm)); DUST.set(lambda i: (V((math.sin(i * 2.4) * (3 + 14 * q * hash_(i)), .5 + 13 * hash_(i, 1) * q * 2 - 14 * q * q, hz + math.cos(i * 2.4) * (3 + 12 * q * hash_(i, 2)))), 1.3 * hash_(i, 3) + .5, i + q * 6) if 0 < q < 1.2 else None); lit((0, 3, z), kp=200, front=0, dist=8, r_=(.6, .4, 1)); GOLDL.at((0, 50, z + 40), (0, 0, z + 10), (1, .7, .2), 30000, 16); shoot(V((mix(-4, 4, u), 2.0, z - 12.5)) + s_, V((0, 4.4, z)) + s_, 52, None, 5)
_hv = Auto(); rb.ROOT = SETS['cast']; _hvo = car_(T(0, 0, 0), (.9, .35, .6)); _hv.objs = lambda: [_hvo] + list(_hvo.children)
def HOV(m): _hv.used = True; _hvo.matrix_world = UP @ m
STALLS = []
@build('market')
def _():
    for k in range(9):
        for s_ in (-1, 1): x, z = s_ * 9.5, 20 - k * 13; c = NEON[(k * 2 + (s_ > 0)) % 5]; o = box((5, .4, 6), 'plastic', c, .1, T(x, 7, z) @ R(0, 0, s_ * .15)); STALLS.append((o, V((x, 7, z)))); b = box((4, 3, 5), 'plastic', (.6, .42, .28), .1, T(x, 1.5, z)); STALLS.append((b, V((x, 1.5, z)))); [STALLS.append((box((.9,) * 3, 'plastic', NEON[(k + j) % 5], .2), V((x - s_ * 1 + .2 * j, 3.6, z - 1.8 + j * 1.2)))) for j in range(4)]; [STALLS.append((box((.35, 7, .35), 'plastic', (.5, .34, .22), .05), V((x + a * 2.1, 3.5, z + 2.6)))) for a in (-1, 1)]
def tear(front, power=1.0):
    """Market stalls fly apart once the wave (going toward -Z) has passed them."""
    t = NOW['t']
    for i, (o, p) in enumerate(STALLS): q = max(0, (front(p) if callable(front) else 0)) * power; s_ = 1 if p.x > 0 else -1; o.matrix_world = UP @ T(p.x + s_ * 9 * q * hash_(i), max(.5, p.y + 17 * q * hash_(i, 1) - 13 * q * q), p.z - 5 * q * hash_(i, 2)) @ R(q * 5 * hash_(i, 3), q * 4, q * 6 * hash_(i, 4))
@shot('8B', 'ave', 'ave_night', 'market')
def _(t, u):
    ave(.35); stop = 3.1; z = 24 - min(t, stop) * 17; tn = ease(stop, stop + .5, t); tear(lambda p: t - (24 - p.z) / 17 + 1.5, .8); b = abs(math.sin(t * 13)) * .35 * (t < stop); s_ = shk(t, .1 + hit(t, stop, .3)); yaw = PI * tn; f = V((-math.sin(yaw), 0, -math.cos(yaw))); r_ = V((math.cos(yaw), 0, -math.sin(yaw))); e = V((0, 3.75 + b, z)); g = ease(stop + .3, stop + 1.5, t)
    K_.do((0, 0, z), yaw, 'run' if t < stop else 'idle', armL=(1.2 + .5 * math.sin(t * 13), -.5) if t < stop else (1.45, mix(-.5, .75, ease(stop + .2, stop + .6, t))), armR=(1.2 - .5 * math.sin(t * 13), -.5) if t < stop else (1.45, mix(-.5, .75, ease(stop + .2, stop + .6, t))), M=T(0, 2.4 + b, z) @ R(0, yaw, 0) @ T(0, 0, -.55)); FP(); LYRA.do((0, 0, z + 5.6) if tn < .5 else (0, 0, z + 3), 0, 'run' if t < stop else 'idle', emo='W', armR=(1.2, .3)) if tn < .5 else None
    h = hollow(); h.do((0, 0, z + 50), PI, 1, hL=(30, 20, z + 30), hR=tuple(V((-34, 16, z + 20)).lerp(V((-1, 5, z + 4.5)), g)), nod=.4, eye=1); GOLDL.at((0, 50, z + 40), (0, 0, z), (1, .7, .2), 30000, 16); q = e + s_; blink = ease(NOW['d'] - 1.1, NOW['d'] - .75, t); shoot(q, q + f * 10 + V((0, -1.2 + 3.4 * tn, 0)), 84, 10, 6); lit(e + f * 2, kp=60, front=yaw + PI, rp=60); SC.view_settings.exposure = mix(.55, -10, blink)
def FP(torso=True):
    """First person: only Kael's arms and hands stay visible."""
    K_.fp = True
_kapply = K_.apply
def _kfp():
    _kapply()
    if getattr(K_, 'fp', False):
        for n in ('Head', 'Torso', 'Dream'):
            for o in [K_.part[n]] + list(K_.part[n].children_recursive): o.hide_render = True
        for o in K_.tail.o: o.hide_render = True
        K_.tail.vis = None; K_.vis = None; K_.fp = False
K_.apply = _kfp
@shot('8C', 'ave', 'ave_night', 'market')
def _(t, u):
    ave(.35); tear(lambda p: (.9 + .12 * t) if p.z > -34 else 0, .8); s = t * .55; z = -28; K_.do((0, 0, z), PI, 'idle', emo='W' if t < 2.4 else 'w', armL=(.25, 1.45), armR=(.25, 1.45), head=(-.1, 0, 0), mouth='grit' if t < .8 else None); K_.windw = V((.5, .3, -1)); LYRA.do((.4, 0, z - 3.6), PI, 'idle', emo='W', armR=(.9, .2), look='l'); scarf_link(.5)
    h = hollow(); rt = ease(2.6, 4.2, t); h.do((0, 0, z + 48), PI, 1, noarm='R' if t > .35 else '', hR=(-2, 5, z + 5), hL=(26, 18, z + 26), nod=.45, tilt=.35 * ease(3, 4.4, t), eye=1 - .3 * ease(3, 4, t)); BLK.set(lambda i: (lambda a, q: (V((math.sin(a) * (2.4 + 3.5 * hash_(i, 1)) * (1 if q < 1 else q), 1 + 6 * hash_(i, 2) + 2.5 * math.sin(q * 2 + i), z + 7 - q * 7.5)), (.35 + .4 * hash_(i, 3)) * min(1, (5.6 - t) * 2), i + t))(i * 2.4 + t * .25, (t * .32 + hash_(i)) % 1.9) if t < 5.6 else None); GOLDL.at((0, 45, z + 36), (0, 0, z), (1, .7, .2), 26000, 14); lit((0, 3, z), kp=180, front=PI, dist=6, r_=(.6, .5, 1)); a = mix(-.75, .55, u); shoot((math.sin(a) * 12.5, 3.2, z + math.cos(a) * 12.5), (0, 3.6, z - .8), 46, None, 3.4)
# ---- the train bridge
TRN = []
@build('bridge')
def _():
    for k in range(9): c = box((21, 9, 9), 'car', (.93, .93, .97), 1.2, T(0, 0, 0)); TRN.append(c); [box((18.5, 3.2, .3), 'neon', (1, .8, .5), .1, T(0, 1, q * 4.55), c) for q in (-1, 1)]; [box((21, .8, .3), 'neon', (1, .25, .65), .1, T(0, -2.2, q * 4.55), c) for q in (-1, 1)]; box((17, .5, 5), 'metal', (.5, .52, .6), .15, T(0, 4.6, 0), c); G.setdefault('bm', []).append(box((21.6, 1.6, 6), 'metal', (.35, .37, .46), .2))
    r_ = random.Random(2); [box((a * 1.6, a * .6, a), 'wall', (.55, .48, .7), 1.4, T(r_.uniform(-60, 230), -46 + r_.uniform(-4, 5), r_.uniform(-70, 40))) for a in [r_.uniform(10, 24) for _ in range(90)]]; st = []; [tower(x, -78 - 26 * (k % 3), 28, 26, 130 + 60 * hash_(k), -90, st) for k, x in enumerate(range(-60, 250, 24))]; [dark(st, k, .12) for k in range(len(st))]; light('AREA', (.6, .65, 1), 90000, aim((90, 70, 70), (90, 0, 0)), 60); light('SUN', (.6, .5, 1), 1.4, aim((-60, 60, -50), (0, 0, 0))); haze((340, 160, 200), T(80, 10, -20), .0016, (.7, .7, 1)); box((60, 8, 40), 'pave', (.45, .44, .56), .3, T(187, 0, 0))
def bridge(t, sp=24):
    sky((.2, .12, .3), (.08, .06, .18), (.012, .015, .06)); ev.volumetric_end = 300; x = 4 + t * sp
    for k, (c, b) in enumerate(zip(TRN, G['bm'])):
        q = max(0, (x - 16 - k * 21.8) / sp); y = -13 * q * q; c.matrix_world = UP @ T(k * 21.8 - 24, y, 0) @ R(.4 * q * (-1) ** k, 0, -.35 * q); b.matrix_world = UP @ T(k * 21.8 - 24, -6 + y * .7, 0) @ R(0, 0, -q * .9)
    return x
@shot('8D', 'bridge')
def _(t, u):
    d = NOW['d']; end = 157; sp = (end + 3) / (d - 2.0); x = min(bridge(t, sp), 400); jump = lambda x_: 4.6 * math.sin(PI * min(1, max(0, (x_ - 144) / 15))) if 144 < x_ < 159 else sum(1.6 * math.sin(PI * (x_ - g) / 6) for g in [k * 21.8 - 24 + 8 for k in range(8)] if g < x_ < g + 6); kx = min(x + 3, 163); lx = x - 2.4; y = lambda x_: 4.85 if x_ < 146 else mix(4.85, 4, min(1, (x_ - 146) / 10)); K_.do((kx, y(kx) + jump(kx), 0), -PI / 2 if kx < 163 else PI / 2, 'run' if kx < 162 else 'idle', emo='W', lean=0); fall = max(0, (lx - 151) / sp); LYRA.do((lx if lx < 151 else 151 + 3 * fall, y(lx) + (jump(lx) if lx < 151 else 4.6 - 16 * fall * fall * 2), 0), -PI / 2, 'run' if lx < 150 else 'fall', emo='W'); K_.windw = V((-1, .1, .1)); scarf_link(.3)
    s_ = shk(t, .18); cx = min(x + 1.5, 157); lit((cx, 7, 0), kp=260, front=PI, dist=9, r_=(.7, .5, 1), side=-1); DUST.set(lambda i: (V((x - 18 - 26 * hash_(i), 3 - 20 * ((t * 1.3 + hash_(i, 1)) % 1), mix(-5, 5, hash_(i, 2)))), 1.2, i + t * 5) if i < 90 else None); le = ease(151, 160, lx); shoot(V((cx + 4, 9.5 - 1.5 * le, 22 + 6 * le)) + s_, V((cx - 1.2 + 3.0 * le, 5.4 - .6 * le, 0)) + s_, 46 + 8 * le, None, 7)
@shot('8E', 'bridge')
def _(t, u):
    bridge(30); EX_ = 157.6; up = ease(2.6, 3.9, t); sl = ease(0, .7, t); tug = .25 * abs(math.sin(t * 5)) * (1.0 < t < 3.9)
    if t < 4.0: K_.do((0, 0, 0), M=T(mix(161.5, 159.2, sl) + up * 1.6 + tug, 4.45, 0) @ R(0, PI / 2, 0) @ R(-PI / 2 + .12), emo='W' if t < 1.4 else 'a', mouth='grit', armL=(3.0, .05), armR=(2.8, .3), head=(-.8, 0, 0)); LYRA.do((0, 0, 0), M=T(mix(155.6, 156.2, up) , mix(-2.4, 3.6, up) + tug, 0) @ R(0, -PI / 2, 0) @ R(0, 0, .2 * math.sin(t * 2.4) * (1 - up)), emo='W', armR=(2.95, .05), armL=(1.2 + .5 * math.sin(t * 7), .7), legL=(.4 * math.sin(t * 7), .1), legR=(-.4 * math.sin(t * 7), .1), head=(-.6, 0, 0))
    else: K_.do((161.5, 4, 1.5), PI / 2, 'sit', emo='w', mouth='o', armL=(-.6, .3), armR=(-.6, .3), head=(.06 * math.sin(t * 9), 0, 0), look='l' if t > 5.6 else 'c'); LYRA.do((161.5, 4, -1.6), PI / 2, 'sit', emo='w' if t < 5.8 else 'W', armL=(-.6, .3), armR=(-.6, .3), head=(.06 * math.sin(t * 9 + 1), .12, 0))
    scarf_link(.05 if t < 4 else .7); h = hollow(); h.do((214, -4, 0), -PI / 2, 1, eye=ease(4.8, 5.3, t), nod=.5, hL=(190, 14, -26), hR=(190, 14, 26)) if t > 4 else None; lit((159, 5, 0), kp=230, front=-PI / 2, dist=7)
    if t < 1.9: shoot(V((161.4, 12.5, 1.2)) + shk(t, .06), (154.2, -6, 0), 58, None, 7)
    elif t < 4.0: shoot(V((146.5, -.5 + 2.5 * up, 6.5)) + shk(t, .06), (157.4, mix(1.4, 3.6, up), 0), 50, None, 4)
    else: g = ease(4.6, 6.2, t); shoot((mix(151, 146, g), mix(9.5, 9, g), 1), (mix(162, 190, g), mix(5, 17, g), 0), mix(44, 66, g), None, 6); GOLDL.at((190, 46, 0), (160, 4, 0), (1, .7, .2), 9000 * g, 16)
@build('hole')
def _():
    r_ = random.Random(6); G['ringb'] = []
    for a in range(40): q = a / 40 * 6.283; [box((r_.uniform(5, 8), 4, r_.uniform(5, 8)), 'road', (0, 0, 0), .2, T(math.sin(q) * d, -2 + r_.uniform(-.6, .3), math.cos(q) * d) @ R(0, q)) for d in (17, 23.5, 30, 37)]
    for k in range(9): y = -14 - k * 17; [box((r_.uniform(4, 9), r_.uniform(3, 8), 5), r_.choice(('metal', 'wall', 'wall')), r_.choice(((.5, .36, .28), (.35, .36, .46), (.45, .4, .5))), .3, T(math.sin(a * .524) * 21, y + r_.uniform(-6, 6), math.cos(a * .524) * 21) @ R(0, a * .524)) for a in range(12)]; [box((1.2, 1.2, 1.2), 'neon', NEON[(k + a) % 5], .1, T(math.sin(a * 1.57 + k) * 17.5, y, math.cos(a * 1.57 + k) * 17.5)) for a in range(4)]
    G['disc'] = []; [G['disc'].append((box((4.4, 3, 4.4), 'road', (0, 0, 0), .15), x * 4.6, z * 4.6, r_.random())) for x in range(-3, 4) for z in range(-3, 4) if x * x + z * z < 11]; light('AREA', (.6, .65, 1), 5200, aim((10, 40, 14), (0, 0, 0)), 14); [light('POINT', NEON[k % 5], 5000, T(0, -30 - k * 30, 0), 3, False) for k in range(4)]
@shot('8F', 'hole')
def _(t, u):
    sky((.012, .008, .025), (.02, .02, .05), (.01, .01, .03)); sm = .55; q = max(0, t - 1.25); y = -5.5 * q * q; h = hollow(); fy = lambda: 3 + 34 * max(0, (sm - t) / sm) ** 1.4 if t < sm else 3 + 9 * ease(1, 2, t)
    h.do((0, -6, -44), 0, 1, eye=1, hL=(-17, fy(), 0), hR=(17, fy(), 0), nod=.7); jo = hit(t, sm, .7, 5)
    for i, (o, x, z, r_) in enumerate(G['disc']): o.matrix_world = UP @ T(x * (1 + .1 * q), -1.5 + y - r_ * 7 * q * (q > .4), z * (1 + .1 * q)) @ R(.5 * q * (r_ - .5) * 2, 0, .5 * q * (r_ - .3))
    K_.do((0, 0, 0), M=T(2, 2.4 + y * .93 + jo, 0) @ R(0, .3 + q, 0) @ R(-.9 * ease(0, .8, q) if False else .9 * ease(0, .8, q)), kind='fall' if q > 0 else 'idle', emo='W', head=(-.6, 0, 0)); LYRA.do((0, 0, 0), M=T(-2, 2.4 + y * .9 + jo, .6) @ R(0, -.3 - q * .6, 0) @ R(.9 * ease(0, .8, q)), kind='fall' if q > 0 else 'idle', emo='W', head=(-.6, 0, 0)); K_.windw = V((.2, 1, .1)); scarf_link(.8 - .5 * ease(0, 1, q)); DUST.set(lambda i: (V((math.sin(i * 2.4) * (5 + 13 * hash_(i)), 1 + 12 * hash_(i, 1) * (t - sm) - 9 * (t - sm) ** 2, math.cos(i * 2.4) * (5 + 13 * hash_(i)))), 1, i + t * 4) if t > sm else None); lit((0, 3 + y, 0), kp=260, front=.3, dist=8); s_ = shk(t, hit(t, sm, 1.2, 3) + hit(t, 1.25, .4)); shoot(V((.5, 33, 5)) + s_, V((0, y * .4, 0)) + s_, 52, None, 9)

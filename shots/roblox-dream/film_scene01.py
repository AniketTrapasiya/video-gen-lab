"""Scene 1 "The Boy Still Standing", high quality Blender version (EEVEE, vertical 1080x1920, 30 fps).
blender -b --factory-startup -P film_scene01.py -- --frames 0-419 [--out frames]      env: BW=1080 BSAMPLES=48
Movement and layout come from scene01.anim.json (exported from scene01.client.luau); this file adds shape detail, materials and light.
Matrices are applied per frame, so any range can render on any machine; finished frames are skipped."""
import bpy, bmesh, json, math, os, random, sys, time
from mathutils import Matrix, Vector
H = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
def arg(n, d): return argv[argv.index(n) + 1] if n in argv else d
FR = []
for s in arg('--frames', '0-419').split(','):
    a, _, b = s.partition('-'); FR += range(int(a), int(b or a) + 1)
OUT = os.path.join(H, arg('--out', 'frames-v')); os.makedirs(OUT, exist_ok=True)
W = int(os.environ.get('BW', 1080)); SAMPLES = int(os.environ.get('BSAMPLES', 48))
WIDE = os.environ.get('BWIDE') == '1'; FK = float(os.environ.get('BFK', 1)) if WIDE else 1     # BWIDE=1: 1920x1080; BFK < 1 moves the picture closer
D = json.load(open(os.path.join(H, 'scene01.anim.json'))); PARTS, FRAMES = D['parts'], D['frames']
rnd = random.Random(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
SC = bpy.context.scene; ROOT = SC.collection
UP = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))   # Y-up layout -> Blender Z-up
def smooth(a, b, t): x = min(1, max(0, (t - a) / (b - a))); return x * x * (3 - 2 * x)
def lin(c): return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)
def hx(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
def M(a): p, m = a[:3], a[3:]; return UP @ Matrix((((*m[0:3], p[0])), ((*m[3:6], p[1])), ((*m[6:9], p[2])), (0, 0, 0, 1)))
def T(x, y, z): return Matrix.Translation((x, y, z))

# ------------------------------------------------ materials (colour comes from each object, so one material serves many)
def nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    return m, nt, nt.nodes['Principled BSDF']
def new(nt, kind, **kw):
    n = nt.nodes.new(kind)
    for k, v in kw.items(): setattr(n, k, v)
    return n
def math_(nt, op, a, b=None):
    n = new(nt, 'ShaderNodeMath', operation=op)
    for i, v in enumerate((a, b)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: nt.links.new(v, n.inputs[i])
    return n.outputs[0]
def studs(nt, p, size=1.0, strength=0.6):
    """The round studs of block toys, as a bump on upward faces (local X and Z)."""
    co = new(nt, 'ShaderNodeTexCoord'); sp = new(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(co.outputs['Object'], sp.inputs[0])
    d = []
    for ax in ('X', 'Z'):
        f = math_(nt, 'FRACT', math_(nt, 'ADD', math_(nt, 'DIVIDE', sp.outputs[ax], size), 500.0)); d.append(math_(nt, 'POWER', math_(nt, 'SUBTRACT', f, 0.5), 2.0))
    r = math_(nt, 'SQRT', math_(nt, 'ADD', d[0], d[1]))
    mr = new(nt, 'ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); nt.links.new(r, mr.inputs['Value'])
    for k, v in (('From Min', 0.27), ('From Max', 0.33), ('To Min', 1.0), ('To Max', 0.0)): mr.inputs[k].default_value = v
    b = new(nt, 'ShaderNodeBump'); b.inputs['Strength'].default_value = strength; b.inputs['Distance'].default_value = 0.14
    nt.links.new(mr.outputs[0], b.inputs['Height']); nt.links.new(b.outputs[0], p.inputs['Normal'])
def plastic(name, rough=0.38, coat=0.25, stud=False, metal=0.0, fabric=False):
    m, nt, p = nodes(name); oi = new(nt, 'ShaderNodeObjectInfo'); nt.links.new(oi.outputs['Color'], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = rough; p.inputs['Coat Weight'].default_value = coat; p.inputs['Coat Roughness'].default_value = 0.2; p.inputs['Metallic'].default_value = metal
    if stud: studs(nt, p)
    if fabric:
        wv = new(nt, 'ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 9; b = new(nt, 'ShaderNodeBump'); b.inputs['Strength'].default_value = 0.35; b.inputs['Distance'].default_value = 0.03
        co = new(nt, 'ShaderNodeTexCoord'); nt.links.new(co.outputs['Object'], wv.inputs[0]); nt.links.new(wv.outputs['Fac'], b.inputs['Height']); nt.links.new(b.outputs[0], p.inputs['Normal'])
        p.inputs['Sheen Weight'].default_value = 0.4
    return m
def glow(name, strength, panes=False):
    m, nt, p = nodes(name); oi = new(nt, 'ShaderNodeObjectInfo'); p.inputs['Roughness'].default_value = 0.25
    nt.links.new(oi.outputs['Color'], p.inputs['Base Color']); nt.links.new(oi.outputs['Color'], p.inputs['Emission Color'])
    if panes:   # window: cross bars, a brighter lower half, each window its own level
        co = new(nt, 'ShaderNodeTexCoord'); sp = new(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(co.outputs['Generated'], sp.inputs[0])
        bars = None
        for ax, w in (('Y', 0.018), ('Z', 0.022)):
            g = math_(nt, 'GREATER_THAN', math_(nt, 'ABSOLUTE', math_(nt, 'SUBTRACT', sp.outputs[ax], 0.5)), w); bars = g if bars is None else math_(nt, 'MULTIPLY', bars, g)
        lvl = math_(nt, 'MULTIPLY', math_(nt, 'ADD', math_(nt, 'MULTIPLY', oi.outputs['Random'], 0.9), 0.25), math_(nt, 'SUBTRACT', 1.25, math_(nt, 'MULTIPLY', sp.outputs['Y'], 0.7)))
        nt.links.new(math_(nt, 'MULTIPLY', math_(nt, 'MULTIPLY', bars, lvl), strength), p.inputs['Emission Strength'])
    else: p.inputs['Emission Strength'].default_value = strength
    return m
def road():
    m, nt, p = nodes('road'); co = new(nt, 'ShaderNodeTexCoord')
    big = new(nt, 'ShaderNodeTexNoise'); big.inputs['Scale'].default_value = 0.09; big.inputs['Detail'].default_value = 4; nt.links.new(co.outputs['Object'], big.inputs['Vector'])
    fine = new(nt, 'ShaderNodeTexNoise'); fine.inputs['Scale'].default_value = 3.5; fine.inputs['Detail'].default_value = 8; nt.links.new(co.outputs['Object'], fine.inputs['Vector'])
    wet = new(nt, 'ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); nt.links.new(big.outputs['Fac'], wet.inputs['Value'])
    for k, v in (('From Min', 0.46), ('From Max', 0.60), ('To Min', 0.42), ('To Max', 0.07)): wet.inputs[k].default_value = v
    nt.links.new(wet.outputs[0], p.inputs['Roughness'])
    r = new(nt, 'ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (0.010, 0.011, 0.018, 1); r.color_ramp.elements[1].color = (0.045, 0.048, 0.07, 1); nt.links.new(fine.outputs['Fac'], r.inputs[0]); nt.links.new(r.outputs[0], p.inputs['Base Color'])
    b = new(nt, 'ShaderNodeBump'); b.inputs['Distance'].default_value = 0.05; nt.links.new(fine.outputs['Fac'], b.inputs['Height']); nt.links.new(math_(nt, 'MULTIPLY', wet.outputs[0], 0.7), b.inputs['Strength']); nt.links.new(b.outputs[0], p.inputs['Normal'])
    return m
MAT = dict(plastic=plastic('plastic'), skin=plastic('skin', 0.45, 0.1), hair=plastic('hair', 0.5, 0.15), cloth=plastic('cloth', 0.75, 0.0), knit=plastic('knit', 0.85, 0, fabric=True), wall=plastic('wall', 0.55, 0.0),
           pave=plastic('pave', 0.4, 0.2, stud=True), car=plastic('car', 0.18, 1.0), glass=plastic('glass', 0.05, 1.0), metal=plastic('metal', 0.35, 0, metal=0.9), hollow=plastic('hollow', 0.32, 0.3),
           neon=glow('neon', 5.0), window=glow('window', 2.6, True), dream=glow('dream', 5), sign=glow('sign', 3.2), eye=glow('eye', 1.3), lamp=glow('lamp', 9), road=road())

# ------------------------------------------------ shapes
_mesh = {}
def mesh(size, bevel, mat, segs=2):
    k = (tuple(round(x, 3) for x in size), round(bevel, 3), mat, segs)
    if k in _mesh: return _mesh[k]
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    if bevel: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(bevel, min(size) * 0.45), segments=segs, profile=0.5, affect='EDGES')
    me = bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); me.materials.append(MAT[mat])
    if bevel:   # flat sides stay truly flat, only the rounded edges shade smoothly
        me.shade_smooth(); nv = [v.normal.copy() for v in me.vertices]     # flat sides stay truly flat, only the edges shade round
        for q in me.polygons:
            if max(abs(x) for x in q.normal) > .9999:
                for v in q.vertices: nv[v] = q.normal.copy()
        me.normals_split_custom_set_from_vertices(nv)
    _mesh[k] = me; return me
def box(size, mat, color, bevel=0.06, m=None, parent=None, segs=2):
    o = bpy.data.objects.new('o', mesh(size, bevel, mat, segs)); ROOT.objects.link(o); o.color = (*lin(color), 1)
    if parent: o.parent = parent
    if m is not None: o.matrix_basis = m if parent else UP @ m
    return o
def light(kind, color, power, m=None, size=1.0, shadow=True):
    d = bpy.data.lights.new('l', kind); d.color = lin(color); d.energy = power; d.use_shadow = shadow
    if kind == 'AREA': d.size = size
    elif kind != 'SUN': d.shadow_soft_size = size
    o = bpy.data.objects.new('l', d); ROOT.objects.link(o)
    if m is not None: o.matrix_world = UP @ m
    return o
def aim(p, q):   # lights point along local -Z, like the camera
    return Matrix.Translation(p) @ (Vector(q) - Vector(p)).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
def face(headobj, size, img):
    me = bpy.data.meshes.new('f'); h = size / 2 * 0.94; z = -size / 2 - 0.006
    me.from_pydata([(h, -h, z), (-h, -h, z), (-h, h, z), (h, h, z)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
    me.materials.append(facemat(img)); o = bpy.data.objects.new('face', me); ROOT.objects.link(o); o.parent = headobj; o.visible_shadow = False
    return o
_fm = {}
def facemat(img):
    if img in _fm: return _fm[img]
    m, nt, p = nodes('face_' + img); t = new(nt, 'ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(H, 'faces', img + '.png'))
    nt.links.new(t.outputs['Color'], p.inputs['Base Color']); nt.links.new(t.outputs['Alpha'], p.inputs['Alpha']); p.inputs['Roughness'].default_value = 0.4; m.surface_render_method = 'DITHERED'
    _fm[img] = m; return m

# ------------------------------------------------ build every part of the layout
OBJ, late, avatars, i = [None] * len(PARTS), [], [], 0      # late: (object, z, colour) that must die in the blackout
AV = ['Torso', 'Head', 'ArmL', 'ArmR', 'LegL', 'LegR', 'HandL', 'HandR', 'ShoeL', 'ShoeR', 'Hair', 'HairBack', 'Dream']
last_avatar = max(k for k, p in enumerate(PARTS) if p['n'] == 'Torso')
scaled = set()
for k, p in enumerate(PARTS):
    s, c, m, n = p['s'], p['c'], p['m'].split('.')[-1], p['n']; pos = FRAMES[0]['p'][str(k)][0][:3]; bev = 0.06; kind = 'plastic'
    if n == 'Torso': avatars.append(k)
    if n:
        u = s[1] if n == 'Head' else 1; kael = k >= last_avatar
        kind = {'Head': 'skin', 'HandL': 'skin', 'HandR': 'skin', 'Hair': 'hair', 'HairBack': 'hair', 'Dream': 'dream'}.get(n, 'cloth' if kael and n[:3] in ('Tor', 'Arm') else 'plastic')
        bev = 0.16 if n == 'Head' else 0.09
        if kael and n == 'Dream': kind = 'glass'
    elif k > last_avatar:                       # scarf, eyes, shadow
        r = k - last_avatar - 13
        kind, bev = ('knit', 0.1 if r == 0 else 0.05) if r <= 10 else ('eye', 0) if r <= 12 else ('plastic', 0)
        if r >= 10: scaled.add(k); s = (1, 1, 1); bev = 0
    elif m == 'Asphalt': kind, bev = 'road', 0
    elif m == 'Concrete': kind, bev = 'pave', 0.15
    elif m == 'Metal': kind = 'metal'
    elif m == 'Glass': kind, bev = 'glass', 0.35
    elif m == 'Neon':
        kind = 'window' if s[1] == 4 and s[0] < 0.4 else 'lamp' if s[0] > 3 and s[2] > 1 else 'dream' if abs(s[2] - 0.9) < 0.01 else 'neon'
    elif s[0] == 24: kind, bev = 'wall', 0.25
    elif s[0] == 6 and s[2] == 13: kind, bev = 'car', 0.45
    o = bpy.data.objects.new('p%d' % k, mesh(s, bev, kind, 4 if n == 'Head' else 2)); ROOT.objects.link(o); o.color = (*lin(c), 1); OBJ[k] = o
    if n == 'Dream' and k < last_avatar: o.color = (*lin(c), 1)
    # ---- building detail
    if kind == 'wall':
        h, w = s[1], s[2]; side = 1 if pos[0] > 0 else -1; fx = pos[0] - side * 12; z0 = pos[2]
        for y in range(18, int(h), 18): box((0.9, 0.7, w - 0.4), 'wall', (0.20, 0.21, 0.30), 0.12, T(fx, y + 2, z0))
        for q in (-1, 1): box((0.8, h, 0.9), 'wall', (0.17, 0.18, 0.27), 0.12, T(fx, h / 2, z0 + q * (w / 2 - 0.6)))
        box((25, 2, w), 'wall', (0.19, 0.20, 0.30), 0.3, T(pos[0], h + 1, z0)); box((9, rnd.uniform(5, 11), 9), 'wall', (0.15, 0.16, 0.24), 0.3, T(pos[0] - side * 4, h + 4, z0 + rnd.uniform(-4, 4)))
        box((0.5, 18, 0.5), 'metal', (0.4, 0.42, 0.5), 0.05, T(pos[0] - side * 5, h + 16, z0)); late.append((box((1, 1, 1), 'neon', (1, 0.7, 0.2), 0.1, T(pos[0] - side * 5, h + 25.5, z0)), z0, (1, 0.7, 0.2)))
        # shop front, awning, and a sign made of blocks that faces along the road
        col = rnd.choice(((0.1, 0.8, 1), (1, 0.25, 0.65), (0.6, 0.35, 1), (1, 0.72, 0.25), (0.2, 1, 0.65)))
        late.append((box((0.5, 5.5, w * 0.62), 'window', (1, 0.84, 0.58), 0.05, T(fx - side * 0.2, 3.6, z0)), z0, (1, 0.84, 0.58)))
        box((3.6, 0.5, w * 0.7), 'plastic', tuple(x * 0.8 for x in col), 0.1, T(fx - side * 1.7, 7.4, z0) @ Matrix.Rotation(side * 0.18, 4, 'Z'))
        y, sz = rnd.uniform(16, 30), rnd.uniform(-w / 3, w / 3); rows = rnd.randint(4, 7)
        box((4.6, rows * 2.2 + 1, 0.9), 'metal', (0.09, 0.09, 0.14), 0.15, T(fx - side * 2.9, y + rows * 1.1, z0 + sz))
        for r in range(rows):
            for cc in range(3):
                if rnd.random() < 0.68 or cc == 1: late.append((box((1.05, 1.55, 1.15), 'sign', col, 0.1, T(fx - side * 2.9 + (cc - 1) * 1.3, y + 1.6 + r * 2.15, z0 + sz)), z0, col))
    if kind == 'car':
        for q in (-1, 1):
            box((0.5, 0.9, 11.6), 'metal', (0.25, 0.27, 0.33), 0.1, T(q * 2.9, -0.55, 0), o); box((1.3, 0.55, 0.3), 'neon', (1, 0.95, 0.8), 0.05, T(q * 2, 0.1, -6.5), o)
            box((0.4, 1.4, 0.5), 'car', c, 0.1, T(q * 2.2, 1.4, 5.9), o); box((1.4, 0.4, 0.3), 'neon', (1, 0.55, 0.1), 0.05, T(q * 2, 0.2, 6.5), o)
        box((5.6, 0.3, 1.5), 'car', c, 0.12, T(0, 2.1, 6), o); box((4.6, 0.25, 6), 'car', c, 0.1, T(0, 2.68, 0.6), o)

# ---- avatar detail
def avatar(k, s, kael=False):
    P = {n: OBJ[k + j] for j, n in enumerate(AV)}; hc, sc = PARTS[k + 10]['c'], PARTS[k]['c']; dk = tuple(x * 0.62 for x in sc); lt = tuple(min(1, x * 1.25 + 0.06) for x in sc)
    def add(par, size, at, mat, color, rot=(0, 0, 0), bevel=0.06):
        m = T(*[a * s for a in at]) @ Matrix.Rotation(rot[1], 4, 'Y') @ Matrix.Rotation(rot[0], 4, 'X') @ Matrix.Rotation(rot[2], 4, 'Z')
        return box(tuple(x * s for x in size), mat, color, bevel * s, m, P[par])
    if kael:
        for x, y, z, w, h, d, rz in ((-.42, .06, -.62, .42, .5, .26, .25), (-.08, .12, -.66, .4, .42, .26, -.18), (.3, .08, -.64, .42, .52, .26, .2), (.6, .0, -.36, .26, .62, .4, .1), (-.6, -.02, -.3, .26, .66, .4, -.12),
                                     (.62, -.05, .15, .24, .75, .5, 0), (-.62, -.05, .15, .24, .75, .5, 0), (-.3, .34, .1, .6, .4, .7, .22), (.25, .36, -.12, .62, .42, .6, -.2), (.05, .4, .35, .7, .36, .5, .1), (.45, .3, .4, .4, .4, .5, -.35)):
            add('Hair', (w, h, d), (x, y, z), 'hair', hc, (0, 0, rz), 0.07)
        add('Torso', (1.5, .75, .5), (0, .72, .62), 'cloth', dk, (.35, 0, 0), .16)                      # hood
        add('Torso', (1.35, .58, .12), (0, -.55, -.52), 'cloth', dk, bevel=.05)                          # pocket
        for x in (-.32, .32): add('Torso', (.09, .55, .07), (x, .28, -.53), 'plastic', (.92, .92, .9), bevel=.03)
        add('Torso', (.5, .42, .05), (.62, -.12, -.515), 'cloth', (.36, .42, .55), (0, 0, .15), .02); add('ArmL', (.5, .5, .05), (0, -.1, -.515), 'cloth', (.5, .4, .3), (0, 0, -.2), .02)
        add('Torso', (2.05, .2, 1.05), (0, -.92, 0), 'cloth', dk, bevel=.05)
        for n, a in (('ArmL', -.42), ('ArmR', -.42)): add(n, (1.07, .18, 1.07), (0, a, 0), 'cloth', dk, bevel=.05)
        add('LegR', (.55, .5, .05), (0, .2, -.515), 'cloth', (.5, .42, .3), (0, 0, .12), .02)
        for x, y, w, h in ((0, .36, .8, .1), (0, -.36, .8, .1), (-.36, 0, .1, .8), (.36, 0, .1, .8)): add('Dream', (w, h, .22), (x, y, -.02), 'metal', (.35, .36, .42), bevel=.03)
        for n in ('ShoeL', 'ShoeR'): add(n, (1.08, .14, 1.1), (0, -.17, -.02), 'plastic', (.95, .95, .95), bevel=.04)
        return
    r = rnd.random()
    if r < .5: add('Hair', (.9, .3, .3), (rnd.choice((-.2, .2)), .0, -.62), 'hair', hc, (0, 0, .15))
    if r < .35: [add('Hair', (.24, 1.1, .9), (q * .64, -.5, .15), 'hair', hc) for q in (-1, 1)]
    elif r < .55: add('Hair', (.6, .6, .6), (0, .42, .3), 'hair', hc, bevel=.14)
    elif r > .8: add('Hair', (1.42, .35, 1.42), (0, .05, 0), 'plastic', lt); add('Hair', (1.2, .1, .6), (0, -.08, -.9), 'plastic', lt)
    q = rnd.random()
    if q < .35: add('Torso', (2.03, .3, 1.03), (0, -.35, 0), 'plastic', lt, bevel=.04)
    elif q < .65: add('Torso', (.5, 1.98, .06), (0, 0, -.5), 'plastic', lt, bevel=.03); [add('Torso', (.12, 1.98, .07), (x, 0, -.5), 'plastic', dk, bevel=.03) for x in (-.3, .3)]
    add('Torso', (2.04, .22, 1.04), (0, -.9, 0), 'plastic', (.12, .1, .1), bevel=.04)
FACES = []
for j, k in enumerate(avatars):
    ka = k == last_avatar; hs = PARTS[k + 1]['s'][1]; avatar(k, hs / 1.25, ka)
    if ka: KFACE = {n: face(OBJ[k + 1], hs, n) for n in ('kael_l', 'kael_c', 'kael_r', 'kael_blink')}
    else: face(OBJ[k + 1], hs, 'sleep%d' % (j % 3))

# ---- lamps (real light), neon colour on the street
LAMPS = [(k, FRAMES[0]['p'][str(k)][0][:3]) for k, p in enumerate(PARTS) if OBJ[k].data.materials[0] == MAT['lamp']]
lampL = []
for k, (x, y, z) in LAMPS:
    near = -60 < z < 60
    o = light('SPOT', (0.68, 0.87, 1), 9000, aim((x, y - 0.5, z), (x * 0.72, 0, z)), 0.5, near); o.data.spot_size = math.radians(125); o.data.spot_blend = 0.6; lampL.append((o, z, 9000))
for z in range(-150, 111, 52):
    for sd in (-1, 1):
        c = rnd.choice(((0.05, 0.75, 1), (1, 0.2, 0.62), (0.55, 0.3, 1))); o = light('AREA', c, 5200, aim((sd * 34, 13, z), (0, 0, z)), 12, False); lampL.append((o, z, 5200))
light('SUN', (0.5, 0.6, 1), 0.35, aim((40, 90, 60), (0, 0, 0)))
KEY = light('AREA', (1, 0.86, 0.72), 90, None, 3.0); RIM = light('AREA', (0.2, 0.75, 1), 260, aim((-6, 7, 7), (0, 3.2, 0)), 3.0); RIM2 = light('AREA', (1, 0.25, 0.65), 200, aim((6, 6, 7), (0, 3.2, 0)), 3.0)
GOLD = light('AREA', (1, 0.66, 0.15), 0, aim((0, 78, -146), (0, 0, 0)), 50, False); BACK = light('AREA', (0.4, 0.3, 1), 0, aim((0, 150, -290), (0, 40, -160)), 120, False)

# ---- the giant: a head and shoulders of restless cubes behind the end of the street
HOL = []
def shell(cx, cy, cz, sx, sy, sz, n, a, b):
    for _ in range(n):
        ax = rnd.randrange(3); v = [rnd.uniform(-1, 1) for _ in range(3)]; v[ax] = rnd.choice((-1, 1)) * rnd.uniform(.82, 1.04); q = rnd.uniform(a, b)
        g = rnd.uniform(.035, .11); HOL.append((box((q, q, q), 'hollow', (g, g, g * 1.35), .25), Vector((cx + v[0] * sx, cy + v[1] * sy, cz + v[2] * sz)), rnd.uniform(0, 6.28), rnd.uniform(.5, 1.6)))
shell(0, 84, -186, 36, 30, 18, 520, 5, 11); shell(0, 28, -198, 60, 30, 24, 420, 7, 15)
for h in [h for h in HOL if h[1].z > -186 and 70 < h[1].y < 96 and 3 < abs(h[1].x) < 31]:     # keep the eyes clear
    HOL.remove(h); bpy.data.objects.remove(h[0])
for x in range(-28, 29, 9):   # crown of broken towers of cubes
    HOL.append((box((7, 7 + rnd.uniform(4, 16), 7), 'hollow', (.05, .05, .08), .3), Vector((x, 116 + rnd.uniform(0, 6), -186)), rnd.uniform(0, 6), .5))
core = [box((62, 54, 28), 'hollow', (.02, .02, .03), .5), box((112, 60, 34), 'hollow', (.02, .02, .03), .5)]; CORE = [Vector((0, 84, -190)), Vector((0, 26, -202))]

# ---- sky, haze
w = bpy.data.worlds.new('w'); SC.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']
tc = new(nt, 'ShaderNodeTexCoord'); sp = new(nt, 'ShaderNodeSeparateXYZ'); rp = new(nt, 'ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['Z'], rp.inputs[0]); nt.links.new(rp.outputs[0], bg.inputs['Color'])
e = rp.color_ramp.elements; e[0].position, e[0].color = 0.0, (0.085, 0.045, 0.17, 1); e[1].position, e[1].color = 0.55, (0.004, 0.006, 0.022, 1); x = e.new(0.18); x.color = (0.035, 0.026, 0.105, 1)
bg.inputs['Strength'].default_value = 1.0
hm = bpy.data.materials.new('haze'); hm.use_nodes = True; nt = hm.node_tree; nt.nodes.clear(); vo = new(nt, 'ShaderNodeOutputMaterial'); vs = new(nt, 'ShaderNodeVolumeScatter'); vs.inputs['Color'].default_value = (0.7, 0.78, 1, 1); vs.inputs['Density'].default_value = 0.0022; vs.inputs['Anisotropy'].default_value = 0.35; nt.links.new(vs.outputs[0], vo.inputs['Volume'])
MAT['haze'] = hm; hz = box((76, 150, 420), 'haze', (1, 1, 1), 0, T(0, 74.6, -40)); hz.visible_shadow = False

# ------------------------------------------------ camera and render settings
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); ROOT.objects.link(cam); SC.camera = cam
cd.sensor_fit = 'VERTICAL'; cd.clip_start = 0.05; cd.clip_end = 1500; cd.dof.use_dof = True; cd.dof.aperture_blades = 7
r = SC.render; r.engine = 'BLENDER_EEVEE_NEXT'; r.resolution_x, r.resolution_y = (W * 16 // 9, W) if WIDE else (W, W * 16 // 9); r.fps = 30; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 30
SC.view_settings.view_transform = 'AgX'; SC.view_settings.look = 'AgX - Medium High Contrast'; SC.view_settings.exposure = 0.55
ev = SC.eevee; ev.taa_render_samples = SAMPLES; ev.use_raytracing = True; ev.ray_tracing_options.resolution_scale = '2'; ev.volumetric_tile_size = '8'; ev.volumetric_samples = 48; ev.volumetric_end = 420; ev.use_volumetric_shadows = False; ev.shadow_pool_size = '1024'; ev.shadow_ray_count = 1; ev.shadow_step_count = 4
SC.use_nodes = True; nt = SC.node_tree; nt.nodes.clear(); rl = new(nt, 'CompositorNodeRLayers'); g = new(nt, 'CompositorNodeGlare', glare_type='BLOOM', quality='HIGH')
for k, v in (('Threshold', 1.3), ('Strength', 0.32), ('Size', 0.55)):
    if k in g.inputs: g.inputs[k].default_value = v
co = new(nt, 'CompositorNodeComposite'); nt.links.new(rl.outputs['Image'], g.inputs[0]); nt.links.new(g.outputs[0], co.inputs[0])

# ------------------------------------------------ frames
def hide(o, h):
    if o.hide_render != h:
        o.hide_render = h
        for c in o.children: hide(c, h)
state = {}
def show(f):
    t = f / 30; fr = FRAMES[f]
    for k in range(len(PARTS)): 
        v = state.get(k)
        if v and v[1]:
            v[1] = False; a, c, s, tr = v[0]; o = OBJ[k]; m = M(a)
            if k in scaled: m = m @ Matrix.Diagonal((*s, 1))
            o.matrix_world = m; o.color = (*lin(c), 1); hide(o, tr >= 1)
    edge = -400 if t < 10 else -260 + 300 * smooth(10.2, 12.9, t)
    for o, z, c in late: o.color = (*lin(c), 1) if z > edge else (0.004, 0.005, 0.01, 1)
    for o, z, pw in lampL: o.data.energy = pw if z > edge else 0; o.hide_render = z <= edge
    OBJ[-1].hide_render = True                                  # the flat shadow is replaced by real darkness
    fp, last = 5 <= t < 10, t >= 10
    # giant
    rise = smooth(10.9, 12.5, t); seen = last and rise > 0
    for o, p, ph, sp_ in HOL:
        o.hide_render = not seen
        if seen: o.matrix_world = UP @ T(p.x + math.sin(t * sp_ * 2 + ph) * 1.3, p.y - 95 * (1 - rise) + math.sin(t * sp_ * 2.6 + ph * 2) * 1.3, p.z) @ Matrix.Rotation(ph + t * sp_ * .35, 4, 'Y') @ Matrix.Rotation(math.sin(t * sp_ + ph) * .3, 4, 'X')
    for o, p in zip(core, CORE):
        o.hide_render = not seen; o.matrix_world = UP @ T(p.x, p.y - 95 * (1 - rise), p.z)
    op = smooth(12.2, 12.6, t); GOLD.data.energy = 16000 * op; BACK.data.energy = 420000 * rise if last else 0
    # people light, face
    KEY.hide_render = fp; RIM.hide_render = RIM2.hide_render = fp or t > 3.6 and not last
    KEY.data.energy = 90 * (1 - smooth(1.4, 3.2, t)) if t < 5 else 0; KEY.matrix_world = UP @ aim((-2.6, 5.4, -4.5), (0, 3.4, 0))
    dim = 1 - .55 * smooth(11.5, 12.9, t) if last else 1; RIM.data.energy = 260 * dim; RIM2.data.energy = 200 * dim
    nm = 'kael_blink' if t % 2.3 > 2.2 else 'kael_c' if t < 1.0 or t > 2.9 else 'kael_l' if t < 1.95 else 'kael_r'
    for n, o in KFACE.items(): o.hide_render = fp or n != nm
    # camera
    cam.matrix_world = M(fr['cam']); cd.angle_y = 2 * math.atan(math.tan(math.radians(fr['fov']) / 2) * FK); c = fr['cam']
    head = Vector(state[last_avatar + 1][0][0][:3]); d = (head - Vector(c[:3])).length
    if t < 5: cd.dof.focus_distance = max(0.3, d - .5); cd.dof.aperture_fstop = 1.6 + 6 * smooth(1.2, 3, t)
    elif fp: cd.dof.focus_distance = 9; cd.dof.aperture_fstop = 4
    else: cd.dof.focus_distance = d + 130 * smooth(12.0, 12.7, t); cd.dof.aperture_fstop = 5
todo = set(FR); t0 = time.time(); n = 0
for f in range(max(FR) + 1):
    for k, v in FRAMES[f]['p'].items(): state[int(k)] = [v, True]
    path = os.path.join(OUT, f'{f:04d}.png')
    if f not in todo or os.path.exists(path): continue
    show(f); r.filepath = path; bpy.ops.render.render(write_still=True); n += 1
    print(f'FRAME {f} avg {(time.time() - t0) / n:.1f}s', flush=True)
print('ALL DONE', n, flush=True)

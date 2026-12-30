"""Shared toolkit for the block film (taken from Scene 1): materials, bevelled boxes, avatars with joints and faces, light, sky, render loop.
Every scene file: from rb import *; build; def show(f): ...; run(show). Coordinates are Y-up, UP turns them into Blender's Z-up."""
import bpy, bmesh, json, math, os, random, sys, time
from mathutils import Matrix, Vector
H = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:]
def arg(n, d): return argv[argv.index(n) + 1] if n in argv else d
FR = []
for s in arg('--frames', '0-0').split(','):
    a, _, b = s.partition('-'); FR += range(int(a), int(b or a) + 1)
OUT = os.path.join(H, arg('--out', 'frames')); os.makedirs(OUT, exist_ok=True)
W = int(os.environ.get('BW', 1080)); SAMPLES = int(os.environ.get('BSAMPLES', 32))
WIDE = os.environ.get('BWIDE') == '1'; FK = float(os.environ.get('BFK', 1)) if WIDE else 1     # BWIDE=1: 1920x1080; BFK < 1 moves the picture closer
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


def R(x=0, y=0, z=0): return Matrix.Rotation(y, 4, 'Y') @ Matrix.Rotation(x, 4, 'X') @ Matrix.Rotation(z, 4, 'Z')
def mix(a, b, x): return a + (b - a) * x
def spline(keys, t):
    """Smooth path through [(time, vector)...]."""
    ks = [(k, Vector(v)) for k, v in keys]
    if t <= ks[0][0]: return ks[0][1].copy()
    if t >= ks[-1][0]: return ks[-1][1].copy()
    i = next(j for j in range(len(ks) - 1) if ks[j][0] <= t <= ks[j + 1][0]); (a, p), (b, q) = ks[i], ks[i + 1]
    v0 = (q - ks[i - 1][1]) / (b - ks[i - 1][0]) if i else (q - p) / (b - a); v1 = (ks[i + 2][1] - p) / (ks[i + 2][0] - a) if i + 2 < len(ks) else (q - p) / (b - a)
    u = (t - a) / (b - a); h = b - a; return (2*u**3 - 3*u**2 + 1) * p + (u**3 - 2*u**2 + u) * h * v0 + (3*u**2 - 2*u**3) * q + (u**3 - u**2) * h * v1

# ---- sets: each shot's objects live in their own collection, so only the set being filmed is drawn
SETS = {}
def use(name):
    global ROOT
    if name not in SETS: SETS[name] = bpy.data.collections.new(name); SC.collection.children.link(SETS[name])
    ROOT = SETS[name]
def only(*names):
    for n, c in SETS.items(): c.hide_render = n not in names
def link(o): ROOT.objects.link(o); return o
def empty(parent=None): o = link(bpy.data.objects.new('e', None)); o.parent = parent; return o

# ---- avatars: six block parts on joints. root.matrix_world = UP @ T(...) @ R(...) @ scale; the front is local -Z
def tower_mat():
    """Walls with lit windows drawn by the shader: every window has its own colour and brightness."""
    m, nt, p = nodes('tower'); oi = new(nt, 'ShaderNodeObjectInfo'); nt.links.new(oi.outputs['Color'], p.inputs['Base Color']); p.inputs['Roughness'].default_value = 0.5
    co = new(nt, 'ShaderNodeTexCoord'); sp = new(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(co.outputs['Object'], sp.inputs[0]); ns = new(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(co.outputs['Normal'], ns.inputs[0])
    front = math_(nt, 'GREATER_THAN', math_(nt, 'ABSOLUTE', ns.outputs['Z']), 0.5); side = math_(nt, 'LESS_THAN', math_(nt, 'ABSOLUTE', ns.outputs['Y']), 0.5)
    u = math_(nt, 'ADD', math_(nt, 'MULTIPLY', sp.outputs['X'], front), math_(nt, 'MULTIPLY', sp.outputs['Z'], math_(nt, 'SUBTRACT', 1.0, front)))
    U, V_ = math_(nt, 'ADD', math_(nt, 'DIVIDE', u, 4.2), 500.0), math_(nt, 'ADD', math_(nt, 'DIVIDE', sp.outputs['Y'], 6.0), 500.0)
    def band(x, a): return math_(nt, 'LESS_THAN', math_(nt, 'ABSOLUTE', math_(nt, 'SUBTRACT', math_(nt, 'FRACT', x), 0.5)), a)
    cell = new(nt, 'ShaderNodeCombineXYZ'); nt.links.new(math_(nt, 'FLOOR', U), cell.inputs[0]); nt.links.new(math_(nt, 'FLOOR', V_), cell.inputs[1]); nt.links.new(math_(nt, 'ADD', math_(nt, 'MULTIPLY', oi.outputs['Random'], 97.0), math_(nt, 'MULTIPLY', front, 13.0)), cell.inputs[2])
    wn = new(nt, 'ShaderNodeTexWhiteNoise', noise_dimensions='3D'); nt.links.new(cell.outputs[0], wn.inputs['Vector']); sc = new(nt, 'ShaderNodeSeparateColor'); nt.links.new(wn.outputs['Color'], sc.inputs[0])
    win = math_(nt, 'MULTIPLY', math_(nt, 'MULTIPLY', band(U, 0.31), band(V_, 0.30)), side); lit = math_(nt, 'MULTIPLY', win, math_(nt, 'GREATER_THAN', sc.outputs[0], 0.62))
    rp = new(nt, 'ShaderNodeValToRGB'); rp.color_ramp.interpolation = 'CONSTANT'; e = rp.color_ramp.elements; e[0].color = (1, .62, .25, 1); e[1].position = .5; e[1].color = (1, .8, .5, 1); x = e.new(.75); x.color = (.25, .7, 1, 1); x = e.new(.92); x.color = (1, .3, .65, 1); nt.links.new(sc.outputs[1], rp.inputs[0])
    nt.links.new(rp.outputs[0], p.inputs['Emission Color']); nt.links.new(math_(nt, 'MULTIPLY', oi.outputs['Alpha'], math_(nt, 'MULTIPLY', lit, math_(nt, 'ADD', math_(nt, 'MULTIPLY', sc.outputs[2], 1.6), 0.7))), p.inputs['Emission Strength'])
    nt.links.new(math_(nt, 'SUBTRACT', 0.5, math_(nt, 'MULTIPLY', win, 0.42)), p.inputs['Roughness'])
    b = new(nt, 'ShaderNodeBump'); b.invert = True; b.inputs['Strength'].default_value = 0.8; b.inputs['Distance'].default_value = 0.5; nt.links.new(win, b.inputs['Height']); nt.links.new(b.outputs[0], p.inputs['Normal'])
    return m
MAT['tower'] = tower_mat()
MOUTH = ('smile', 'm1', 'm2', 'm3', 'sad', 'sleep')
class Avatar:
    def __init__(s, name, skin, shirt, pants, hair, dream, shoe=(.14, .14, .17), eyes=('c', 'l', 'r', 'blink', 'sleep'), cloth='plastic'):
        s.name = name; s.root = empty(); s.j = {}; s.col = dict(skin=skin, shirt=shirt, pants=pants, hair=hair)
        for n, at in dict(Head=(0, 1, 0), ArmL=(-1.5, .5, 0), ArmR=(1.5, .5, 0), LegL=(-.5, -1, 0), LegR=(.5, -1, 0)).items(): e = empty(s.root); s.j[n] = (e, Vector(at))
        s.part = {}; P = s.part
        P['Torso'] = box((2, 2, 1), cloth, shirt, .09, T(0, 0, 0), s.root); P['Head'] = box((1.25,) * 3, 'skin', skin, .16, T(0, .625, 0), s.j['Head'][0], 4)
        for q in 'LR':
            a, l = s.j['Arm' + q][0], s.j['Leg' + q][0]
            P['Arm' + q] = box((1, 2, 1), cloth, shirt, .09, T(0, -.5, 0), a); P['Hand' + q] = box((1.02, .45, 1.02), 'skin', skin, .09, T(0, -1.3, 0), a)
            P['Leg' + q] = box((1, 2, 1), 'plastic', pants, .09, T(0, -1, 0), l); P['Shoe' + q] = box((1.04, .4, 1.04), 'plastic', shoe, .09, T(0, -1.82, 0), l)
        P['Hair'] = box((1.35, .4, 1.35), 'hair', hair, .09, T(0, .6, .03), P['Head']); P['HairBack'] = box((1.35, .9, .3), 'hair', hair, .09, T(0, .15, .55), P['Head'])
        P['Dream'] = box((.55, .55, .2), 'dream' if dream else 'glass', dream or (.03, .03, .04), .06, T(0, .25, -.5), s.root); s.dream = dream
        for x, y, w, h in ((0, .36, .8, .1), (0, -.36, .8, .1), (-.36, 0, .1, .8), (.36, 0, .1, .8)): s.add('Dream', (w, h, .22), (x, y, -.02), 'metal', (.55, .56, .62), bevel=.03)
        s.E = {e: face(P['Head'], 1.25, f'{name}_e_{e}') for e in eyes}; s.Mo = {m: face(P['Head'], 1.25, f'{name}_m_{m}') for m in MOUTH}
        for o in s.Mo.values(): o.location.z -= .004
    def add(s, par, size, at, mat, color, rot=(0, 0, 0), bevel=.06): return box(size, mat, color, bevel, T(*at) @ R(*rot), s.part[par])
    def pose(s, m, scale=1.0, eye='c', mouth='smile', head=(0, 0, 0), armL=(0, .08), armR=(0, .08), legL=(0, 0), legR=(0, 0)):
        """head = (nod, turn, tilt); limbs = (forward, outward) in radians."""
        s.root.matrix_world = UP @ m @ Matrix.Diagonal((scale, scale, scale, 1))
        for n, r in (('Head', R(*head)), ('ArmL', R(armL[0], 0, -armL[1])), ('ArmR', R(armR[0], 0, armR[1])), ('LegL', R(legL[0], 0, -legL[1])), ('LegR', R(legR[0], 0, legR[1]))):
            e, at = s.j[n]; e.matrix_basis = Matrix.Translation(at) @ r
        for k, o in s.E.items(): o.hide_render = k != eye
        for k, o in s.Mo.items(): o.hide_render = k != mouth
def text(body, size, mat, color, m, font='Lato-Black.ttf', depth=.3):
    c = bpy.data.curves.new('t', 'FONT'); c.body = body; c.size = size; c.extrude = depth; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.font = bpy.data.fonts.load(os.path.join(H, 'fonts', font), check_existing=True); c.materials.append(MAT[mat])
    o = link(bpy.data.objects.new('t', c)); o.color = (*lin(color), 1); o.matrix_world = UP @ m; return o

# ---- camera, sky, render settings
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); SC.collection.objects.link(cam); SC.camera = cam
cd.sensor_fit = 'VERTICAL'; cd.clip_start = .05; cd.clip_end = 2500; cd.dof.use_dof = True; cd.dof.aperture_blades = 7
def shoot(p, q, fov, focus=None, fstop=4.0, roll=0.0):
    p, q = Vector(p), Vector(q); z = (p - q).normalized(); x = Vector((0, 1, 0)).cross(z).normalized(); y = z.cross(x)
    cam.matrix_world = UP @ Matrix.Translation(p) @ Matrix((x, y, z)).transposed().to_4x4() @ Matrix.Rotation(roll, 4, 'Z')
    cd.angle_y = 2 * math.atan(math.tan(math.radians(fov) / 2) * FK); cd.dof.focus_distance = focus if focus else (q - p).length; cd.dof.aperture_fstop = fstop
_w = bpy.data.worlds.new('w'); SC.world = _w; _w.use_nodes = True; _nt = _w.node_tree; _bg = _nt.nodes['Background']
_tc = new(_nt, 'ShaderNodeTexCoord'); _sp = new(_nt, 'ShaderNodeSeparateXYZ'); _rp = new(_nt, 'ShaderNodeValToRGB'); _nt.links.new(_tc.outputs['Generated'], _sp.inputs[0]); _nt.links.new(_sp.outputs['Z'], _rp.inputs[0]); _nt.links.new(_rp.outputs[0], _bg.inputs['Color'])
_rp.color_ramp.elements.new(.18)
def sky(low, mid, high, strength=1.0):
    for e, p, c in zip(_rp.color_ramp.elements, (0, .16, .6), (low, mid, high)): e.position = p; e.color = (*c, 1)
    _bg.inputs['Strength'].default_value = strength
def haze(size, m, density, color=(.7, .78, 1)):
    n = 'haze%d' % len(MAT); hm = bpy.data.materials.new(n); hm.use_nodes = True; nt = hm.node_tree; nt.nodes.clear(); vo = new(nt, 'ShaderNodeOutputMaterial'); vs = new(nt, 'ShaderNodeVolumeScatter'); vs.inputs['Color'].default_value = (*color, 1); vs.inputs['Density'].default_value = density; vs.inputs['Anisotropy'].default_value = .35; nt.links.new(vs.outputs[0], vo.inputs['Volume'])
    MAT[n] = hm; o = box(size, n, (1, 1, 1), 0, m); o.visible_shadow = False; return o
r = SC.render; r.engine = 'BLENDER_EEVEE_NEXT'; r.resolution_x, r.resolution_y = (W * 16 // 9, W) if WIDE else (W, W * 16 // 9); r.fps = 30; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 30
SC.view_settings.view_transform = 'AgX'; SC.view_settings.look = 'AgX - Medium High Contrast'; SC.view_settings.exposure = .55
ev = SC.eevee; ev.taa_render_samples = SAMPLES; ev.use_raytracing = True; ev.ray_tracing_options.resolution_scale = '2'; ev.volumetric_tile_size = '8'; ev.volumetric_samples = 48; ev.volumetric_end = 420; ev.use_volumetric_shadows = False; ev.shadow_pool_size = '1024'; ev.shadow_ray_count = 1; ev.shadow_step_count = 4
SC.use_nodes = True; _c = SC.node_tree; _c.nodes.clear(); _rl = new(_c, 'CompositorNodeRLayers'); _g = new(_c, 'CompositorNodeGlare', glare_type='BLOOM', quality='HIGH')
for k, v in (('Threshold', 1.3), ('Strength', .32), ('Size', .55)):
    if k in _g.inputs: _g.inputs[k].default_value = v
_co = new(_c, 'CompositorNodeComposite'); _c.links.new(_rl.outputs['Image'], _g.inputs[0]); _c.links.new(_g.outputs[0], _co.inputs[0])
def run(show):
    t0 = time.time(); n = 0
    for f in sorted(set(FR)):
        path = os.path.join(OUT, f'{f:04d}.png')
        if os.path.exists(path): continue
        show(f); SC.render.filepath = path; bpy.ops.render.render(write_still=True); n += 1; print(f'FRAME {f} avg {(time.time() - t0) / n:.1f}s', flush=True)
    print('ALL DONE', n, flush=True)

"""Cast, scarf, giant, particles and shot runner for the whole film. All positions are Y-up; people stand 5.3 (adult) or 4.2 (child) tall; yaw 0 looks toward -Z."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rb
from rb import *
rb.MOUTH = (); PI = math.pi; V = Vector
TL = {s['id']: s for s in json.load(open(os.path.join(H, 'timeline.json')))}
NOW = dict(id='', t=0.0, d=1.0); AUTO = []          # everything in AUTO hides itself in any frame that does not use it
class Auto:
    used = False; vis = None
    def __init__(s): AUTO.append(s)
    def objs(s): return []
    def apply(s):
        if s.vis != s.used:
            for o in s.objs(): o.hide_render = not s.used
            s.vis = s.used
def line(who, k=0): L = [l for l in TL[NOW['id']]['lines'] if l['who'] == who]; return L[k]
def talking(who, t):
    for l in TL[NOW['id']]['lines']:
        i = int((t - l['at']) * 30)
        if l['who'] == who and 0 <= i < len(l['mouth']): return l['mouth'][i]
    return 0
def yaw_to(p, q): d = V(q) - V(p); return math.atan2(-d.x, -d.z)
def ease(a, b, t): return smooth(a, b, t)
def pop(a, t, d=.35): u = min(1, max(0, (t - a) / d)); return 1 + (2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2) if u else 0          # overshoot
rnd2 = random.Random(5)
hash_ = lambda i, k=0: (math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1
MAT['hcube'] = plastic('hcube', .32, .3); _p = MAT['hcube'].node_tree; _oi = new(_p, 'ShaderNodeObjectInfo'); _b = _p.nodes['Principled BSDF']; _p.links.new(_oi.outputs['Color'], _b.inputs['Emission Color']); _p.links.new(math_(_p, 'MULTIPLY', _oi.outputs['Alpha'], 2.2), _b.inputs['Emission Strength'])
MAT['spark'] = glow('spark', 4.0); MAT['soft'] = glow('soft', 1.0); MAT['white'] = glow('white', 7.0); MAT['screen'] = glow('screen', 1.6)
def ghost_(n, c, s, a):
    m, nt, p = nodes(n); p.inputs['Base Color'].default_value = (*c, 1); p.inputs['Emission Color'].default_value = (*c, 1); p.inputs['Emission Strength'].default_value = s; p.inputs['Alpha'].default_value = a; m.surface_render_method = 'DITHERED'; MAT[n] = m
ghost_('ghost', (1, .55, .08), 1.3, .5); ghost_('glassy', (.6, .85, 1), .06, .2); MAT['glassy'].surface_render_method = 'BLENDED'
def portal_():
    m, nt, p = nodes('portal'); co = new(nt, 'ShaderNodeTexCoord'); vo = new(nt, 'ShaderNodeTexVoronoi', distance='CHEBYCHEV'); vo.inputs['Scale'].default_value = .16; mp = new(nt, 'ShaderNodeMapping'); nt.links.new(co.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], vo.inputs['Vector']); hs = new(nt, 'ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = 1.5; hs.inputs['Value'].default_value = 1.1
    nt.links.new(vo.outputs['Color'], hs.inputs['Color']); nt.links.new(hs.outputs[0], p.inputs['Emission Color']); p.inputs['Base Color'].default_value = (0, 0, 0, 1); p.inputs['Emission Strength'].default_value = 1.8; MAT['portal'] = m; return mp
PORTAL = portal_()

# ------------------------------------------------ actors
use('cast')
def limb(ax, az, side): return R(ax, 0, -az if side == 'L' else az)
REST = dict(n='smile', w='sad', s='sad', a='flat', W='o', j='grin', sleep='sleep')
class Actor(Avatar, Auto):
    def __init__(s, face_, voice, scale, skin, shirt, pants, hair, dream, shoe=(.14, .14, .17), cloth='plastic', dress=None):
        rb.ROOT = SETS['cast']; Avatar.__init__(s, face_, skin, shirt, pants, hair, dream, shoe, (), cloth); Auto.__init__(s); s.f, s.voice, s.scale, s.full = face_, voice, scale, scale; s.fc = {}; s.on = (); s.M = Matrix(); s.L = {}; s.extra = []; s.cut = 0; s.fmat = None
        if dress: dress(s)
        s.base = None
    def objs(s): return s.root.children_recursive
    def apply(s):
        if s.vis != s.used or s.used:
            if s.vis != s.used:
                for o in s.objs(): o.hide_render = not s.used
                s.vis = s.used
            if s.used:
                for k, o in s.fc.items(): o.hide_render = k not in s.on
                if s.cut or getattr(s, 'cutwas', 0): s.dissolve()
    def fface(s, key):
        if key not in s.fc: rb.ROOT = SETS['cast']; o = face(s.part['Head'], 1.25, f'x_{key}'.replace('_W_', '_wide_')); o.location.z -= .004 * (1 + ('_m_' in key) + 2 * (key == 'tears')); s.fc[key] = o
        return key
    def dress_all(s, mat):                    # one material for the whole body (the gold memory of Kael)
        for o in s.objs():
            if o.type == 'MESH' and o.name[:4] != 'face': o.data = o.data.copy(); o.data.materials.clear(); o.data.materials.append(MAT[mat])
    def dissolve(s):                          # body parts vanish from the feet up; cut 0..1, last = name of the part that goes last
        s.cutwas = s.cut; order = [n for n in ('LegL', 'LegR', 'ShoeL', 'ShoeR', 'HandL', 'HandR', 'ArmL', 'ArmR', 'Torso', 'Dream', 'Head') if n != getattr(s, 'last', None)] + ([s.last] if getattr(s, 'last', None) else [])
        for i, n in enumerate(order):
            gone = s.cut > (i + 1) / len(order) - .02
            for o in [s.part[n]] + list(s.part[n].children_recursive):
                if o.name[:4] == 'face': o.hide_render = gone or o.hide_render
                elif o is s.part[n] or n != 'Torso' or True: o.hide_render = gone
    def do(s, at, yaw=0.0, kind='idle', t=None, emo='n', look='c', mouth=None, head=(0, 0, 0), armL=None, armR=None, legL=None, legR=None, lean=0.0, roll=0.0, rate=1.0, tears=False, amp=1.0, scale=None, M=None, still=False, cut=0, last=None):
        t = NOW['t'] if t is None else t; c = s.scale = scale or s.full; at = V(at); q = t * rate; b = math.sin(t * 2.3 + c * 9) * .02; al, ar, ll, lr, y = (.05 + b, .08), (.05 - b, .08), (0, 0), (0, 0), 0.0
        if kind == 'walk': w = math.sin(q * 8); al, ar, ll, lr, y = (-.55 * w * amp, .06), (.55 * w * amp, .06), (.6 * w * amp, 0), (-.6 * w * amp, 0), abs(math.cos(q * 8)) * .12 - .06
        elif kind == 'run': w = math.sin(q * 13); al, ar, ll, lr, y, lean = (-1.15 * w, .12), (1.15 * w, .12), (1.05 * w, 0), (-1.05 * w, 0), abs(math.cos(q * 13)) * .45 - .1, lean - .28
        elif kind == 'tip': w = math.sin(q * 5); al, ar, ll, lr, y = (.35, .7 + .1 * w), (.35, .7 - .1 * w), (.4 * max(0, w), 0), (.4 * max(0, -w), 0), .06
        elif kind == 'sit': al, ar, ll, lr = (.35, .06), (.35, .06), (1.5 + b * 2, .05), (1.5 - b * 2, .05)
        elif kind == 'kneel': ll, lr = (-1.4, .05), (.25, .05)
        elif kind == 'fall': w = t * 9; al, ar, ll, lr = (2.4 + .4 * math.sin(w), .7), (2.3 + .4 * math.cos(w), .7), (.4 * math.sin(w), .2), (.4 * math.cos(w * 1.1), .2)
        elif kind == 'cheer': al, ar, y = (2.9 + .2 * math.sin(q * 11), .3), (2.9 - .2 * math.sin(q * 11), .3), abs(math.sin(q * 7)) * .6
        al, ar, ll, lr = armL or al, armR or ar, legL or ll, legR or lr
        if M is None:
            h = {'sit': 1.0, 'lie': .5, 'prone': .5, 'kneel': 2.0}.get(kind, 3.0); M = T(at.x, at.y + (h + y) * c, at.z) @ R(0, yaw, 0)
            M = M @ (R(PI / 2) if kind == 'lie' else R(-PI / 2) if kind == 'prone' else T(0, -2 * c if h == 3 else 0, 0) @ R(lean, 0, roll) @ T(0, 2 * c if h == 3 else 0, 0))
        s.M = M @ Matrix.Diagonal((c, c, c, 1)); s.root.matrix_world = UP @ s.M; s.used = True; s.cut, s.last = cut, last
        s.L = dict(Head=R(-head[0], head[1], head[2]), ArmL=limb(*al, 'L'), ArmR=limb(*ar, 'R'), LegL=limb(*ll, 'L'), LegR=limb(*lr, 'R'))
        for n, r_ in s.L.items(): e, p = s.j[n]; e.matrix_basis = Matrix.Translation(p) @ r_
        lv = talking(s.voice, t) if s.voice else 0; mo = mouth or (f'm{lv}' if lv else REST.get(emo, 'smile')); em = emo; lk = look
        if emo in ('n', 'w', 's', 'a', 'W') and not still and (t + c * 3.1) % 2.7 > 2.59: em, lk = 'blink', 'c'
        if em in ('sleep', 'blink', 'j'): lk = 'c'
        s.on = [s.fface(f'{s.f}_{em}_{lk}'), s.fface(f'{s.f}_m_{mo}')] + ([s.fface('tears')] if tears else [])
        for fn in s.extra: fn(t)
        return s
    def pt(s, joint, off): e, p = s.j[joint]; return s.M @ (Matrix.Translation(p) @ s.L[joint]) @ V(off)
    def hand(s, q='R'): return s.pt('Arm' + q, (0, -1.35, 0))
    def head(s): return s.pt('Head', (0, .62, 0))
    def chest(s): return s.M @ V((0, .25, -.62))
    def cube(s, k=1.0, c=None): s.part['Dream'].color = (*(v * k for v in lin(c or s.dream)), 1)
class Rope(Auto):
    def __init__(s, n, w=.4, h=.12, col=(.84, .118, .149), mat='knit', L=1.0): Auto.__init__(s); rb.ROOT = SETS['cast']; s.o = [box((w, h, L), mat, col, min(w, h) * .3) for _ in range(n)]
    def objs(s): return s.o
    def set(s, pts):
        s.used = True; pts = [V(p) for p in pts]; n = len(s.o); m = len(pts) - 1; P = [pts[min(m, int(k / n * m))].lerp(pts[min(m, int(k / n * m) + 1)], k / n * m - int(k / n * m)) for k in range(n + 1)]
        for o, a, b in zip(s.o, P, P[1:]):
            d = b - a; l = max(1e-4, d.length); z = d / l; x = V((0, 1, 0)).cross(z); x = x.normalized() if x.length > .05 else V((1, 0, 0)); y = z.cross(x); o.matrix_world = UP @ Matrix.Translation((a + b) / 2) @ Matrix((x, y, z)).transposed().to_4x4() @ Matrix.Diagonal((1, 1, l * 1.06, 1))
    def hang(s, a, b, sag=1.0, wave=0.0): a, b = V(a), V(b); t = NOW['t']; s.set([a.lerp(b, k / 10) - V((0, sag * 4 * k / 10 * (1 - k / 10), 0)) + V((math.sin(k * 1.3 + t * 9), math.cos(k + t * 8), 0)) * wave * math.sin(PI * k / 10) for k in range(11)])
class Swarm(Auto):
    """n cubes; fn(i) -> (position, size, spin) or None. Colours come from pal."""
    def __init__(s, n, mat='spark', pal=None, size=.35): Auto.__init__(s); rb.ROOT = SETS['cast']; pal = pal or DREAMS; s.o = [box((size,) * 3, mat, pal[i % len(pal)], size * .12) for i in range(n)]
    def objs(s): return s.o
    def apply(s):
        if not s.used and s.vis is not False: [setattr(o, 'hide_render', True) for o in s.o]
        s.vis = s.used
    def set(s, fn):
        s.used = True
        for i, o in enumerate(s.o):
            r_ = fn(i); h = r_ is None or r_[1] <= .01
            if o.hide_render != h: o.hide_render = h
            if not h: p, z, a = r_; o.matrix_world = UP @ Matrix.Translation(p) @ R(a, a * .7, a * .3) @ Matrix.Diagonal((z, z, z, 1))
class Lamp(Auto):
    def __init__(s, kind='AREA', shadow=True): Auto.__init__(s); rb.ROOT = SETS['cast']; s.o = light(kind, (1, 1, 1), 0, T(0, 0, 0), 1, shadow)
    def objs(s): return [s.o]
    def at(s, p, q, col, power, size=2.0):
        s.used = True; s.o.matrix_world = UP @ (aim(p, q) if q is not None else T(*p)); d = s.o.data; d.color = lin(col); d.energy = max(0, power)
        if d.type == 'AREA': d.size = size
        else: d.shadow_soft_size = size
DREAMS = ((1, .35, .7), (.27, .67, 1), (.35, 1, .63), (1, .82, .27), (.7, .43, 1), (1, .55, .25))
KEYL, RIML, FILL = Lamp(), Lamp(), Lamp(shadow=False); PT = [Lamp('POINT') for _ in range(3)]
def lit(p, k=(1, .88, .74), kp=120, r_=(.3, .7, 1), rp=200, side=1, dist=5.0, front=None):
    """Head nod in do(): positive looks down. Three-point light on a person at p; front = direction (yaw) they face."""
    p = V(p); a = (front or 0); f = V((-math.sin(a), 0, -math.cos(a))); s_ = V((math.cos(a), 0, -math.sin(a))) * side
    KEYL.at(p + f * dist * .8 + s_ * dist * .6 + V((0, dist * .7, 0)), p, k, kp * dist * dist / 25, 3); RIML.at(p - f * dist * .9 - s_ * dist * .5 + V((0, dist * .9, 0)), p, r_, rp * dist * dist / 25, 3)

def kael_dress(s):
    hc, dk = (.11, .086, .094), (.29, .3, .325)
    for x, y, z, w, h, d, rz in ((-.42, .06, -.62, .42, .5, .26, .25), (-.08, .12, -.66, .4, .42, .26, -.18), (.3, .08, -.64, .42, .52, .26, .2), (.6, .0, -.36, .26, .62, .4, .1), (-.6, -.02, -.3, .26, .66, .4, -.12), (.62, -.05, .15, .24, .75, .5, 0), (-.62, -.05, .15, .24, .75, .5, 0), (-.3, .34, .1, .6, .4, .7, .22), (.25, .36, -.12, .62, .42, .6, -.2), (.05, .4, .35, .7, .36, .5, .1), (.45, .3, .4, .4, .4, .5, -.35)): s.add('Hair', (w, h, d), (x, y, z), 'hair', hc, (0, 0, rz), .07)
    s.add('Torso', (1.5, .75, .5), (0, .72, .62), 'cloth', dk, (.35, 0, 0), .16); s.add('Torso', (1.35, .58, .12), (0, -.55, -.52), 'cloth', dk, bevel=.05)
    s.add('Torso', (.5, .42, .05), (.62, -.12, -.515), 'cloth', (.36, .42, .55), (0, 0, .15), .02); s.add('ArmL', (.5, .5, .05), (0, -.1, -.515), 'cloth', (.5, .4, .3), (0, 0, -.2), .02); s.add('Torso', (2.05, .2, 1.05), (0, -.92, 0), 'cloth', dk, bevel=.05)
    for n in ('ArmL', 'ArmR'): s.add(n, (1.07, .18, 1.07), (0, -.42, 0), 'cloth', dk, bevel=.05)
    s.add('LegR', (.55, .5, .05), (0, .2, -.515), 'cloth', (.5, .42, .3), (0, 0, .12), .02); s.part['ShoeR'].color = (*lin((.157, .353, .784)), 1); s.part['ShoeL'].color = (*lin((.84, .118, .149)), 1)
    for n in ('ShoeL', 'ShoeR'): s.add(n, (1.08, .14, 1.1), (0, -.17, -.02), 'plastic', (.95, .95, .95), bevel=.04)
    s.wrap = s.add('Torso', (1.55, .44, 1.5), (0, 1.03, 0), 'knit', (.84, .118, .149), bevel=.12); s.tail = Rope(10, .4, .1); s.wind = V((.15, -.25, .5)); s.scarf = True
    def tail(t):
        s.wrap.hide_render = not s.scarf
        if not s.scarf: return
        p = s.M @ V((-.45, 1.0, .72)); a = s.M.to_quaternion(); w = a @ s.wind.normalized() if not getattr(s, 'windw', None) else s.windw.normalized(); L_ = .36 * s.scale / .8; P = [p]
        for k in range(10): v = (w + V((math.sin(t * 5 - k * .7) * .18, math.sin(t * 6.3 - k * .8) * .22 - (.05 * k if not getattr(s, 'windw', None) else 0), math.cos(t * 4 - k * .5) * .12))).normalized(); p = p + v * L_; P.append(p)
        s.tail.set(P)
    s.extra.append(tail)
KAEL = Actor('kael', 'KAEL', .8, (.855, .643, .455), (.47, .478, .518), (.36, .26, .18), (.11, .086, .094), None, (.84, .118, .149), 'cloth', kael_dress); K_ = KAEL
def lyra_dress(s):
    hc, yel, dk = (.93, .45, .12), (1, .8, .14), (.86, .62, .06)
    for q in (-1, 1):
        s.add('Hair', (.62, .62, .62), (q * .62, .34, .1), 'hair', hc, (0, 0, q * .2), .12); s.add('Hair', (.3, .14, .68), (q * .62, .04, .1), 'plastic', (.1, .72, .7), (0, 0, q * .2), .05); s.add('Hair', (.24, .8, .8), (q * .63, -.32, .2), 'hair', hc); s.add('Hair', (.5, .36, .22), (q * .4, -.1, -.62), 'hair', hc, (0, 0, q * .2), .07)
        g = s.add('Hair', (.5, .42, .2), (q * .3, -.08, -.76), 'metal', (.55, .42, .25), bevel=.08); box((.36, .29, .1), 'glass', (.25, .75, .85), .05, T(0, 0, -.09), g); s.add('Hair', (.1, .2, 1.45), (q * .7, -.06, -.04), 'plastic', (.25, .2, .18), bevel=.03)
        s.add('Leg' + 'LR'[q > 0], (1.06, .75, 1.06), (0, -.62, 0), 'plastic', (.08, .62, .62), bevel=.07); s.add('Torso', (.62, .42, .1), (q * .55, -.62, -.52), 'cloth', dk, bevel=.04)
    s.add('Hair', (1.05, .16, .1), (0, -.08, -.7), 'plastic', (.25, .2, .18), bevel=.03); s.add('Torso', (2.12, .55, 1.14), (0, -1.05, 0), 'cloth', yel, bevel=.07); s.add('Torso', (1.5, .7, .5), (0, .74, .6), 'cloth', dk, (.35, 0, 0), .16); s.add('Torso', (.12, .9, .08), (0, -.55, -.52), 'cloth', dk, bevel=.03)
    for n in ('ArmL', 'ArmR'): s.add(n, (1.07, .2, 1.07), (0, -.42, 0), 'cloth', dk, bevel=.05)
LYRA = Actor('lyra', 'LYRA', .8, (.62, .41, .27), (1, .8, .14), (.26, .3, .46), (.93, .45, .12), (.1, .95, .9), (.08, .62, .62), 'cloth', lyra_dress)
def wren_dress(young):
    def f(s):
        hc = (.26, .17, .13) if young else (.93, .93, .95); s.add('Hair', (.75, .6, .7), (0, .42, .25), 'hair', hc, bevel=.16); s.add('Hair', (.6, .34, .2), (-.34, -.1, -.62), 'hair', hc, (0, 0, -.22), .07); s.add('Hair', (.6, .34, .2), (.34, -.1, -.62), 'hair', hc, (0, 0, .22), .07)
        for q in (-1, 1): s.add('Hair', (.24, .7, .8), (q * .63, -.3, .2), 'hair', hc)
        if young: [s.add('Torso', (.92, 2.6, 1.08), (q * .56, -.35, 0), 'cloth', (.95, .96, .98), bevel=.06) for q in (-1, 1)]; s.add('Torso', (.4, .3, .08), (.55, .1, -.58), 'plastic', (.2, .5, .9), bevel=.03)
        else: s.add('Torso', (1.5, 1.9, .12), (0, -.45, -.52), 'cloth', (.2, .55, .3), bevel=.05); s.add('Torso', (2.06, .2, 1.08), (0, -.5, 0), 'cloth', (.16, .45, .24), bevel=.04); s.add('Torso', (2.04, .5, 1.04), (0, .85, 0), 'cloth', (.85, .78, .68), bevel=.07)
        s.part['Dream'].matrix_basis = T(0, .3, -.6)
    return f
WREN = Actor('wren', 'WREN', .95, (.95, .79, .68), (.78, .7, .6), (.36, .3, .32), (.93, .93, .95), (.35, .9, .5), (.3, .2, .18), 'cloth', wren_dress(False))
WRENY = Actor('wreny', 'WRENY', .98, (.95, .79, .68), (.55, .7, .75), (.25, .26, .32), (.26, .17, .13), (.35, .9, .5), (.2, .16, .16), 'cloth', wren_dress(True))
def brock_dress(s):
    hc, dk = (.96, .8, .36), (.3, .14, .46); s.add('Hair', (1.38, .55, 1.38), (0, .3, 0), 'hair', hc, bevel=.05); [s.add('Hair', (.2, .5, .9), (q * .64, -.25, .1), 'hair', hc) for q in (-1, 1)]
    s.add('Torso', (2.06, .24, 1.06), (0, -.9, 0), 'cloth', dk, bevel=.04); [s.add(n, (1.05, 1.1, 1.05), (0, .42, 0), 'cloth', (.93, .92, .95), bevel=.08) for n in ('ArmL', 'ArmR')]; s.add('Torso', (.5, .5, .07), (.66, .5, -.5), 'plastic', (1, .85, .3), bevel=.04)
    d = s.part['Dream']; d.matrix_basis = T(0, .1, -.5) @ Matrix.Diagonal((1.75, 1.75, 1.3, 1)); s.part['Torso'].matrix_basis = Matrix.Diagonal((1.12, 1, 1.05, 1)); s.j['ArmL'] = (s.j['ArmL'][0], V((-1.62, .5, 0))); s.j['ArmR'] = (s.j['ArmR'][0], V((1.62, .5, 0)))
BROCK = Actor('brock', 'BROCK', .88, (.97, .8, .66), (.46, .2, .68), (.24, .28, .42), (.96, .8, .36), (.72, .3, 1), (.92, .92, .95), 'cloth', brock_dress)
YBROCK = Actor('brock', 'YBROCK', .55, (.97, .8, .66), (.62, .4, .8), (.3, .34, .5), (.96, .8, .36), (.72, .3, 1), dress=brock_dress)
def girl_dress(s):
    hc = (.36, .2, .12)
    for q in (-1, 1): s.add('Hair', (.5, .5, .5), (q * .9, 0, .1), 'hair', hc, bevel=.12); s.add('Hair', (.42, .8, .42), (q * 1.02, -.6, .1), 'hair', hc, (0, 0, q * .15), .12); s.add('Hair', (.2, .3, .56), (q * .72, 0, .1), 'plastic', (1, .85, .3), bevel=.05); s.add('Hair', (.62, .34, .2), (q * .33, -.1, -.62), 'hair', hc, (0, 0, q * .22), .07); s.add('Hair', (.2, .9, .9), (q * .62, -.35, .2), 'hair', hc)
GIRL = Actor('girl', 'GIRL', .7, (.78, .53, .34), (.98, .62, .74), (.98, .62, .74), (.36, .2, .12), (1, .3, .68), (.78, .53, .34), 'cloth', girl_dress)
def father_dress(s):
    hc = (.24, .14, .1); [s.add('Hair', (.22, .8, .9), (q * .62, -.3, .15), 'hair', hc) for q in (-1, 1)]; [s.add('Torso', (.7, .3, .12), (q * .42, .86, -.5), 'cloth', (.92, .92, .95), (0, 0, q * .3), .05) for q in (-1, 1)]; s.add('Hair', (1.2, .4, .5), (.05, .18, -.45), 'hair', hc, (0, 0, .12), .12); s.add('Hair', (.9, .35, .6), (-.1, .36, .1), 'hair', hc, (0, 0, -.1), .12); s.add('Torso', (2.04, .2, 1.04), (0, -.9, 0), 'plastic', (.3, .2, .14), bevel=.04)
FATHER = Actor('father', 'FATHER', 1, (.78, .53, .34), (.3, .52, .78), (.3, .28, .34), (.24, .14, .1), (1, .62, .2), (.4, .26, .18), 'cloth', father_dress)
SK = ((.945, .76, .57), (.776, .525, .337), (.47, .306, .2), (1, .86, .675)); SH_ = ((.235, .47, .86), (.94, .59, .16), (.27, .7, .43), (.59, .35, .82), (.92, .92, .94), (.16, .67, .7)); HC = ((.157, .11, .094), (.43, .26, .133), (.9, .745, .35), (.35, .35, .39))
def extra_dress(k):
    def f(s):
        r_ = random.Random(k); hc, sc = s.col['hair'], s.col['shirt']; lt, dk = tuple(min(1, x * 1.25 + .06) for x in sc), tuple(x * .62 for x in sc); a = r_.random()
        s.add('Hair', (.9, .3, .3), (r_.choice((-.2, .2)), 0, -.62), 'hair', hc, (0, 0, .15))
        if a < .4: [s.add('Hair', (.24, 1.1, .9), (q * .64, -.5, .15), 'hair', hc) for q in (-1, 1)]
        elif a < .6: s.add('Hair', (.6, .6, .6), (0, .42, .3), 'hair', hc, bevel=.14)
        elif a > .82: s.add('Hair', (1.42, .35, 1.42), (0, .05, 0), 'plastic', lt); s.add('Hair', (1.2, .1, .6), (0, -.08, -.9), 'plastic', lt)
        if r_.random() < .5: s.add('Torso', (2.03, .3, 1.03), (0, -.35, 0), 'plastic', lt, bevel=.04)
        else: s.add('Torso', (.5, 1.98, .06), (0, 0, -.5), 'plastic', lt, bevel=.03)
        s.add('Torso', (2.04, .22, 1.04), (0, -.9, 0), 'plastic', (.12, .1, .1), bevel=.04)
    return f
EX = []
def extras(n):
    while len(EX) < n: k = len(EX); EX.append(Actor('extra', 'CHILD' if k == 0 else None, 1, SK[k % 4], SH_[(k * 5 + k // 6) % 6], ((.157, .173, .275), (.27, .235, .196), (.196, .196, .22))[k % 3], HC[(k * 3 + k // 4) % 4], DREAMS[k % 5], dress=extra_dress(k)))
    return EX[:n]
SCARF, STAR = Rope(16), None
def star_(p, s=1.0, spin=0.0, k=1.0, unfold=0.0):
    """The crooked gold star folded from a sweet wrapper."""
    global STAR
    if STAR is None:
        rb.ROOT = SETS['cast']; STAR = Auto(); bm = bmesh.new(); n = 10; v = []
        for z in (.13, -.13): v.append(bm.verts.new((0, 0, z)))
        ring = [bm.verts.new((math.sin(i * PI / 5 + .06) * (1.0 + .1 * (i == 2) if i % 2 == 0 else .46), math.cos(i * PI / 5 + .06) * (1 if i % 2 == 0 else .46), .03 * (-1) ** i)) for i in range(n)]
        for i in range(n): a, b = ring[i], ring[(i + 1) % n]; bm.faces.new((v[0], b, a)); bm.faces.new((v[1], a, b))
        me = bpy.data.meshes.new('star'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); m, nt, pr = nodes('gold'); pr.inputs['Base Color'].default_value = (1, .55, .06, 1); pr.inputs['Metallic'].default_value = .75; pr.inputs['Roughness'].default_value = .28; pr.inputs['Emission Color'].default_value = (1, .5, .05, 1); STAR.em = pr.inputs['Emission Strength']; me.materials.append(m); STAR.o = link(bpy.data.objects.new('star', me)); STAR.objs = lambda: [STAR.o]
    STAR.used = True; STAR.em.default_value = .5 * k; STAR.o.matrix_world = UP @ Matrix.Translation(V(p)) @ R(0, spin, 0) @ Matrix.Diagonal((s, s, s, 1))

# ------------------------------------------------ the Hollow: 60 tall at size 1, faces +Z at yaw 0
class Hollow(Auto):
    B = dict(head=((0, 50, 0), (10, 8.5, 7), 190), torso=((0, 32, 0), (14, 12, 8), 300), hips=((0, 17, 0), (10, 5, 7), 90))
    def __init__(s):
        Auto.__init__(s); rb.ROOT = SETS['cast']; r_ = random.Random(3); s.c = []; s.core = {}
        def cube(part, off, q, u=0): g = r_.uniform(.035, .1); o = box((q, q, q), 'hcube', (g, g, g * 1.35), q * .07); o.color = (*o.color[:3], 0); s.c.append([o, part, V(off), u, r_.uniform(0, 6.28), r_.uniform(.5, 1.6), o.color[:3], lin(r_.choice(DREAMS)), r_.random(), q])
        for n, (c, h, k) in s.B.items():
            for _ in range(k): ax = r_.randrange(3); v = [r_.uniform(-1, 1) for _ in range(3)]; v[ax] = r_.choice((-1, 1)) * r_.uniform(.85, 1.04); (n == 'head' and v[2] > .7 and abs(v[1] - .05) < .42 and .14 < abs(v[0]) < .84) or cube(n, [c[i] * 0 + v[i] * h[i] for i in range(3)], r_.uniform(1.5, 3.4))
            s.core[n] = box(tuple(x * 1.72 for x in h), 'hcube', (.02, .02, .03), .5)
        for x in range(-8, 9, 3): cube('head', (x, 9 + r_.uniform(0, 2.5), 0), 2.6)
        for side in 'LR':
            for _ in range(105): u = r_.random(); a = r_.uniform(0, 6.28); w = 3 - .5 * u; cube('arm' + side, (math.cos(a) * w, math.sin(a) * w, 0), r_.uniform(1.3, 2.7), u)
            for f_ in range(4):
                for j in range(4): cube('hand' + side, ((f_ - 1.5) * 2.0, -2.6 - j * 1.35, .8 - .25 * j * j * .5), 1.7 - .14 * j)
            for j in range(3): cube('hand' + side, (4.2 if side == 'L' else -4.2, -.6 - j * 1.1, 1), 1.5)
            for _ in range(30): cube('hand' + side, (r_.uniform(-4, 4), r_.uniform(-2.4, 2.6), r_.uniform(-1.3, 1.3)), r_.uniform(1.5, 2.5))
            for _ in range(70): u = r_.random(); a = r_.uniform(0, 6.28); w = 3.4 + 1.6 * (u > .88); cube('leg' + side, (math.cos(a) * w, 0, math.sin(a) * w + 1.6 * (u > .88)), r_.uniform(1.6, 3), u)
            for n in ('ua', 'fa', 'lg'): s.core[n + side] = box((1, 1, 1), 'hcube', (.02, .02, .03), .05)
        for k, o in s.core.items(): o.color = (*o.color[:3], 0)
        s.eye = [box((5.6, 1, .8), 'eye', (1, .6, 0), .1) for _ in 'LR']
    def objs(s): return [c[0] for c in s.c] + list(s.core.values()) + s.eye
    def do(s, at, yaw=0.0, k=1.0, t=None, hL=None, hR=None, eye=1.0, nod=0.0, turn=0.0, tilt=0.0, lean=0.0, reveal=0.0, near=None, jit=1.0, burst=0.0, fall=0.0, noarm='', bend=1.0, skip=(), sink=0.0, eyecol=(1, .54, 0)):
        """hL/hR: world points for the hands. reveal 0..1 turns cubes to colour; near=(point, radius) does it around a point. burst 0..1 blows the giant apart."""
        t = NOW['t'] if t is None else t; s.used = True; M = T(*at) @ R(0, yaw, 0) @ Matrix.Diagonal((k, k, k, 1)) @ R(lean); I = M.inverted(); s.M = M; HD = T(0, 42, 0) @ R(nod, turn, tilt) @ T(0, 8, 0); F = dict(head=HD, torso=T(0, 32, 0), hips=T(0, 17, 0)); sd = dict(L=-1, R=1); A = {}
        for q in 'LR':
            a = V((sd[q] * 17, 41, 0)); tgt = hL if q == 'L' else hR; b = I @ V(tgt) if tgt is not None else V((sd[q] * (20 + math.sin(t * .9) * .6), 4, 5 + 2 * math.sin(t * .8 + sd[q]))); m = (a + b) / 2 + V((sd[q] * 6, 1, 3)) * bend; A[q] = (a, m, b)
        def bez(A_, u): a, m, b = A_; return a * (1 - u) ** 2 + m * 2 * u * (1 - u) + b * u * u
        def frame(A_, u): d = (bez(A_, min(1, u + .03)) - bez(A_, max(0, u - .03))).normalized(); x = d.cross(V((0, 0, 1))); x = x.normalized() if x.length > .1 else V((1, 0, 0)); return x, d.cross(x), d
        for q in 'LR': x, y, d = frame(A[q], 1); F['hand' + q] = Matrix.Translation(A[q][2]) @ Matrix((-x if False else x, -d, x.cross(-d))).transposed().to_4x4()
        P = I @ V(near[0]) if near else None
        for o, part, off, u, ph, sp_, dark, col, rn, q in s.c:
            if part[:3] == 'arm': x, y, d = frame(A[part[-1]], u); p = bez(A[part[-1]], u) + x * off.x + y * off.y
            elif part[:3] == 'leg': g = sd[part[-1]]; p = V((g * (6 + u), 15 * (1 - u) + .8, 2 * u)) + off
            else: p = F[part] @ off
            hid = part in skip or (part[-1] in noarm and part[:3] in ('arm', 'han'))
            j = .28 * jit * q / 2; p = p + V((math.sin(t * sp_ * 2 + ph) * j, math.sin(t * sp_ * 2.6 + ph * 2) * j, math.cos(t * sp_ * 2.2 + ph) * j)); sz = 1.0
            if burst: dr = (p - V((0, 30, 0))); p = p + dr * burst * (1.5 + 2.5 * rn) + V((0, 30 * burst * (1 - burst * .6), 0)); sz = 1 - .5 * burst
            c = reveal > rn if not near else (p - P).length < near[1] * (.7 + .5 * rn); o.color = (*col, .55 + .4 * math.sin(t * 3 + ph)) if c else (*dark, 0); 
            if o.hide_render != hid: o.hide_render = hid
            if not hid: o.matrix_world = UP @ M @ Matrix.Translation(p) @ R(ph + t * sp_ * .5 * jit, ph * 2 + math.sin(t * sp_) * .3) @ Matrix.Diagonal((sz, sz, sz, 1))
        for n, o in s.core.items():
            if n in F: o.matrix_world = UP @ M @ F[n]; o.hide_render = burst > .03 or n in skip
            else:
                q = n[-1]; a, b = (V((sd[q] * 6, 16, 0)), V((sd[q] * 7, .5, 2))) if n[:2] == 'lg' else (bez(A[q], 0), bez(A[q], .5)) if n[:2] == 'ua' else (bez(A[q], .5), bez(A[q], 1)); d = b - a; o.hide_render = burst > .03 or (q in noarm and n[:2] != 'lg') or n in skip; o.matrix_world = UP @ M @ Matrix.Translation((a + b) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Diagonal((3.9, 3.9, d.length, 1))
        for o, g in zip(s.eye, (-1, 1)): e = max(.03, eye); o.hide_render = burst > .1 or eye <= .01 or 'head' in skip; o.color = (*lin(eyecol), 1); o.matrix_world = UP @ M @ HD @ T(g * 4.8, .3, 8.7) @ Matrix.Diagonal((1, 4.6 * e, 1, 1))
        s.HD, s.A = M @ HD, {q: [M @ p for p in A[q]] for q in 'LR'}
    def vis_fix(s): pass
    def apply(s):
        if not s.used and s.vis is not False: [setattr(o, 'hide_render', True) for o in s.objs()]
        s.vis = s.used
_H = None
def hollow():
    global _H
    if _H is None: _H = Hollow()
    return _H

# ------------------------------------------------ camera helpers and the runner
def shk(t, a, f=1.0): return V((math.sin(t * 71 * f) + math.sin(t * 43 * f), math.cos(t * 83 * f) + math.sin(t * 37 * f), 0)) * a * .5
def hit(t, at, a=1.0, d=5.0): return a * math.exp(-(t - at) * d) if t >= at else 0.0
SHOT, NEED = {}, {}
def shot(i, *sets):
    def w_(fn): SHOT[i] = fn; NEED[i] = sets; return fn
    return w_
BUILD, DONE = {}, set()
def build(name):
    def w_(fn): BUILD[name] = fn; return fn
    return w_
def show_shot(i, f):
    """Draws frame f of shot i."""
    for n in NEED[i]:
        if n not in DONE: use(n); BUILD[n](); DONE.add(n)
    only('cast', *NEED[i]); t = f / 30; NOW.update(id=i, t=t, d=TL[i]['n'] / 30)
    for a in AUTO: a.used = False
    KAEL.scarf = True; KAEL.windw = None; SC.view_settings.exposure = .55; ev.volumetric_end = 200; SHOT[i](t, t / NOW['d'])
    for a in AUTO: a.apply()
def film(ids, pick=None):
    t0 = time.time(); n = 0
    for i in ids:
        d = os.path.join(OUT, i); os.makedirs(d, exist_ok=True)
        for f in (pick(TL[i]['n']) if pick else range(TL[i]['n'])):
            path = os.path.join(d, f'{f:04d}.png')
            if os.path.exists(path): continue
            if '--dry' in argv:
                try: show_shot(i, f)
                except Exception as e_: import traceback; print('FAIL', i, f, traceback.format_exc().strip().splitlines()[-3:], flush=True); break
                continue
            show_shot(i, f); SC.render.filepath = path; bpy.ops.render.render(write_still=True); n += 1; print(f'FRAME {i} {f} avg {(time.time() - t0) / n:.1f}s', flush=True)
        print('SHOT DONE', i, flush=True)
    print('ALL DONE', n, flush=True)

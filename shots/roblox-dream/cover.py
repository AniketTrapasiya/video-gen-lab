"""Cover art from the end of Scene 1 (Kael in front of the giant), brighter and closer: blender -b --factory-startup -P cover.py -- --out cover     env: BWIDE BW BSAMPLES"""
import os, sys
H0 = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(H0, 'film_scene01.py')).read().split('todo = set(FR)')[0]
exec(compile(src, os.path.join(H0, 'film_scene01.py'), 'exec'))
F = 419
for f in range(F + 1):
    for k, v in FRAMES[f]['p'].items(): state[int(k)] = [v, True]
show(F)
def cam_(p, q, fov):
    p, q = Vector(p), Vector(q); z = (p - q).normalized(); x = Vector((0, 1, 0)).cross(z).normalized(); cam.matrix_world = UP @ Matrix.Translation(p) @ Matrix((x, z.cross(x), z)).transposed().to_4x4(); cd.angle_y = math.radians(fov); cd.dof.focus_distance = 9; cd.dof.aperture_fstop = 9
for o, z, c in late: o.color = (*lin(c), 1)                     # the street keeps some light on the cover
for o, z, pw in lampL: o.data.energy = pw * .12; o.hide_render = False
RIM.data.energy = 620; RIM2.data.energy = 560; RIM.matrix_world = UP @ aim((-6, 7, 5), (0, 3.2, 0)); RIM2.matrix_world = UP @ aim((6, 6, 5), (0, 3.2, 0))
light('AREA', (1, .62, .25), 900, aim((0, 13, -11), (0, 3.4, 0)), 5.0)                          # the eyes' light on his hair and shoulders
light('AREA', (.75, .8, 1), 110, aim((1.5, 5, 9), (0, 3, 0)), 4.0)
GOLD.data.energy = 42000; BACK.data.energy = 330000; SC.view_settings.exposure = .5
for n, (p, q, fov) in (dict(wide=((-.6, 1.4, 10.5), (-4.2, 5.9, 0), 52)) if WIDE else dict(tall=((.4, 1.3, 10.4), (0, 6.1, 0), 62))).items():
    cam_(p, q, fov); r.filepath = os.path.join(OUT, n + '.png'); bpy.ops.render.render(write_still=True)

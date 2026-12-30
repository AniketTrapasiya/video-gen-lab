"""BVH motion capture -> 2D joint tracks (side view), for 2D figures in our films.

Idea borrowed from OpenMontage's ink-theater (re-implemented, not copied): real human motion
from the free CMU mocap set, flattened to 2D, then played back as *named moves*.
The film script only picks moves ("walk", "run", "sword"); it never hand-tunes joints.

    python3 tools/motion2d/bvh2d.py            # builds tools/motion2d/moves/*.json from moves.py
    python3 tools/motion2d/bvh2d.py --sheet    # also draws a pose sheet per move to check by eye

Output per move (30 fps): {"fps":30, "frames":[{joint:[x,y,depth], ...}], "travel":[x per frame]}
Units: 1.0 = the figure's standing height (feet to top of head). x grows in the facing direction,
y grows UP, depth > 0 = nearer the camera. Root travel is kept separately so a script can
either let the figure travel across the frame or hold it in place.
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CMU = os.path.join(ROOT, 'shots', 'mocap', 'cmu')
OUT = os.path.join(HERE, 'moves')

# joints we keep (CMU names)
KEEP = ['Hips', 'LowerBack', 'Spine1', 'Neck', 'Head',
        'LeftUpLeg', 'LeftLeg', 'LeftFoot', 'LeftToeBase',
        'RightUpLeg', 'RightLeg', 'RightFoot', 'RightToeBase',
        'LeftArm', 'LeftForeArm', 'LeftHand',
        'RightArm', 'RightForeArm', 'RightHand']


def _rot(axis, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    if axis == 'X':
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == 'Y':
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def parse(path):
    """Returns (joints, frames, frame_time). joints: list of dict(name, parent, offset, channels)."""
    with open(path) as f:
        tokens = f.read().split()
    i = 0
    joints, stack = [], []
    while tokens[i] != 'MOTION':
        t = tokens[i]
        if t in ('ROOT', 'JOINT'):
            joints.append(dict(name=tokens[i + 1], parent=stack[-1] if stack else -1, offset=None, channels=[]))
            i += 2
        elif t == 'End':  # End Site
            joints.append(dict(name=None, parent=stack[-1], offset=None, channels=[]))
            i += 2
        elif t == '{':
            stack.append(len(joints) - 1)
            i += 1
        elif t == '}':
            stack.pop()
            i += 1
        elif t == 'OFFSET':
            joints[stack[-1]]['offset'] = np.array([float(x) for x in tokens[i + 1:i + 4]])
            i += 4
        elif t == 'CHANNELS':
            n = int(tokens[i + 1])
            joints[stack[-1]]['channels'] = tokens[i + 2:i + 2 + n]
            i += 2 + n
        else:
            i += 1
    nframes = int(tokens[i + 2])
    ftime = float(tokens[i + 5])
    vals = np.array(tokens[i + 6:], dtype=float)
    width = sum(len(j['channels']) for j in joints)
    frames = vals[:nframes * width].reshape(nframes, width)
    return joints, frames, ftime


def forward(joints, row):
    """World positions of every joint for one frame row."""
    pos = [None] * len(joints)
    rot = [None] * len(joints)
    c = 0
    for k, j in enumerate(joints):
        local_t = j['offset'].copy()
        R = np.eye(3)
        for ch in j['channels']:
            v = row[c]
            c += 1
            if ch.endswith('position'):
                local_t[{'X': 0, 'Y': 1, 'Z': 2}[ch[0]]] = v
            else:
                R = R @ _rot(ch[0], v)
        if j['parent'] < 0:
            pos[k], rot[k] = local_t, R
        else:
            p = j['parent']
            pos[k] = pos[p] + rot[p] @ local_t
            rot[k] = rot[p] @ R
    return pos


def extract(take, start, end, fps=30, facing=None):
    joints, frames, ftime = parse(os.path.join(CMU, take + '.bvh'))
    names = {j['name']: k for k, j in enumerate(joints) if j['name']}
    n0 = max(0, int(round(start / ftime)))
    n1 = min(len(frames) - 1, int(round(end / ftime)))
    step = (1.0 / fps) / ftime
    idx = [int(round(n0 + q * step)) for q in range(int((n1 - n0) / step) + 1)]
    world = []
    for n in idx:
        p = forward(joints, frames[n])
        world.append(np.array([p[names[jn]] for jn in KEEP]))
    world = np.array(world)  # (T, J, 3), y is up in CMU bvh
    hips = world[:, 0, :]
    # facing / travel axis on the ground plane
    move = hips[-1, [0, 2]] - hips[0, [0, 2]]
    if facing is None:
        if np.linalg.norm(move) > 3.0:  # clearly travelling: side view along the travel direction
            axis = move / np.linalg.norm(move)
        else:  # in place: face perpendicular to the hip line, averaged
            lr = world[:, KEEP.index('RightUpLeg'), :] - world[:, KEEP.index('LeftUpLeg'), :]
            lr = lr[:, [0, 2]].mean(axis=0)
            axis = np.array([lr[1], -lr[0]]) / (np.linalg.norm(lr) + 1e-9)
            # make sure it points where the chest points (toes ahead of heels)
            toe = world[:, KEEP.index('RightToeBase'), :][:, [0, 2]].mean(0) - world[:, KEEP.index('RightFoot'), :][:, [0, 2]].mean(0)
            if np.dot(toe, axis) < 0:
                axis = -axis
    else:
        a = math.radians(facing)
        axis = np.array([math.cos(a), math.sin(a)])
    perp = np.array([-axis[1], axis[0]])
    g = world[:, :, [0, 2]]
    x = g @ axis
    d = g @ perp
    y = world[:, :, 1]
    # height unit: standing head top ~ head joint + a bit; measure on frame 0 from lowest foot
    floor = float(np.min(y[:, [KEEP.index('LeftToeBase'), KEEP.index('RightToeBase'),
                               KEEP.index('LeftFoot'), KEEP.index('RightFoot')]]))
    head = float(np.median(y[:, KEEP.index('Head')]))
    height = (head - floor) * 1.08
    travel = (x[:, 0] - x[0, 0]) / height
    out = []
    for t in range(len(idx)):
        fr = {}
        for k, jn in enumerate(KEEP):
            fr[jn] = [round(float((x[t, k] - x[t, 0]) / height), 4),
                      round(float((y[t, k] - floor) / height), 4),
                      round(float(d[t, k] / height), 4)]
        out.append(fr)
    return dict(fps=fps, take=take, start=start, end=end,
                frames=out, travel=[round(float(v), 4) for v in travel])


def loop_trim(mv, min_len=0.6):
    """Cut a looping move so its last frame flows into its first (best matching pose)."""
    fr = mv['frames']
    def vec(f):
        return np.array([f[j][:2] for j in KEEP]).ravel()
    v0 = vec(fr[0])
    best, bi = 1e9, len(fr) - 1
    for i in range(int(min_len * 30), len(fr)):
        e = np.abs(vec(fr[i]) - v0).mean()
        if e < best:
            best, bi = e, i
    mv['frames'] = fr[:bi]
    mv['travel'] = mv['travel'][:bi]
    mv['loop_error'] = round(float(best), 4)
    mv['cycle_travel'] = round(float(mv['travel'][-1] + (mv['travel'][-1] - mv['travel'][-2])), 4) if bi > 2 else 0
    return mv


def sheet(name, mv, path, n=8):
    from PIL import Image, ImageDraw
    fr = mv['frames']
    W, H = 200, 260
    im = Image.new('RGB', (W * n, H), (245, 240, 230))
    dr = ImageDraw.Draw(im)
    bones = [('Hips', 'LowerBack'), ('LowerBack', 'Spine1'), ('Spine1', 'Neck'), ('Neck', 'Head'),
             ('Hips', 'LeftUpLeg'), ('LeftUpLeg', 'LeftLeg'), ('LeftLeg', 'LeftFoot'), ('LeftFoot', 'LeftToeBase'),
             ('Hips', 'RightUpLeg'), ('RightUpLeg', 'RightLeg'), ('RightLeg', 'RightFoot'), ('RightFoot', 'RightToeBase'),
             ('Spine1', 'LeftArm'), ('LeftArm', 'LeftForeArm'), ('LeftForeArm', 'LeftHand'),
             ('Spine1', 'RightArm'), ('RightArm', 'RightForeArm'), ('RightForeArm', 'RightHand')]
    for q in range(n):
        fi = int(q * (len(fr) - 1) / (n - 1))
        f = fr[fi]
        ox, oy, s = q * W + W / 2, H - 20, 200
        for a, b in bones:
            col = (200, 60, 60) if 'Left' in a + b else (40, 40, 40)
            dr.line([ox + f[a][0] * s, oy - f[a][1] * s, ox + f[b][0] * s, oy - f[b][1] * s], fill=col, width=4)
        dr.text((q * W + 6, 4), f'{name} {mv["start"] + fi / 30:.2f}s', fill=(0, 0, 0))
    im.save(path)


def main():
    sys.path.insert(0, HERE)
    from moves import MOVES
    os.makedirs(OUT, exist_ok=True)
    want = [a for a in sys.argv[1:] if not a.startswith('--')]
    for name, spec in MOVES.items():
        if want and name not in want:
            continue
        mv = extract(spec['take'], spec['start'], spec['end'], facing=spec.get('facing'))
        if spec.get('loop'):
            mv = loop_trim(mv)
        mv['loop'] = spec.get('loop', False)
        mv['about'] = spec.get('about', '')
        with open(os.path.join(OUT, name + '.json'), 'w') as f:
            json.dump(mv, f, separators=(',', ':'))
        sp = mv['travel'][-1] / max(1e-6, len(mv['frames']) / 30)
        le = mv.get('loop_error', '')
        print(f'{name:12s} {spec["take"]:7s} {len(mv["frames"]):4d} frames  travel/s {sp:+.2f} {le}')
        if '--sheet' in sys.argv:
            os.makedirs(os.path.join(OUT, 'sheets'), exist_ok=True)
            sheet(name, mv, os.path.join(OUT, 'sheets', name + '.png'), n=int(spec.get('sheet', 8)))


if __name__ == '__main__':
    main()

"""Named moves: CMU take + time range (seconds). Check by eye with: python3 bvh2d.py --sheet
Ranges picked from pose sheets on 29 Dec 2026. Frame 0 of every CMU take is a T-pose: never start at 0."""
MOVES = {
    'walk':    dict(take='07_01', start=0.30, end=2.6, loop=True, about='normal walk'),
    'run':     dict(take='09_01', start=0.10, end=1.24, loop=True, about='run'),
    'sword':   dict(take='02_07', start=0.50, end=4.30, about='two overhead two-hand strikes'),
    'jump':    dict(take='13_11', start=0.40, end=3.40, about='crouch, forward jump, land'),
    'sitdown': dict(take='13_01', start=11.0, end=14.0, about='sit down on a seat'),
    'sitting': dict(take='13_01', start=14.0, end=17.0, about='sitting still'),
    'standup': dict(take='13_01', start=17.0, end=19.0, about='stand up from a seat'),
    'grief':   dict(take='22_03', start=0.60, end=6.70, about='sitting, face in hands'),
    'pickup':  dict(take='26_09', start=0.50, end=4.60, about='bend down, pick up, rise'),
    'stand':   dict(take='26_09', start=4.60, end=6.00, about='standing, small breathing'),
    'stumble': dict(take='22_12', start=0.30, end=2.47, about='pushed, stumbles back'),
    'kick':    dict(take='135_07', start=0.50, end=1.60, about='karate front kick'),
    'guard':   dict(take='135_10', start=0.50, end=3.00, about='fighting guard stance'),
}

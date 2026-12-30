"""Sound for The Boy Who Couldn't Die (read by ../roblox-short/sound.py). One narrator; music stays gentle under the voice."""
CAST = dict(N=1.0); HOOK = "WHY CAN'T I\\NDIE?"
WET = {1: (.6, .08), 2: (1.0, .1), 3: (1.0, .1), 4: (1.6, .15), 5: (1.6, .15), 6: (.8, .1)}; LOUD = {}
FX = '''
birds('1B', 5); birds('1G', 4); birds('6A', 5); birds('6B', 4)
bed('2A', '3D', stereo(120, 1400, .6, .4), .05); bed('4A', '4A', stereo(150, 900, .5, .3), .12)
seq('1A', [(.1, boom(2.0, 40), .5), (.6, ping(1568, 1.6, 3), .12)]); sparkle('1B', 0, 3.5, 14, .05); seq('1C', [(1.2, thud(.3), .5), (2.3, whoosh(1.0, 300, 3000), .35), (2.6, ping(1047, 1.6, 3), .18)])
seq('1E', [(0, whoosh(2.2, 2600, 200), .5), (2.4, thud(), .9), (2.4, boom(1.6, 40), .5)]); sparkle('1H', 0, 4.5, 16, .05)
seq('2A', [(1.6, ping(880, 1.4, 3), .2), (2.2, boom(2.0, 36), .6)]); sparkle('2B', 0, 3.5, 10, .04); seq('2D', [(.4, ping(1319, 1.6, 3), .16)])
seq('2E', [(.2, whoosh(2.6, 3000, 200), .35), (3.1, boom(2.2, 34), .8)]); steps('2G', 0, 2.0, 7, .25); seq('2G', [(2.1, whoosh(.3, 400, 5000), .4), (2.8, whoosh(.3, 400, 5000), .35), (3.5, whoosh(.3, 400, 5000), .35)])
seq('2H', [(.6, whoosh(3.0, 200, 1800), .3)]); seq('3B', [(.4, whoosh(2.6, 150, 1500), .35), (1.0, growl(2.0, 34), .3)]); seq('3C', [(.1, whoosh(.5, 300, 3000), .5), (1.6, boom(1.6, 40), .8), (1.6, cubes(1.2, 60, 90, 450), .4)])
steps('3E', 1.3, 5.0, 7, .22); steps('4A', 0, 4.4, 2.4, .2); seq('4B', [(1.8, boom(2.6, 34), .9), (1.8, ping(523, 2.4, 2), .25)]); sparkle('4B', 1.9, 4.0, 24, .06); sparkle('4C', 0, 4.4, 22, .05)
seq('4E', [(.5 + .8 * k, whoosh(.7, 2000, 200), .2) for k in range(3)] + [(3.3, ping(1047, 1.8, 2), .2)]); seq('4F', [(.2, whoosh(2.0, 150, 4000), .5), (2.1, boom(2.0, 44), .8), (2.1, ping(1047, 2.4, 1.6), .22)])
seq('4H', [(.3, growl(3.0, 30), .28), (1.8, thud(.4), .5)]); sparkle('5A', 0, 3.8, 12, .04); sparkle('5B', .5, 4.8, 22, .05); seq('5D', [(1.8, whoosh(1.6, 200, 5000), .45)]); sparkle('5E', 0, 4.8, 40, .06)
seq('5F', [(.2, whoosh(2.4, 150, 6000), .6), (.5, boom(2.6, 44), 1.0), (.5, ping(1047, 2.6, 1.6), .3)]); sparkle('5F', .5, 3.8, 36, .06)
steps('6B', 0, 2.0, 7, .25); seq('6C', [(.55, ping(1568, 2.0, 2.4), .3)]); sparkle('6C', .6, 4.0, 18, .05); seq('6E', [(.05, ping(1047, 2.4, 2), .2)])
'''
MUSIC = '''
wonder(0, End('1C'), .8, (C, G, Am, F), 2.0); tender(Z('1D'), End('1F'), .8, (Am, F, C, G)); tender(Z('1G'), End('1H'), .9, (F, C, Dm, Bb))
tension(Z('2A'), End('2D'), .6); hit(Z('2E', 3.1), Dm, 100); tension(Z('2E'), End('2H'), .8)
sad(Z('3A'), End('3D'), .8, (Dm, Am, F, C)); rise(Z('3E'), End('3E'), .8); wonder(Z('4A'), End('4A'), .7, (Am, F), 2.0); hit(Z('4B', 1.8), F, 100)
wonder(Z('4B', 2.0), End('4D'), .9, (F, G, Am, C), 2.2); sad(Z('4E'), End('4E'), .9, (Am, F, C, G), 2.4); hit(Z('4F', 2.1), C, 105); drone(Z('4F'), End('4H'), .7)
tender(Z('5A'), End('5D'), .9, (F, C, Dm, Bb)); rise(Z('5E'), End('5E'), 1.0); wonder(Z('5E'), End('5F'), 1.1, (F, G, Am, C), 1.4); hit(Z('5F', .5), C, 115)
wonder(Z('6A'), End('6C'), .9, (C, G, Am, F), 2.0); theme(Z('6D', .1), 'box', .6, 68, 12); theme(Z('6E', .1), 'cel', .5, 62)
'''

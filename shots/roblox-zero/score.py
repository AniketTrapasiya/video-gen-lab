CAST = dict(N=1.0, MILO=1.3, RIVAL=1.3, MASTER=.92, SPELL=.9); HOOK = 'HIS MAGIC\\NNUMBER: ZERO'
WET = {1: (1.4, .13), 2: (1.6, .15), 3: (1.4, .12), 7: (2.2, .2), 8: (2.2, .22)}; LOUD = {'4B': 1.25, '5B': 1.1}
FX = '''
wd = stereo(150, 700, .5, .13); rum = stereo(22, 110, .4, .5); storm = stereo(120, 1400, .6, .4)
bed('3A', '3A', rum, .2); bed('3B', '4B', rum, .32); bed('3B', '6A', storm, .06); bed('5A', '6A', rum, .22); bed('7A', '8B', hum(41, 62, 82, 123), .07); bed('9A', '9A', wd, .02); birds('9A', 8)
sparkle('1A', 0, 4.6, 20, .05); seq('1A', [(0, whoosh(.5, 500, 5000), .2), (2.9, alarm(150, .5), .22)]); seq('1B', [(.3, thud(), .4), (1.0, whoosh(.3), .3), (1.25, cubes(.4, 10, 90, 300), .5), (1.9, cubes(.7, 8, 300, 900), .1)])
seq('2A', [(k * .45, band(ns(.35), 900, 5000) * np.sin(np.pi * tt(.35) / .35), .14, .3 * (-1) ** k) for k in range(6)] + [(3.2, whoosh(.3), .25), (3.7, ping(2093, .3, 14), .12)])
seq('3A', [(.45, click(1800), .5), (.6, whoosh(1.4, 150, 3000), .5), (1.0, growl(3.6, 40), .35), (2.7, boom(2.2, 38), .9)]); seq('3B', [(0, growl(3.1, 34), .45), (.2, cubes(2.8, 60, 90, 500), .5)])
zap = lambda d=2.6: (np.sign(np.sin(2 * np.pi * 180 * tt(d) + 6 * np.sin(2 * np.pi * 31 * tt(d)))) * .25 + band(ns(d), 1500, 7000) * .5) * np.minimum(1, tt(d) * 12) * np.minimum(1, (d - tt(d)) * 5)
seq('4A', [(.5, zap(), .35), (.5, whoosh(.6), .6), (1.4, growl(2.6, 36), .5), (2.6, boom(2, 36), .9)]); seq('4B', [(1.7 + .15 * k, ping(520 - 50 * k, .7, 6), .16) for k in range(6)] + [(1.7, whoosh(1.2, 200, 3000), .4), (2.4, thud(.4), .8)])
seq('5A', [(0, growl(3.8, 31), .35), (2.65, boom(1.6, 32), .6)] + [(k * .75, hb(), .55) for k in range(5)] + [(3.55, whoosh(.5, 200, 2000), .3)]); seq('5B', [(2.9, ping(1319, 1.4, 3), .22), (2.95, ping(1976, 1.4, 3), .16)]); steps('6A', 0, 3.6, 2.6, .35); seq('6A', [(0, whoosh(3.5, 200, 4000), .5), (2.6, whoosh(1.0, 600, 8000), .4)])
steps('7A', 0, 2.4, 2.2, .3); seq('7A', [(k * 1.21 + .2, hb(), .8) for k in range(4)] + [(k * .5, click(1600), .22) for k in range(8)]); seq('7B', [(k * 1.21, hb(), .7) for k in range(5)] + [(k * .5, click(1600), .2) for k in range(10)] + [(0, whoosh(5, 300, 2400), .22)]); seq('8A', [(.2, ping(392, 3, 1.2), .2)] + [(k * 1.21 + .4, hb(), .5) for k in range(3)])
e8 = [e for e in TL if e['id'] == '8B'][0]['lines'][0]['end']; seq('8B', [(e8 + .1, band(ns(.5), 200, 2500) * np.sin(np.pi * tt(.5) / .5), .4), (e8 + .55, thud(.5), 1.2), (e8 + .55, boom(2.6, 48), 1.2), (e8 + .6, ping(523, 2.6, 1.6), .35), (e8 + .6, ping(784, 2.6, 1.6), .25)]); sparkle('8B', e8 + .5, D['8B'], 16, .07)
sparkle('9A', 0, 6, 20, .04); seq('9A', [(2.6 + k * .4, thud(.15), .15) for k in range(6)]); seq('9B', [(.05, ping(1047, 2.4, 2), .2)])
'''
MUSIC = '''
wonder(0, End('1A'), .8, (F, G, C)); tender(Z('1B'), End('1B'), .6, (Dm, Am)); tender(Z('2A'), End('2A'), .85, (F, C, Dm)); rise(Z('3A', .3), Z('3A', 2.6), .9); hit(Z('3A', 2.7), Dm); tension(Z('3A', 2.9), End('3B'), 1.1); chase(Z('4A'), End('4A'), (Dm, Bb), 158, 1.05, True); hit(Z('4B'), Gm); sad(Z('4B', .8), End('4B'), 1.0, (Dm, Am)); drone(Z('5A'), End('5A'), 1.2)
theme(Z('5B', .1), 'cel', .55, 70); rise(Z('5B', 1.6), End('5B'), .7); chase(Z('6A'), End('6A') - .3, (Am, F, C, G), 140, 1.0, True); drone(Z('7A'), End('7B'), 1.0); [n('piano', k, Z('7A', 1 + i * 1.6), 2.4, 52) for i, k in enumerate((57, 64, 60, 56, 53))]; sad(Z('8A'), End('8A'), .9, (F, C), 3.0); rise(Z('8B', .2), Z('8B', 3.4), 1.0); hit(Z('8B', 3.6), C, 115)
wonder(Z('9A'), End('9A'), 1.25, (C, G, Am, F), 1.9); theme(Z('9B', .2), 'cel', .7, 60)
'''

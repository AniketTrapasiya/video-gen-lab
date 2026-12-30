CAST = dict(N=1.0, ALEX=1.12, MIA=1.08, JACK=1.08, ETHAN=1.0, ENGINE=.92); HOOK = 'HE NEVER\\NLOGGED OUT'
WET = {1: (1.0, .1), 2: (.6, .08), 3: (1.0, .1), 4: (1.8, .18), 5: (1.6, .15), 6: (1.6, .15), 7: (1.6, .14), 8: (2.2, .2), 10: (.8, .1)}; LOUD = {'7C': 1.15, '7D': 1.15, '8B': 1.1}
FX = '''
zap_ = lambda d=1.0: (np.sign(np.sin(2 * np.pi * 180 * tt(d) + 6 * np.sin(2 * np.pi * 31 * tt(d)))) * .25 + band(ns(d), 1500, 7000) * .5) * np.minimum(1, tt(d) * 12) * np.minimum(1, (d - tt(d)) * 5)
rum = stereo(22, 110, .4, .5); storm = stereo(120, 1400, .6, .4); night = stereo(80, 320, .2, .1); srv = hum(55, 82.5, 110, 165)
bed('1B', '1G', night, .05); bed('3A', '3F', rum, .3); bed('3A', '3F', storm, .08); bed('4A', '4D', srv, .06); bed('6B', '6B', rum, .25); bed('6C', '7F', rum, .34); bed('8A', '8G', srv, .09); bed('9A', '9C', stereo(150, 700, .5, .13), .02); birds('9A', 6); birds('5A', 6); birds('5B', 4)
def cut(ids, v=.3): [seq(i, [(0, whoosh(.3, 400, 5000), v)]) for i in ids.split()]
cut('1B 1C 1D 1F 3B 3C 3D 3E 4A 6B 7A 7B 8A 9A 10A', .3); cut('5A 5E', .45)
seq('1A', [(0, boom(2.0, 40), .6), (.7, ping(1568, 1.6, 3), .14)]); steps('1C', 0, 2.5, 6, .2); steps('1D', 0, 2.0, 6.5, .28); seq('1E', [(0, whoosh(1.2, 200, 3000), .6), (1.3, thud(), 1.0)]); seq('1F', [(.4, ping(880, .8, 6), .2), (.55, ping(1175, .8, 6), .2)]); seq('1G', [(0, zap_(.5), .2), (.2, boom(2.2, 34), .7)])
seq('2B', [(1.5, alarm(150, .45), .2), (1.5, boom(1.6, 40), .5)]); seq('2D', [(.3, zap_(1.2), .25), (.4, cubes(1.4, 50, 200, 900), .35), (.3, boom(2, 36), .8)]); seq('2E', [(k * .3 + .1, click(1800), .4) for k in range(7)] + [(0, whoosh(2.0, 3000, 200), .25)])
seq('3A', [(0, boom(2.4, 34), 1.0), (.2, cubes(2.2, 120, 80, 600), .6), (1.0, boom(2, 40), .7)]); steps('3B', 0, 2.0, 7, .32); seq('3B', [(0, cubes(2.0, 90, 90, 500), .5)]); steps('3C', 0, 2.2, 7, .3); seq('3C', [(.3, boom(1.8, 38), .8), (.3, cubes(1.8, 80, 80, 450), .6)]); seq('3D', [(0, boom(2.2, 32), .8), (0, cubes(2.2, 130, 80, 700), .55)])
seq('3E', [(k * .73 + .02, ping(330 + 110 * k, .6, 6), .35) for k in range(3)] + [(k * .73 + .02, thud(.3), .7) for k in range(3)]); steps('3E', 0, 2.2, 7.5, .3); seq('3F', [(0, cubes(1.5, 40, 100, 500), .3)]); steps('3F', 0, 1.35, 7, .25)
steps('4A', 0, 2.4, 2.4, .22); seq('4B', [(0, whoosh(2.6, 150, 1800), .3)]); sparkle('4B', 0, 2.8, 14, .04); seq('4C', [(.5, alarm(200, .5), .22), (.5, boom(1.6, 40), .6)]); seq('4D', [(.3, ping(784, 2, 2), .2)])
sparkle('5A', 0, 3, 14, .05); steps('5B', 0, 2.8, 6, .12); seq('5D', [(.9, whoosh(1.6, 80, 600), .3)]); seq('5F', [(1.3, ping(523, 2, 2), .15)])
seq('6A', [(2.3, click(2500), .6), (2.4, alarm(180, .5), .18)]); seq('6B', [(k * .45, alarm(260, .25), .22) for k in range(5)] + [(0, boom(2, 36), .9)]); seq('6C', [(.2, whoosh(1.6, 80, 1500), .6), (.6, growl(2.2, 34), .55), (1.8, boom(2.4, 34), 1.2), (1.85, cubes(1, 60, 90, 450), .5)]); seq('6D', [(0, growl(2.4, 32), .4)])
for i, z in (('7A', 2.2), ('7B', 2.0)): steps(i, 0, z, 7.5, .3); seq(i, [(0, cubes(z, 100, 70, 420), .6), (0, growl(z, 38), .4), (.6, boom(1.4, 38), .7)])
seq('7C', [(0, cubes(1.4, 40, 120, 700), .5), (.1, whoosh(1.6, 2400, 200), .6)]); seq('7D', [(k * .42, thud(.22), .55) for k in range(4)] + [(1.7, whoosh(.5, 300, 3000), .6), (2.5, thud(), .9)]); seq('7E', [(.2, zap_(1.6), .25), (.2, boom(1.8, 44), .8), (1.3, growl(.9, 30), .5)]); steps('7F', 0, 2.3, 7.5, .3); seq('7F', [(0, zap_(2.3), .18), (0, growl(2.3, 36), .35)])
steps('8A', 0, 1.4, 4, .25); seq('8A', [(.55, boom(1.8, 40), .7)]); seq('8D', [(k * .7, hb(), .5) for k in range(3)]); seq('8E', [(k * .9, hb(), .35) for k in range(2)]); seq('8F', [(0, whoosh(2.6, 150, 5000), .7)]); sparkle('8F', 0, 2.6, 30, .06); seq('8G', [(.1, whoosh(2.0, 200, 8000) * np.linspace(.2, 1.3, int(2.0 * SR)), .7), (1.6, boom(2.6, 44), 1.2), (1.6, ping(1047, 2.4, 1.6), .3)])
sparkle('9C', .2, 2.4, 20, .06); seq('9C', [(.3 + .1 * k, thud(.14), .2) for k in range(10)])
seq('10A', [(1.25, ping(880, .7, 7), .3), (1.45, ping(1175, .9, 6), .3)]); seq('10B', [(0, whoosh(.4), .35), (.1, ping(1319, 1.6, 3), .16)]); seq('10C', [(k * .8, hb(), .5) for k in range(3)]); seq('10D', [(.2, zap_(.7), .2), (.3, boom(2.4, 32), .8), (2.2, boom(1.6, 30), .6)]); seq('10E', [(.2, ping(880, .7, 7), .3), (.3, boom(2.4, 30), .9), (.3, growl(2.6, 30), .45)] + [(k * .8 + .4, hb(), .6) for k in range(3)]); seq('10F', [(.05, ping(1047, 2.4, 2), .2)])
'''
MUSIC = '''
drone(0, End('1A'), 1.0); wonder(Z('1B'), End('1C'), 1.1, (C, G, Am, F), 1.6); chase(Z('1D'), End('1E'), (C, G, Am, F), 150, .7); tension(Z('1F'), End('1G'), .8); hit(Z('1G', .2), Am, 90)
tension(Z('2A'), End('2C'), .7); hit(Z('2D', .3), Dm); tension(Z('2D', .3), End('2E'), 1.0)
chase(Z('3A'), End('3E'), (Am, F, C, G), 164, 1.0, True); chase(Z('3F'), End('3F'), (Dm, Bb), 150, .8)
drone(Z('4A'), End('4B'), 1.0); wonder(Z('4B'), End('4B'), .5, (Am, F), 1.4); tension(Z('4C'), End('4D'), .8)
tender(Z('5A'), End('5B'), 1.0, (F, C, Dm, Bb)); theme(Z('5A', .2), 'box', .7, 70, 12); sad(Z('5C'), End('5F'), 1.0, (Dm, Am, F, C))
tension(Z('6A'), End('6A'), .8); hit(Z('6B'), Gm); chase(Z('6B'), End('6B'), (Dm, Bb), 150, .9); rise(Z('6C'), Z('6C', 1.8), 1.0); hit(Z('6C', 1.8), Dm, 120); tension(Z('6C', 2.0), End('6D'), 1.0)
chase(Z('7A'), End('7C'), (Dm, Bb, Gm, E), 172, 1.1, True); drone(Z('7D'), Z('7D', 1.7), 1.0); hit(Z('7D', 1.75), F, 105); chase(Z('7E'), End('7F'), (Dm, Bb, Gm, E), 172, 1.1, True)
drone(Z('8A'), End('8A'), 1.1); sad(Z('8B'), End('8E'), 1.0, (Am, F, C, G), 2.6); rise(Z('8F'), End('8G') - .9, 1.1); wonder(Z('8F'), End('8G'), 1.2, (F, G, Am, C), 1.4); hit(Z('8G', 1.6), C, 115)
wonder(Z('9A'), End('9C'), 1.1, (C, G, Am, F), 2.0)
theme(Z('10A', .1), 'box', .6, 68, 12); drone(Z('10C'), End('10D'), 1.0); [n('piano', k, Z('10D', .3 + i * .55), 2.4, 58) for i, k in enumerate((69, 72, 76, 74))]; hit(Z('10D', 2.2), Am, 100); hit(Z('10E', .3), Gm, 105); drone(Z('10E'), End('10E'), 1.1); theme(Z('10F', .2), 'cel', .6, 62)
'''

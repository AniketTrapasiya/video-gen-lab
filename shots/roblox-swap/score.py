"""Sound for I Wished For His Life (read by ../roblox-short/sound.py). One narrator; bouncy comedy score, warm in the middle."""
CAST = dict(N=1.0); HOOK = "SAME BIRTHDAY.\\NSAME WISH."
WET = {}; LOUD = {}
FX = '''
def cut(ids, v=.25): [seq(i, [(0, whoosh(.3, 400, 5000), v)]) for i in ids.split()]
cut('1B 1C 1D 1E 1F 2B 2C 2D 2E 3B 3C 3D 4B 5B 5C 5D 5E 6B 6C 6D 7B 7C')
sparkle('0A', 0, 4.5, 14, .04); seq('0A', [(2.4, whoosh(.5, 400, 4000), .3)]); birds('1A', 6); birds('1B', 4); birds('1D', 5); birds('5D', 5); birds('5E', 4); birds('6D', 6); birds('7C', 3)
steps('1A', .5, 3.5, 4, .08); seq('1C', [(.2, whoosh(2.8, 150, 1400), .4), (2.6, ping(1319, 1.2, 4), .15)]); sparkle('1C', 0, 3, 10, .04)
seq('1E', [(1.6, ping(988, .8, 6), .12), (2.0, ping(988, .8, 6), .12)]); sparkle('1E', .2, 3.5, 12, .04)
seq('1G', [(.3, whoosh(1.2, 300, 2600), .3), (2.6, whoosh(.9, 300, 2600), .35)]); seq('1H', [(.1, boom(2.4, 40), .9), (.2, cubes(2.0, 50, 200, 900), .3)]); sparkle('1H', 0, 3.5, 40, .06)
seq('2A', [(1.0, thud(.3), .4), (1.3, ping(1568, 1.0, 4), .18)]); seq('2B', [(.2, whoosh(.4, 600, 5000), .4), (2.2, ping(1319, 1.2, 4), .2)])
seq('2C', [(.1, whoosh(1.8, 300, 3000), .4), (1.9, boom(1.0, 70), .5), (1.9, band(ns(1.2), 800, 6000) * np.exp(-tt(1.2) * 3), .5), (2.9, ping(1568, 1, 4), .18)])
seq('2D', [(.8, thud(.25), .25), (2.2, thud(.25), .3), (3.0, thud(.3), .35)]); seq('2E', [(k * .45, click(2500), .15) for k in range(8)])
seq('3A', [(1.2, thud(.3), .35)]); seq('3B', [(1.4, band(ns(2.0), 300, 3000) * np.exp(-tt(2.0) * 1.2), .5), (1.6, ping(1760, .6, 6), .12)])
seq('3C', [(.3 + k * .35, click(3500), .12) for k in range(9)]); seq('3D', [(.2, hum(70, 105)(3.2) * .2, .4), (2.4, ping(659, .8, 5), .15)])
seq('4B', [(.4, tick(1800), .2), (.6, tick(1800), .2)]); seq('4C', [(1.4, thud(.4), .5), (1.4, whoosh(.5, 100, 800), .3)])
sparkle('4D', 0, 4.5, 10, .03); sparkle('4E', 0, 4, 10, .03)
steps('5A', 0, 3.0, 4, .12); seq('5C', [(2.4, thud(.3), .35), (2.6, ping(1047, 1.4, 3), .18)]); sparkle('5D', 0, 4, 18, .05); sparkle('5E', 0, 4, 14, .04)
seq('6A', [(.1, boom(2.4, 40), .9), (.2, cubes(2.0, 50, 200, 900), .3)]); sparkle('6A', 0, 3.5, 40, .06); sparkle('6C', 0, 4, 22, .05)
seq('6D', [(k * .62 + .3, thud(.18), .18) for k in range(6)]); seq('7A', [(1.8, thud(.25), .2)]); seq('7B', [(.3, ping(784, 2.4, 2), .2), (2.6, boom(2.0, 36), .6)])
seq('7C', [(.2, whoosh(.6, 300, 4000), .3), (2.0, ping(1047, 2.4, 2), .2)]); seq('7D', [(.05, ping(1047, 2.4, 2), .2)])
'''
MUSIC = '''
def bounce(a, z, v=1.0, ch=(C, G, Am, F), bar=2.0):
    def f(t, d, c, k, u):
        for i, q in enumerate((c[0], c[2], c[1], c[2], c[0] + 12, c[2], c[1], c[2])):
            if i * bar / 8 < d: n('stac', q + 12, t + i * bar / 8, .16, (64 if i % 2 == 0 else 50) * v)
        n('bass', root[c], t, bar / 2 * .8, 72 * v)
        if bar / 2 < d: n('bass', root[c] + 7, t + bar / 2, bar / 2 * .8, 62 * v)
        if k % 2 and bar * .75 < d: n('box', c[2] + 24, t + bar * .75, .3, 46 * v)
    run(a, z, ch, bar, f)
drone(0, End('0A'), .8); rise(Z('0A', 2.2), End('0A'), .7); bounce(Z('1A'), End('1D'), .9); wonder(Z('1E'), End('1F'), .8, (F, C, Dm, Bb), 2.2); rise(Z('1G'), End('1G'), .8); hit(Z('1H', .1), Am, 105); tension(Z('1H', .4), End('1H'), .6)
bounce(Z('2A'), End('2E'), 1.0, (C, F, G, C), 1.7); bounce(Z('3A'), End('3D'), .9, (Am, F, C, G), 1.8)
sad(Z('4A'), End('4C'), .9, (Dm, Am, F, C)); tender(Z('4D'), End('4E'), 1.0, (F, C, Dm, Bb), 2.4)
tender(Z('5A'), End('5C'), .9, (C, G, Am, F), 2.4); bounce(Z('5D'), End('5E'), 1.1, (C, G, Am, F), 1.6)
hit(Z('6A', .1), C, 105); wonder(Z('6B'), End('6D'), 1.0, (C, G, Am, F), 2.0)
tension(Z('7A'), End('7B'), .8); hit(Z('7B', 2.6), Dm, 100); drone(Z('7C'), End('7C'), .7); theme(Z('7D', .1), 'box', .6, 66, 12)
'''

"""Places for the Wojtek film: tents, ship, Monte Cassino, field gun, zoo. Built from the shared parts in kit.py."""
import random
from math import sin, cos, pi, radians
import kit as K
from kit import *
RS = random.Random(1942); V = RS.uniform
def look(place):
    """ground and mountain colours of the country; call before ground()/mesa()"""
    G = {'iran': ('#c9a06a', '#dfc08e', '#a9774f', '#cda074'), 'italy': ('#a08a5c', '#c2ac78', '#7f8a5c', '#a7a37c'), 'zoo': ('#6f8a45', '#8fa558', '#68705c', '#8d937a')}[place]
    K.soil = mat('soil_' + place, G[0], .95, 0, G[1], .9, .5, bump=1, bscale=22, detail=10); K.mesaM = mat('mesa_' + place, G[2], .95, 0, G[3], .16, .5, bump=.8, bscale=1.2, stretch=(.25, .25, 4.5))
    if place == 'iran': K.stoneL, K.rock, K.stoneD = mat('sLi', '#dcc4a0', .9, 0, '#bfa37e', 3, .6, bump=.6, bscale=20), mat('sMi', '#b3906a', .9, 0, '#94724f', 3, .6, bump=.6, bscale=16), mat('sDi', '#8d7258', .9, 0, '#705a45', 3, .6, bump=.6, bscale=20)
    else: K.stoneL, K.rock, K.stoneD = mat('sL' + place, '#c9c0ac', .9, 0, '#a59c88', 3, .6, bump=.6, bscale=20), mat('sM' + place, '#9a917f', .9, 0, '#7a7264', 3, .6, bump=.6, bscale=16), mat('sD' + place, '#746c60', .9, 0, '#5b554c', 3, .6, bump=.6, bscale=20)
def text(s, loc, size, m, rot=(pi / 2, 0, 0), parent=None, ext=.004):
    c = bpy.data.curves.new('txt', 'FONT'); c.body = s; c.size = size; c.extrude = ext; c.offset = size * .03; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.materials.append(m); o = bpy.data.objects.new('txt', c); COL.objects.link(o); o.location = loc; o.rotation_euler = rot; o.parent = parent; return o
tentM = mat('tent', '#b5a878', .9, 0, '#958a5c', 5, .6, bump=.5, bscale=110, grime=.7, dirt=.35); tentIn = mat('tentIn', '#5e5438', .95, 0, '#453d2a', 4, .5); sack = mat('sack', '#bda678', .95, 0, '#9c8658', 9, .6, bump=.7, bscale=120, grime=.8)
def tent(x, y, yaw=0, w=3.2, d=4.2, h=2.6):
    """ridge tent, open flaps facing -Y"""
    T = empty('tent'); T.location = on(x, y); T.rotation_euler[2] = yaw; r = random.Random(int(x * 10 + y)); n = 14
    for s in (-1, 1): # cloth sags a little between ridge and wall
        v = [(s * w / 2 * u ** .92, -d / 2 + d * j / n, h - (h - .75) * u - .13 * sin(pi * u) - .07 * sin(pi * j / n) * (1 - u) + .015 * sin(j * 2.3 + u * 9)) for j in range(n + 1) for u in [i / 10 for i in range(11)]] ; v += [(s * (w / 2 + .03), -d / 2 + d * j / n, 0) for j in range(n + 1)]
        f = [(j * 11 + i, j * 11 + i + 1, (j + 1) * 11 + i + 1, (j + 1) * 11 + i) for j in range(n) for i in range(10)] + [(j * 11 + 10, (n + 1) * 11 + j, (n + 1) * 11 + j + 1, (j + 1) * 11 + 10) for j in range(n)]
        me = bpy.data.meshes.new('cloth'); me.from_pydata(v, [], f); obj('cloth', me, tentM, T, True).modifiers.new('t', 'SOLIDIFY').thickness = .03
        me = bpy.data.meshes.new('flap'); q = -d / 2; me.from_pydata([(0, q, h - .02), (s * w / 2, q, .75), (s * w / 2, q, 0), (s * w * .36, q - .1, 0), (s * w * .2, q - .14, 1.1)], [], [(0, 1, 2, 3, 4)]); obj('flap', me, tentM, T).modifiers.new('t', 'SOLIDIFY').thickness = .03
        for k in range(4): yy = -d / 2 + d * k / 3; tube([(s * w / 2, yy, .75), (s * (w / 2 + 1.0), yy + (-.3 if k == 0 else 0), .02)], .012, rope, T, res=2); cyl((s * (w / 2 + 1.0), yy + (-.3 if k == 0 else 0), .08), .025, .2, wood, parent=T)
    me = bpy.data.meshes.new('back'); me.from_pydata([(-w / 2, d / 2 - .05, 0), (w / 2, d / 2 - .05, 0), (w / 2, d / 2 - .05, .75), (0, d / 2 - .05, h), (-w / 2, d / 2 - .05, .75)], [], [(0, 1, 2, 3, 4)]); obj('back', me, tentIn, T); [cyl((0, yy, h / 2 + .05), .045, h + .2, wood, parent=T) for yy in (-d / 2 + .02, d / 2)]; box((.55, .6, .25), (.75, 1.7, .4), sack, .05, None, T); return T
def flag(x, y, h=6.5):
    """plain white-over-red flag on a pole"""
    p = on(x, y); cyl((x, y, p.z + h / 2), .05, h, white); me = bpy.data.meshes.new('flag'); n = 16; me.from_pydata([(x + .05 + 1.9 * i / n, y + .12 * sin(i * .75) * i / n, p.z + h - .05 - .6 * j - .05 * sin(i * .5)) for j in range(3) for i in range(n + 1)], [], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(2) for i in range(n)]); o = obj('flag', me, white, smooth=True); me.materials.append(red); [setattr(q, 'material_index', int(q.index >= n)) for q in me.polygons]
def sandbags(x, y, n, rows, yaw=0):
    e = empty('bags'); e.location = on(x, y); e.rotation_euler[2] = yaw
    for r in range(rows):
        for k in range(n - r % 2): o = lump(.24, .1, sack, k % 5 + r, 3, (1.25, .75, .5), 1.2); o.parent = e; o.location = ((k - (n - 1 - r % 2) / 2) * .5, V(-.03, .03), .1 + r * .2); o.rotation_euler = (0, V(-.06, .06), V(-.12, .12))
def cypress(x, y, h, seed=1):
    r = random.Random(seed); c = on(x, y); cyl((x, y, c.z + h * .06), .07 * h / 4, h * .14, bark); lump(h * .5, .12, leafB, seed, 3, (.22, .22, 1)).location = c + Vector((0, 0, h * .55)); it = []
    for _ in range(1300): z = r.uniform(-1, 1); a = r.uniform(0, 6.3); q = (1 - z * z) ** .5 * h * .117 * r.uniform(.9, 1.15); it.append((c + Vector((q * cos(a), q * sin(a), h * .55 + z * h * .5)), r.uniform(0, 6), r.uniform(-1.4, 1.4), .05 * h * r.uniform(.6, 1.1)))
    me = bpy.data.meshes.new('leaf'); me.from_pydata([(-.5, 0, 0), (-.1, -.2, .04), (.5, 0, 0), (-.1, .2, .04)], [], [(0, 1, 2, 3)]); scatter('leaves', obj('leaf', me, leafB if seed % 2 else leafA), it)
def hill(x, y, r, h, m, seed=1, flat_=0., n=110, sy=1.):
    """noisy mountain; flat_ = share of the height cut off as a summit plateau"""
    def z(u, v):
        d = (u * u + v * v) ** .5; k = max(0, 1 - d) ** 1.25; q = k * (1 + .55 * noise.fractal(Vector((u * 2.6, v * 2.6, seed * 5)), 1, 2, 6)) + .05 * k * noise.noise(Vector((u * 16, v * 16, seed))); return min(q, 1 - flat_ + .1 * max(0, q - 1 + flat_)) * h - .6
    me = bpy.data.meshes.new('hill'); G = [-1 + 2 * i / n for i in range(n + 1)]; me.from_pydata([(x + u * r, y + v * r * sy, z(u, v)) for v in G for u in G], [], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]); obj('hill', me, m, smooth=True); return lambda u, v: Vector((x + u * r, y + v * r * sy, z(u, v)))
def scrub(zt, n, lo, hi, m=None):
    """bushes and trees dotted over a hill"""
    for k, q in enumerate((m or leafB, leafA)): scatter('scrub', lump(1, .35, q, k + 3, 2, (1, 1, .8)), [(zt(V(-.95, .95), V(-.98, .1)), V(0, 6), 0, V(lo, hi)) for _ in range(n // 2)])
def abbey(p, s):
    """big war-torn hilltop monastery: long walls, rows of windows, broken roof line"""
    E = empty('abbey'); E.location = p; E.scale = (s,) * 3; wl = mat('abbey', '#efe2c4', .8, 0, '#cdbb96', 1.5, .6, bump=.3, bscale=8, grime=.5); dk = mat('win', '#4a4038', .9); X = -9.
    for k, (w, h) in enumerate(((3, 3.2), (2.2, 4.4), (3.4, 3.7), (1.2, 2.2), (2.8, 4.0), (1.8, 5.4), (2.6, 3.4), (1.4, 1.7))):
        box((X + w / 2, (k % 2) * .4, h / 2 - .6), (w, 3, h + 1.2), wl, .03, None, E); [box((X + .45 + .7 * i, (k % 2) * .4 - 1.5, .8 + .95 * j), (.24, .06, .42), dk, .01, None, E) for i in range(int((w - .3) / .7)) for j in range(int((h - .5) / .95))]
        if k in (1, 4, 5): box((X + w / 2, (k % 2) * .4, h + .08), (w + .2, 3.2, .18), roofm, .03, None, E)
        else: [box((X + V(.2, w - .2), (k % 2) * .4 - 1.2, h + V(0, .25)), (V(.2, .5), .5, V(.4, .9)), wl, .03, (0, V(-.2, .2), 0), E) for _ in range(4)]
        X += w
    return E
def howitzer(x, y, yaw=0, el=.32):
    """field gun, muzzle along +X"""
    E = empty('gun'); E.location = on(x, y); E.rotation_euler[2] = yaw; B = lambda c, s, m, bv=.015, r=None, p=E: box(c, s, m, bv, r, p); og = K.paintD
    for s in (-1, 1):
        lathe([(.44, -.05), (.52, -.07), (.55, -.05), (.55, .05), (.52, .07), (.44, .05), (.44, -.05)], (0, s * .72, .55), rubber, 'Y', 48, E, ring=True); lathe([(.03, -.09), (.12, -.08), (.16, -.02), (.4, -.03), (.45, -.05), (.45, .05), (.4, .03), (.16, .02), (.12, .08), (.03, .09)], (0, s * .72, .55), og, 'Y', 40, E)
        B((-1.1, s * .3, .42), (2.3, .13, .16), og, .02, (0, -.2, s * -.12))
    cyl((0, 0, .55), .06, 1.5, iron, 'Y', parent=E); q = plate(rrect(-.85, .35, .85, 1.5, .08), -.02, .02, og, .01); q.parent = E; q.location = (.2, 0, 0); q.rotation_euler[2] = pi / 2
    G = empty('barrel'); G.parent = E; G.location = (-.05, 0, .98); G.rotation_euler = (0, -el, 0); cyl((1.0, 0, 0), .085, 1.9, og, 'X', parent=G); cyl((.35, 0, 0), .12, .9, og, 'X', parent=G); cyl((2.0, 0, 0), .125, .26, iron, 'X', parent=G); cyl((.5, 0, -.17), .07, 1.2, iron, 'X', parent=G); box((-.2, 0, 0), (.36, .26, .28), iron, .03, None, G); B((-2.15, 0, .16), (.35, .45, .1), iron); return E, G
def shells(x, y, n=8): # brass rounds standing in a row
    for k in range(n): lathe([(.075, 0), (.08, .02), (.075, .04), (.07, .42), (.05, .46), (.05, .5), (.035, .62), (.004, .72)], on(x + (k % 4) * .2, y + (k // 4) * .2), brass, n=20)
def ship(x, y):
    """grey troop ship lying side-on along X, bow to the right"""
    E = empty('ship'); E.location = (x, y, 0); gr = mat('hull', '#7f8e98', .5, 0, '#6b7a84', .5, .6, bump=.12, bscale=5, coat=.2, grime=.6); gd = mat('hullD', '#5d6a73', .5, 0, '#4b565e', 1, .6, grime=.6); B = lambda c, s, m, bv=.04, r=None: box(c, s, m, bv, r, E); dk = mat('port', '#22303a', .15, .2)
    h = plate([(-15, -1.5), (13.4, -1.5), (17.2, 5.9), (10, 5.1), (-15.6, 5.1), (-16.2, 3.2)], 0, 6, gr, .12); h.parent = E; r_ = plate([(-15.1, -1.5), (13.45, -1.5), (13.95, -.45), (-15.3, -.45)], -.03, 6.03, red, .02); r_.parent = E
    [lathe([(.17, 0), (.27, .01), (.28, .07), (.2, .09)], (-14 + k * 1.35, 0, z), gd, 'Y', 24, E) for z in (3.7, 2.2) for k in range(19 if z > 3 else 17)]; [cyl((-14 + k * 1.35, -.01, z), .18, .03, dk, 'Y', parent=E) for z in (3.7, 2.2) for k in range(19 if z > 3 else 17)]
    for k in range(9): B((-15.5 + k * 3.2, -.005, 2.2), (.035, .02, 6), gd, .004)
    B((-3, 3, 6.4), (13, 4.4, 2.6), white, .06); B((-1.5, 3, 8.8), (8, 3.8, 2.2), white, .06); B((.8, 2.9, 10.7), (3.6, 3.6, 1.6), white, .06)
    [B((-8.6 + k * .95, .78, 6.7), (.5, .04, .55), dk, .02) for k in range(13)]; [B((-4.8 + k * .95, 1.08, 9.1), (.5, .04, .55), dk, .02) for k in range(8)]; [B((-.6 + k * .7, 1.08, 10.9), (.55, .04, .5), dk, .02) for k in range(5)]
    f = cyl((-4.6, 3, 11.4), 1.0, 4.2, gd, parent=E, rot=(0, -.08, 0)); cyl((-4.45, 3, 12.6), 1.03, .7, red, parent=E, rot=(0, -.08, 0)); [cyl((mx, 3, 9.5), .13, 9, gd, parent=E) for mx in (8, -12)]; [tube([(8, 3, 13.8), (16.5, 3, 6)], .03, iron, E, res=2), tube([(8, 3, 13.8), (.8, 3, 11.6)], .03, iron, E, res=2), tube([(-12, 3, 13.8), (-4.6, 3, 13.4)], .03, iron, E, res=2)]
    [tube([(-15.4, .1, z), (10, .1, z)], .025, white, E, res=2) for z in (5.55, 5.95)]; [cyl((-15.4 + k * 1.27, .1, 5.55), .025, .9, white, parent=E, n=8) for k in range(21)]
    for lx in (-9.2, 3.2): o = lump(1, .02, white, 1, 4, (1.35, .5, .6)); [setattr(q.co, 'z', min(q.co.z, .04 + .1 * abs(q.co.x) ** 3 / 2.5)) for q in o.data.vertices]; o.parent = E; o.location = (lx, .5, 8.3 if lx > 0 else 8.4); [tube([(lx + d, .9, 7.7), (lx + d, .7, 9.4), (lx + d, .3, 9.5)], .05, gd, E) for d in (-.9, .9)]
    return E
def ironfence(y, x0, x1, h=1.5, step=.2):
    og = mat('zooiron', '#2c4238', .4, .5, '#3a5548', 6, .5, coat=.3, grime=.6); a = cyl((0, 0, h / 2), .018, h, og, n=10); b = lathe([(.018, h - .02), (.035, h + .03), (.001, h + .13)], (0, 0, 0), og, n=10); n = int((x1 - x0) / step)
    for q in (a, b): scatter('bars', q, [(Vector((x0 + k * step, y, height(x0 + k * step, y))), 0, 0, 1) for k in range(n + 1)])
    [box(((x0 + x1) / 2, y, z), (x1 - x0, .04, .05), og, .01) for z in (.16, h - .12)]; [(box((x, y, h / 2 + .06), (.1, .1, h + .22), og, .02), cyl((x, y, h + .25), .075, .1, brass)) for x in [x0 + k * 2.4 for k in range(int((x1 - x0) / 2.4) + 1)]]
def castle(p, s):
    """old hilltop castle on a crag"""
    E = empty('castle'); E.location = p; E.scale = (s,) * 3; st = mat('castle', '#8d8578', .9, 0, '#6b645a', 1.6, .6, bump=.5, bscale=9, grime=.6); dk = mat('win', '#4a4038', .9)
    def block(x, w, h, d=2., y=0.):
        box((x, y, h / 2 - .5), (w, d, h + 1), st, .03, None, E); [box((x - w / 2 + .15 + k * .38, y - d / 2 + .08, h + .1), (.2, .16, .24), st, .01, None, E) for k in range(int(w / .38))]; [box((x - w / 2 + .5 + i * .8, y - d / 2, .7 + j * .9), (.16, .05, .36), dk, .01, None, E) for i in range(max(1, int((w - .4) / .8))) for j in range(int((h - .4) / .9))]
    [block(*a) for a in ((-6, 4, 1.7), (-3.2, 2, 3.1), (-.6, 3.4, 2.3), (1.8, 1.6, 4.0), (4.2, 3.4, 2.9), (7, 3, 1.6))]; cyl((5.9, -.6, 1.6), .9, 4.6, st, parent=E); lathe([(1.0, 0), (.6, .7), (.001, 1.5)], (5.9, -.6, 3.9), K.roofm, n=32, parent=E); lathe([(.9, 0), (.001, 1.1)], (-3.2, 0, 3.1), K.roofm, n=4, parent=E); return E
def banner(x, y, s, w, size=.36, h=2.9):
    """painted board on two posts"""
    p = on(x, y); [cyl((x + d * (w / 2 - .1), y, p.z + h / 2), .06, h, wood) for d in (-1, 1)]; box((x, y - .07, p.z + h - .3), (w, .07, .72), cream, .03); box((x, y - .05, p.z + h - .3), (w + .1, .07, .82), K.paintD, .03); return text(s, (x, y - .112, p.z + h - .31), size, K.paintD)

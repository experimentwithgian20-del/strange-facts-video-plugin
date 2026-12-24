"""Extra set dressing for every shot: wildflowers, spinifex, shrubs, twigs, leaves, logs, termite mounds, birds, farmyard things."""
import random, math
from math import sin, cos, pi
import kit as K
from kit import *
RD = random.Random(1932); U = RD.uniform  # own generator, so the approved layouts stay exactly where they are
twigM = mat('twig', '#8a6a50', .85, 0, '#5f4636', 8, .6, bump=.5, bscale=40); mound = mat('mound', '#b8623a', .95, 0, '#8f4426', 2.5, .6, bump=1, bscale=9, grime=.7); tin = mat('tin', '#b9bcbc', .35, .9, '#8f8a84', 7, .6, dirt=.5, grime=.8)
petal = {n: leafmat('petal' + n, a, b) for n, a, b in (('Y', '#ffd23c', '#ffe88a'), ('W', '#fff6ea', '#ffe3f0'), ('P', '#c46fd0', '#e59be0'), ('R', '#e8452f', '#ff7a4a'))}

def flat(name, polys, m): # small mesh from a list of polygons
    v, f = [], []
    for q in polys: f.append(tuple(range(len(v), len(v) + len(q)))); v += q
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); return obj(name, me, m)
def spots(n, pick, lo, hi, dz=0., tilt=.15): return [(on(*pick(), dz), U(0, 6.3), U(-tilt, tilt), U(lo, hi)) for _ in range(n)]
def flowers(n, pick):
    """clumps of little outback wildflowers"""
    for c, m in petal.items():
        it = []
        for _ in range(max(1, n // 32)):
            x, y = pick()
            for _ in range(8): it.append((on(x + RD.gauss(0, .16), y + RD.gauss(0, .13)), U(0, 6.3), U(-.2, .2), U(.7, 1.25)))
        head = []
        for k in range(3):
            hx, hy, hz = (.05 * cos(2.1 * k), .05 * sin(2.1 * k), .13 + .035 * k)
            head += [[(hx, hy, hz), (hx + .022 * cos(a - .45), hy + .022 * sin(a - .45), hz + .012), (hx + .04 * cos(a), hy + .04 * sin(a), hz + .016), (hx + .022 * cos(a + .45), hy + .022 * sin(a + .45), hz + .012)] for a in [2 * pi * q / 6 for q in range(6)]]
        scatter('petals', flat('petals', head, m), it); scatter('stems', tuft(leafA, 9, .15, .07, .004, False, 50), it)
def spinifex(n, pick, lo=.7, hi=1.5): [scatter('spinifex', tuft(m, 130, .36, .42, .005, False, s), spots(n // 2, pick, lo, hi, -.03)) for m, s in ((grassM, 61), (leafB, 62))]
def litter(n, pick):
    """twigs, fallen gum leaves and bark curls lying on the dirt"""
    a = tube([(-.16, 0, .008), (-.03, .015, .012), (.07, -.012, .01), (.17, .02, .006)], .006, twigM, taper=[1, .9, .7, .4]); scatter('twigs', a, spots(n // 15, pick, .3, .95, .004))
    for m in (leafB, grassM, twigM): scatter('fallen', flat('leafF', [[(-.045, 0, .004), (-.01, -.011, .009), (.045, 0, .003), (-.01, .011, .009)]], m), spots(n // 4, pick, .6, 1.4, .004, .3))
def log(x, y, l, yaw, r=.13):
    p = on(x, y, r * .8); d = Vector((cos(yaw), sin(yaw), 0)); q = Vector((-d.y, d.x, 0)); tube([p - d * l / 2, p + q * .06, p + d * l / 2 + Vector((0, 0, .05))], r, bark, taper=[1.1, 1, .75], res=12)
    for t, s, h in ((-.18, 1, .5), (.2, -1, .4), (.38, 1, .3)): b = p + d * l * t; tube([b, b + q * s * h * .5 + Vector((0, 0, h * .5)), b + q * s * h * .7 + d * .15 + Vector((0, 0, h))], r * .36, bark, taper=[1, .7, .25])
def termites(x, y, h, seed): o = lump(h * .5, .42, mound, seed, 4, (.55, .5, 1.25)); o.location = on(x, y, h * .32); o2 = lump(h * .27, .4, mound, seed + 5, 3, (.7, .6, 1.2)); o2.location = on(x + h * .32, y - h * .08, h * .14)
def shrub(x, y, r, seed): bush(x, y, r, seed)
def can(x, y, s=1.): lathe([(.17, 0), (.18, .02), (.18, .4), (.1, .53), (.1, .6), (.125, .62), (.125, .67), (.03, .7)], on(x, y), tin, n=28).scale = (s,) * 3
def pot(x, y, z=0.):
    p = on(x, y, z); lathe([(.1, 0), (.14, .2), (.155, .2), (.155, .25), (.13, .25), (.12, .2)], p, red, n=24); t = tuft(leafA, 60, .3, .2, .012, False, 70); t.location = p + Vector((0, 0, .2))
    for k in range(9): a = 2.4 * k; h = p + Vector((.05 * cos(a) * (1 + k * .22), .05 * sin(a) * (1 + k * .22), .44 + .02 * (k % 3))); flat('bloom', [[tuple(h + Vector((.045 * cos(b + j * .5) * (1 if j else 0), .045 * sin(b + j * .5) * (1 if j else 0), .012 * j))) for j in range(3)] for b in [2 * pi * q / 7 for q in range(7)]], petal['RWY'[k % 3]])
def cartwheel(x, y, yaw, lean=.2):
    E = empty('cartwheel'); E.location = on(x, y, .52); E.rotation_euler = (lean, 0, yaw); lathe([(.46, -.035), (.52, -.035), (.52, .035), (.46, .035), (.46, -.035)], (0, 0, 0), wood, 'Y', 40, E, ring=True); lathe([(.52, -.04), (.54, -.04), (.54, .04), (.52, .04), (.52, -.04)], (0, 0, 0), iron, 'Y', 40, E, ring=True); cyl((0, 0, 0), .085, .14, wood, 'Y', parent=E)
    for k in range(10): a = 2 * pi * k / 10; box((cos(a) * .27, 0, sin(a) * .27), (.42, .035, .045), wood, .008, (0, -a, 0), E)
def birds(n, c, spread, vel, seed=1):
    """white cockatoos flapping slowly far away; c = (x, y, z) at the start of the shot"""
    q = random.Random(seed); wm = emit('bird', '#fffaf0', .95)
    for i in range(n):
        B = empty('bird'); p = Vector(c) + Vector((q.gauss(0, 1) * spread, q.gauss(0, 1) * spread * .5, q.gauss(0, 1) * spread * .3)); s_ = q.uniform(1.6, 2.3); W = []
        flat('bbody', [[(-.42, 0, 0), (0, -.1, 0), (.4, 0, .02), (0, .1, 0)], [(-.42, 0, 0), (0, 0, -.1), (.4, 0, .02), (0, 0, .1)]], wm).parent = B
        for sd in (-1, 1): w = flat('wing', [[(-.13, 0, 0), (.15, 0, 0), (.1, sd * .55, .02), (-.02, sd * .95, 0), (-.16, sd * .5, 0)]], wm); w.parent = B; W.append((w, sd))
        B.rotation_euler = (0, 0, math.atan2(vel[1], vel[0])); B.scale = (s_,) * 3; ph = q.random() * 6
        for f in range(S.frame_start - 1, S.frame_end + 2, 2):
            t = (f - S.frame_start) / 30; key(B, 'location', p + Vector(vel) * t + Vector((0, 0, .15 * sin(t * 5 + ph))), f)
            for w, sd in W: key(w, 'rotation_euler', sd * (.25 + .6 * sin(t * 13 + ph)), f, 0)

ring = lambda x, y, sx, sy: (lambda: (x + RD.gauss(0, sx), y + RD.gauss(0, sy)))
sides = lambda a, b, y0, y1, cx=0: (lambda: (cx + RD.choice((-1, 1)) * U(a, b), U(y0, y1)))
wide = lambda y0, y1, k=.62: (lambda: (lambda y: (U(-1, 1) * (3 + max(0, y + 5) * k), y))(U(y0, y1)))
def desert(y0, y1, n=1.):
    """living middle distance for the open-country shots"""
    spinifex(int(170 * n), wide(y0, y1), .8, 1.9); flowers(int(500 * n), wide(y0, y1 * .7)); [termites(U(-1, 1) * y * .42, y, U(.9, 1.8), k) for k, y in enumerate([U(y0 + (y1 - y0) * .35, y1) for _ in range(int(6 * n))])]
    for k in range(int(7 * n)): y = U(y0 + (y1 - y0) * .45, y1); shrub(U(-1, 1) * y * .5, y, U(.5, .95), 20 + k)

def dress(name, span=0):
    if name in ('chase', 'race'):
        x = lambda: U(-14, span + 22); lane = lambda a, b: (lambda: (x(), RD.choice((-1, 1)) * U(a, b)))
        flowers(1500, lane(2.0, 6.5)); litter(2600, lane(.3, 6)); spinifex(170, lambda: (x(), U(3.2, 14)), .7, 1.4); [log(q, U(6.2, 8.5) if name == 'race' else U(-6.6, -5.9), U(1.4, 2.2), U(-.5, .5)) for q in range(-8, int(span) + 20, 13)]
        if name == 'race': [termites(q, U(8, 13), U(.9, 1.7), q) for q in range(-22, int(span) + 14, 7)]; [shrub(q, U(9, 14), U(.6, 1), q) for q in range(-25, int(span) + 14, 6)]
        birds(9, (-34, 40, 19), 5, (4.5 + 8, 1.2, .3)); return
    N = {'herd': (0, -1.4), 'crops': (.4, -.4), 'beg': (0, -7.2), 'army': (.6, -4.2), 'range': (0, -1.8), 'ambush': (0, -2.2), 'jam': (0, .4), 'wait': (0, -.6), 'split': (0, 0), 'chicken': (0, -2.6), 'home': (0, -4), 'fine': (0, -1.4), 'emusfine': (0, -2), 'arms': (0, -5.2)}[name]
    near = ring(*N, 2.4, 1.5); litter(1500, near); ed = sides(.75, 2.7, N[1] - .9, N[1] + 2.0, N[0]); flowers(330 if name != 'jam' else 120, ed); spinifex(20, ed, .35, .75)
    if name in ('range', 'ambush', 'jam'): desert(18 if name == 'ambush' else 6, 38, 1 if name != 'jam' else .8)
    if name == 'split': spinifex(420, wide(-6, 58), .8, 1.7); flowers(1600, wide(-6, 40)); [termites(sx, y, h, k) for k, (sx, y, h) in enumerate(((-9.5, 24, 1.6), (11, 27, 1.8), (17, 19, 1.5), (-16, 31, 1.7), (3, 34, 1.6)))]; [shrub(sx, y, r, k) for k, (sx, y, r) in enumerate(((-13, 21, .9), (8, 31, 1.1), (-4, 29, 1.), (15, 33, 1.2), (-19, 27, 1.1), (20, 25, 1.)))]; log(-6.5, -2.2, 2.4, .5); log(7.4, 22, 2.6, -.4)
    if name in ('herd', 'crops'): shrub(-4.6 if name == 'herd' else -3.4, 2.2, .5, 4); log(3.5, -.9, 1.7, .35) if name == 'herd' else log(2.6, 1.2, 1.5, .3); [box((x, 12 + (k % 3) * 5, height(x, 12) + .75), (1.5, .9, .9), mat('hay%d' % k, '#d8b45a', .95, 0, '#a98538', 30, .8, bump=1, bscale=60), .06, (0, 0, U(-.5, .5))) for k, x in enumerate((-8, 6.5, -4.5, 9.5))]
    if name in ('beg', 'chicken'):
        dx, dy = (0, 0) if name == 'beg' else (-1.2, 6.2); [pot(dx + x, dy - 4.35) for x in ((-2.15, 2.15, -3.0) if name == 'beg' else (-2.6, -1.9, 2.0, 2.7))]
        if name == 'beg': cartwheel(-2.95, -5.3, .35); can(2.45, -5.0); can(2.8, -4.75, .9)
        else: cartwheel(-3.0, 1.6, .25); can(1.75, 2.0); can(1.35, 2.15, .85); a, b = on(3.9, 4.4), on(8.2, 5.2); [box((q.x, q.y, q.z + 1.05), (.09, .09, 2.1), wood, .02) for q in (a, b)]
    if name in ('army', 'wait', 'home', 'fine', 'emusfine', 'arms'): fy = {'army': 5.2, 'wait': 5.4, 'home': 3.1, 'fine': 3.1, 'emusfine': 3.1, 'arms': 4.4}[name]; spinifex(34, lambda: (U(-7, 7), fy - U(-.2, .7)), .6, 1.2); flowers(320, lambda: (U(-7, 7), fy - U(-.2, 1.0))); shrub(-4.3, fy - .1, .6, 3); shrub(5.2, fy, .55, 5)
    if name == 'army': log(-3.9, 1.0, 1.8, .3)
    if name == 'arms': [pot(x, -.75, .56) for x in (-2.35, -.75, .45)]
    far = {'beg': (-9, 45, 17), 'chicken': (-9, 48, 19), 'jam': (3, 40, 10), 'split': (-26, 95, 14)}.get(name, (-9, 60, 17)); birds(8, far, 3.2, (4.2, .6, .25))

# Every shot of the Wojtek film. Frames are global (30 fps, voice-timed).
# usage: python wojtek.py <shot> <outdir> <width> <samples> [first last step | f,f,f]   existing frames are skipped
import sys, os, time, random, math
from math import sin, cos, pi, radians, exp
import kit as K
from kit import *
SHOTS = {'open': (0, 125), 'cub': (125, 283), 'grow': (283, 404), 'wrestle': (404, 500), 'ship': (500, 646), 'desk': (646, 801), 'cassino': (801, 970), 'carry': (970, 1135), 'wait': (1135, 1183), 'argue': (1183, 1373), 'badge': (1373, 1510), 'stripes': (1510, 1590), 'zoo': (1590, 1700), 'friends': (1700, 1893), 'end': (1893, 2040)}
name, out, W, SPP = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); A, B = SHOTS[name]
S.frame_start, S.frame_end = A, B; R = random.Random(sum(map(ord, name))); K.R = R; FR = range(A - 1, B + 2); U = R.uniform
import dress as D
from wojtek_sets import *
ROAD[0] = name in ('cub', 'cassino', 'carry')
lid = lambda f, *b: next(((1, 2, 2, 1)[f - x] for x in b if 0 <= f - x < 4), 0)
kick = lambda t, t0, amp=.03: amp * exp(-7 * (t - t0)) * (1 if int(t * 30) % 2 else -1) if t >= t0 else 0
pop = lambda t, t0: 1 - exp(-7 * (t - t0)) * cos(13 * (t - t0)) if t > t0 else 0
squash = lambda t, t0, a=.16: a * exp(-7 * (t - t0)) * cos(20 * (t - t0)) if t > t0 else 0
def path(keys, extra=None):
    """camera keys [(time, pos, target, mm, focus)], smooth glide between them"""
    for f in FR:
        t = f / 30; i = max(0, min(len(keys) - 2, sum(t >= k[0] for k in keys) - 1)); a, b = keys[i], keys[i + 1]; k = ease((t - a[0]) / (b[0] - a[0])); e = extra(t) if extra else (0, 0); K.lens(f, L3(a[1], b[1], k), L3(a[2], b[2], k) + Vector((0, 0, e[0])), lerp(a[3], b[3], k), lerp(a[4], b[4], k), e[1])
CAM = (0, -7) # the cards look here
def pose(o, f, p, dz=0, tilt=0, sq=0): key(o, 'location', (p[0], p[1], (p[2] if len(p) > 2 else height(p[0], p[1])) + dz), f); key(o, 'rotation_euler', (0, tilt, face(p, Vector(CAM))), f); key(o, 'scale', (1 + sq, 1, 1 - sq), f)
def idle(o, f, p, k=0, dz=0, sq=0): t = f / 30; pose(o, f, p, dz, .018 * sin(t * 2.1 + k * 1.9), sq - .008 * sin(t * 3.2 + k * 2))
def march(o, f, p, k=0, v=1.6): t = f / 30; pose(o, f, p, .06 * abs(sin((t * v + k) * 2 * pi)), .04 * sin((t * v + k) * 2 * pi))
step = lambda f, k=0, v=1.6: int((f / 30 * v + k) * 8) % 8
two = lambda f, k=0, n=5: (f // n + k) % 2
def glow(name, k):
    """light of an explosion: yellow in the middle, orange further out, fading to nothing at the edge"""
    m = emit(name, '#ffffff', k); T = m.node_tree; N = T.nodes; o = next(n for n in N if n.type == 'OUTPUT_MATERIAL'); e = next(n for n in N if n.type == 'EMISSION')
    w = N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5; c, a = N.new('ShaderNodeValToRGB'), N.new('ShaderNodeValToRGB'); t = N.new('ShaderNodeBsdfTransparent'); x = N.new('ShaderNodeMixShader')
    for r, stops in ((c, ((0, '#fff3c0'), (.25, '#ffd257'), (.8, '#ff9a10'))), (a, ((0, '#ffffff'), (.12, '#e8e8e8'), (.4, '#808080'), (.85, '#000000')))):
        E = r.color_ramp.elements; E[0].position, E[0].color = stops[0][0], srgb(stops[0][1]); E[1].position, E[1].color = stops[-1][0], srgb(stops[-1][1])
        for q, h in stops[1:-1]: E.new(q).color = srgb(h)
    [T.links.new(*l) for l in ((w.outputs['Facing'], c.inputs[0]), (w.outputs['Facing'], a.inputs[0]), (c.outputs[0], e.inputs[0]), (a.outputs[0], x.inputs[0]), (t.outputs[0], x.inputs[1]), (e.outputs[0], x.inputs[2]), (x.outputs[0], o.inputs[0]))]; return m
def poppies(n, pick): D.petal = {'R': leafmat('poppy', '#e23a22', '#ff5a32')}; D.flowers(n, pick)
def zagros():
    a, b, c = mat('zagA', '#a97f55', .95, 0, '#d3ac7c', .1, .55, bump=.9, bscale=.7), mat('zagB', '#b99a80', 1, 0, '#d0b59a', .06, .5), mat('zagC', '#b9b4bd', 1, 0, '#c9c0c0', .04, .5)
    for x, y, r, h, m, k in ((-48, 120, 52, 27, a, 2), (52, 125, 56, 32, a, 5), (0, 170, 70, 38, b, 7), (-110, 190, 90, 60, b, 9), (110, 200, 90, 56, b, 4), (-30, 300, 120, 82, c, 6), (120, 310, 120, 74, c, 8)): zt = hill(x, y, r, h, m, k, 0, 110, .7); m is a and scrub(zt, 260, .5, 1.3)
def scenery(place, kind='day', az=None, far=True, n=1.):
    """ground, plants and mountains of the country, all along +Y"""
    look(place); ground(-20, 20, -10, 30); near = lambda: (R.gauss(0, 2.6), R.gauss(-2.4, 1.9)); stones(int((5000 if place == 'zoo' else 16000) * n), near, 6 if place == 'zoo' else 14); D.litter(700, near); light(kind, (0, 1), az)
    side = lambda a, b, c, d: (lambda: (R.choice((-1, 1)) * U(a, b), U(c, d)))
    if place == 'iran': plants('grass', 170, side(2.6, 11, -3, 24), .5, 1.4); D.spinifex(150, D.wide(4, 34), .7, 1.6); zagros()
    else:
        plants('green', 1500 if place == 'zoo' else 700, side(1.9, 12, -3, 26), .6, 1.5); plants('green', 2600 if place == 'zoo' else 260, lambda: (R.gauss(0, 2.2), R.gauss(-2.9, 1.0)), .18, .5); D.flowers(260, lambda: (R.gauss(0, 2.2), R.gauss(-2.9, .8))); plants('grass', 300, side(2.2, 13, -3, 26), .6, 1.4); D.flowers(700, side(1.7, 8, -4, 14))
    D.birds(7, (-9, 60, 17), 3.2, (4.2, .6, .25), A)
def camp(): [tent(*q) for q in ((-4.3, 7.0, .35), (4.4, 7.6, -.35), (-8.6, 13, .3), (8.8, 14, -.3), (-.6, 16, .05))]; flag(-1.9, 10.5); [ammo(x, y, height(x, y) + z, r) for x, y, z, r in ((3.0, 4.2, 0, .2), (3.6, 4.0, 0, -.1), (3.3, 4.1, .345, .15))]; D.can(-2.9, 4.5); D.can(-3.35, 4.3, .9); D.log(-4.4, 2.2, 1.8, .4)
def army_truck(loc, yaw=0):
    TR, BO, wh, _ = truck(False); TR.location = loc; TR.rotation_euler[2] = yaw
    for c in bpy.data.curves:
        if getattr(c, 'body', '') == 'WA 1932': c.body = 'PL 1942'
    return TR, BO, wh
faces = lambda f: None
burst = lambda t, p, n=6, s=1.: [puff(t + .015 * k, (p[0] + .2 * cos(k * 6.28 / n), p[1] - .1, p[2] if len(p) > 2 else .1), (1.6 * cos(k * 6.28 / n), .5 * sin(k * 6.28 / n), .3), s, .38, .7) for k in range(n)]
def crew(P, h=2.7): return [(cast(n + '_0', hgt=h * U(.97, 1.03)), n, p) for n, p in P]

if name == 'open': # line 1: the bear salutes with his unit, then the stripes land
    scenery('iran'); camp(); X = cast('woj_0', hgt=3.25); C = crew((('polA', (-1.55, 1.3)), ('polB', (1.55, 1.3)), ('polC', (-2.7, 2.5)), ('polA', (2.6, 2.5)), ('polC', (0, 2.9)))); T1 = 3.38
    path([(0, (.5, -6.6, 1.2), (0, 0, 1.35), 40, 6.6), (2.7, (.1, -5.3, 1.3), (0, 0, 1.3), 42, 5.3), (3.4, (0, -4.0, 1.45), (0, 0, 1.32), 43, 4.0), (4.3, (0, -3.8, 1.45), (0, 0, 1.32), 43, 3.8)], lambda t: (kick(t, T1, .02), 0)); burst(T1, (0, -.1, .9), 7, .8)
    for f in FR: t = f / 30; idle(X, f, (0, 0), 0, 0, squash(t, 1.5, .1) + squash(t, T1)); [idle(o, f, p, k + 1) for k, (o, n, p) in enumerate(C)]
    def faces(f): t = f / 30; show(X, 'corG_%d' % lid(f, 112) if t > T1 else 'wojS_%d' % lid(f, 78) if t > 1.5 else 'woj_%d' % lid(f, 28)); [show(o, n + 'S_%d' % lid(f, 40 + 11 * k) if t > 1.3 + .06 * k else n + '_%d' % lid(f, 14 + 5 * k)) for k, (o, n, p) in enumerate(C)]
if name == 'cub': # line 2: a tiny cub on a road in Iran
    scenery('iran'); TR, *_ = army_truck((2.6, 5.6, 0), pi + .35); X = cast('cub_0', hgt=2.7); C = crew((('polC', (-1.25, .55)), ('polB', (1.3, .7)), ('polA', (-2.3, 2.0)))); D.shrub(-4, 5, .7, 4); D.shrub(6.4, 9, .8, 5)
    path([(4.2, (2.0, -9.6, 3.0), (0, 8, 2.2), 46, 10), (6.4, (.9, -6.4, 1.5), (0, 2, 1.35), 38, 6.6), (8.0, (.1, -4.6, 1.0), (0, 0, .98), 40, 4.7), (9.5, (0, -3.7, .85), (0, 0, .82), 40, 3.7)]); burst(8.0, (0, -.1), 5, .5)
    for f in FR: t = f / 30; idle(X, f, (0, -.1), 0, .16 * abs(sin(t * 9)) * (t > 8.0), squash(t, 8.0, .12)); [idle(o, f, p, k + 1) for k, (o, n, p) in enumerate(C)]
    def faces(f): t = f / 30; show(X, 'cubU_%d' % two(f) if t > 8 else 'cub_%d' % lid(f, 165, 215)); [show(o, n + ('O_%d' if 6.9 + .2 * k < t < 8.2 + .2 * k else '_%d') % lid(f, 150 + 9 * k, 225, 262 + k * 5)) for k, (o, n, p) in enumerate(C)]
if name == 'grow': # line 3: he grows up as one of the guys
    scenery('iran'); camp(); T1 = 11.3; X = cast('cub_0', hgt=2.9); Y = cast('yng_0', hgt=3.25); C = crew((('polA', (-1.6, .35)), ('polC', (1.65, .35)), ('polB', (-2.7, 1.7)), ('polA', (2.8, 1.8))))
    path([(9.4, (.1, -3.9, 1.0), (0, 0, .9), 40, 3.9), (11.1, (0, -4.3, 1.05), (0, 0, .95), 40, 4.3), (11.8, (0, -5.6, 1.3), (0, 0, 1.25), 41, 5.6), (13.5, (.2, -5.1, 1.3), (0, 0, 1.25), 41, 5.1)], lambda t: (kick(t, T1, .025), 0)); burst(T1, (0, -.1), 9, 1.1)
    for f in FR: t = f / 30; idle(X, f, (0, 0) if t < T1 else (0, 0, -9), 0, .1 * abs(sin(t * 8)) * (t < 10.8)); idle(Y, f, (0, 0) if t >= T1 else (0, 0, -9), 0, 0, squash(t, T1, .22)); [idle(o, f, p, k + 1, .1 * abs(sin(t * 7 + k)) * (t > 12.3)) for k, (o, n, p) in enumerate(C)]
    def faces(f): t = f / 30; show(X, 'cubU_%d' % two(f) if t < 10.8 else 'cub_%d' % lid(f, 328)); show(Y, 'yngW_%d' % two(f) if t > 12.3 else 'yng_%d' % lid(f, 356)); [show(o, n + ('W_%d' % two(f, k) if t > 12.3 else 'O_%d' % lid(f, 352) if t > T1 + .1 * k else '_%d' % lid(f, 296 + 8 * k))) for k, (o, n, p) in enumerate(C)]
if name == 'wrestle': # line 4: wrestling, then a salute
    scenery('iran'); camp(); X = cast('yngU_0', hgt=3.25); Q = cast('polCU_0', hgt=2.7); C = crew((('polA', (-2.2, 1.5)), ('polB', (2.2, 1.7)))); T1 = 14.85; T2 = 15.75
    path([(13.4, (-.5, -5.2, 1.15), (0, 0, 1.15), 41, 5.2), (14.9, (.3, -4.7, 1.2), (0, 0, 1.15), 41, 4.7), (15.6, (0, -4.9, 1.3), (0, 0, 1.25), 42, 4.9), (16.7, (0, -4.4, 1.35), (0, 0, 1.28), 42, 4.4)], lambda t: (kick(t, T1, .04), .02 * sin(t * 9) * (t < T1))); burst(T1 + .1, (.95, -.3), 8, 1.); [puff(13.3 + .13 * k, (U(-.7, .8), -.2, .1), (U(-.8, .8), -.3, .3), .8, .5, .9) for k in range(12)]
    for f in FR:
        t = f / 30; w = sin(t * 10); fall = ease((t - T1) / .3) * (1 - ease((t - T2 + .2) / .3)); pose(X, f, (-.5 + .12 * w if t < T1 else lerp(-.45, -.62, ease((t - T1) / .5)), 0), .06 * abs(w) * (t < T1), .1 * w * (t < T1), squash(t, T2, .1)); pose(Q, f, (.62 + .12 * w if t < T1 else .82, -.25), .06 * abs(cos(t * 10)) * (t < T1) + .32 * fall, .12 * w * (t < T1) + 1.4 * fall, squash(t, T2, .1)); [idle(o, f, p, k, .12 * abs(sin(t * 8 + k)) * (t < T2)) for k, (o, n, p) in enumerate(C)]
    def faces(f): t = f / 30; show(X, 'yngU_%d' % two(f, 0, 4) if t < T1 + .3 else 'yngS_%d' % lid(f, 484) if t > T2 else 'yngG_%d' % lid(f, 456)); show(Q, 'polCU_%d' % two(f, 1, 4) if t < T1 else 'polCO_0' if t < T2 - .1 else 'polCS_%d' % lid(f, 490)); [show(o, n + ('U_%d' % two(f, k) if t < T2 - .2 else 'S_%d' % lid(f, 478 + 5 * k))) for k, (o, n, p) in enumerate(C)]
if name == 'ship': # line 5: a troop ship, and no bears allowed
    look('italy'); light('day', (0, 1)); st = mat('quay', '#b9ad97', .85, 0, '#998d79', 2, .6, bump=.4, bscale=10, grime=.8); sea = mat('sea', '#2b7486', .06, 0, '#3a8f9c', .4, .6, bump=.6, bscale=2.2)
    [box((-11 + .92 * i + (j % 2) * .45 + U(-.01, .01), -7.6 + .62 * j, -.1 + U(-.008, .008)), (.89, .59, .2), st, .03, (U(-.012, .012), U(-.012, .012), 0)) for i in range(25) for j in range(20)]
    for x, y in ((-2.15, -.9), (-2.6, -.4), (2.35, .3)): o = lump(.36, .08, sack, int(x * 9) % 7, 3, (.62, .58, 1.15), 1.2); o.location = (x, y, .38); cyl((x, y, .74), .12, .08, rope)
    for k in range(4): tube([(1.15 + .42 * cos(a) * (1 - .1 * k), -1.75 + .42 * sin(a) * (1 - .1 * k), .04 + .06 * k) for a in [2 * pi * q / 28 for q in range(29)]], .035, rope)
    stones(1500, lambda: (U(-3, 3), U(-4.5, 2)), 0); box((0, 4.95, -.9), (30, .5, 1.9), st, .05); me = bpy.data.meshes.new('sea'); me.from_pydata([(-400, 5, -1.1), (400, 5, -1.1), (400, 500, -1.1), (-400, 500, -1.1)], [], [(0, 1, 2, 3)]); obj('sea', me, sea); K.height = globals()['height'] = lambda x, y: 0.
    ship(-1, 6.6); hz = mat('coast', '#8fa3a8', 1, 0, '#a7b5b2', 1, .5); [hill(x, 330, 90, h, hz, k, .0, 50, .3) for k, (x, h) in enumerate(((-120, 40), (30, 30), (150, 46)))]
    g0, g1 = Vector((-.3, 2.7, 0)), Vector((-4.4, 6.3, 4.4)); d = (g1 - g0); q = d.normalized(); sd = Vector((q.y, -q.x, 0)).normalized(); [tube([g0 + sd * .5 * s + Vector((0, 0, z)), g1 + sd * .5 * s + Vector((0, 0, z))], r, m, res=3) for s in (-1, 1) for z, r, m in ((0, .07, iron), (.5, .02, white), (.95, .03, white))]
    for k in range(20): o = box(g0 + d * (k + .5) / 20, (1.0, .24, .05), wood, .01); o.rotation_euler = (0, 0, math.atan2(sd.y, sd.x))
    [cyl((x, 4.2, .2), .16, .4, iron) for x in (-6, 3.4)]; [cyl((x, 4.2, .43), .22, .1, iron) for x in (-6, 3.4)]; tube([(3.4, 4.2, .3), (5, 5.5, 1.6), (6.5, 6.6, 4.4)], .05, rope); [ammo(x, y, z, r) for x, y, z, r in ((3.3, 1.5, 0, .1), (3.95, 1.6, 0, -.1), (3.6, 1.55, .345, .05), (-3.7, .6, 0, .3))]; [box((x, y, .32), (.95, .8, .64), crate, .03, (0, 0, r)) for x, y, r in ((-3.5, 2.6, .1), (-4.4, 2.3, -.2), (4.9, 2.8, .2))]; box((-3.8, 2.5, .95), (.9, .8, .6), crate, .03, (0, 0, .15))
    p = (1.72, -.25); cyl((*p, .75), .04, 1.5, wood); pl = box((p[0], p[1] - .05, 1.55), (1.0, .05, .66), cream, .02); box((p[0], p[1] - .03, 1.55), (1.08, .05, .74), red, .02); [text(s, (p[0], p[1] - .079, z), .2, red) for s, z in (('NO', 1.68), ('ANIMALS', 1.44))]
    X = cast('yng_0', hgt=3.25); O = cast('offW_0', hgt=2.75); M = [(cast(n + 'M_0', hgt=2.7), n) for n in ('polA', 'polB', 'polC', 'polA', 'polC')]; T1 = 20.1; CAM = (0, -9)
    path([(16.6, (1.5, -9.5, 2.0), (-.6, 6, 3.6), 36, 11), (18.8, (.9, -8.0, 1.6), (-.4, 4, 2.3), 38, 8), (20.3, (.25, -5.6, 1.35), (.2, 0, 1.3), 38, 5.6), (21.6, (.2, -5.1, 1.35), (.2, 0, 1.28), 38, 5.1)]); D.birds(9, (-7, 24, 9), 3, (2.6, .4, .1), 5)
    for f in FR:
        t = f / 30; idle(X, f, (-.95, 0), 0, 0, squash(t, T1, .08)); idle(O, f, (.72, .35), 2)
        for k, (o, n) in enumerate(M): u = (t - 16.6) * .13 + k * .17 - .12; pt = g0 + d * u if 0 < u < 1 else Vector((g0.x - u * 1.5, g0.y + u * 6, 0)) if u <= 0 else Vector((0, 0, -9)); march(o, f, tuple(pt + Vector((0, -.02, .03))), k * .2, 1.3)
    def faces(f): t = f / 30; show(X, 'yng_%d' % lid(f, 520, 590, 628) if t < T1 else 'yngW_%d' % two(f, 0, 7) if t < 20.9 else 'yng_%d' % lid(f, 632)); show(O, 'offW_%d' % two(f, 0, 4) if t > 19.3 else 'off_%d' % lid(f, 540)); [show(o, n + 'M_%d' % step(f, k * .2, 1.3)) for k, (o, n) in enumerate(M)]
if name == 'desk': # line 6: he is signed up: rank, number, paybook
    scenery('iran', 'day', 150); tent(-3.9, 6.2, .3); tent(4.2, 6.6, -.3); tent(.2, 9.5, 0, 4, 5, 3); flag(-1.7, 6.8); T1 = 22.3; pap = mat('paper', '#f6ecd2', .8, 0, '#e8d9b4', 4, .5); ink = mat('ink', '#2b2a38', .6); CAM = (0, -6)
    box((.0, -.55, .74), (2.5, .85, .07), wood, .02); [box((x, y, .36), (.09, .09, .72), wood, .01) for x in (-1.13, 1.13) for y in (-.9, -.2)]; box((0, -.93, .6), (2.3, .04, .2), wood, .01)
    def card(x, w, h, lines, m=pap, tc=ink): # upright paper on the desk
        e = empty('card'); e.location = (x, -.72, .79); e.rotation_euler = (-.42, 0, 0); box((0, 0, h / 2), (w, .025, h), m, .012, None, e); [text(s, (0, -.0175, h * z), sz, tc, parent=e, ext=.001) for s, z, sz in lines]; return e
    P1 = card(-.62, .42, .42, (('RANK', .82, .075), ('PRIVATE', .45, .083))); P2 = card(0, .42, .42, (('NUMBER', .82, .075), ('No.', .5, .12), ('_ _ _ _', .27, .08))); P3 = card(.62, .42, .45, (('PAYBOOK', .8, .078), ('WOJTEK', .22, .07)), leather, brass)
    for a, b, r in ((0, 0, .055), (-.075, .06, .024), (-.027, .09, .025), (.027, .09, .025), (.075, .06, .024)): c = cyl((a, -.02, .215 + b), r, .01, brass, 'Y', .002, parent=P3)
    lathe([(.045, 0), (.05, .06), (.03, .07), (.03, .09)], (1.05, -.6, .775), ink, n=20); ST = empty('stamp'); box((0, 0, .03), (.16, .1, .05), wood, .01, None, ST); cyl((0, 0, .12), .025, .16, wood, parent=ST); [box((-1.0, -.5, .785 + .012 * k), (.3, .22, .01), pap, .002, (0, 0, .1 * sin(k * 3))) for k in range(9)]
    X = cast('yng_0', hgt=3.25); C = crew((('off', (.8, .25)), ('polA', (-1.75, 1.2)), ('polB', (1.9, 1.5)))); Tc = (23.95, 24.95, 25.9)
    path([(21.4, (.4, -5.7, 1.45), (0, 0, 1.25), 41, 5.7), (22.8, (.05, -4.8, 1.45), (0, 0, 1.25), 41, 4.8), (23.6, (0, -4.5, 1.8), (0, 0, 1.2), 41, 4.4), (24.4, (0, -4.0, 2.2), (0, -.4, 1.14), 41, 3.6), (26.8, (0, -3.6, 2.2), (0, -.45, 1.1), 41, 3.2)], lambda t: (kick(t, T1, .02), 0)); burst(T1, (-.45, -.1, 1.2), 6, .7)
    for f in FR:
        t = f / 30; idle(X, f, (-.45, .3), 0, .1 * max(0, sin((t - 22.4) * 9)) * (22.4 < t < 23.2), squash(t, T1)); [idle(o, f, p, k + 1) for k, (o, n, p) in enumerate(C)]; [key(e, 'scale', (max(.001, pop(t, t0)),) * 3, f) for e, t0 in zip((P1, P2, P3), Tc)]
        h = .55 * abs(cos((t - 21.4) / .9 * pi / 2)) if t < T1 else .55 * ease((t - T1) / .5); key(ST, 'location', (.1 + .6 * ease((t - T1 - .1) / .6), -.55, .78 + h * (t < T1 + .1) + (0 if t < T1 + .1 else .2 * sin(pi * clamp((t - T1 - .1) / .6)))), f)
    def faces(f): t = f / 30; show(X, 'yng_%d' % lid(f, 655) if t < T1 else 'wojG_%d' % lid(f, 690) if t < 23.3 else 'wojS_%d' % lid(f, 716, 764)); [show(o, n + ('_%d' % lid(f, 660 + 9 * k, 740 + 7 * k) if n == 'off' or t < 22.5 else 'U_%d' % two(f, k) if t < 23.6 else '_%d' % lid(f, 740 + 7 * k))) for k, (o, n, p) in enumerate(C)]
if name in ('cassino', 'carry', 'wait'): # lines 7-9: Monte Cassino
    look('italy'); az = {'cassino': 118, 'carry': 135, 'wait': 140}[name]; light('day', (0, 1), az); HM = mat('monte', '#77805c', .95, 0, '#a79a78', .12, .55, bump=.9, bscale=.7); HF = mat('monteF', '#8f9c8e', 1, 0, '#a5aa98', .06, .5)
    zt = hill(6, 118, 74, 50, HM, 3, .16, 170, .8); ab = zt(0, -.06); scrub(zt, 1500, .5, 1.5); abbey(Vector((ab.x - 1, ab.y, 40.0)), 1.25); [hill(*q) for q in ((-95, 210, 95, 62, HF, 5, 0, 90, .6), (95, 230, 100, 54, HF, 8, 0, 90, .6), (-60, 120, 50, 20, HM, 9, 0, 80, .8))]
    ground(-24, 24, -10, 40); near = lambda: (R.gauss(0, 2.6), R.gauss(-1.8, 2)); stones(18000, near, 30); D.litter(900, near); plants('grass', 900, lambda: (U(-18, 18), U(3, 40)), .6, 1.5); plants('green', 500, lambda: (U(-18, 18), U(3, 40)), .6, 1.4); plants('green', 420, lambda: (R.gauss(0, 2.8), R.gauss(-3.4, 1.1)), .25, .8); poppies(900, lambda: (R.gauss(0, 3), R.gauss(-3.4, 1.0))); poppies(1500, lambda: (U(-14, 14), U(2.5, 16))); [cypress(x, y, h, k) for k, (x, y, h) in enumerate(((-7.5, 16, 6), (-9.2, 18, 7), (9.5, 17, 6.5), (13, 26, 7.5), (-15, 28, 7), (4.5, 34, 6)))]
    smoke = [(b, R.choice((-1, 1)) * U(9, 22) + 1, U(46, 56), U(5, 15)) for b in [A / 30 - 5 + .42 * k for k in range(int(((B - A) / 30 + 5) / .42))]]; old = set(bpy.data.materials); [puff(b, (x, y, z), (.9, 0, 1.1), 6, 2.0, 5.5) for b, x, y, z in smoke]
    for m in set(bpy.data.materials) - old: # battle smoke is grey, not dust-coloured
        for q in m.node_tree.nodes:
            if q.type in ('EMISSION', 'BSDF_TRANSLUCENT'): q.inputs[0].default_value = srgb('#5d5753')
    fx = [(lump(2.8, 0, glow('bang%d' % k, 3), k, 4), R.choice((-1, 1)) * U(9, 19) + 1, U(46, 56), U(3, 8), A / 30 + .4 + .55 * k + U(0, .2)) for k in range(int((B - A) / 17))]
    for o, x, y, z, b in fx:
        for f in FR: u = f / 30 - b; key(o, 'location', (x, y, z), f); key(o, 'scale', (max(.001, 1.5 - 9 * abs(u - .06)) if 0 <= u < .2 else .001,) * 3, f)
if name == 'cassino':
    [sandbags(x, y, n, 3, r) for x, y, n, r in ((-3.2, -2.9, 4, .2), (3.3, -3.1, 4, -.25))]; TR, BO, wh = army_truck((0, 0, 0)); X = cast('woj_0', (-1.05, -.42, 1.02), 3.0); S1 = cast('polB_0', (-1.95, -.1, 1.02), 2.5); S2 = cast('polA_0', (.36, -.6, .92), 1.9); [ride(o, BO) for o in (X, S1, S2)]; TR2, BO2, wh2 = army_truck((0, 0, 0)); S3 = cast('polC_0', (-1.1, -.42, 1.02), 2.6); ride(S3, BO2); V_ = 1.9; CAM = (0, -10)
    path([(26.7, (-.6, -9.8, 1.5), (.6, 14, 6.4), 34, 12), (29.0, (-.3, -8.2, 1.6), (.5, 14, 4.6), 37, 9), (32.4, (.6, -6.6, 1.7), (.6, 14, 2.6), 40, 6.8)], lambda t: (.05 * sum(kick(t, q[4], 1) for q in fx if 0 <= t - q[4] < .4), 0))
    for f in FR:
        t = f / 30; g = t - 26.7
        for T, Bd, w, x0 in ((TR, BO, wh, -6.6), (TR2, BO2, wh2, -.6)): x = x0 + V_ * g * (1 - .06 * g); key(T, 'location', (x, .3, 0), f); key(Bd, 'location', (0, 0, .5 + .035 * abs(sin(t * 9 + x0))), f); key(Bd, 'rotation_euler', (.015 * sin(t * 8 + x0), .02 * sin(t * 11), 0), f); [key(q, 'rotation_euler', x / .47, f, 1) for q in w]
        for k, (o, z) in enumerate(((X, 1.02), (S1, 1.02), (S2, .92), (S3, 1.02))): key(o, 'rotation_euler', (0, .04 * sin(t * 7 + k), .05), f); key(o, 'location', (*o.location[:2], z + .05 * abs(sin(t * 9 + k))), f)
    for k in range(34): tb = 26.2 + k * .17; g = tb - 26.7; [puff(tb, (x0 + V_ * g * (1 - .06 * g) - 1.9, -.6, .1), (.4, U(-.4, 0), .25), 1.1, .45, 1.2) for x0 in ((-6.6,) if k % 2 else (-.6,))]
    def faces(f): t = f / 30; show(X, 'woj_%d' % lid(f, 830, 905) if t < 30.6 else 'wojU_%d' % two(f, 0, 6)); show(S1, 'polB_%d' % lid(f, 850, 930)); show(S2, 'polA_%d' % lid(f, 866)); show(S3, 'polCW_%d' % two(f, 0, 6) if t > 29.6 else 'polC_%d' % lid(f, 820))
if name == 'carry':
    TR, *_ = army_truck((-4.9, 5.6, 0), .45); E1, G1 = howitzer(2.0, 1.5, 2.45); howitzer(7.2, 5.2, 1.35); sandbags(3.4, 2.7, 6, 4, -.1); sandbags(-3.9, -2.4, 5, 2, .25); shells(1.55, .1, 8); D.can(-3.2, 1.8); [ammo(x, y, height(x, y) + z, r) for x, y, z, r in ((-2.9, 3.4, 0, .4), (-2.3, 3.6, 0, .2), (-2.6, 3.5, .345, .3), (-3.5, 3.1, 0, .5), (2.7, .4, 0, .1), (2.7, .4, .345, -.1))]
    X = cast('wojC_0', hgt=3.3); C = crew((('polC', (-3.0, 1.9)), ('polB', (2.45, 2.7)), ('polA', (-1.95, -.1)))); fl = lump(.7, 0, glow('mz', 3.5), 3, 4); T1 = 37.2; CAM = (0, -6.5); FI = (33.1, 35.45, 37.5)
    path([(32.3, (-.9, -6.4, 1.5), (-.7, 3, 1.6), 37, 7.4), (34.3, (-.5, -6.0, 1.35), (-.5, 1.6, 1.5), 39, 6.4), (36.3, (.2, -5.6, 1.25), (.2, 0, 1.35), 40, 5.0), (37.9, (.35, -5.2, 1.3), (.35, 0, 1.35), 41, 4.8)], lambda t: (sum(kick(t, q, .05) for q in FI if 0 <= t - q < .5), 0)); pos = lambda t: (lerp(-.8, .3, clamp((t - 34.4) / 3.0)), lerp(2.9, -.6, clamp((t - 34.4) / 3.0)))
    mz = E1.location + Vector((cos(2.45) * 2.1, sin(2.45) * 2.1, 1.75)); [burst(q, tuple(mz), 6, 1.6) for q in FI]
    for f in FR:
        t = f / 30; mv = 34.4 < t < 37.4; march(X, f, pos(t), 0, 1.7) if mv else idle(X, f, pos(t), 0, 0, squash(t, 34.35, .1)); [idle(o, f, p, k + 1) for k, (o, n, p) in enumerate(C)]; q = next((t - z for z in FI if 0 <= t - z < .6), 9); key(fl, 'location', mz, f); key(fl, 'scale', (1.6,) * 3 if q < .08 else (.001,) * 3, f); key(G1, 'location', (-.05 - .3 * exp(-9 * q) * cos(.32), 0, .98 - .3 * exp(-9 * q) * sin(.32)), f)
    [puff(34.4 + k * .3, (*pos(34.4 + k * .3), .05), (0, 0, .25), .6, .4, .8) for k in range(10)]
    def faces(f): t = f / 30; show(X, 'wojC_%d' % step(f, 0, 1.7) if 34.4 < t < 37.4 else 'wojC_0' if t > 34.3 else 'woj_%d' % lid(f, 985, 1015)); [show(o, n + ('O_%d' % lid(f, 1075 + 9 * k) if t > 34.9 + .35 * k else '_%d' % lid(f, 990 + 11 * k))) for k, (o, n, p) in enumerate(C)]
if name == 'wait': # line 9: did that really happen?
    sandbags(-1.6, 2.2, 5, 3, .1); sandbags(2.9, 2.6, 4, 3, -.1); Q = cast('polB_0', hgt=2.75); X = cast('wojC_0', hgt=3.2, flip=False); CAM = (0, -4)
    path([(37.8, (.1, -3.7, 1.4), (0, 0, 1.4), 45, 3.7), (38.3, (0, -2.7, 1.42), (0, 0, 1.38), 48, 2.7), (39.5, (0, -2.45, 1.42), (0, 0, 1.38), 48, 2.45)], lambda t: (0, .07 * ease((t - 37.9) / .45)))
    for f in FR: t = f / 30; idle(Q, f, (-.1, 0), 0, 0, squash(t, 37.95, .1)); march(X, f, (lerp(2.6, -1.7, (t - 37.8) / 1.7), 1.7), 0, 1.7)
    def faces(f): show(Q, 'polBO_%d' % lid(f, 1160) if f > 1138 else 'polB_0'); show(X, 'wojC_%d' % step(f, 0, 1.7))
if name == 'argue': # line 10: the witness against the officer, the bear in the middle
    scenery('italy', 'day', 140); camp(); [cypress(x, y, h, k) for k, (x, y, h) in enumerate(((-7, 20, 7), (7.5, 23, 7.5), (12, 21, 6)))]; hz = mat('far', '#8f9c8e', 1, 0, '#a5aa98', .06, .5); [hill(x, 200, 90, h, hz, k, 0, 80, .5) for k, (x, h) in enumerate(((-90, 44), (20, 34), (110, 50)))]
    X = cast('woj_0', hgt=3.1); P_ = cast('polA_0', hgt=2.75); O = cast('off_0', hgt=2.8); C = crew((('polB', (-2.6, 2.2)), ('polC', (2.6, 2.3)))); T1, T2 = 41.4, 42.95
    path([(39.4, (0, -6.4, 1.45), (0, 0, 1.3), 42, 6.4), (41.2, (0, -5.6, 1.4), (0, 0, 1.3), 42, 5.6), (42.0, (-.95, -4.2, 1.45), (-.75, 0, 1.36), 42, 4.2), (42.8, (-.95, -4.0, 1.45), (-.75, 0, 1.36), 42, 4.0), (43.6, (.95, -4.1, 1.45), (.75, 0, 1.36), 42, 4.1), (44.6, (.95, -3.8, 1.45), (.75, 0, 1.36), 42, 3.8), (45.8, (.5, -4.4, 1.42), (.4, 0, 1.33), 42, 4.4)], lambda t: (kick(t, 45.1, .02), 0))
    for f in FR: t = f / 30; a = T1 < t < T2 or t < 40.6; b = t > 44.6 or 40.2 < t < T1; idle(X, f, (0, .75), 0); pose(P_, f, (-1.12, 0), .1 * abs(sin(t * 10)) * a, .05 * sin(t * 10) * a); pose(O, f, (1.15, 0), .05 * abs(sin(t * 9)) * b, .04 * sin(t * 9) * b); [idle(o, f, p, k + 3) for k, (o, n, p) in enumerate(C)]
    def faces(f): t = f / 30; a = T1 < t < T2 or t < 40.6; b = t > 44.6 or 40.2 < t < T1; show(P_, 'polAU_%d' % two(f, 0, 4) if a else 'polA%s_%d' % ('O' if t > 45 else '', lid(f, 1240, 1318))); show(O, 'offW_%d' % two(f, 0, 4) if b else 'off_%d' % lid(f, 1200, 1270, 1310)); show(X, 'woj%s_0' % ('L' if a or 40.6 < t < 40.9 else 'R') if lid(f, 1222, 1290, 1340) == 0 else 'woj_%d' % lid(f, 1222, 1290, 1340)); [show(o, n + '_%d' % lid(f, 1210 + 17 * k, 1330 - 21 * k)) for k, (o, n, p) in enumerate(C)]
if name == 'badge': # line 11: the badge of a bear carrying a shell
    scenery('italy', 'day', 145); camp(); hz = mat('far', '#8f9c8e', 1, 0, '#a5aa98', .06, .5); [hill(x, 200, 90, h, hz, k + 4, 0, 80, .5) for k, (x, h) in enumerate(((-90, 44), (20, 34), (110, 50)))]; [cypress(x, y, h, k) for k, (x, y, h) in enumerate(((-7, 20, 7), (7.5, 23, 7.5)))]
    st = mat('quay', '#cfc4ae', .85, 0, '#ada28e', 2, .6, bump=.4, bscale=10, grime=.8); box((0, .5, .16), (3.0, 1.4, .32), st, .04); box((0, .55, .42), (2.4, 1.1, .22), st, .04); [cyl((x, .62, 1.65), .07, 2.5, wood, rot=(0, r, 0)) for x, r in ((-.75, .12), (.75, -.12))]; T1 = 48.32; CAM = (0, -6)
    BD = empty('badge'); BD.location = (0, .3, 2.0); cyl((0, .06, 0), 1.03, .12, brass, 'Y', .03, 64, BD); b = cast('badge', (0, 0, 0), 2.17); b.parent = BD; b.location = (0, -.012, -1.085); n = 22; me = bpy.data.meshes.new('drape'); me.from_pydata([((-1.12 + 2.24 * i / n) * (1 + .12 * (1 - j / n)), -.12 - .05 * sin(i * 1.7) * (1 - .6 * j / n) - .05, 1.2 - 2.45 * (1 - j / n)) for j in range(n + 1) for i in range(n + 1)], [], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]); DR = obj('drape', me, mat('drape', '#a83a30', .8, 0, '#8e2f28', 5, .5, bump=.4, bscale=130), smooth=True)
    X = cast('woj_0', hgt=2.9); C = crew((('polC', (-2.4, 1.3)), ('polA', (1.2, -.7)), ('polB', (2.3, 1.2))), 2.6); CF = [(box((0, 0, 0), (.07, .004, .045), [white, red, brass][k % 3], .001), U(-3, 3), U(-2.6, .8), U(0, 1.2), U(.7, 1.3)) for k in range(80)]
    path([(45.7, (.5, -7.6, 1.5), (0, 0, 1.45), 41, 7.4), (47.9, (.2, -6.4, 1.6), (0, 0, 1.5), 41, 6.4), (49.0, (0, -5.9, 1.65), (0, 0, 1.55), 42, 6.0), (50.4, (0, -5.0, 1.65), (0, 0, 1.55), 42, 5.1)]); burst(T1 + .25, (0, -.5, .5), 7, 1.)
    for f in FR:
        t = f / 30; u = max(0, t - T1); key(DR, 'location', (.25 * u, (.3 - 1.6 * min(u, .35)), 2.0 - 4.9 * u * u if u < 1 else -9), f); key(DR, 'rotation_euler', (-1.1 * min(u, .8), .3 * u, 0), f); key(BD, 'scale', (1 + squash(t, T1 + .12, .1),) * 3, f); idle(X, f, (-1.12, -.8), 0); [idle(o, f, p, k + 1, .16 * abs(sin(t * 8 + k)) * (t > T1 + .2)) for k, (o, n, p) in enumerate(C)]
        for c, x, y, d, v in CF: g = max(0, t - T1 - .15 - d); key(c, 'location', (x + .3 * sin(g * 3 + x), y, 5.2 - v * g if g > 0 else 25), f); key(c, 'rotation_euler', (g * 6 * v, g * 4, x), f)
    def faces(f): t = f / 30; show(X, 'wojU_%d' % two(f) if t > T1 + .5 else 'wojO_%d' % lid(f, 1462) if t > T1 else 'wojR_0'); [show(o, n + ('U_%d' % two(f, k) if t > T1 + .15 else '_%d' % lid(f, 1390 + 14 * k))) for k, (o, n, p) in enumerate(C)]
if name == 'stripes': # line 12: Corporal Wojtek
    scenery('italy', 'golden', 120); camp(); [cypress(x, y, h, k) for k, (x, y, h) in enumerate(((-7, 20, 7), (7.5, 23, 7.5)))]; hz = mat('far', '#8f9c8e', 1, 0, '#a5aa98', .06, .5); [hill(x, 200, 90, h, hz, k, 0, 80, .5) for k, (x, h) in enumerate(((-90, 44), (20, 34), (110, 50)))]
    X = cast('woj_0', hgt=3.25); C = crew((('polA', (-1.75, .9)), ('polC', (1.75, .9)), ('polB', (-2.7, 2.1)), ('polA', (2.75, 2.1)), ('off', (.05, 2.6)))); T1 = 51.75; gold = mat('gold', '#ffc93c', .25, .6, '#f0a92a', 6, .5, coat=.5); CV = empty('chev'); CAM = (0, -5); hit = Vector((-.62, -.14, 1.14)); D.log(3.9, 3, 1.5, .2)
    for k in range(2): q = plate([(-.5, .3), (0, -.08), (.5, .3), (.5, .1), (0, -.28), (-.5, .1)], -.05, .05, gold, .02); q.parent = CV; q.location = (0, 0, -.36 * k)
    path([(50.3, (.4, -5.4, 1.3), (0, 0, 1.35), 42, 5.4), (51.6, (0, -4.6, 1.35), (0, 0, 1.4), 42, 4.6), (52.4, (-.1, -3.7, 1.35), (-.08, 0, 1.28), 43, 3.7), (53.1, (-.1, -3.5, 1.35), (-.08, 0, 1.28), 43, 3.5)], lambda t: (kick(t, T1, .03), 0)); burst(T1, tuple(hit), 7, .6)
    for f in FR: t = f / 30; idle(X, f, (0, 0), 0, 0, squash(t, T1)); [idle(o, f, p, k + 1) for k, (o, n, p) in enumerate(C)]; u = ease((t - 51.35) / .4) ; key(CV, 'location', L3((0, -.6, 2.35 + .05 * sin(t * 4)), hit, u) if t < T1 else (0, 0, -9), f); key(CV, 'scale', (max(.001, pop(t, 50.45)) * lerp(.85, .16, u),) * 3, f); key(CV, 'rotation_euler', .5 * sin(t * 3) * (1 - u), f, 2)
    def faces(f): t = f / 30; show(X, 'corS_%d' % lid(f, 1580) if t > 52.25 else 'corG_0' if t > T1 else 'wojO_%d' % lid(f, 1530)); [show(o, n + ('_%d' % lid(f, 1540) if n == 'off' else 'S_%d' % lid(f, 1524 + 9 * k))) for k, (o, n, p) in enumerate(C)]
if name in ('zoo', 'friends', 'end'): # lines 13-15: Edinburgh Zoo
    scenery('zoo', 'day' if name != 'end' else 'golden', {'zoo': 140, 'friends': 214, 'end': 122}[name]); cr = mat('crag', '#6e6a5c', .95, 0, '#7f8a5c', .12, .5, bump=1, bscale=.6); zt = hill(-2, 92, 42, 20, cr, 6, .3, 120, .7); castle(Vector((-3, 90, 13.2)), 1.75); hz = mat('far', '#8fa598', 1, 0, '#a3b3a0', .06, .5); [hill(x, 230, 100, h, hz, k, 0, 80, .5) for k, (x, h) in enumerate(((-100, 34), (60, 40), (150, 30)))]
    K.leafA, K.leafB = leafmat('leafC', '#5f8f42', '#8ab552'), leafmat('leafD', '#47703a', '#6f9446'); [gum(on(x, y), s, k + 3) for k, (x, y, s) in enumerate(((-9, 17, 1.5), (9.5, 19, 1.6), (14, 27, 1.7), (-15, 28, 1.7)))]; [D.shrub(x, y, r, k) for k, (x, y, r) in enumerate(((-4.6, 6.5, .8), (4.9, 6.9, .9), (6.4, 6.2, .7), (-6.2, 7.0, .7)))]
    gr = mat('zrock', '#a39a88', .9, 0, '#7f7768', 2, .6, bump=.7, bscale=9, grime=.7); [(setattr(o, 'location', on(x, y, r * .25)), setattr(o, 'rotation_euler', (0, 0, k))) for k, (x, y, r) in enumerate(((-3.4, 3.7, .95), (-2.3, 4.5, 1.2), (3.3, 4.1, 1.1), (2.3, 5.0, .9), (4.3, 3.2, .6))) for o in (lump(r, .35, gr, k + 2, 4, (1.2, 1, .8)),)]
if name == 'zoo':
    banner(0, 2.9, 'EDINBURGH ZOO', 3.7, .36, 3.15); ironfence(-1.7, -7.2, -1.35, 1.2); ironfence(-1.7, 1.35, 7.2, 1.2); X = cast('corW_0', hgt=3.2); D.pot(-1.55, -2.1); D.pot(1.55, -2.1); C = [(cast(n + '_0', hgt=2.6), n, p) for n, p in (('oldB', (-2.3, -1.0)), ('oldC', (2.35, -1.0)))]; CAM = (0, -8); [o.__setattr__('location', on(*p)) for o, n, p in C]
    path([(52.9, (1.3, -9.8, 3.0), (-.4, 10, 3.6), 44, 10), (54.8, (.5, -7.4, 1.7), (-.05, 2, 1.85), 38, 7.6), (56.7, (0, -6.0, 1.5), (0, 1, 1.65), 39, 6.0)])
    for f in FR: t = f / 30; idle(X, f, (0, 0), 0, .08 * abs(sin(t * 7)) * (t > 54.2)); [idle(o, f, p, k + 1) for k, (o, n, p) in enumerate(C)]
    def faces(f): t = f / 30; show(X, 'corW_%d' % two(f, 0, 6) if t > 54.2 else 'cor_%d' % lid(f, 1602)); [show(o, n + '_%d' % lid(f, 1625 + 12 * k, 1680)) for k, (o, n, p) in enumerate(C)]
if name == 'friends':
    ironfence(-.55, -7.2, 7.4, 1.0); X = cast('cor_0', hgt=3.2); C = [(cast(n + 'W_0', hgt=2.7), n, p) for n, p in (('oldA', (-1.25, -1.15)), ('oldB', (1.75, -1.2)), ('oldC', (.75, -1.1)))]; T0, T1, T2 = 61.35, 62.05, 62.3; CAM = (0, -7); XP = (-.2, .95); rk = lump(1.5, .1, gr, 4, 4, (1.3, .8, .33)); rk.location = (.1, 1.15, .02); top = .46
    path([(56.6, (-.6, -7.6, 1.7), (0, 0, 1.5), 41, 7.0), (58.8, (0, -6.3, 1.55), (0, 0, 1.42), 41, 5.7), (60.6, (.1, -5.7, 1.5), (0, 0, 1.38), 41, 5.1), (62.0, (0, -5.9, 1.5), (0, 0, 1.4), 41, 6.6), (63.2, (0, -5.0, 1.45), (0, 1, 1.35), 42, 5.9)], lambda t: (kick(t, T1, .03), .015 * sin(t * 9) * (t > T2))); burst(T1, (.75, .6, .5), 6, .9); [puff(T2 + .1 * k, (U(-.6, 1.0), .7, .1), (U(-.8, .8), -.2, .3), .8, .5, .8) for k in range(9)]
    for f in FR:
        t = f / 30; w = sin(t * 10) * (t > T2); pose(X, f, (XP[0] - .25 * ease((t - T1) / .3) + .1 * w, XP[1]), top + .06 * abs(w), .1 * w + .02 * sin(t * 2), squash(t, T1, .08)); walk_ = clamp((t - 56.6) / 1.0)
        for k, (o, n, p) in enumerate(C):
            q = Vector((*p, 0)) + Vector(((-1.4 if k == 0 else 1.4) * (1 - walk_), -.8 * (1 - walk_), 0))
            if n == 'oldC' and t > T0: u = clamp((t - T0) / (T1 - T0)); pose(o, f, (lerp(p[0], .8, u) + .1 * w, lerp(p[1], .75, u)), 1.5 * 4 * u * (1 - u) * 0.9 + top * u + .05 * abs(w), -.5 * sin(pi * u) + .12 * w, squash(t, T1, .15))
            elif walk_ < 1: march(o, f, (q.x, q.y), k * .3)
            else: idle(o, f, p, k, .12 * abs(sin(t * 8 + k)) * (t > T1))
    def faces(f):
        t = f / 30; show(X, 'corU_%d' % two(f, 0, 4) if t > T1 else 'corW_%d' % two(f, 0, 6) if 57.4 < t < 59 else 'corG_%d' % lid(f, 1790, 1815)); [show(o, n + ('M_%d' % step(f, k * .3) if t < 57.6 else 'W_%d' % two(f, k, 6) if t < 58.9 + .2 * k else 'U_%d' % two(f, k, 4) if t > T0 - .1 * (n == 'oldC') else 'O_0' if 59.4 + .5 * k < t < 59.9 + .5 * k else '_%d' % lid(f, 1775 + 9 * k))) for k, (o, n, p) in enumerate(C)]
if name == 'end': # line 15: a bear in a zoo, or a soldier they served with
    ironfence(1.55, -7.2, 7.4, 1.0); T1 = 65.55; X = cast('yng_0', hgt=3.25); C = crew([('oldA', (-1.4, .45)), ('oldB', (1.4, .45)), ('oldC', (-2.3, 1.1)), ('oldA', (2.35, 1.1))])
    path([(63.0, (0, -4.3, 1.3), (0, 0, 1.25), 43, 4.3), (65.2, (0, -4.7, 1.3), (0, 0, 1.27), 42, 4.7), (66.0, (0, -5.4, 1.3), (0, 0, 1.35), 41, 5.4), (68.1, (0, -6.3, 1.35), (0, 0, 1.6), 41, 6.3)], lambda t: (kick(t, T1, .02), 0)); burst(T1, (0, -.15, .8), 9, .9); [burst(T1, (p[0], p[1] - .1, .8), 5, .7) for _, _, p in C]
    for f in FR: t = f / 30; idle(X, f, (0, 0), 0, 0, squash(t, T1)); [idle(o, f, p, k + 1, 0, squash(t, T1, .12)) for k, (o, n, p) in enumerate(C)]
    def faces(f): t = f / 30; show(X, 'corS_%d' % lid(f, 1992, 2024) if t > T1 else 'yng_%d' % lid(f, 1912, 1948)); [show(o, 'pol' + n[3] + 'S_%d' % lid(f, 1985 + 8 * k) if t > T1 else n + '_%d' % lid(f, 1905 + 9 * k, 1950)) for k, (o, n, p) in enumerate(C)]

next(n for n in S.world.node_tree.nodes if n.type == 'MAPPING').inputs['Location'].default_value = (U(0, 9), U(0, 9), U(0, 3)) # other clouds in every scene
straighten(); engine(W, SPP); fr_ = sys.argv[5] if len(sys.argv) > 5 else None
frames = [int(x) for x in fr_.split(',')] if fr_ and ',' in fr_ else range(int(fr_), int(sys.argv[6]), int(sys.argv[7])) if fr_ and len(sys.argv) > 6 else [int(fr_)] if fr_ else range(A, B)
for f in frames:
    p = f'{out}/{f:04d}.png'
    if os.path.exists(p): continue
    t1 = time.time(); S.frame_set(f); faces(f); q_ = f'{out}/.{f:04d}.png'; S.render.filepath = q_; bpy.ops.render.render(write_still=True); os.replace(q_, p); print('FRAME', name, f, round(time.time() - t1, 1), flush=True)

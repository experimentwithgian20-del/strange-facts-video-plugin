# Every shot of "The Army That Lost to Birds". Frames are global (30 fps, voice-timed); shot 1 is the approved test (anim.py).
# usage: python shots.py <shot> <outdir> <width> <samples> [first last step | f,f,f]   existing frames are skipped
import sys, os, time, random, math
from math import sin, cos, pi, radians, exp
import kit as K
from kit import *
SHOTS = {'herd': (121, 276), 'crops': (276, 331), 'beg': (331, 381), 'army': (381, 505), 'range': (505, 573), 'ambush': (573, 696), 'jam': (696, 732), 'chase': (732, 880), 'wait': (880, 920), 'split': (920, 1156), 'chicken': (1156, 1228), 'race': (1228, 1318),
         'home': (1318, 1467), 'fine': (1467, 1502), 'emusfine': (1502, 1563), 'arms': (1563, 1690)}
name, out, W, SPP = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); A, B = SHOTS[name]
S.frame_start, S.frame_end = A, B; R = random.Random(sum(map(ord, name))); K.R = R; FR = range(A - 1, B + 2); U = R.uniform
lid = lambda f, *b: next(((1, 2, 2, 1)[f - x] for x in b if 0 <= f - x < 4), 0)
kick = lambda t, t0, amp=.03: amp * exp(-7 * (t - t0)) * (1 if int(t * 30) % 2 else -1) if t >= t0 else 0
def path(keys, extra=None):
    """camera keys [(time, pos, target, mm, focus)], smooth glide between them"""
    for f in FR:
        t = f / 30; i = max(0, min(len(keys) - 2, sum(t >= k[0] for k in keys) - 1)); a, b = keys[i], keys[i + 1]; k = ease((t - a[0]) / (b[0] - a[0])); e = extra(t) if extra else (0, 0); K.lens(f, L3(a[1], b[1], k), L3(a[2], b[2], k) + Vector((0, 0, e[0])), lerp(a[3], b[3], k), lerp(a[4], b[4], k), e[1])
def yaw_to(o, c): o.rotation_euler[2] = face(o.location, Vector(c))
def horizon(fwd=(0, 1), d=190):
    """mesas and gum trees beyond the stage along the view"""
    f = Vector((*fwd, 0)).normalized(); r = Vector((f.y, -f.x, 0))
    for a, b, w, h, s in ((1, .24, 46, 34, 1), (1.2, -.28, 62, 40, 2), (1.36, .02, 40, 25, 3), (1.15, .62, 50, 30, 4), (1.1, -.7, 52, 32, 5)): mesa(f * d * a + r * d * b, w, h, s)
def trees(P): [gum(on(x, y), s, k + 3) for k, (x, y, s) in enumerate(P)]
faces = lambda f: None
NEAR = {'herd': (0, -2.4), 'crops': (.4, -.6), 'beg': (0, -7.4), 'army': (0, -4.6), 'range': (0, -2.6), 'ambush': (0, -2.4), 'jam': (0, -.4), 'wait': (0, -1.4), 'split': (0, -4), 'chicken': (0, -3), 'home': (0, -4.6), 'fine': (0, -1.6), 'emusfine': (0, -2.2), 'arms': (0, -6)}
def gravel():
    if name in NEAR: x, y = NEAR[name]; stones(15000, lambda: (x + R.gauss(0, 1.9), y + R.gauss(0, 1.7)), 9)

if name in ('herd', 'crops'):
    bite = lambda x, y: name == 'crops' and ((x + .2) / 3.4) ** 2 + ((y - 4.6) / 2.0) ** 2 < 1
    ground(-22, 22, -10, 20); stones(9000, lambda: (U(-9, 9), U(-6, 4)))
    def field():
        while True:
            y = 3.9 + 46 * R.random() ** (1.5 if name == 'crops' else 1.15); x = U(-1, 1) * (7 + y * .75)
            if math.hypot(x + 6, y - 34) > 7.5 and not bite(x, y): return x, y
    plants('wheat', 30000 if name == 'herd' else 15000, field, .8, 1.2); plants('grass', 260, lambda: (U(-12, 12), R.choice((U(2.3, 3.4), U(-5, -1.6)))), .5, 1.2)
    house(-6, 34, .25); FAN = windmill(7, 30, .2 - pi / 2); trees(((13, 38, 1.5), (-17, 40, 1.6), (3, 52, 1.5), (-9, 58, 1.7))); horizon(); light('day', (0, 1))
if name == 'herd': # line 2: the herd pours over the farm, first birds jump the fence into the lens
    fence(3.4); path([(4.0, (3.2, -9.5, 8.6), (0, 20, .5), 34, 16), (7.6, (1.0, -5.4, 2.5), (-.2, 10, 1.55), 37, 8), (9.4, (.8, -5.0, 2.3), (-.2, 10, 1.5), 37, 6)])
    E = []
    for i in range(150):
        lead = i < 7; side = not lead and i % 5 < 2; x1 = (-2.6, 1.9, -.4, 3.3, -4.4, .9, -1.6)[i] if lead else U(-11, 11); y1 = (-.6, .5, 1.3, 1.7, 1.2, 2.3, 2.9)[i] if lead else 4.6 + 40 * R.random() ** 1.2
        fl = R.random() < .5; E.append((cast('emuR_0' if side else 'emu_10', hgt=2.85 * U(.92, 1.08), flip=fl), x1, y1, side, fl, U(0, 1), U(5, 7.5)))
    for f in FR:
        t = f / 30; key(FAN, 'rotation_euler', t * 2.6, f, 0)
        for o, x1, y1, side, fl, ph, v in E:
            g = max(0, (7.5 if y1 < 3.4 else 8.6) - t); y = y1 + v * g; x = x1 * (1 + .02 * (y - y1)) + (g * 1.6 * (1 if fl else -1) if side else .25 * sin(t * 2 + ph * 9)); j = abs(sin((t * 2.6 + ph) * pi)) * (0 if side else .3); z = height(x, y) + (.4 if y > 3.7 else 0) + j
            if abs(y - 3.4) < 1.5: z += 1.15 * (1 - ((y - 3.4) / 1.5) ** 2)
            if f % 2 or f in (A, B) or y < 9: key(o, 'location', (x, y, z), f); key(o, 'rotation_euler', (0, .07 * sin((t * 2.6 + ph) * pi), face((x, y), Vector((.8, -5.2)))), f)
    for k in range(20): puff(6.4 + k * .13, (U(-4, 4), U(1.4, 2.6), .1), (U(-.4, .4), -.7, .2), 1.5, .5, 1.3)
    def faces(f):
        t = f / 30
        for i, (o, *_, ph, v) in enumerate(E): side = E[i][3]; show(o, 'emuR_%d' % (int((t * 2.6 + ph) * 8) % 8) if side else 'emu_1%d' % lid(f, A + 12 + i * 5 % 140))
if name == 'crops': # line 3a: eating the crop, one bird simply walks through the fence
    fence(3.2, gap=(-1.3, 1.3)); path([(9.1, (1.0, -3.6, 1.25), (-.1, 4, 1.2), 38, 6.4), (11.2, (.5, -2.5, 1.15), (-.1, 4, 1.2), 40, 4.4)], lambda t: (kick(t, 10.45), 0))
    P = [cast('emuP_0', on(x, y), 2.75, fl) for x, y, fl in ((-2.1, 4.5, False), (1.9, 5.0, True), (-.5, 6.0, True), (3.0, 3.9, True))]; Q = cast('emu_10', hgt=2.75)
    for o in P: yaw_to(o, (0.7, -3))
    po = box((-.2, 2.6, .12), (.11, 1.35, .11), wood, .02); st = [tuft(wheatM, 5, .55, .1, .005, True, 30 + k) for k in range(12)]
    for f in FR:
        t = f / 30; u = ease((t - 9.5) / 1.1); y = lerp(4.6, 1.35, u); j = .16 * abs(sin(t * 9)) * (0 < u < 1); key(Q, 'location', (-.1, y, height(-.1, y) + j), f); key(Q, 'rotation_euler', (0, .06 * sin(t * 9) * (0 < u < 1), face((-.1, y), Vector((.7, -3)))), f)
        fall = clamp((t - 10.25) / .22) ** 2; key(po, 'location', (-.2, 3.2 - .62 * fall, lerp(.62, .1, fall)), f); key(po, 'rotation_euler', (radians(90) - radians(88) * fall, 0, .1 * fall), f)
        for k, o in enumerate(st): t0 = 9.25 + k * .15; g = max(0, t - t0); key(o, 'location', (-2 + (k % 4) * 1.35 + (k % 3 - 1) * g, 4.3 - .7 * g, 1.0 + 2.6 * g - 4.9 * g * g if g > 0 else -3), f); key(o, 'rotation_euler', (7 * g, 5 * g, k), f)
    for k in range(6): puff(10.45, (-.9 + k * .3, 2.4, .05), ((k - 2.5) * .5, -.7, .2), 1.0, .6, .9)
    def faces(f): [show(o, 'emuP_%d' % (int(f / 3 + i * 1.7) % 4)) for i, o in enumerate(P)]; show(Q, 'emu_1%d' % lid(f, 318))
if name == 'beg': # line 3b: farmers begging on the veranda steps
    ROAD[0] = False; ground(); stones(9000, lambda: (U(-6, 6), U(-7, -4.6) if R.random() < .5 else U(-9, 2)), 10); house(0, 0); light('day', (0, 1), 150); plants('grass', 60, lambda: (R.choice((-1, 1)) * U(3.6, 7), U(-6, -1)), .6, 1.4); plants('wheat', 9000, lambda: (R.choice((-1, 1)) * U(6.2, 16), U(-3, 14)), .8, 1.2); trees(((8, 10, 1.4), (-9, 12, 1.5))); horizon()
    path([(11.0, (.5, -11.4, 1.35), (0, -4, 1.6), 44, 6.4), (12.9, (.1, -10.0, 1.3), (0, -4, 1.5), 45, 4.9)]); F = [cast('farmer%s_0' % k, on(x, y), h) for k, x, y, h in (('A', -1.25, -4.9, 2.55), ('B', 0, -5.6, 2.75), ('C', 1.3, -4.95, 2.6))]; box((0, -4.55, .06), (2.2, .5, .12), wood)
    e = cast('emuP_0', on(2.75, -5.6), 2.5, True); e2 = cast('emuW_0', on(-3.0, -4.6), 2.5)
    for f in FR: t = f / 30; [(key(o, 'location', (*o.location[:2], height(*o.location[:2]) + .13 * abs(sin(t * 8 + k * 1.1))), f), key(o, 'rotation_euler', (0, .05 * sin(t * 8 + k), face(o.location, Vector((.2, -10)))), f)) for k, o in enumerate(F)]
    def faces(f): [show(o, 'farmer%s_%d' % ('ABC'[k], (f // 4 + k) % 2)) for k, o in enumerate(F)]; show(e, 'emuP_%d' % (f // 3 % 4))
if name == 'army': # line 4: a major, two soldiers, two guns, ten thousand bullets
    ground(-16, 16, -9, 12); stones(12000, lambda: (U(-6, 6), U(-6, 5))); fence(5.6); plants('wheat', 12000, lambda: (U(-20, 20), U(6.2, 32)), .8, 1.2); plants('grass', 70, lambda: (R.choice((-1, 1)) * U(2.9, 8), U(-3, 5)), .6, 1.4); trees(((9, 24, 1.5), (-12, 27, 1.6), (1, 44, 1.5))); horizon(); light('day', (0, 1))
    TR, BO, wh, _ = truck(); TR.location = (1.1, 3.1, 0); g1 = lewis((-1.35, -2.45, .5), (0, -.05, -2.72)); g2 = lewis((1.35, -2.45, .5), (0, -.05, -.42)); [ammo(x, y, height(x, y), z) for x, y, z in ((-1.5, -2.45, .3), (1.5, -2.45, -.3))]
    pile = [(-.75, 0), (.0, .05), (.75, -.02), (-.4, .36, 1), (.38, .36, 1), (0, .72, 2)]; [ammo(3.3 + p[0], -4.0 + .0, height(3.3, -4) + (p[1] if len(p) > 2 else 0), U(-.08, .08)) for p in pile]
    it = [(on(3.1 + r * cos(a), -5.0 + .55 * r * sin(a), .016 + max(0, .16 - .16 * r)), U(0, 6.3), U(-.3, .3), 1.35) for r, a in ((1.25 * R.random() ** .7, U(0, 2 * pi)) for _ in range(520))]
    for q in round_(): [q.modifiers.remove(m) for m in list(q.modifiers)]; scatter('rounds', q, it)
    M = [(cast('majorM_0'), 0, -1.7, 'major'), (cast('soldierM_0'), -1.2, -.9, 'soldier'), (cast('gunnerM_0'), 1.2, -.9, 'gunner')]; stop = 14.45
    path([(12.6, (-.5, -7.4, 1.35), (0, 0, 1.45), 38, 6.0), (15.2, (.15, -6.9, 1.35), (.05, 0, 1.4), 41, 5.2), (16.0, (3.0, -8.4, 1.15), (3.2, -4, .8), 43, 4.0), (17, (3.05, -7.9, 1.05), (3.2, -4, .8), 44, 3.6)])
    for f in FR:
        t = f / 30
        for k, (o, x, y, _n) in enumerate(M): g = max(0, stop - t); yy = y + 1.15 * g; key(o, 'location', (x, yy, height(x, yy) + .05 * abs(sin(t * 2 * pi * 1.6)) * (g > 0)), f); key(o, 'rotation_euler', (0, .03 * sin(t * 2 * pi * 1.6) * (g > 0), face((x, yy), Vector((0, -7)))), f)
    def faces(f):
        t = f / 30; st = int(t * 1.6 * 8) % 8
        for k, (o, _x, _y, n) in enumerate(M): show(o, n + 'M_%d' % st if t < stop else {'major': 'majorS_%d' % lid(f, 446), 'soldier': 'soldier_0%d' % lid(f, 452), 'gunner': 'gunner_%d' % lid(f, 448)}[n])
if name == 'range': # line 5: bullets drop short, the birds stroll on
    ROAD[0] = False; ground(-20, 20, -8, 34); stones(12000, lambda: (lambda y: (U(-1, 1) * (3 + y * .5), y - 5))(15 * R.random() ** 1.4)); plants('grass', 160, lambda: (lambda y: (U(-1, 1) * (4 + y * .5), y))(U(-2, 28)), .6, 1.5); trees(((10, 40, 1.5), (-11, 44, 1.6))); horizon(); light('day', (0, 1))
    path([(16.7, (.9, -5.6, 1.35), (.2, 6, 1.6), 48, 6.2), (19.2, (.2, -4.9, 1.25), (0, 6, 1.55), 50, 5.6)]); E = [cast('emuW_0', hgt=h, flip=fl) for h, fl in ((2.8, False), (2.65, False), (2.75, True), (2.5, False))]; X = ((-1.35, .2, .55), (-.2, 2.6, .4), (1.45, .6, -.45), (.9, 4.2, .4))
    g = lewis((.35, 27.5, .95), (0, -.1, -pi / 2)); ammo(.35, 27.7, .2); sold = [cast(n, on(x, 28.4), 2.7) for n, x in (('gunnerJ_0', .3), ('soldier_s', 1.7), ('majorS_0', -1.2))]; [yaw_to(o, (0, -5)) for o in sold]
    line = [box((-9 + k * .9, 8.6, height(-9 + k * .9, 8.6) + .03), (.62, .3, .03), emit('ln', '#ff5a3c', 5), .004) for k in range(21)]; fl = lump(.35, .5, emit('mz', '#ffd27a', 14), 3, 3, (1, 1.6, 1)); hits = [(16.95 + k * .16, U(-3, 3), U(8.8, 12)) for k in range(12)]
    for f in FR:
        t = f / 30; [(key(o, 'location', (x + v * (t - 17.8), y, height(x, y)), f), key(o, 'rotation_euler', face((x, y), Vector((.4, -5))), f, 2)) for o, (x, y, v) in zip(E, X)]; key(fl, 'location', (.35, 26.3, .97), f); on_ = any(0 <= t - h[0] < .07 for h in hits); key(fl, 'scale', (1.0,) * 3 if on_ else (.001,) * 3, f)
    [puff(tb, (x, y, .05), (0, 0, .8), .9, 1.1, .8) for tb, x, y in hits]
    def faces(f): [show(o, 'emuW_%d' % (int((f / 30 * 1.1 + i * .3) * 8) % 8)) for i, o in enumerate(E)]
if name == 'ambush': # line 6a: three hats in a bush, a thousand emus behind them
    ROAD[0] = False; ground(-18, 18, -7, 26); stones(8000, lambda: (U(-5, 5), U(-5, 2.5)), 14); plants('grass', 90, lambda: (U(-9, 9), U(-1.5, 3.4)), .6, 1.5); horizon(); light('day', (0, 1)); trees(((11, 26, 1.4), (-12, 30, 1.6)))
    mud = mat('mud', '#8a5434', .5, 0, '#a86a42', 1.5, .6, bump=.5, bscale=18); wat = mat('water', '#2f7f8c', .05, 0, '#3f9aa0', .5, .6, bump=.35, bscale=3.2); sh = lambda r, a: r * (1 + .07 * sin(3 * a + 1) + .04 * sin(7 * a))
    for r, z, m in ((6.4, .03, mud), (5.7, .075, wat)): me = bpy.data.meshes.new('pond'); me.from_pydata([(sh(r, a) * 1.25 * cos(a), 10.5 + sh(r, a) * sin(a), z) for a in [2 * pi * k / 90 for k in range(90)]], [], [tuple(range(90))]); obj('pond', me, m)
    plants('reed', 170, lambda: (lambda a: (sh(6.2, a) * 1.25 * cos(a) + U(-.3, .3), 10.5 + sh(6.2, a) * sin(a) + U(-.3, .3)))(U(-.2 * pi, 1.2 * pi)), .6, 1.15); [bush(x, y, r, k) for k, (x, y, r) in enumerate(((-1.55, .15, .95), (0, -.15, .85), (1.55, .1, 1.0), (-2.9, .8, .9), (3.0, .7, .95)))]
    H = [cast(n, on(x, y), h) for n, x, y, h in (('soldier_00', -1.5, 1.05, 2.75), ('major_10', .02, .8, 2.75), ('gunner_0', 1.5, 1.05, 2.75))]; lewis((.78, .2, 1.78), (0, -.05, -1.15))
    path([(19.0, (.7, -6.4, 2.9), (0, 6, 1.5), 40, 7.2), (23.3, (.05, -5.0, 2.75), (0, 6, 1.75), 42, 5.9)]); E = []
    for i in range(130):
        a = U(-.12 * pi, 1.12 * pi); r = 6.6 + 8.5 * R.random() ** 1.3; side = i % 3 == 0; E.append((cast('emuP_0' if side else 'emu_10', hgt=2.7 * U(.9, 1.1), flip=cos(a) > 0), a, r, U(3.2, 5.5), U(0, 1), side))
    for f in FR:
        t = f / 30
        for o, a, r, v, ph, side in E:
            g = max(0, 21.4 + ph * 1.2 - t); q = r + v * g; x, y = q * 1.25 * cos(a), 10.5 + q * sin(a); j = .22 * abs(sin((t * 2.4 + ph) * pi)) * (g > 0)
            if f % 2 or f in (A, B): key(o, 'location', (x, y, height(x, y) + j), f); key(o, 'rotation_euler', face((x, y), Vector((0, -5))), f, 2)
        for k, o in enumerate(H): x, y = o.location[:2]; key(o, 'location', (x, y, height(x, y) + .26 + .2 * ease((t - 19.4 - k * .18) / .35) + .012 * sin(t * 3 + k)), f); key(o, 'rotation_euler', (0, .025 * sin(t * 2.2 + k * 2), face((x, y), Vector((.2, -5)))), f)
    def faces(f):
        t = f / 30; w = t > 21.6
        for i, (o, a, r, v, ph, side) in enumerate(E): g = 21.4 + ph * 1.2 - t; show(o, ('emuR_%d' % (int((t * 2.4 + ph) * 8) % 8) if g > 0 else 'emuP_%d' % (int(f / 4 + ph * 4) % 4)) if side else 'emu_1%d' % lid(f, A + i * 7 % 120))
        show(H[0], 'soldier_%s' % ('s' if w and not lid(f, 672) else '%d%d' % (1 if t % 1.6 < .8 else 0, lid(f, 600, 672)))); show(H[1], 'major_%s' % ('%d%d' % (0 if t % 2 < 1 else 1, lid(f, 612, 680)))); show(H[2], 'gunnerJ_%d' % lid(f, 660) if w else 'gunner_%d' % lid(f, 605))
if name == 'jam': # line 6b: x-ray of the jammed gun
    ROAD[0] = False; ground(); stones(5000, lambda: (U(-3, 3), U(-2, 5))); trees(((5, 20, 1.4), (-7, 24, 1.5))); horizon(); light('day', (0, 1)); plants('grass', 40, lambda: (U(-6, 6), U(1.5, 9)))
    before = set(bpy.data.objects); G = lewis((0, 0, .84), (0, 0, 0)); kids = [o for o in bpy.data.objects if o not in before and o.type == 'MESH']
    def xray(col, k, base):
        m = bpy.data.materials.new('xray'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; N.clear(); lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = srgb(col); e.inputs[1].default_value = k; tr = N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.55, .8, .9, 1); mx = N.new('ShaderNodeMixShader'); mr = N.new('ShaderNodeMapRange'); mr.inputs[3].default_value = base; mr.inputs[4].default_value = .95; o = N.new('ShaderNodeOutputMaterial'); [L.new(a, b) for a, b in ((lw.outputs[1], mr.inputs[0]), (mr.outputs[0], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (e.outputs[0], mx.inputs[2]), (mx.outputs[0], o.inputs[0]))]; return m
    X = xray('#58d8ee', 1.5, .03)
    for o in kids: o.data.materials[0] = X
    ammo(0, .05, height(0, 0), .06); ammo(.02, .05, height(0, 0) + .345, -.08); hot = emit('hot', '#ff7a2a', 6); warm = emit('warm', '#ffd98a', 2.6); RD = []
    def shell(p, r, m, s=2.0): a = lathe([(.012, 0), (.012, .058), (.0085, .066), (.0085, .076), (.005, .106), (.001, .114)], p, m, 'X', 16, G, r); a.scale = (s,) * 3; return a
    for k in range(26): a = 2 * pi * k / 26; shell((-.02 + .05 * cos(a), .05 * sin(a), .105), (0, 0, a), warm, 1.0)
    J = shell((-.02, -.03, .0), (0, -.75, .1), hot, 1.7); shell((.1, -.02, -.01), (0, 0, 0), warm, 1.7); spring = tube([(-.33 + .2 * k / 60, .028 * cos(k * .9), .028 * sin(k * .9)) for k in range(61)], .005, warm, G); bolt_ = box((-.12, 0, 0), (.1, .05, .05), warm, .01, None, G)
    path([(23.1, (.62, -2.1, 1.25), (.08, 0, .98), 40, 2.2), (23.6, (.12, -1.15, 1.08), (-.02, 0, .92), 40, 1.16), (24.5, (.08, -1.0, 1.05), (-.02, 0, .91), 40, 1.02)], lambda t: (kick(t, 23.42, .012), 0)); H = cast('gunnerJ_0', on(-.95, .75), 2.75); yaw_to(H, (.2, -1.6))
    for f in FR: t = f / 30; w = .035 * sin(t * 60) * exp(-3 * max(0, t - 23.42)) * (t > 23.42); key(J, 'rotation_euler', (0, -.75 * clamp((t - 23.2) / .2) + w, .1), f); key(G, 'rotation_euler', (0, w * .5, 0), f); key(bolt_, 'location', (-.12 - .03 * abs(sin(t * 13)), 0, 0), f)
    [puff(23.45 + k * .07, (.05 * k, -.05, 1.0), (U(-.1, .2), .15, .5), .3, .6, .9) for k in range(4)]
    def faces(f): show(H, 'gunnerJ_%d' % lid(f, 718))
if name in ('chase', 'race'): # line 7: the bumpy chase / line 10b: emus overtake the truck at sunset
    ch = name == 'chase'; T0 = A / 30; V = 8.5; span = V * (B - A) / 30; ground(-20, span + 26, -9, 9); stones(26000, lambda: (U(-6, span + 14), U(-1, 1) * U(.4, 7)), 60); plants('grass', 420, lambda: (U(-14, span + 24), R.choice((-1, 1)) * U(2.1, 8)), .5, 1.4)
    horizon((-.7, .7), 210); light('day' if ch else 'golden', (-.75, .66), None if ch else 118); trees([(-26 + 17 * k, 17 + 9 * (k % 3), 1.4 + .1 * (k % 4)) for k in range(7)])
    if ch: fence(4.4, -24, span + 24); plants('wheat', 14000, lambda: (U(-30, span + 22), U(4.9, 20)), .8, 1.2)
    TR, BO, wh, G = truck(); GN = cast('gunner_0', (-1.12, -.42, 1.62), 2.75); MJ = cast('major_10', (.36, -.6, .92), 1.9); bx = box((-1.1, -.3, 1.31), (.9, 1.0, .62), crate, .015); [ride(o, BO) for o in (GN, MJ, bx)]; amp = 1.7 if ch else .7
    n = 9 if ch else 46; E = [(cast('emuR_0', hgt=U(2.55, 2.9)), ((3.75, 4.5, 3.6, 5.3, 5.0, 4.2, 2.6, 6.0, 3.3)[i] if ch else U(-13, 5)), ((-1.0, .35, 1.7, 1.5, 2.9, 3.0, 3.6, .2, 2.5)[i] if ch else (U(-2.3, -1.5) if i % 6 == 0 else U(1.7, 6.5))), U(0, 1), (.35 if ch else U(1.6, 3.6))) for i in range(n)]
    if ch: E = [(o, x, y, ph, v) for o, x, y, ph, v in E]
    for f in FR:
        t = f / 30; g = t - T0; x = V * g; bz = amp * (.045 * abs(sin(t * 11)) + .03 * abs(sin(t * 17.3))); key(TR, 'location', (x, 0, 0), f); key(BO, 'location', (0, 0, .5 + bz), f); key(BO, 'rotation_euler', (amp * .022 * sin(t * 9.1), amp * .03 * sin(t * 12.7), 0), f); [key(w_, 'rotation_euler', x / .47, f, 1) for w_ in wh]
        key(GN, 'location', (-1.12, -.42, 1.62 + amp * .1 * abs(sin(t * 11 + .7))), f); key(GN, 'rotation_euler', (0, amp * .11 * sin(t * 8.3), face((x - 1.12, -.42), Vector((x + 6, -4.2)))), f); key(MJ, 'rotation_euler', (0, amp * .05 * sin(t * 10), .3), f); key(MJ, 'location', (.36, -.6, .92 + amp * .035 * abs(sin(t * 11 + 1.4))), f)
        if G: key(G, 'rotation_euler', (0, .02 + amp * .16 * sin(t * 7.1), -.2 + amp * .4 * sin(t * 5.3)), f)
        c = (x + (7.0 if ch else 7.4), -4.6 if ch else -5.0, 1.15 + .02 * sin(t * 13) * amp); K.lens(f, c, (x + (2.5 if ch else .6), -.1, 1.5 + .025 * sin(t * 11)), 42 if ch else 40, 6.2, .012 * sin(t * 7) * amp)
        for o, ox, oy, ph, v in E: X_ = x + ox + v * g; key(o, 'location', (X_, oy, height(X_, oy)), f); key(o, 'rotation_euler', (0, 0, face((X_, oy), Vector(c))), f)
    nP = int((B - A) / 30 * 11)
    for k in range(nP): tb = T0 - .5 + k / 11; xx = V * (tb - T0) - 1.9; puff(tb, (xx, (-1, .9)[k % 2], .1), (V * .3, U(-.4, .1), .25), 1.5, .6, 1.3)
    def faces(f):
        t = f / 30; [show(o, 'emuR_%d' % (int((t * 3.0 + e[2]) * 8) % 8)) for o, *e in E]; show(GN, 'gunnerJ_%d' % lid(f, 770, 815, 850, 1260, 1300) if t > 25.6 else 'gunner_%d' % lid(f, 750)); show(MJ, 'major_s' if (t % 1.7) < .5 else 'major_1%d' % lid(f, 790, 840, 1270))
if name == 'wait': # line 8: how do you lose to a bird?
    ground(); stones(7000, lambda: (U(-4, 4), U(-3, 6))); fence(6); plants('wheat', 9000, lambda: (U(-14, 14), U(6.6, 26)), .8, 1.2); trees(((7, 22, 1.4), (-8, 25, 1.5))); horizon(); light('day', (0, 1)); TR, *_ = truck(); TR.location = (1.4, 3.6, 0); M = cast('majorQ_0', on(0, 0), 2.75); e = cast('emu_10', on(1.15, 1.5), 2.75)
    path([(29.2, (.15, -4.2, 1.45), (.05, 0, 1.42), 44, 4.2), (29.75, (.05, -3.0, 1.4), (.02, 0, 1.40), 50, 3.0), (30.7, (.05, -2.75, 1.4), (.02, 0, 1.40), 51, 2.75)], lambda t: (0, -.07 * ease((t - 29.3) / .5))); [yaw_to(o, (.05, -3)) for o in (M, e)]
    for f in FR: t = f / 30; key(M, 'rotation_euler', .035 * sin(t * 3), f, 1); key(e, 'location', (lerp(2.6, .98, ease((t - 29.55) / .4)), 1.5, height(1, 1.5)), f)
    def faces(f): show(M, 'majorQ_%d' % lid(f, 890, 911)); show(e, 'emu_0%d' % lid(f, 905))
if name == 'split': # line 9: the flock bursts into tiny groups, seen from above
    ROAD[0] = False; ground(-34, 34, -14, 60); stones(16000, lambda: (U(-16, 16), U(-8, 26)), 90); plants('grass', 900, lambda: (U(-30, 30), U(-8, 60)), .7, 2.0); trees(((22, 44, 1.6), (-24, 50, 1.7), (-9, 62, 1.6), (12, 70, 1.6))); horizon((0, 1), 230); light('golden', (0, 1), 62); CX, CY, SP = 0, 8, 34.15
    path([(30.6, (0, -9, 5.6), (0, 8, .9), 38, 15), (33.4, (0, -9.6, 7.4), (0, 8, .6), 36, 16), (35.0, (0, -13.5, 13.5), (0, 10, 0), 34, 24), (38.6, (0, -15, 15.5), (0, 11, 0), 34, 26)], lambda t: (kick(t, SP, .12), 0)); E = []; NG = 9; hop = 'emu_10'
    for i in range(81):
        g = i % NG; a0 = U(0, 2 * pi); r0 = 4.4 * R.random() ** .5; ga = 2 * pi * g / NG + .35; E.append((cast('emuW_0', hgt=2.7 * U(.92, 1.08), flip=cos(ga) < 0), CX + 1.35 * r0 * cos(a0), CY + r0 * sin(a0), ga, U(0, 1), U(.9, 1.1), U(-.9, .9)))
    ar = emit('arrow', '#ffd75e', 2.4); AR = []
    for g in range(NG): # glowing arrows grow under each group
        me = bpy.data.meshes.new('arrow'); me.from_pydata([(0, -.22, 0), (1, -.22, 0), (1, .22, 0), (0, .22, 0)], [], [(0, 1, 2, 3)]); h = bpy.data.meshes.new('head'); h.from_pydata([(0, -.62, 0), (1.15, 0, 0), (0, .62, 0)], [], [(0, 1, 2)]); AR.append((obj('arrow', me, ar), obj('head', h, ar), 2 * pi * g / NG + .35))
    for f in FR:
        t = f / 30; u = max(0, t - SP); d = 7.2 * u * (1 - exp(-3 * u)) * (1 / (1 + .16 * u)); cz = Vector((0, lerp(-9, -15, ease((t - 30.6) / 4.5))))
        for o, x, y, ga, ph, v, off in E:
            k = ease(u / 1.2); X_ = lerp(x + .35 * sin(t * .8 + ph * 6), CX + off * sin(ga) * 1.2 + (ph - .5) * 2.4 * cos(ga), k * .75) + d * v * cos(ga); Y_ = lerp(y, CY - off * cos(ga) * 1.2 + (ph - .5) * 2.4 * sin(ga), k * .75) + d * v * sin(ga)
            if f % 2 or f in (A, B) or 0 < u < 2: key(o, 'location', (X_, Y_, height(X_, Y_)), f); key(o, 'rotation_euler', (-.38 * ease((t - 31) / 4), 0, face((X_, Y_), cz)), f)
        for s_, hd, ga in AR: q = max(.001, min(d - .5, 11)); p = (CX + 3.4 * cos(ga), CY + 3.4 * sin(ga), .16); key(s_, 'location', p, f); key(s_, 'rotation_euler', ga, f, 2); key(s_, 'scale', (q, 1, 1), f); key(hd, 'location', (p[0] + q * cos(ga), p[1] + q * sin(ga), .17), f); key(hd, 'rotation_euler', ga, f, 2); key(hd, 'scale', (1.25,) * 3 if q > .1 else (.001,) * 3, f)
    [puff(33.7 + .09 * k, (U(-4.5, 4.5), CY + U(-3.5, 3.5), .05), (0, 0, 1.2), 2.0, 1.0, 1.1) for k in range(14)]; [puff(SP + .1 + .05 * k, (CX + 3.2 * cos(k * .7), CY + 3 * sin(k * .7), .05), (2.6 * cos(k * .7), 2.6 * sin(k * .7), .3), 2.3, .6, 1.6) for k in range(9)]
    def faces(f):
        t = f / 30
        for o, x, y, ga, ph, v, off in E: show(o, ('emuX_%d' if t < SP + 1.1 else 'emuR_%d') % (int((t * 3 + ph) * 8) % 8) if t > SP else 'emuW_%d' % (int((t * .9 + ph) * 8) % 8))
if name == 'chicken': # line 10a: one chicken, one backyard
    ROAD[0] = False; ground(); stones(8000, lambda: (U(-6, 6), U(-6, 4)), 8); house(-1.2, 6.2, .12); plants('grass', 90, lambda: (R.choice((-1, 1)) * U(3, 8), U(-3, 6)), .6, 1.4); trees(((8, 14, 1.4), (-10, 15, 1.5))); horizon(); light('golden', (0, 1), 128); fence(9.5); [cyl((x, y, .45), .33, .9, wood, bv=.03) for x, y in ((2.9, 2.0), (3.5, 1.5))]; [cyl((2.9 + .6 * k, 2 - .5 * k, z), .345, .05, iron) for k in (0, 1) for z in (.2, .7)]
    path([(38.4, (.5, -6.6, 1.35), (0, 0, 1.2), 42, 6.4), (41.1, (0, -5.6, 1.2), (0, 0, 1.12), 44, 5.4)]); M = cast('farmerB_0', hgt=2.75); C_ = [cast('chicken_0', hgt=2.5, flip=fl) for fl in (False, True)]; w = 3.3
    for f in FR:
        t = f / 30; a = w * (t - 38.4); lag = a - 1.0; p = lambda q, r: (r * 1.55 * cos(q), r * .95 * sin(q)); cx, cy = p(a, 1.05); mx, my = p(lag, .85); key(M, 'location', (mx, my, height(mx, my) + .17 * abs(sin(t * 11))), f); key(M, 'rotation_euler', (0, -.16 * sin(lag) * -1, face((mx, my), Vector((0, -6)))), f); right_ = -sin(a) > 0
        for o, vis in zip(C_, (right_, not right_)): key(o, 'location', (cx, cy, height(cx, cy) + .07 * abs(sin(t * 19)) if vis else -5), f); key(o, 'rotation_euler', face((cx, cy), Vector((0, -6))), f, 2)
        if f % 6 == 0: puff(t, (cx, cy, .02), (0, 0, .3), .5, .7, .6)
    def faces(f): show(M, 'farmerB_%d' % (f // 3 % 2)); [show(o, 'chicken_%d' % (int(f / 30 * 4 * 8) % 8)) for o in C_]
if name in ('home', 'fine', 'emusfine'): # lines 11-13: December, the army goes home; nobody is hurt, least of all the emus
    ground(-16, 16, -9, 14); stones(11000, lambda: (U(-6, 6), U(-7, 6))); fence(3.6); plants('wheat', 14000, lambda: (U(-24, 24), U(4.3, 36)), .8, 1.2); plants('grass', 80, lambda: (R.choice((-1, 1)) * U(2.6, 8), U(-3, 3)), .6, 1.4); trees(((10, 30, 1.5), (-12, 34, 1.6), (2, 50, 1.6))); FAN = windmill(-6.5, 24, -1.4); house(5, 34, -.2); horizon(); light('golden', (0, 1), 74 if name == 'home' else 125)
    it = [(on(x, y, .015), U(0, 6.3), 0, 1.25) for x, y in ((U(-3.4, 3.4), U(-5.4, 1.4)) for _ in range(620))]; cs = lathe([(.0125, 0), (.0125, .003), (.0105, .005), (.012, .008), (.0115, .058), (.0085, .066), (.0085, .076), (.006, .074)], (0, 0, 0), brass, 'X', 14); [cs.modifiers.remove(m) for m in list(cs.modifiers)]; scatter('cases', cs, it)
    [ammo(x, y, height(x, y) + z, r) for x, y, z, r in ((-2.5, .7, 0, .4), (-2.2, 1.1, .35, -.2), (2.6, .5, 0, -.5), (2.2, 1.3, 0, .2))]
    if name == 'home':
        TR, BO, wh, _ = truck(); TR.location = (1.6, 1.9, 0); M = [(cast('majorM_0'), 0, 'major'), (cast('soldierM_0'), -1.15, 'soldier'), (cast('gunnerM_0'), 1.15, 'gunner')]; H = [cast('emu_10', on(x, 4.15, .1), 2.8) for x in (-4.3, -3.2, -2.1, -.9, 3.9, 5.0)]
        path([(43.8, (-.7, -7.6, 1.2), (0, 0, 1.5), 41, 7.4), (49.0, (.3, -8.4, 1.25), (0, 0, 1.45), 42, 4.6)])
        for f in FR:
            t = f / 30; key(FAN, 'rotation_euler', t * 1.4, f, 0)
            for k, (o, x, n) in enumerate(M): y = 1.4 - .62 * (t - 43.9) - (.7 if k == 0 else 0); key(o, 'location', (x, y, height(x, y) + .04 * abs(sin(t * 2 * pi * .9))), f); key(o, 'rotation_euler', (0, .05 * sin(t * 2 * pi * .9 + k), face((x, y), Vector((0, -8)))), f)
            for k, o in enumerate(H): key(o, 'rotation_euler', (0, .03 * sin(t * 2 + k), face(o.location, Vector((0, -8)))), f)
        def faces(f): [show(o, n + 'M_%d' % (int((f / 30 * .9 + k * .2) * 8) % 8)) for k, (o, x, n) in enumerate(M)]; [show(o, 'emu_1%d' % lid(f, 1330 + k * 9, 1400 + k * 11)) for k, o in enumerate(H)]
    if name == 'fine':
        M = [cast('soldierH_0', on(-.72, 0), 2.7), cast('gunnerH_0', on(.72, .1), 2.7)]; path([(48.8, (.1, -4.7, 1.2), (0, 0, 1.22), 46, 4.7), (50.1, (0, -4.2, 1.2), (0, 0, 1.2), 47, 4.2)])
        for f in FR: t = f / 30; [(key(o, 'location', (*o.location[:2], .02 + .05 * abs(sin(t * 7 + k))), f), key(o, 'rotation_euler', (0, .05 * sin(t * 7 + k * pi), face(o.location, Vector((0, -5)))), f)) for k, o in enumerate(M)]
        def faces(f): show(M[0], 'soldierH_%d' % lid(f, 1474, 1494)); show(M[1], 'gunnerH_%d' % lid(f, 1482))
    if name == 'emusfine':
        P = ((-2.15, .7), (-1.1, 0), (0, -.55), (1.1, 0), (2.15, .7)); E = [cast('emuH_0' if k == 2 else 'emu_10', on(x, y), 2.8) for k, (x, y) in enumerate(P)]; path([(50.0, (.7, -6.6, 1.25), (0, 0, 1.2), 38, 6.0), (52.2, (0, -4.6, 1.3), (0, 0, 1.28), 42, 4.0)])
        for f in FR: t = f / 30; [(key(o, 'scale', (1 - .01 * sin(t * 4 + k), 1, 1 + .015 * sin(t * 4 + k)), f), key(o, 'rotation_euler', (0, .03 * sin(t * 3 + k), face(o.location, Vector((.2, -5)))), f)) for k, o in enumerate(E)]
        def faces(f): [show(o, ('emuH_%d' if k == 2 else 'emu_%d%%d' % (2 if k < 2 else 0)) % lid(f, 1512 + 7 * k, 1546 + (0 if k == 2 else k))) for k, o in enumerate(E)]
if name == 'arms': # line 14: the coat of arms, the emu right where the winner belongs
    ROAD[0] = False; ground(-16, 16, -9, 14); stones(8000, lambda: (U(-6, 6), U(-8, 4))); plants('wheat', 10000, lambda: (U(-22, 22), U(5, 34)), .8, 1.2); trees(((10, 28, 1.5), (-12, 31, 1.6))); horizon(); light('day', (0, 1), 145); plants('green', 60, lambda: (R.choice((-1, 1)) * U(2.8, 6), U(-3, 2)), .7, 1.5)
    marble = mat('marble', '#e9dcc4', .4, 0, '#cdb999', 2.2, .7, bump=.15, bscale=12, coat=.2, grime=.8); box((0, .2, .28), (5.6, 2.2, .56), marble, .05); box((0, .25, .72), (5.0, 1.8, .34), marble, .05); box((0, .25, .92), (5.2, 1.95, .08), brass, .02); box((1.62, .1, 1.17), (1.5, 1.2, .46), marble, .04); box((1.62, .1, 1.41), (1.6, 1.3, .06), brass, .02); t1 = bpy.data.curves.new('one', 'FONT'); t1.body = '1'; t1.size = .4; t1.extrude = .02; t1.bevel_depth = .006; t1.align_x = 'CENTER'; t1.materials.append(brass); q = bpy.data.objects.new('one', t1); COL.objects.link(q); q.location = (1.62, -.52, 1.04); q.rotation_euler = (pi / 2, 0, 0)
    pts = [(-.858, .922), (.858, .922)] + [(.858 * cos(a), -.193 - .90 * sin(a)) for a in [pi * k / 28 for k in range(29)]]; body_ = plate([(x * 1.05, z * 1.045 + .01) for x, z in pts], -.09, .03, brass, .03); fr = cast('shield', (0, 0, 0), 2.36); SH = empty('shield'); body_.parent = SH; fr.parent = SH; fr.location = (0, -.13, -1.18); SH.location = (-.05, .2, 2.3)
    star = plate([((.36 if k % 2 == 0 else .17) * sin(pi * k / 7), (.36 if k % 2 == 0 else .17) * cos(pi * k / 7)) for k in range(14)], -.05, .05, brass, .02); SP = empty('star'); star.parent = SP; SP.location = (-.05, .2, 3.95)
    roo = cast('kangaroo', (-1.72, .1, .97), 2.35); em = cast('emuW_0', (1.62, -.05, 1.45), 2.75, True)
    path([(52.0, (0, -11.0, 1.7), (0, 0, 2.35), 46, 10.8), (54.0, (0, -9.6, 1.9), (0, 0, 2.3), 47, 9.5), (55.4, (1.15, -5.4, 2.65), (1.12, 0, 2.5), 42, 5.3), (56.6, (1.12, -5.0, 2.65), (1.1, 0, 2.5), 42, 4.9)]); CF = []
    for k in range(90): c = box((0, 0, 0), (.07, .004, .045), [paint, red, brass, emit('w', '#fff3d6', 1.0)][k % 4], .001); CF.append((c, U(-4, 4), U(-2.6, 1.2), U(0, 1.6), U(.7, 1.3)))
    for f in FR:
        t = f / 30; pop = lambda t0: (lambda u: 1 - exp(-7 * u) * cos(13 * u) if u > 0 else 0)(t - t0); key(SH, 'scale', (max(.001, pop(52.0)),) * 3, f); key(SP, 'scale', (max(.001, pop(52.35)),) * 3, f); key(SP, 'rotation_euler', t * 1.7, f, 2); key(roo, 'location', (-1.72, .1, .97 + .25 * max(0, sin((t - 52.5) * 6)) * (52.5 < t < 53.0)), f); key(em, 'location', (1.62, -.05, lerp(13, 1.45, clamp((t - 52.6) / .42) ** 2)), f); sq = .16 * exp(-7 * max(0, t - 53.02)) * cos(20 * (t - 53.02)) * (t > 53.02); key(em, 'scale', (1 + sq, 1, 1 - sq), f)
        for c, x, y, d, v in CF: g = max(0, t - 53.05 - d); key(c, 'location', (x + .3 * sin(g * 3 + x), y, 5.6 - v * g if g > 0 else 25), f); key(c, 'rotation_euler', (g * 6 * v, g * 4, x), f)
    [puff(53.03, (1.62 + .5 * sg, -.4, 1.5), (sg * 1.2, -.2, .1), .7, .7, .8) for sg in (-1, 1, -.3, .5)]
    def faces(f): show(em, 'emuW_0')
gravel(); import dress; dress.dress(name, span if name in ('chase', 'race') else 0); straighten(); engine(W, SPP); fr_ = sys.argv[5] if len(sys.argv) > 5 else None
frames = [int(x) for x in fr_.split(',')] if fr_ and ',' in fr_ else range(int(fr_), int(sys.argv[6]), int(sys.argv[7])) if fr_ and len(sys.argv) > 6 else [int(fr_)] if fr_ else range(A, B)
for f in frames:
    p = f'{out}/{f:04d}.png'
    if os.path.exists(p): continue
    t1 = time.time(); S.frame_set(f); faces(f); q_ = f'{out}/.{f:04d}.png'; S.render.filepath = q_; bpy.ops.render.render(write_still=True); os.replace(q_, p); print('FRAME', name, f, round(time.time() - t1, 1), flush=True)

"""Places and props of the Mike film: a 1945 farmyard in Fruita, Colorado."""
import kit as K, dress as D
from kit import *
barnR = mat('barnR', '#a8392c', .75, 0, '#7e2a22', 2.6, .7, bump=.5, bscale=9, grime=.8, dirt=.25, stretch=(9, 9, .5)); trim = mat('trim', '#f1e8d6', .6, 0, '#d2c3a4', 5, .6, bump=.3, bscale=14, grime=.7); old = mat('oldwood', '#9b8468', .8, 0, '#6a5642', 3, .7, bump=.6, bscale=9, grime=.9, stretch=(9, 9, .5)); oldX = mat('oldwoodX', '#a58c6c', .8, 0, '#6f5a44', 3, .7, bump=.6, bscale=9, grime=.9, stretch=(.5, 9, 9))
zinc = mat('zinc', '#b9c0c2', .38, .85, '#8f989c', 7, .6, bump=.12, bscale=50, dirt=.35, grime=.7); rust = mat('rust', '#8a5236', .8, .3, '#5c3424', 6, .7, bump=.4, bscale=40); steel = mat('steel', '#c3c8cc', .24, 1, '#9aa1a8', 9, .5); dark = mat('dark', '#1d1512', 1); straw = leafmat('straw', '#e3bf62', '#c99a3c'); strawB = mat('strawB', '#d9b155', .95, 0, '#a97b2c', 9, .7, bump=1., bscale=60, stretch=(.6, 8, 8)); corn = mat('corn', '#f6c12e', .4, 0, '#e2921a', 30, .5, coat=.3); water = mat('water', '#4b7f8c', .04, 0, coat=1)
def country():
    """dry western soil, book cliffs behind"""
    K.soil = mat('soil_fruita', '#b98d62', .95, 0, '#8f6a48', 1.1, .6, bump=1, bscale=24, detail=10); cl = mat('cliff', '#c79a72', .95, 0, '#8d6a58', .22, .5, bump=1., bscale=.9, stretch=(.22, .22, 3.6)); K.mesaM = cl
    K.stoneL, K.rock, K.stoneD = mat('sLf', '#d2bb9c', .9, 0, '#ab9072', 3, .6, bump=.6, bscale=20), mat('sMf', '#a3856a', .9, 0, '#7e6450', 3, .6, bump=.6, bscale=16), mat('sDf', '#7a6250', .9, 0, '#5d4a3d', 3, .6, bump=.6, bscale=20)
    K.ground(-20, 20, -10, 30); [K.mesa(Vector((x, y, 0)), w, h, s) for x, y, w, h, s in ((-46, 95, 52, 17, 2), (18, 118, 70, 21, 5), (74, 100, 46, 16, 8))]
def barn(x, y, yaw=0):
    """gambrel barn with plank walls, white X doors, hay loft and shingled roof, facing -Y"""
    H = K.empty('barn'); H.location = K.on(x, y); H.rotation_euler[2] = yaw; B = lambda c, s, m, bv=.012, r=None: box(c, s, m, bv, r, H); w, l, h = 6.4, 8, 3.3; pr = [(-w / 2, h), (-w / 2 + .95, h + 1.75), (0, h + 2.75), (w / 2 - .95, h + 1.75), (w / 2, h)]
    top = lambda q: next(lerp(a[1], b[1], (q - a[0]) / (b[0] - a[0])) for a, b in zip(pr, pr[1:]) if a[0] <= q <= b[0] + 1e-6); n = 32
    for k in range(n): q = -w / 2 + w * (k + .5) / n; t = top(q) - .04; B((q, 0, t / 2), (w / n - .012, .07 + .02 * R.random(), t), barnR, .012)
    for s in (-1, 1):
        for k in range(38): B((s * w / 2, .1 + l * (k + .5) / 38, h / 2), (.07 + .02 * R.random(), l / 38 - .012, h), barnR)
        B((s * w / 2, -.06, h / 2), (.17, .1, h), trim)
    for (a, za), (b, zb) in zip(pr, pr[1:]): # roof slopes in shingle rows, white edge boards
        d = math.hypot(b - a, zb - za); an = -atan2(zb - za, b - a); nx, nz = -(zb - za) / d, (b - a) / d; B(((a + b) / 2 + nx * .02, -.12, (za + zb) / 2 + nz * .02), (d + .12, .1, .2), trim, .012, (0, an, 0)); m = max(5, int(d / .24)); up = zb > za
        for r in range(m): t = (r + .5) / m; B((lerp(a, b, t) + nx * .11, l / 2 - .1, lerp(za, zb, t) + nz * .11), (d / m + .07, l + .7, .05), K.roofm if r % 2 else rust, .01, (0, an + (-.1 if up else .1), 0))
    B((0, -.03, 1.2), (2.7, .06, 2.4), dark, 0)
    for s in (-1, 1): # doors, a little open
        c = s * 1.32; [B((c - .62 + .25 * k, -.14, 1.2), (.236, .05, 2.36), barnR) for k in range(6)]; [B((c, -.185, z), (1.5, .05, .15), trim) for z in (.12, 1.2, 2.28)]; [B((c + d, -.185, 1.2), (.15, .05, 2.3), trim) for d in (-.67, .67)]
        for z in (.66, 1.74): [B((c, -.182, z), (1.55, .04, .12), trim, .01, (0, e * .67, 0)) for e in (-1, 1)]
        B((c - s * .5, -.23, 1.32), (.05, .05, .3), iron); [B((c + s * .7, -.21, z), (.34, .03, .07), iron) for z in (.45, 1.95)]
    B((0, -.2, 2.5), (5.6, .1, .1), iron); B((0, -.05, 4.25), (1.3, .06, 1.2), dark, 0); [B((x_, -.1, 4.25), (.13, .08, 1.35), trim) for x_ in (-.68, .68)]; [B((0, -.1, z), (1.49, .08, .13), trim) for z in (3.62, 4.88)]; B((0, -.5, 5.45), (.16, 1.2, .16), old); tube([(0, -1.0, 5.4), (0, -1.0, 4.6)], .02, rope, H); lathe([(.05, -.05), (.11, -.03), (.11, .03), (.05, .05)], (0, -1.0, 5.32), iron, 'X', parent=H)
    for s in (-1, 1): B((s * 2.35, -.06, 1.75), (.75, .06, .85), dark, 0); [B((s * 2.35 + e, -.1, 1.75), (.09, .07, 1.0), trim) for e in (-.42, 0, .42)]; [B((s * 2.35, -.1, z), (.93, .07, .09), trim) for z in (1.29, 1.75, 2.21)]
    for k in range(5): o = hay(.0, 0); o.parent = H; o.scale = (.62,) * 3; o.location = (-.45 + .42 * (k % 3) + .2 * (k // 3), .25, 3.72 + .34 * (k // 3))
    tube([(-.0, -.12, 6.05), (0, -.12, 6.75)], .025, iron, H); plate([(-.4, 6.62), (.3, 6.62), (.3, 6.56), (.46, 6.65), (.3, 6.74), (.3, 6.68), (-.4, 6.68)], -.13, -.11, iron, .004, H); return H
def hay(x, y, z=0., yaw=0.):
    """tied hay bale: 1 x .5 x .42 m with stalks sticking out all over"""
    H = K.empty('hay'); H.location = (x, y, z); H.rotation_euler[2] = yaw; me = box((0, 0, .21), (1, .5, .42), strawB, .04, None, H); v, f = [], []
    for _ in range(1500):
        ax = R.choice((0, 1, 1, 2, 2)); s = R.choice((-1, 1)); p = Vector((R.uniform(-.5, .5), R.uniform(-.25, .25), R.uniform(0, .42))); p[ax] = (s * .5, s * .25, .42 if s > 0 else 0)[ax]; n = Vector((0, 0, 0)); n[ax] = s; d = (Vector((R.gauss(0, 1), R.gauss(0, .5), R.gauss(0, .5))) + n * R.uniform(.05, .8)).normalized() * R.uniform(.05, .15); w = d.cross(n + Vector((.01, .02, .03))).normalized() * .0032; k = len(v); v += [p - w, p + w, p + d + w, p + d - w]; f.append((k, k + 1, k + 2, k + 3))
    me = bpy.data.meshes.new('stalks'); me.from_pydata(v, [], f); obj('stalks', me, straw, H)
    for q in (-.24, .24): tube([(q, -.258, 0), (q, -.258, .428), (q, .258, .428), (q, .258, 0)], .0085, rope, H, False)
    return H
from wojtek_sets import text
SKY = lambda: (next(n for n in S.world.node_tree.nodes if n.type == 'VALTORGB').color_ramp.elements, next(n for n in S.world.node_tree.nodes if n.type == 'BACKGROUND').inputs[1], next(n for n in S.world.node_tree.nodes if n.type == 'MIX').inputs[7], next(o for o in S.objects if o.type == 'LIGHT').data)
def stump(x, y, axe=True, h=.46):
    """chopping block with rings, bark and a clean axe standing in it"""
    H = K.empty('stump'); H.location = K.on(x, y); b = mat('barkB', '#6e5138', .95, 0, '#46321f', 5, .7, bump=1., bscale=14, stretch=(4, 4, .5), grime=.8); top = mat('cut', '#dcb179', .8, 0, '#b98850', 5, .6, bump=.4, bscale=30); n = 60; rr = [.29 + .02 * sin(5 * 2 * pi * k / n) + .014 * R.uniform(-1, 1) for k in range(n)]; v, f = [], []
    for z, g in ((0, 1.3), (.08, 1.1), (.2, 1.0), (h - .015, .99), (h, .93)): v += [(rr[k] * g * cos(2 * pi * k / n), rr[k] * g * sin(2 * pi * k / n), z) for k in range(n)]
    f = [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(4) for k in range(n)]; me = bpy.data.meshes.new('stump'); me.from_pydata(v, [], f); obj('stump', me, b, H, True); lathe([(.262, h - .02), (.262, h + .002), (.001, h + .003)], (0, 0, 0), top, parent=H); rg = mat('ring', '#9c6c3c', .9)
    for r_ in (.04, .08, .115, .155, .19, .225): lathe([(r_, h + .002), (r_ + .003, h + .0055), (r_ + .006, h + .002)], (.01, .01, 0), rg, n=36, parent=H)
    [box((.12 * cos(a) , .12 * sin(a), h + .003), (.2, .006, .004), dark, .001, (0, 0, a), H) for a in (.4, 2.3, 4.4)]
    if axe:
        A = axe_(); A.parent = H; A.location = (.02, 0, h + .035); A.rotation_euler = (0, -.62, .25)
    return H
def axe_():
    A = K.empty('axe'); tube([(-.0, 0, .1), (-.18, 0, .13), (-.45, 0, .09), (-.72, 0, .13), (-.8, 0, .09)], .019, K.wood, A, taper=[1, 1, .9, 1, 1.3]); plate([(-.05, .16), (.05, .16), (.055, .06), (.10, -.06), (-.1, -.06), (-.055, .06)], -.022, .022, steel, .008, A); plate([(-.052, .165), (.052, .165), (.056, .07), (-.056, .07)], -.027, .027, red, .006, A)
    return A
def bucket(x, y, grain=True):
    H = K.empty('bucket'); H.location = K.on(x, y); lathe([(.105, 0), (.112, .005), (.15, .27), (.158, .27), (.158, .283), (.143, .283), (.105, .02)], (0, 0, 0), zinc, parent=H, ring=True); lathe([(.1, .0), (.1, .012)], (0, 0, 0), zinc, parent=H); [lathe([(.112 + .038 * z / .27, z - .006), (.117 + .038 * z / .27, z), (.112 + .038 * z / .27, z + .006)], (0, 0, 0), zinc, parent=H) for z in (.07, .19)]
    tube([(-.152, 0, .26), (-.14, -.09, .33), (0, -.15, .36), (.14, -.09, .33), (.152, 0, .26)], .006, iron, H); tube([(-.05, -.142, .356), (.05, -.142, .356)], .013, K.wood, H)
    if grain: lathe([(.139, .22), (.1, .25), (.001, .275)], (0, 0, 0), corn, parent=H); kernels(500, lambda: (lambda a, r: (r * cos(a), r * sin(a)))(R.uniform(0, 6.3), .135 * R.random() ** .5), lambda x, y: .279 - .35 * math.hypot(x, y) ** 1.05, H)
    return H
def kernels(n, pick, z=None, parent=None):
    k = lump(.012, .1, corn, 3, 2, (1, .75, .55)); k.parent = None; it = []
    for _ in range(n): x, y = pick(); it.append((Vector((x, y, z(x, y) if z else height(x, y) + .008)), R.uniform(0, 6.3), R.uniform(-.6, .6), R.uniform(.7, 1.15)))
    o = scatter('kernels', k, it); o.parent = parent; return o
def milkcan(x, y, s=1.):
    o = lathe([(.155, 0), (.165, .015), (.165, .36), (.158, .38), (.085, .5), (.085, .56), (.12, .585), (.12, .6), (.09, .605), (.09, .63), (.03, .65)], K.on(x, y), zinc, n=36); o.scale = (s,) * 3; [lathe([(.165, z), (.172, z + .008), (.165, z + .016)], (0, 0, 0), zinc, parent=o) for z in (.05, .3)]; [tube([(d * .1, 0, .46), (d * .19, 0, .47), (d * .19, 0, .36), (d * .162, 0, .34)], .011, zinc, o) for d in (-1, 1)]; return o
def trough(x, y, yaw=0):
    H = K.empty('trough'); H.location = K.on(x, y); H.rotation_euler[2] = yaw; B = lambda c, s, m, r=None: box(c, s, m, .01, r, H); [B((0, s * (.21 + .035 * k), .2 + .12 * k), (1.5, .035, .115), oldX, (s * -.28, 0, 0)) for s in (-1, 1) for k in range(3)]; [B((d, 0, .3), (.04, .5, .36), oldX) for d in (-.75, .75)]; B((0, 0, .15), (1.5, .42, .04), oldX); B((0, 0, .39), (1.44, .47, .01), water); [B((d, s * .2, .08), (.07, .07, .2), old) for d in (-.6, .6) for s in (-1, 1)]; [B((d, s * .285, .32), (.035, .012, .34), rust, (s * -.28, 0, 0)) for d in (-.45, .45) for s in (-1, 1)]
def coop(x, y, yaw=0):
    """hen house on legs: planks, wire window, nest door, ramp with rungs"""
    H = K.empty('coop'); H.location = K.on(x, y); H.rotation_euler[2] = yaw; B = lambda c, s, m, r=None, bv=.01: box(c, s, m, bv, r, H); [B((a, b, .3), (.09, .09, .6), old) for a in (-.8, .8) for b in (0, 1.1)]; [B((-.85 + .131 * k, -.05, 1.12 + .0), (.122, .04, 1.05), old) for k in range(14)]; [B((s * .92, .06 + .131 * k, 1.12), (.04, .122, 1.05), old) for s in (-1, 1) for k in range(9)]
    [B((0, .5 + s * .42, 1.86), (2.2, 1.08, .05), K.roofm, (s * -.55, 0, 0)) for s in (-1, 1)]; [B((-1.05 + .105 * k, .5 + s * .42, 1.89), (.05, 1.1, .05), K.roofm, (s * -.55, 0, 0)) for s in (-1, 1) for k in range(21)]; me = bpy.data.meshes.new('g'); me.from_pydata([(-.92, -.06, 1.6), (.92, -.06, 1.6), (.92, .5, 2.02), (-.92, .5, 2.02)], [], [(0, 1, 2, 3)]); obj('g', me, old, H)
    B((-.42, -.075, .95), (.44, .02, .62), dark); [B((-.42 + d, -.09, .95), (.06, .04, .72), trim) for d in (-.25, .25)]; B((-.42, -.09, 1.3), (.56, .04, .06), trim); B((.4, -.075, 1.2), (.74, .02, .5), dark); [B((.4, -.095, z), (.86, .04, .06), trim) for z in (.93, 1.47)]; [B((.4 + d, -.095, 1.2), (.06, .04, .58), trim) for d in (-.4, .4)]
    for k in range(13): [tube([(.05 + k * .058, -.1, .95 + (.0 if e else .5)), (.05 + k * .058, -.1, 1.45 if e else .95)], .0025, iron, H, False) for e in (0,)]
    for k in range(8): tube([(.03, -.1, .97 + k * .065), (.77, -.1, .97 + k * .065)], .0025, iron, H, False)
    B((-.42, -.62, .33), (.4, 1.2, .035), oldX, (.54, 0, 0)); [B((-.42, -.17 - .15 * k, .615 - .09 * k), (.4, .035, .03), old, (.54, 0, 0)) for k in range(7)]; return H
def sunflower(x, y, h, seed=1):
    q = random.Random(seed); b = K.on(x, y); t = b + Vector((q.gauss(0, .06), -.08, h)); tube([b, b + Vector((.02, 0, h * .5)), t], .016, K.leafB); pet = K.leafmat('sunpet', '#ffc42e', '#f59a12'); F = K.empty('sf'); F.location = t; F.rotation_euler = (1.25 + q.gauss(0, .12), 0, q.gauss(0, .5)); lathe([(.085, -.02), (.09, 0), (.06, .025), (.001, .03)], (0, 0, 0), mat('sunC', '#5a3418', .95, 0, '#2f1a0d', 50, .6, bump=1., bscale=120), parent=F, n=24)
    for r, n, l in ((0, 18, .13), (.17, 18, .115)): [flat_petal(F, r + 2 * pi * k / n, l, pet, q) for k in range(n)]
    for k in range(5): z = h * (.18 + .15 * k); a = q.uniform(0, 6.3); l = .26 * q.uniform(.8, 1.2); c = b + Vector((.012, 0, z)); d = Vector((cos(a), sin(a), 0)); s = Vector((-sin(a), cos(a), 0)); me = bpy.data.meshes.new('lf'); me.from_pydata([c, c + d * l * .35 + s * l * .3 + Vector((0, 0, .05)), c + d * l - Vector((0, 0, .07)), c + d * l * .35 - s * l * .3 + Vector((0, 0, .05)), c + d * l * .45 + Vector((0, 0, .02))], [], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]); obj('lf', me, K.leafA)
def flat_petal(F, a, l, m, q):
    c, s = cos(a), sin(a); w = .024; z = q.uniform(0, .02); me = bpy.data.meshes.new('p'); me.from_pydata([(c * .08, s * .08, 0), (c * (.08 + l * .5) - s * w, s * (.08 + l * .5) + c * w, .012 + z), (c * (.08 + l), s * (.08 + l), z - .005), (c * (.08 + l * .5) + s * w, s * (.08 + l * .5) - c * w, .012 + z)], [], [(0, 1, 2, 3)]); obj('p', me, m, F)
def railfence(y, x0, x1, gap=None):
    """old split-rail fence with wire and leaning posts"""
    n = int((x1 - x0) / 1.7); X = [x0 + 1.7 * k for k in range(n + 1)]
    for a, b in zip(X, X[1:]):
        if gap and gap[0] < (a + b) / 2 < gap[1]: continue
        box(K.on(a, y, .55), (.13, .12, 1.25), old, .025, (R.uniform(-.06, .06), R.uniform(-.06, .06), R.random())); [box(((a + b) / 2, y - .07, height((a + b) / 2, y) + z + R.uniform(-.03, .03)), (1.78, .05, .11), oldX, .015, (0, R.uniform(-.02, .02), R.uniform(-.02, .02))) for z in (.42, .74, 1.03)]

# ---------------------------------------------------------------- lab, sideshow, motel, town
chalk = emit('chalk', '#f7f5ea', .85); chalkR = emit('chalkR', '#ff6a5c', 1.1); chalkB = emit('chalkB', '#7fc4ff', 1.); stemG = emit('stemG', '#ffd84a', 2.2); gold = mat('gold', '#f0bb3c', .2, 1, '#d99a24', 9, .5); goldP = mat('goldP', '#ffc93a', .4, 0, coat=.6); goldP.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = srgb('#ffb52a'); goldP.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .35; bronze = mat('bronze', '#b98a4e', .32, .95, '#6f8a78', 5, .7, bump=.2, bscale=50, grime=.8); bulb = emit('bulb', '#ffd79a', 9); night_m = {}
def lampglow(x, y, z, k, col=(1, .72, .4), r=.12): l = bpy.data.lights.new('lamp', 'POINT'); l.energy = k; l.color = col; l.shadow_soft_size = r; o = bpy.data.objects.new('lamp', l); COL.objects.link(o); o.location = (x, y, z); return o
def night():
    E, k, cl, sun = SKY(); [setattr(e, 'color', srgb(c)) for e, c in zip(E, ('#5a4a78', '#34386f', '#1b2352', '#0c1233'))]; k.default_value = .9; cl.default_value = srgb('#4a4a7c'); sun.energy = 2.4; sun.color = (.55, .68, 1)
    st = lump(.5, 0, emit('star', '#fff6dd', 3.5), 0, 1); q = random.Random(4); it = []
    for _ in range(420): a, e = q.uniform(.25, pi - .25), q.uniform(.12, 1.2); it.append((Vector((cos(a) * cos(e), sin(a) * cos(e), sin(e))) * 420, 0, 0, 1.1 * q.uniform(.5, 1.6)))
    scatter('stars', st, it); m = lump(17, 0, emit('moon', '#fff3d0', 1.6), 0, 4); m.location = (120, 370, 235)
def board(x, y, z, w, h):
    """blackboard with a wooden frame and a chalk ledge"""
    box((x, y, z), (w, .05, h), mat('slate', '#2f4a42', .85, 0, '#3a5a50', 2.5, .7), .004); [box((x, y - .02, z + s * h / 2), (w + .16, .1, .09), K.wood) for s in (-1, 1)]; [box((x + s * w / 2, y - .02, z), (.09, .1, h), K.woodY) for s in (-1, 1)]; box((x, y - .09, z - h / 2 - .02), (w, .14, .03), K.wood); [cyl((x + d, y - .1, z - h / 2 + .015), .012, .09, m, 'X') for d, m in ((-.6, chalk), (-.42, chalkR), (.5, chalkB))]; box((x + .85, y - .1, z - h / 2 + .03), (.2, .08, .05), old)
def drawing(x, y, z, k=1.):
    """chalk chicken: where the axe went, the vein it missed, and the part of the brain that stayed; returns the glowing dot"""
    L_ = lambda P, m, r=.011: tube([(x + a * k, y, z + b * k) for a, b in P], r, m); L_([(-.78, .28), (-.62, .02), (-.25, -.36), (.25, -.36), (.55, -.05), (.6, .3), (.63, .58)], chalk); L_([(-.78, .28), (-.4, .2), (.08, .14), (.28, .34), (.33, .58)], chalk); [L_([(-.72, .25), (-1.0, .5 - .13 * i), (-1.12, .3 - .16 * i)], chalk) for i in range(4)]; L_([(-.35, .06), (.0, -.12), (.2, .02)], chalk); L_([(-.3, .05), (-.05, -.2), (.2, .02)], chalk)
    for d in (-.1, .14): L_([(d, -.36), (d, -.62)], chalk); [L_([(d, -.62), (d + e, -.68)], chalk) for e in (-.1, .02, .13)]
    for i in range(11): a = -.25 + i * .33; L_([(.49 + .23 * cos(a), .78 + .22 * sin(a)), (.49 + .23 * cos(a + .1), .78 + .22 * sin(a + .1)), (.49 + .23 * cos(a + .2), .78 + .22 * sin(a + .2))], chalk, .009)
    [L_([(.72, .8), (.9, .74), (.73, .69)], chalk, .009)]; [L_([(.02 + .16 * i, .69 - .012 * i), (.11 + .16 * i, .683 - .012 * i)], chalkR, .014) for i in range(7)]; L_([(.52, .6), (.5, .3), (.36, .05), (.1, -.08)], chalkB, .016)
    g = lump(.075, 0, stemG, 0, 3); g.location = (x + .42 * k, y - .02, z + .6 * k); g.scale = (1, .3, 1); return g
def lab():
    """university lab: tiled floor, green walls, shelves of glass, blackboard, table, microscope"""
    wl, wl2 = mat('wallG', '#a9c2ac', .85, 0, '#97b39c', 1.5, .6, bump=.15, bscale=40), mat('wallC', '#efe6cf', .85, 0, '#ddd2b6', 1.5, .6); fa, fb = mat('tileA', '#e4dcc8', .3, 0, coat=.4), mat('tileB', '#6f8a88', .3, 0, coat=.4)
    [box((-3.2 + .5 * i, -3.6 + .5 * j, -.02), (.49, .49, .04), (fa, fb)[(i + j) % 2], .004) for i in range(14) for j in range(14)]; box((0, 3.1, 2.6), (7.2, .1, 5.2), wl2); box((0, 3.04, .55), (7.2, .05, 1.1), wl); box((0, 3.0, 1.12), (7.2, .08, .07), K.wood); box((-3.4, 0, 2.6), (.1, 7, 5.2), wl2); box((-3.34, 0, .55), (.05, 7, 1.1), wl); box((3.4, 1.2, 2.6), (.1, 4.4, 5.2), wl2)
    c = box((0, .2, 5.0), (7.2, 7.6, .1), trim, 0); [box((x, .2, 4.9), (.16, 7.4, .18), K.wood) for x in (-2.4, 0, 2.4)]
    for o in COL.objects:
        if o.location.z > 4.85: o.visible_shadow = o.visible_diffuse = False # seen by the camera, but daylight still comes in
    board(0, 2.98, 2.62, 3.5, 1.9); text('UNIVERSITY OF UTAH', (0, 2.98, 3.86), .25, K.wood, ext=.015)
    cols = [(.35, .75, .5, 1), (.9, .55, .2, 1), (.4, .6, .95, 1), (.85, .35, .55, 1), (.95, .85, .3, 1)]; liq = [mat('liq%d' % i, '#%02x%02x%02x' % tuple(int(255 * v) for v in c[:3]), .15, 0, coat=1) for i, c in enumerate(cols)]; gl = mat('labglass', '#d9ecf0', .08, 0, coat=1)
    for s in (-1, 1):
        for z in (1.55, 2.2, 2.85):
            box((s * 2.62, 2.8, z), (1.2, .36, .05), K.wood); [box((s * 2.62 + d, 2.86, z - .1), (.04, .22, .16), iron) for d in (-.5, .5)]
            for i in range(5):
                x, m, k = s * 2.62 - .46 + .23 * i, liq[(i * 3 + int(z * 4) + s) % 5], (i + int(z * 7) + s) % 3; at = (x, 2.76, z + .025)
                if k == 0: lathe([(.085, 0), (.09, .02), (.032, .17)], at, m, n=20); lathe([(.032, .17), (.026, .2), (.026, .28), (.034, .29)], at, gl, n=20)
                elif k == 1: lathe([(.05, 0), (.05, .22)], at, m, n=20); lathe([(.05, .22), (.05, .27), (.03, .3), (.036, .34)], at, gl, n=20)
                else: [box((x - .05 + .045 * b, 2.77, z + .025 + .14), (.038, .2, .28 - .03 * (b % 2)), (red, K.paintD, mat('bookB', '#3b5c8c', .6))[b], .006) for b in range(3)]
    box((0, .35, .74), (2.5, .95, .06), K.wood, .015); [box((a, .35 + b, .36), (.08, .08, .72), K.woodY) for a in (-1.15, 1.15) for b in (-.4, .4)]; box((0, -.1, .64), (2.3, .04, .14), K.wood)
    H = K.empty('scope'); H.location = (-.95, .12, .77); box((0, 0, .02), (.2, .24, .04), iron, .015, None, H); tube([(0, .08, .03), (0, .13, .2), (0, .07, .36)], .022, iron, H); cyl((0, 0, .17), .075, .015, iron, parent=H); cyl((0, .02, .33), .03, .22, brass, rot=(.25, 0, 0), parent=H); cyl((0, .05, .45), .022, .06, iron, rot=(.25, 0, 0), parent=H); cyl((.05, .12, .2), .03, .03, brass, 'X', parent=H)
    lathe([(.09, 0), (.095, .02), (.03, .18), (.03, .26), (.038, .27)], (.98, .2, .77), liq[2]); lathe([(.05, 0), (.05, .13)], (1.12, .02, .77), liq[1]); box((.72, .02, .785), (.26, .34, .012), trim, .002, (0, 0, .3)); box((.72, .02, .795), (.22, .3, .006), mat('paperL', '#ffffff', .9), .001, (0, 0, .3))
    for s in (-1, 1): cyl((s * 1.3, .9, 4.0), .012, 1.6, iron); lathe([(.05, .2), (.09, .16), (.3, 0), (.29, 0), (.08, .14)], (s * 1.3, .9, 3.1), K.paintD, ring=True); b = lump(.08, 0, bulb, 0, 3); b.location = (s * 1.3, .9, 3.12); lampglow(s * 1.3, .9, 3.0, 45, (1, .86, .64))
def tent(x, y, r=2.9, h=2.6):
    """round striped show tent with scalloped edge and pennant"""
    A, Bm = mat('strR', '#c8362c', .8, 0, bump=.3, bscale=90, grime=.4), mat('strW', '#f6ead0', .8, 0, bump=.3, bscale=90, grime=.4); n = 24
    for k in range(n):
        a, b = 2 * pi * k / n, 2 * pi * (k + 1) / n; m = (A, Bm)[k % 2]; ds = lambda q, z, rr: (x + rr * cos(q), y + rr * sin(q), z)
        if abs((a + b) / 2 - 1.5 * pi) > .34: D.flat('t', [[ds(a, 0, r), ds(b, 0, r), ds(b, h, r), ds(a, h, r)]], m)
        D.flat('t', [[ds(a, h, r * 1.06), ds(b, h, r * 1.06), ds(b, h + .75, r * .5), ds(a, h + .75, r * .5)], [ds(a, h + .75, r * .5), ds(b, h + .75, r * .5), ds((a + b) / 2, h + 1.9, .02)]], m); c = (a + b) / 2; D.flat('t', [[ds(a, h + .01, r * 1.07), ds(b, h + .01, r * 1.07), ds(lerp(a, b, .8), h - .2, r * 1.07), ds(c, h - .28, r * 1.07), ds(lerp(a, b, .2), h - .2, r * 1.07)]], (Bm, A)[k % 2])
    cyl((x, y, h + 2.2), .025, .8, brass); D.flat('p', [[(x, y, h + 2.6), (x + .6, y - .05, h + 2.45), (x, y, h + 2.3)]], A)
def lightstring(a, b, sag, n):
    P = [Vector(a).lerp(Vector(b), i / n) - Vector((0, 0, sag * sin(pi * i / n))) for i in range(n + 1)]; tube(P, .009, iron)
    for p in P[1:-1]: o = lump(.042, 0, bulb, 0, 2); o.location = p - Vector((0, 0, .06)); cyl(p - Vector((0, 0, .015)), .02, .04, brass)
def bigsign(x, y, z, w, h, lines, bg='#8f2a24', lit=True):
    """painted board on posts with bulbs round the edge; lines = (text, size, dz)"""
    H = K.empty('sign'); H.location = (x, y, z); box((0, 0, 0), (w, .07, h), mat('sg' + bg, bg, .6, 0, bump=.2, bscale=20, grime=.5), .02, None, H); [box((0, -.02, s * h / 2), (w + .1, .1, .07), gold, .01, None, H) for s in (-1, 1)]; [box((s * w / 2, -.02, 0), (.07, .1, h + .07), gold, .01, None, H) for s in (-1, 1)]; [text(t, (0, -.045, dz), s, (cream, goldP)[i % 2], parent=H, ext=.012) for i, (t, s, dz) in enumerate(lines)]
    if lit:
        n = int(w / .2); m = int(h / .2)
        for p in [(-w / 2 + w * i / n, s * h / 2) for i in range(n + 1) for s in (-1, 1)] + [(s * w / 2, -h / 2 + h * i / m) for i in range(1, m) for s in (-1, 1)]: o = lump(.028, 0, bulb, 0, 2); o.parent = H; o.location = (p[0], -.09, p[1])
    return H
def saguaro(x, y, h, seed=1):
    g = mat('cactus', '#4f7d4a', .75, 0, '#3a6139', 6, .6, bump=.5, bscale=40, grime=.6); b = K.on(x, y)
    def rib(P, r): tube(P, r, g); [tube([(p[0] + r * .93 * cos(a), p[1] + r * .93 * sin(a), p[2]) for p in P[:-1]], r * .16, g) for a in [k * pi / 6 for k in range(12)]] if len(P) < 4 else None; o = lump(r, 0, g, 0, 3); o.location = P[-1]
    rib([b, b + Vector((0, 0, h * .5)), b + Vector((0, 0, h))], .17); [rib([b + Vector((0, 0, h * z)), b + Vector((s * .42, 0, h * z)), b + Vector((s * .48, 0, h * z + .15)), b + Vector((s * .48, 0, h * z + l))], .115) for s, z, l in ((-1, .42, h * .36), (1, .3, h * .42))]
def motel(x, y):
    """long low roadside motel at night: lit windows, numbered doors, neon sign"""
    H = K.empty('motel'); H.location = K.on(x, y); B = lambda c, s, m, bv=.012, r=None: box(c, s, m, bv, r, H); st = mat('stucco', '#d9a583', .9, 0, '#c78f6d', 3, .6, bump=.5, bscale=30, grime=.5); lit = emit('lit', '#ffc873', 2.4); B((0, 1.5, 1.35), (10, 3, 2.7), st, .02); B((0, .9, 2.8), (10.6, 4.4, .14), trim); B((0, -1.28, 2.74), (10.7, .1, .24), K.paintD); [B((-5 + 2.5 * k, -1.1, 1.35), (.12, .12, 2.7), trim) for k in range(5)]; B((0, -.55, .06), (10.4, 1.3, .12), rock)
    for k in range(4):
        c = -3.75 + 2.5 * k; B((c - .55, -.02, 1.1), (.9, .08, 2.1), red); [B((c - .55, -.07, z), (.62, .03, .7), mat('redD', '#8f2a22', .5), .02) for z in (.65, 1.55)]; text(str(k + 1), (c - .55, -.1, 1.98), .2, brass, parent=H); B((c - .2, -.09, 1.05), (.05, .07, .05), brass, .02); B((c + .5, -.02, 1.45), (.95, .05, .9), lit, 0); [B((c + .5 + d, -.05, 1.45), (.06, .07, 1.0), trim) for d in (-.5, 0, .5)]; [B((c + .5, -.05, z), (1.08, .07, .07), trim) for z in (.97, 1.45, 1.93)]; [B((c + .5 + s * .38, -.04, 1.45), (.2, .02, .9), leafmat('curt', '#e8c79a', '#d9a878'), .004) for s in (-1, 1)]
        o = lump(.07, 0, bulb, 0, 3); o.parent = H; o.location = (c - .05, -.12, 2.2)
    return H
def neon(x, y, z=3.4):
    p = K.on(x, y); [cyl(p + Vector((d, 0, z / 2)), .06, z, K.paintD) for d in (-.55, .55)]; r = emit('neonR', '#ff4a5e', 7); b = emit('neonB', '#54d6ff', 6); box(p + Vector((0, 0, z + .3)), (2.1, .2, .85), mat('nb', '#22304a', .5, 0, grime=.4), .05); text('MOTEL', p + Vector((0, -.12, z + .33)), .52, r, ext=.012); tube([p + Vector(q) for q in ((-.95, -.12, z - .03), (.95, -.12, z - .03), (.95, -.12, z + .66), (-.95, -.12, z + .66), (-.95, -.12, z - .03))], .018, b, smooth=False); tube([p + Vector(q) for q in ((-.7, -.12, z - .5), (.55, -.12, z - .5), (.3, -.12, z - .3), (.55, -.12, z - .5), (.3, -.12, z - .7))], .022, b, smooth=False); box(p + Vector((0, 0, z - .5)), (1.7, .16, .6), mat('nb', '#22304a'), .05); lampglow(p.x, p.y - .6, z + .1, 60, (1, .3, .38), .4)
def shop(x, y, w, h, col, name, yaw=0., aw='#c8362c'):
    """small-town shop with cornice, striped awning, big window and upstairs windows"""
    H = K.empty('shop'); H.location = K.on(x, y); H.rotation_euler[2] = yaw; B = lambda c, s, m, bv=.012, r=None: box(c, s, m, bv, r, H); m = mat('br' + col, col, .85, 0, '#%02x%02x%02x' % tuple(int(int(col[i:i + 2], 16) * .82) for i in (1, 3, 5)), 5, .7, bump=.5, bscale=26, grime=.7); B((0, 1.5, h / 2), (w, 3, h), m, .01); gd = mat('pane', '#5f8fa6', .06, 0, coat=1)
    for k in range(int(h / .16)): B((0, -.002, .1 + .16 * k), (w, .012, .012), mat('mortar', '#cbb79c', .95), 0)
    B((0, -.08, h), (w + .24, .3, .16), trim); B((0, -.05, h - .2), (w + .1, .2, .1), trim); [B((-w / 2 + .15 + k * (w - .3) / 9, -.1, h - .1), (.09, .2, .14), trim) for k in range(10)]
    B((0, -.03, 2.45), (w - .2, .08, .42), mat('sb' + col, '#2f3f4a', .6), .01); text(name, (0, -.08, 2.45), .26, cream, parent=H, ext=.01); B((-.35, -.03, 1.15), (w * .56, .05, 1.4), gd, 0); [B((-.35 + s * w * .28, -.05, 1.15), (.08, .08, 1.5), trim) for s in (-1, 0, 1)]; [B((-.35, -.05, z), (w * .6, .08, .08), trim) for z in (.43, 1.87)]; B((w * .36, -.03, 1.0), (.75, .06, 2.0), K.woodY); B((w * .36, -.07, 1.35), (.5, .03, .9), gd, 0); B((w * .36 - .27, -.1, .95), (.04, .06, .14), brass)
    n = int(w / .28); [B((-w / 2 + .14 + .28 * k, -.42, 2.05), (.28, .95, .03), mat('aw' + aw, aw, .8) if k % 2 else mat('strW', '#f6ead0', .8), .004, (.42, 0, 0)) for k in range(n)]
    if h > 4:
        for s in (-1, 1): B((s * w * .24, -.02, 3.5), (.7, .05, 1.0), gd, 0); [B((s * w * .24 + d, -.05, 3.5), (.07, .08, 1.1), trim) for d in (-.37, 0, .37)]; [B((s * w * .24, -.06, z), (.9, .12, .1), trim) for z in (2.97, 4.05)]; B((s * w * .24, -.17, 2.95), (.8, .2, .14), K.wood); [D_ for D_ in ()]
def street():
    """the middle of Fruita: shops, lamps, flower pots, bunting"""
    country(); road = mat('road', '#8f8478', .95, 0, '#7a7068', 2, .6, bump=.6, bscale=60); grid(-3.4, 3.4, -9, 26, 60, road, 200).location.z = .02
    for i, (s, y, w, h, c, n, a) in enumerate(((-1, 5.5, 3.4, 4.9, '#b5563f', 'BAKERY', '#c8362c'), (1, 5.8, 3.4, 4.6, '#c79a5e', 'HARDWARE', '#2f7a68'), (-1, 9.6, 3.6, 4.4, '#8fa0a8', 'BOOKS', '#d9942e'), (1, 9.8, 3.6, 5.2, '#a8604e', 'DINER', '#3f6fb0'), (-1, 13.8, 3.6, 5.2, '#c9b088', 'BANK', '#c8362c'), (1, 13.9, 3.6, 4.4, '#8a5a4a', 'BARBER', '#c8362c'))): shop(s * 5.1, y, w, h, c, n, s * -.9, a)
    [box((s * 3.7, 6, .06), (.5, 30, .12), mat('kerb', '#cfc5b2', .9, 0, '#b8ad98', 4, .6, bump=.4, bscale=30), .03) for s in (-1, 1)]
    for s in (-1, 1):
        for y in (2.2, 7.6): cyl((s * 3.4, y, 1.6), .045, 3.2, K.paintD); lathe([(.12, 0), (.09, .1), (.05, .35)], (s * 3.4, y, .1), K.paintD); o = lump(.17, 0, emit('globe', '#fff1cf', 1.6), 0, 3); o.location = (s * 3.4, y, 3.3)
        [D.pot(s * 3.2, y) for y in (1.4, 3.4, 5.0)]
    cs = [mat('bu%d' % i, c, .8) for i, c in enumerate(('#e0453a', '#f3c03c', '#3f8fc4', '#4fa86a', '#f4efe2'))]
    for j, (y, z) in enumerate(((3.6, 3.75), (7.6, 4.0), (11.5, 4.3))):
        P = [Vector((-3.7 + 7.4 * i / 24, y, z - .45 * sin(pi * i / 24))) for i in range(25)]; tube(P, .01, rope); [D.flat('bf', [[p + Vector((-.13, 0, 0)), p + Vector((.13, 0, 0)), p + Vector((0, -.04, -.27))]], cs[(i + j) % 5]) for i, p in enumerate(P[1:-1])]
def plinth(x, y, h=.7):
    c = K.on(x, y); st = mat('plin', '#c9bda6', .85, 0, '#a99c84', 4, .6, bump=.4, bscale=24, grime=.7); [box(c + Vector((0, 0, z)), (w, w, t), st, .025) for w, z, t in ((1.5, .08, .16), (1.25, .22, .14), (1.0, .27 + h / 2 - .1, h - .1), (1.16, h + .2, .12))]; box(c + Vector((0, -.51, h * .55 + .1)), (.78, .03, .36), bronze, .01); text('MIKE', c + Vector((0, -.535, h * .55 + .15)), .2, goldP); text('1945 - 1947', c + Vector((0, -.535, h * .55 + .0)), .085, goldP); return h + .27
def scale_(x, y):
    """old shop scale with a big dial; returns the needle"""
    c = K.on(x, y); box(c + Vector((0, 0, .06)), (1.25, .95, .12), K.paintD, .03); box(c + Vector((0, 0, .15)), (1.05, .8, .05), steel, .015); box(c + Vector((0, .55, .95)), (.2, .16, 1.8), K.paintD, .03); lathe([(.55, 0), (.6, .02), (.6, .12), (.55, .14)], c + Vector((0, .5, 2.0)), brass, 'Y'); f = lathe([(.54, 0), (.54, .01)], c + Vector((0, .485, 2.0)), cream, 'Y'); y0 = y + .47
    for i in range(33): a = pi * 1.25 - 1.5 * pi * i / 32; l = .09 if i % 4 == 0 else .045; box((c.x + cos(a) * (.5 - l / 2), y0, c.z + 2.0 + sin(a) * (.5 - l / 2)), (l, .008, .012 if i % 4 == 0 else .007), dark, 0, (0, -a, 0))
    [text(str(i), (c.x + .34 * cos(pi * 1.25 - 1.5 * pi * i / 8), y0, c.z + 2.0 + .34 * sin(pi * 1.25 - 1.5 * pi * i / 8)), .11, dark) for i in range(9)]; text('POUNDS', (c.x, y0, c.z + 1.68), .08, red)
    N = K.empty('needle'); N.location = (c.x, y0 - .02, c.z + 2.0); D.flat('n', [[(-.08, 0, -.012), (.0, 0, -.025), (.43, 0, 0), (0, 0, .025), (-.08, 0, .012)]], red).parent = N; cyl((0, -.005, 0), .035, .03, brass, 'Y', parent=N); return N
needle = lambda lb: -(pi * 1.25 - 1.5 * pi * lb / 8)
def cloche(x, y, z):
    """silver dome with a knob; returns the lid"""
    H = K.empty('cloche'); H.location = (x, y, z); n = 14; ch = mat('silver', '#e6e8ea', .12, 1); lathe([(.62, 0), (.62, .03)] + [(.6 * cos(a), .05 + .95 * sin(a)) for a in [pi / 2 * i / n for i in range(n)]] + [(.05, 1.0)], (0, 0, 0), ch, n=64, parent=H); lathe([(.03, 1.0), (.03, 1.04), (.065, 1.08), (.05, 1.14), (.01, 1.16)], (0, 0, 0), gold, parent=H); return H
def cup(x, y, z, s=1.):
    H = K.empty('cup'); H.location = (x, y, z); H.scale = (s,) * 3; box((0, 0, .05), (.26, .26, .1), dark, .02, None, H); lathe([(.1, .1), (.09, .12), (.03, .17), (.03, .26), (.06, .29), (.15, .4), (.17, .6), (.185, .61), (.18, .63), (.14, .6)], (0, 0, 0), gold, parent=H, n=48); [tube([(s_ * .16, 0, .56), (s_ * .27, 0, .55), (s_ * .26, 0, .4), (s_ * .13, 0, .37)], .014, gold, H) for s_ in (-1, 1)]; text('1', (0, -.165, .48), .16, dark, parent=H); return H

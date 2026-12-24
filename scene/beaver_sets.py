"""Places and props of the beaver film: 1948 Idaho, a mountain meadow, a small plane, drop boxes and parachutes."""
import kit as K, dress as D
from kit import *
from wojtek_sets import text, hill
from mike_sets import rope, rust, steel, zinc, dark, water, stump, lampglow
pineA, pineB = leafmat('pineA', '#2f6b43', '#1d4a31'), leafmat('pineB', '#4c8650', '#2c6040'); boxW = mat('boxwood', '#d3a566', .75, 0, '#a87a42', 3, .7, bump=.5, bscale=12, grime=.8, stretch=(.6, 7, 7)); elastic = mat('elastic', '#2f3a4c', .7, 0, '#232b3a', 30, .4, bump=.3, bscale=160)
alu = mat('alu', '#cfd6da', .3, .85, '#aab3ba', 3, .5, bump=.05, bscale=30, grime=.5); stripe = mat('stripe', '#d9482f', .32, 0, '#b83a26', 3, .4, coat=.7, grime=.4); navy = mat('navy', '#28405e', .35, 0, coat=.6, grime=.4); glassD = mat('glassD', '#20313d', .06, 0, coat=1)
def snowrock():
    if 'snowrock' in MATS: return MATS['snowrock']
    m = mat('snowrock', '#7f8794', .95, 0, '#58606d', .12, .6, bump=1., bscale=.6, stretch=(1, 1, 2.2)); N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; g = N.new('ShaderNodeNewGeometry'); z = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], z.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .2; n.inputs['Detail'].default_value = 9; L.new(g.outputs['Position'], n.inputs['Vector'])
    a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; L.new(n.outputs[0], a.inputs[0]); a.inputs[1].default_value = 95; L.new(z.outputs[2], a.inputs[2]); r = N.new('ShaderNodeMapRange'); r.inputs[1].default_value = 63; r.inputs[2].default_value = 68; L.new(a.outputs[0], r.inputs[0]); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(r.outputs[0], x.inputs[0]); old = b.inputs['Base Color'].links[0].from_socket; L.new(old, x.inputs[6]); x.inputs[7].default_value = srgb('#f7fbff'); L.new(x.outputs[2], b.inputs['Base Color']); return m
def pine_(m, seed, n=17):
    """one conifer 1 m tall: drooping branches carrying flat sprays of needles"""
    q = random.Random(seed); v, f = [], []
    for i in range(n):
        t = i / (n - 1); z = .12 + .83 * t; l = .235 * (1 - t) ** .85 + .012; k = int(13 - 7 * t)
        for j in range(k):
            a = 2 * pi * (j + .5 * (i % 2) + q.uniform(-.25, .25)) / k; L_ = l * q.uniform(.78, 1.12); c, s = cos(a), sin(a); dr = .34 + .2 * (1 - t)
            for u in [w / 13 for w in range(1, 14)]:
                for sd in (-1, 1):
                    r = L_ * u; p = Vector((c * r, s * r, z - dr * r * u + .03 * u * l)); w = .06 * (1.15 - u) * (1 - .55 * t) + .012; e = p + Vector((c * w * .8 - s * sd * w, s * w * .8 + c * sd * w, -.35 * w * q.uniform(.4, 1.6))); b = Vector((-s, c, .25)) * .006 * (1.6 - t); k0 = len(v); v += [p - b, p + b, e]; f.append((k0, k0 + 1, k0 + 2))
    me = bpy.data.meshes.new('pine'); me.from_pydata(v, [], f); o = obj('pine', me, m); return o
def pines(items):
    """items = (x, y, z, height); three shapes, real instances"""
    for i, m in enumerate((pineA, pineB, pineA)):
        it = [(Vector(p[:3]) + Vector((0, 0, -.03 * p[3])), R.uniform(0, 6.3), 0, p[3]) for p in items[i::3]]
        if it: scatter('pines', pine_(m, i + 4), it); scatter('trunks', lathe([(.02, 0), (.014, .2), (.008, .7), (.001, .97)], (0, 0, 0), K.bark, n=9), it)
def valley(near=26, side=5.2):
    """green mountain meadow, pine woods, snowy peaks"""
    K.ROAD[0] = False; K.soil = mat('soil_idaho', '#7d8a48', .95, 0, '#8f7a4c', .7, .6, bump=1, bscale=24, detail=10); K.stoneL, K.rock, K.stoneD = mat('sLb', '#c6c5bb', .9, 0, '#a09f95', 3, .6, bump=.6, bscale=20), mat('sMb', '#8f9296', .9, 0, '#6e7175', 3, .6, bump=.6, bscale=16), mat('sDb', '#62656b', .9, 0, '#4b4e54', 3, .6, bump=.6, bscale=20)
    K.ground(-24, 24, -10, 34); m = snowrock(); wood_ = mat('woodhill', '#3f6b45', .95, 0, '#2c5238', .3, .6, bump=1, bscale=2)
    H = [hill(x, y, r, h, m, s, 0, 330) for x, y, r, h, s in ((-34, 150, 62, 47, 2), (30, 165, 70, 56, 7), (88, 150, 58, 42, 4), (-92, 150, 56, 38, 9))]; F = [hill(x, y, r, h, wood_, s, 0, 80, .6) for x, y, r, h, s in ((-46, 78, 44, 12, 3), (44, 82, 46, 13, 6), (0, 96, 50, 9, 8))]; it = []
    it += [(*q(R.uniform(-.8, .8), R.uniform(-.95, -.5)), R.uniform(3, 5)) for q in H for _ in range(330)]
    for q in F: it += [(*q(R.uniform(-.95, .95), R.uniform(-.98, .2)), R.uniform(3.4, 6.2)) for _ in range(620)]
    it += [(x, y, height(x, y), R.uniform(3.2, 6.4)) for x, y in ((R.uniform(-46, 46), R.uniform(30, 58)) for _ in range(near * 9))]; it += [(s * R.uniform(side, 17), y, 0, R.uniform(2.8, 5.6)) for s in (-1, 1) for y in [R.uniform(8, 30) for _ in range(near // 2)]]; pines(it)
def meadow(clear=1.6, front=True, pond=None):
    """grass, wild flowers and pebbles round an open middle"""
    def far():
        while True:
            p = (R.uniform(-11, 11), R.uniform(1.5, 24))
            if not pond or math.hypot((p[0] - pond[0]) / pond[2], (p[1] - pond[1]) / pond[3]) > 1.12: return p
    near = lambda: (R.gauss(0, 2.5), R.gauss(-1.2, 1.9)); s = lambda: (R.choice((-1, 1)) * R.uniform(clear, 6), R.uniform(-3.6, 4))
    plants('green', 3400, far, .5, 1.3); plants('grass', 700, far, .5, 1.2); plants('green', 3600, near, .16, .42); plants('green', 900, lambda: (R.gauss(0, 1.3), R.uniform(-4.2, -2.2)), .14, .34); plants('green', 700, s, .4, 1.0); plants('grass', 160, s, .4, 1.0); stones(3200, near, 9); D.litter(170, near); D.flowers(260, s); D.flowers(420, far)
    if front: fg = lambda: (R.choice((-1, 1)) * R.uniform(.85, 1.8), R.uniform(-3.7, -2.9)); plants('green', 44, fg, .5, 1.); D.flowers(60, fg)
def cloth(name, c, k=.45):
    """thin fabric: light shines through it"""
    m = mat(name, c, .8, 0, None, 5, .4, bump=.35, bscale=120); N, L = m.node_tree.nodes, m.node_tree.links; o = next(n for n in N if n.type == 'OUTPUT_MATERIAL'); t = N.new('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value = srgb(c); x = N.new('ShaderNodeMixShader'); x.inputs[0].default_value = k; L.new(N['Principled BSDF'].outputs[0], x.inputs[1]); L.new(t.outputs[0], x.inputs[2]); L.new(x.outputs[0], o.inputs[0]); return m
chuteA, chuteB = cloth('chuteA', '#fff4dc'), cloth('chuteB', '#f0642c')
planks = [mat('plank%d' % i, a, .75, 0, b, sc, .8, bump=.6, bscale=14, grime=.8, stretch=(.5, 8, 8)) for i, (a, b, sc) in enumerate((('#d9ac6e', '#a5763c', 3), ('#cf9f5f', '#94672f', 3.7), ('#e0b87e', '#b58648', 2.5), ('#c49357', '#8a5f2e', 4.3)))]; ink = mat('stencil', '#4a231a', .85); paper = mat('paper', '#f4ead0', .9, 0, '#d9c79c', 8, .5, bump=.2, bscale=80); labelR = mat('labelR', '#c9382e', .7, 0, '#a82c24', 12, .5)
def straw_in(parent, X, Y, z, n=900):
    """loose straw heaped in the box"""
    v, f = [], []
    for _ in range(n):
        p = Vector((R.uniform(-X, X), R.uniform(-Y, Y), 0)); p.z = z + .05 * (1 - (p.x / X) ** 2) * R.random() + (.05 if R.random() < .1 else 0); d = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(.1, .35))).normalized() * R.uniform(.05, .13); w = Vector((-d.y, d.x, 0)).normalized() * .0028; q = len(v); v += [p - w, p + w, p + d + w, p + d - w]; f.append((q, q + 1, q + 2, q + 3))
    me = bpy.data.meshes.new('straw'); me.from_pydata(v, [], f); obj('straw', me, leafmat('strawI', '#e8c56a', '#c99a3c'), parent)
def dropbox(open_=1., s=1., full=True):
    """two lidless wooden halves hinged like a suitcase, air holes, wide elastic bands; open_ 0..1 swings the top half back; full = straw, nails, rope and labels"""
    H = K.empty('dropbox'); H.scale = (s,) * 3; X, Y, Z, t = 1.0, .66, .3, .024; top = K.empty('lid'); top.parent = H; top.location = (0, Y / 2, Z); top.rotation_euler[0] = -open_ * 2.35; pk = lambda: R.choice(planks); nails = []
    def half(P, y0, z0, up):
        for sx, sy, c in ((X, t, (0, -Y / 2)), (X, t, (0, Y / 2)), (t, Y, (-X / 2, 0)), (t, Y, (X / 2, 0))):
            for k in range(3): box((c[0], c[1] + y0, z0 + up * (.05 + .1 * k)), (sx + (t if sx > t else 0), sy, .094), pk(), .007, None, P)
        [box((-X / 2 + .1 + .2 * k, y0, z0 + up * .004), (.19, Y, t), pk(), .006, None, P) for k in range(5)]
        for a in (-1, 1):
            for b in (-1, 1): box((a * (X / 2 - .035), y0 + b * (Y / 2 - .035), z0 + up * Z / 2), (.045, .045, Z - .02), boxW, .006, None, P)
        for k in range(6): [(lathe([(.017, -.003), (.021, 0), (.017, .003)], (-X / 2 + .16 + .136 * k, y0 + e * (Y / 2 + .013), z0 + up * .25), steel, 'Y', 18, P, ring=True), cyl((-X / 2 + .16 + .136 * k, y0 + e * (Y / 2 + .0115), z0 + up * .25), .017, .004, dark, 'Y', .001, 14, P)) for e in (-1, 1)]
        for a in (-.29, .29): box((a, y0 - Y / 2 - .016, z0 + up * Z / 2), (.075, .008, Z), elastic, .003, None, P); [box((a + d, y0 - Y / 2 - .0205, z0 + up * Z / 2), (.004, .002, Z), mat('estitch', '#8fa3c4', .8), .0005, None, P) for d in (-.026, .026)]; box((a, y0 - Y / 2 - .022, z0 + up * .1), (.09, .012, .05), steel, .004, None, P); box((a, y0 - Y / 2 - .029, z0 + up * .1), (.05, .008, .012), dark, .002, None, P)
        if not full: return
        for e in (-1, 1): # nail heads, corner irons, rope handles
            [lathe([(.0075, 0), (.0065, .0035), (.001, .0045)], (a * (X / 2 - b), y0 - Y / 2 - .0125 if e < 0 else y0 + Y / 2 + .0125, z0 + up * (.03 + .1 * k + d)), steel, 'Y', 10, P, (0, 0, pi if e < 0 else 0)) for a in (-1, 1) for b in (.05,) for k in range(3) for d in (0, .04)]
            box((e * (X / 2 + .008), y0 - Y / 2 - .008, z0 + up * .15), (.03, .03, .075), steel, .004, None, P); tube([(e * (X / 2 + .012), y0 - .13, z0 + up * .19), (e * (X / 2 + .06), y0 - .1, z0 + up * .13), (e * (X / 2 + .068), y0, z0 + up * .1), (e * (X / 2 + .06), y0 + .1, z0 + up * .13), (e * (X / 2 + .012), y0 + .13, z0 + up * .19)], .013, rope, P); [lump(.024, .1, rope, 3, 2).__setattr__('parent', None) for _ in ()]
    half(H, 0, 0, 1); half(top, -Y / 2, Z, -1)
    for a in (-.3, .3): cyl((a, Y / 2 + .02, Z), .014, .12, steel, 'X', parent=H)
    if full:
        straw_in(H, X / 2 - .05, Y / 2 - .05, .1); [text(q, (0, -Y / 2 - .0145, z), .072, ink, parent=H, ext=.001) for q, z in (('BEAVER', .155), ('AIR MAIL', .06))]
        # inside of the lid: a pasted label, arrows on the end boards and a paper tag
        lb = K.empty('label'); lb.parent = top; lb.location = (0, -Y / 2, Z - .019); lb.rotation_euler = (pi, 0, 0); box((0, 0, 0), (.5, .3, .003), paper, .001, (0, 0, -.03), lb); box((0, .105, .002), (.47, .06, .003), labelR, .001, (0, 0, -.03), lb); [text(q, (.0, y, .005), z, m, (0, 0, -.03), lb, .0008) for q, y, z, m in (('HANDLE WITH CARE', .105, .042, paper), ('LIVE BEAVERS', .018, .056, ink), ('DO NOT CHEW THE BOX', -.045, .032, ink), ('OPENS WHEN IT LANDS', -.095, .03, ink))]
        g = K.empty('tag'); g.parent = H; g.location = (.445, -Y / 2 - .024, .2); g.rotation_euler = (0, .22, 0); plate([(-.045, -.15), (.045, -.15), (.045, -.03), (.02, 0), (-.02, 0), (-.045, -.03)], -.003, .003, paper, .001, g); tube([(0, -.004, -.014), (.01, -.01, .02), (0, 0, .055)], .0028, rope, g); [text(q, (0, -.0045, z), .021, ink, parent=g, ext=.0004) for q, z in (('TO:', -.05), ('IDAHO', -.08), ('WILDS', -.105))]
    return H, top
def parachute(r=1.5, drop=2.6, box_=True, gores=16, full=True):
    """open canopy: stitched panels, reinforced hem and vent, rippled cloth, cords down to the harness round the box at the origin"""
    H = K.empty('chute'); C = K.empty('canopy'); C.parent = H; C.location = (0, 0, drop); v = []; sub, m_ = 8, 20; n = gores * sub
    def at(t, a, g, w=1.): puff_ = sin(pi * g) ** .8; rr = r * sin(t * 1.62) * (1 + .06 * puff_ * t); q = .006 * r * sin(a * 41 + t * 23) * t * sin(pi * g); return (rr * cos(a), rr * sin(a), .78 * r * cos(t * 1.62) + .045 * r * puff_ * t + q + .075 * r * puff_ * max(0, (t - .9) / .1))
    for j in range(m_ + 1):
        for i in range(n): v.append(at(.07 + .93 * j / m_, 2 * pi * i / n, (i % sub) / sub))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m_) for i in range(n)]; me = bpy.data.meshes.new('canopy'); me.from_pydata(v, [], f); obj('canopy', me, chuteA, C, True); me.materials.append(chuteB)
    for p in me.polygons: p.material_index = (p.index % n) // sub % 2
    seam = mat('seam', '#c9a878', .9); web = mat('webbing', '#7d7a4e', .9, 0, '#5f5c38', 30, .5, bump=.5, bscale=140)
    for t, th in ((1, .013), (.07, .013)) + (((.36, .005), (.62, .005), (.84, .005)) if full else ()): tube([Vector(at(t, 2 * pi * i / n, (i % sub) / sub)) * 1.001 for i in range(n + 1)], th, seam, C, False, res=1)
    for k in range(gores):
        a = 2 * pi * k / gores; tube([Vector(at(t_, a, 0)) * 1.002 for t_ in (.07, .3, .55, .8, 1)], .007, seam, C, res=1); e = (cos(a) * .1, sin(a) * .1, 1.02); p = at(1, a, 0); tube([(p[0], p[1], drop + p[2]), e, (0, 0, .9)], .0052, rope, H, False, res=1)
        if full: box((p[0] * .995, p[1] * .995, drop + p[2] + .03), (.02, .05, .08), web, .004, (0, 0, a), H)
    if box_:
        B, _ = dropbox(0, 1., False); B.parent = H; [tube([(x, y, .61), (0, 0, .9)], .013, web, H, False) for x in (-.45, .45) for y in (-.3, .3)]; lathe([(.045, -.01), (.06, 0), (.045, .01)], (0, 0, .92), steel, 'X', 24, H, ring=True)
        for x in (-.4, .4): [box((x, y, .3), (.055, .01, .63), web, .003, None, H) for y in (-.352, .352)]; [box((x, 0, z), (.055, .7, .01), web, .003, None, H) for z in (-.015, .612)]
    return H
def plane():
    """small twin-engined plane of the late 1940s, nose along +X, wheels on z = 0; -> root, propellers"""
    H = K.empty('plane'); B = lambda c, s, m, bv=.02, r=None: box(c, s, m, bv, r, H); P = [(3.62, 1.3, .03, .03), (3.45, 1.3, .22, .22), (3.0, 1.33, .4, .42), (2.4, 1.38, .52, .56), (1.6, 1.46, .6, .68), (.4, 1.5, .62, .7), (-1., 1.55, .55, .6), (-2.4, 1.66, .36, .42), (-3.7, 1.8, .17, .22), (-4.1, 1.84, .05, .08)]; n = 40; v = []
    X = [3.62 - 7.72 * i / 60 for i in range(61)]
    def at(x): i = next(k for k in range(len(P) - 1) if P[k + 1][0] <= x + 1e-6); a, b = P[i], P[i + 1]; t = (a[0] - x) / (a[0] - b[0]); return [lerp(p, q, t) for p, q in zip(a[1:], b[1:])]
    for x in X: z, w, h = at(x); v += [(x, w * cos(2 * pi * k / n), z + h * sin(2 * pi * k / n)) for k in range(n)]
    me = bpy.data.meshes.new('hull'); me.from_pydata(v, [], [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(60) for k in range(n)]); o = obj('hull', me, alu, H, True); [me.materials.append(m) for m in (stripe, glassD)]; me.update()
    for p in me.polygons: c = p.center; z, w, h = at(max(-4.09, min(3.6, c.x))); q = (c.z - z) / h; p.material_index = 1 if -.32 < q < -.06 or c.x > 3.3 else 2 if .36 < q < .84 and 1.75 < c.x < 2.55 and int((c.x - 1.75) / .13) % 3 != 2 else 0
    rv = []
    for x in (3.2, 2.6, 1.65, .7, -.3, -1.3, -2.3, -3.2): z, w, h = at(x); lathe([(1, -.008), (1.006, 0), (1, .008)], (x, 0, z), alu, 'X', 40, H).scale = (1, w, h); rv += [(Vector((x + d, w * 1.003 * cos(a), z + h * 1.003 * sin(a))), 0, 0, .011) for d in (-.035, .035) for a in [2 * pi * k / 64 for k in range(64)]]
    scatter('rivets', lump(1, 0, steel, 0, 2), rv).parent = H
    for k in range(4):
        x = 1.05 - .72 * k; z, w, h = at(x)
        for s in (-1, 1): a = .42; o = lathe([(.17, -.02), (.19, 0), (.17, .02), (.001, .02)], (x, s * w * cos(a) * 1.0, z + h * sin(a)), steel, 'Y', 28, H, (s * a, 0, 0)); o.scale = (1.15, .7, .85); o = lathe([(.15, -.02), (.15, .026), (.001, .03)], (x, s * w * cos(a), z + h * sin(a)), glassD, 'Y', 28, H, (s * a, 0, 0)); o.scale = (1.15, .9 , .85)
    def wing(x, z, span, c0, c1, th, dih, m, tipm):
        for s in (-1, 1):
            v = []; N_ = 10; pr = [(1, 0), (.93, .42), (.75, .8), (.5, 1), (.2, .6), (0, .05), (.2, -.25), (.6, -.4), (.93, -.25)]
            for i in range(N_ + 1): t = i / N_; c = lerp(c0, c1, t) * (1 if i < N_ else .55); v += [(x + c * (a - .55), s * span * t, z + dih * t + b * th * lerp(1, .5, t) * (1 if i < N_ else .4)) for a, b in pr]
            k = len(pr); fs = [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(N_) for j in range(k)] + [tuple(N_ * k + j for j in range(k))]; me = bpy.data.meshes.new('wing'); me.from_pydata(v, [], fs); o = obj('wing', me, m, H, True); me.materials.append(tipm); [setattr(p, 'material_index', int(abs(p.center.y) > span * .87)) for p in me.polygons]; o.modifiers.new('es', 'EDGE_SPLIT').split_angle = radians(50)
    wing(.75, 1.16, 5.6, 1.9, 1.0, .17, .5, alu, stripe); wing(-3.72, 1.95, 1.75, .95, .75, .07, .05, alu, stripe); props = []
    for s in (-1, 1):
        plate([(-4.15, 1.6), (-3.2, 1.6), (-3.05, 1.9), (-3.25, 2.5), (-3.55, 2.72), (-3.95, 2.68), (-4.2, 2.3)], s * 1.72 - .035, s * 1.72 + .035, alu, .03, H); plate([(-4.17, 2.15), (-3.12, 2.15), (-3.22, 2.4), (-4.2, 2.4)], s * 1.72 - .042, s * 1.72 + .042, stripe, .01, H)
        y = s * 1.55; z = 1.33; lathe([(.05, -1.5), (.24, -1.), (.4, -.2), (.45, .5), (.45, 1.0), (.4, 1.12), (.34, 1.14)], (1.3, y, z), alu, 'X', 40, H); lathe([(.452, .86), (.458, .9), (.458, 1.0), (.41, 1.115), (.36, 1.15), (.35, 1.06)], (1.3, y, z), stripe, 'X', 40, H, ring=True); cyl((2.36, y, z), .35, .02, dark, 'X', parent=H)
        for k in range(9): a = 2 * pi * k / 9; lathe([(.052, .0), (.052, .1), (.03, .14)], (2.37, y + .23 * cos(a), z + .23 * sin(a)), steel, 'X', 12, H)
        lathe([(.12, 0), (.12, .1), (.08, .2), (.001, .3)], (2.42, y, z), stripe, 'X', 26, H); q = K.empty('prop'); q.parent = H; q.location = (2.58, y, z); props.append(q)
        for k in range(2): o = box((0, 0, (k * 2 - 1) * .52), (.035, .15, .92), dark, .016, (0, 0, .5 * (k * 2 - 1)), q); box((0, 0, (k * 2 - 1) * .93), (.037, .152, .11), mat('tipY', '#f2c23a', .4), .016, (0, 0, .5 * (k * 2 - 1)), q)
        lathe([(.3, -.09), (.38, -.1), (.41, -.05), (.41, .05), (.38, .1), (.3, .09)], (1.6, y, .41), rubber, 'Y', 40, H); lathe([(.05, -.115), (.22, -.1), (.22, .1), (.05, .115)], (1.6, y, .41), alu, 'Y', 24, H); [tube([(1.6, y + e * .15, .41), (1.45, y + e * .15, 1.2)], .035, steel, H, False) for e in (-1, 1)]
    cyl((-3.6, 0, .95), .1, .09, rubber, 'Y', parent=H); tube([(-3.6, 0, .95), (-3.4, 0, 1.6)], .03, steel, H, False); tube([(.9, 0, 2.18), (.86, 0, 2.55)], .012, steel, H, False); tube([(.86, 0, 2.54), (-3.75, 0, 2.02)], .005, steel, H, False)
    x = -1.62; z, w, h = at(x); [box((x + dx, -w * .97, z + dz), sz, dark, .006, (-.0, 0, 0), H) for dx, dz, sz in ((-.42, 0, (.018, .05, .82)), (.42, 0, (.018, .05, .82)), (0, .41, (.85, .05, .018)), (0, -.41, (.85, .05, .018)))]; text('NC 1948', (-2.75, -.36, 1.92), .24, navy, (pi / 2, 0, pi), H, .004).rotation_euler = (pi / 2, 0, 0)
    [tube([(1.5 + .1 * k, y_ * 1.55 + .3 * e, 1.0), (1.2 + .1 * k, y_ * 1.55 + .36 * e, .98), (.95 + .1 * k, y_ * 1.55 + .38 * e, .97)], .035, rust, H) for y_ in (-1, 1) for e in (-1, 1) for k in (0, 1)]; [text('BUSY BEAVER', (2.05, s_ * .525, 1.2), .15, navy, (pi / 2, 0, 0 if s_ < 0 else pi), H, .003) for s_ in (-1, 1)]
    return H, props

# ---------------------------------------------------------------- forest floor, lake, cabin
fernM = leafmat('fern', '#5f9a45', '#3f7a35'); cloverM = leafmat('clover', '#5f9e4a', '#7fb85e'); capR = mat('capR', '#d8382a', .35, 0, '#b3281f', 9, .5, coat=.5); capB = mat('capB', '#b98352', .6, 0, '#8f6038', 9, .6, coat=.2); stalk = mat('stalk', '#f3e9d6', .8, 0, '#d9c8a8', 12, .5); bite = mat('bite', '#e8c48e', .8, 0, '#c99a5c', 9, .7, bump=.9, bscale=45, stretch=(3, 3, .8)); barkP = mat('barkP', '#76543a', .95, 0, '#4a3322', 5, .7, bump=1., bscale=16, stretch=(4, 4, .6), grime=.8); logM = mat('logM', '#a5764a', .85, 0, '#744d2c', 4, .7, bump=.7, bscale=14, grime=.9, stretch=(.6, 6, 6)); lakeM = mat('lake', '#2f7f9a', .035, 0, '#2a6c88', .3, .5, bump=.18, bscale=3.2, stretch=(1, 3.5, 1), coat=1)
def ferns(n, pick, lo=.6, hi=1.2):
    v, f = [], []
    for k in range(9):
        a = 2 * pi * k / 9 + .3 * sin(k * 2.3); c, s = cos(a), sin(a); l = .3 * (1 + .15 * sin(k * 5))
        for u in [j / 15 for j in range(1, 16)]:
            p = Vector((c * l * u, s * l * u, .26 * sin(u * 2.2) + .01)); w = .085 * sin(pi * min(1, u * .9 + .12)) + .006
            for sd in (-1, 1): e = p + Vector((-s * sd * w + c * w * .45, c * sd * w + s * w * .45, -.02)); q = len(v); v += [p - Vector((c, s, 0)) * .009, p + Vector((c, s, 0)) * .009, e]; f.append((q, q + 1, q + 2))
    me = bpy.data.meshes.new('fern'); me.from_pydata(v, [], f); scatter('ferns', obj('fern', me, fernM), D.spots(n, pick, lo, hi, 0))
def clover(n, pick):
    P = []; q = random.Random(3)
    for _ in range(26):
        x, y, z, y0 = q.gauss(0, .1), q.gauss(0, .1), q.uniform(.025, .05), q.uniform(0, 6)
        for k in range(3): a = y0 + 2.094 * k; c, s = cos(a), sin(a); P.append([(x, y, z), (x + .012 * c - .009 * s, y + .012 * s + .009 * c, z + .004), (x + .025 * c - .005 * s, y + .025 * s + .005 * c, z + .003), (x + .025 * c + .005 * s, y + .025 * s - .005 * c, z + .003), (x + .012 * c + .009 * s, y + .012 * s - .009 * c, z + .004)])
    scatter('clover', D.flat('clover', P, cloverM), D.spots(n, pick, .8, 1.5, 0, .05))
def mushrooms(x, y, n=5, m=None, s=1.):
    for k in range(n):
        a, r, h = 2.4 * k, .06 * k ** .7 * s, (.13 - .014 * k) * s; p = on(x + r * cos(a), y + r * sin(a) * .7); tube([p, p + Vector((.008, 0, h))], .017 * s, stalk, taper=[1.3, .85]); w = .062 * s * (1 - .09 * k); c = lathe([(w * .55, -.004), (w, 0), (w * .93, w * .35), (w * .62, w * .66), (.001, w * .8)], p + Vector((.008, 0, h)), m or capR, n=28); c.rotation_euler = (.12 * sin(k * 3), .12 * cos(k * 2), 0)
        for j in range(9): b = 2.4 * j; q = w * (.25 + .07 * j); lump(w * .1, .1, stalk, j, 2, (1, 1, .5)).location = p + Vector((.008 + q * cos(b), q * sin(b), h + w * .8 * (1 - (q / w) ** 2) ** .62))
def gnawed(x, y, r=.16, h=.5):
    """tree stump chewed to a point by beavers, with chips all round"""
    b = on(x, y); n = 36; P = [(1.35, 0), (1.1, .1), (1., .3), (1., .5), (.86, .56), (.62, .7), (.4, .84), (.2, .95), (.03, 1.)]; v = []
    for z, (w, t) in enumerate(P): v += [(r * w * (1 + .05 * sin(5 * a) + (.1 * abs(sin(4.5 * a + t * 9)) if t > .52 else .03 * sin(11 * a))) * cos(a), r * w * (1 + .05 * sin(5 * a) + (.1 * abs(sin(4.5 * a + t * 9)) if t > .52 else .03 * sin(11 * a))) * sin(a), h * t) for a in [2 * pi * k / n for k in range(n)]]
    me = bpy.data.meshes.new('gnaw'); me.from_pydata(v, [], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(P) - 1) for i in range(n)]); o = obj('gnaw', me, barkP, smooth=True); o.location = b; me.materials.append(bite); [setattr(p, 'material_index', int(p.index // n >= 3)) for p in me.polygons]
    c = lump(.022, .25, bite, 2, 2, (1.6, .8, .25)); scatter('chips', c, D.spots(150, lambda: (x + R.gauss(0, r * 1.6), y + R.gauss(0, r * 1.5)), .5, 1.4, .006, .5))
def gnawed_log(x, y, l, yaw, r=.13):
    """felled trunk with one chewed, pointed end"""
    H = K.empty('glog'); H.location = on(x, y, r * .85); H.rotation_euler[2] = yaw; lathe([(r * .02, 0), (r * .4, .1), (r * .75, .2), (r * .97, .27)], (-l / 2 - .27, 0, 0), bite, 'X', 32, H); lathe([(r, 0), (r * .98, l * .4), (r * .9, l)], (-l / 2, 0, 0), barkP, 'X', 36, H); lathe([(r * .86, 0), (r * .86, .004), (.001, .005)], (l / 2, 0, 0), bite, 'X', 32, H); [lathe([(r * q, 0), (r * q + .003, .003), (r * q + .006, 0)], (l / 2 + .004, 0, 0), barkP, 'X', 28, H) for q in (.2, .38, .56, .72)]
    [tube([(t, 0, r * .7), (t + .05, s_ * .08, r + .1), (t + .12, s_ * .16, r + .22)], .02, barkP, H, taper=[1.2, .8, .4]) for t, s_ in ((-.2 * l, 1), (.12 * l, -1), (.3 * l, 1))]
def cabin(x, y, yaw=0, s=1.):
    """log cabin with porch, stone chimney, lit windows and a stack of firewood"""
    H = K.empty('cabin'); H.location = on(x, y); H.rotation_euler[2] = yaw; H.scale = (s,) * 3; B = lambda c, q, m, bv=.012, r=None: box(c, q, m, bv, r, H); w, l, r = 4.2, 3.4, .13
    for k in range(9):
        z = .16 + .245 * k; [cyl((0, e * l / 2, z), r, w + .5, logM, 'X', .02, 14, H) for e in (-1, 1)]; [cyl((e * w / 2, 0, z + .12), r, l + .5, logM, 'Y', .02, 14, H) for e in (-1, 1)]
    for e in (-1, 1):
        for k in range(7): cyl((e * w / 2, 0, 2.4 + .2 * k), .12, (l + .3) * (1 - k / 7.4), logM, 'Y', .02, 12, H)
        for row in range(11): [B((-w / 2 - .3 + .3 * (i + .5 * (row % 2)), e * (2.05 - .182 * row), 2.2 + .148 * row), (.285, .27, .035), planks[(row * 3 + i * 5) % 4] if (i + row) % 5 else rust, .006, (-e * .68, 0, 0)) for i in range(17)]
    B((-.75, -l / 2 - .14, 1.0), (.9, .07, 1.9), barkP); [B((-.75 + .22 * d, -l / 2 - .19, 1.0), (.2, .04, 1.8), planks[1]) for d in (-1.5, -.5, .5, 1.5)]; B((-.45, -l / 2 - .23, 1.0), (.05, .05, .05), steel, .02)
    B((.95, -l / 2 - .14, 1.35), (1.05, .06, .8), emit('winglow', '#ffcf7a', 1.6)); [B((.95 + d, -l / 2 - .19, 1.35), (.07, .06, .95), planks[2]) for d in (-.54, 0, .54)]; [B((.95, -l / 2 - .19, z), (1.2, .06, .07), planks[2]) for z in (.93, 1.35, 1.78)]; [B((.95 + e * .82, -l / 2 - .17, 1.35), (.4, .04, .95), capR) for e in (-1, 1)]
    for k in range(60): B((w / 2 + .62 + R.uniform(-.03, .03), -1.2 + .24 * (k % 10), .14 + .2 * (k // 10)), (.1, .1, .1), bite, .01) if k < 0 else cyl((w / 2 + .5, -1.2 + .22 * (k % 10) + .1 * (k // 10 % 2), .13 + .17 * (k // 10)), .1, .7, barkP, 'X', .012, 10, H)
    for k in range(64): o = lump(.17, .2, K.stoneL if k % 3 else K.rock, k, 2, (1.1, .9, .75)); o.parent = H; o.location = (-w / 2 - .28 + .3 * (k % 2), .3 * ((k // 2) % 2) - .1, .1 + .13 * (k // 2) + .0)
    return H
def lake(x, y, rx, ry):
    """still water with a pebbled shore and reeds"""
    n = 90; q = lambda k, g=1.: (x + rx * g * (1 + .09 * sin(3 * k) + .05 * sin(7 * k + 1)) * cos(k), y + ry * g * (1 + .09 * sin(3 * k) + .05 * sin(7 * k + 1)) * sin(k)); me = bpy.data.meshes.new('lake'); me.from_pydata([(*q(2 * pi * k / n), .12) for k in range(n)], [], [tuple(range(n))]); obj('lake', me, lakeM)
    v = [(*q(2 * pi * k / n, g), z) for g, z in ((.97, .1), (1.03, .16), (1.1, .1), (1.2, -.05)) for k in range(n)]; me = bpy.data.meshes.new('shore'); me.from_pydata(v, [], [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(3) for k in range(n)]); obj('shore', me, mat('shore', '#b7a27c', .95, 0, '#8f7c5a', 1.5, .6, bump=1, bscale=20), smooth=True); e = lambda: q(R.uniform(0, 6.3), R.gauss(1.07, .05))
    scatter('shorest', lump(1, .3, K.stoneL, 3, 2, (1.2, 1, .6)), [(Vector((*e(), .12)), R.uniform(0, 6), 0, R.uniform(.03, .14)) for _ in range(420)]); scatter('reeds', tuft(K.leafB, 34, 1.1, .3, .009, False, 8), [(Vector((*q(R.choice((R.uniform(-.5, .5), R.uniform(2.6, 3.6))), 1.02), .08)), R.uniform(0, 6), 0, R.uniform(.5, .9)) for _ in range(70)])
def butterflies(P):
    for i, (x, y, z, yaw, a) in enumerate(P):
        m = [leafmat('bf%d' % k, *c) for k, c in enumerate((('#ff9a2e', '#ffd24a'), ('#5fa8e8', '#bfe2ff'), ('#fff0a0', '#ffffff')))][i % 3]; H = K.empty('bf'); H.location = (x, y, z); H.rotation_euler = (.35, .2, yaw); tube([(-.03, 0, 0), (.035, 0, .004)], .0045, dark, H)
        for s in (-1, 1): w = D.flat('w', [[(.03, 0, 0), (.06, s * .035, 0), (.055, s * .075, 0), (.02, s * .08, 0), (0, s * .03, 0)], [(0, 0, 0), (0, s * .03, 0), (-.012, s * .062, 0), (-.045, s * .055, 0), (-.05, s * .02, 0)]], m); w.parent = H; w.rotation_euler[0] = s * a
# ---------------------------------------------------------------- beaver works, map, plane interior
def sticks(it, m=None):
    """a heap of peeled and barky branches: it = [(centre, direction, length, radius)]"""
    for k, mt in enumerate((barkP, bite, logM)):
        v, f = [], []
        for c, d, l, r in it[k::3]:
            d = Vector(d).normalized(); a = d.cross(Vector((.3, .2, 1))).normalized(); b = d.cross(a); n = 7; q = len(v)
            for e, g in ((-.5, .8), (-.46, 1), (.44, .85), (.5, .5)): v += [Vector(c) + d * l * e + (a * cos(2 * pi * j / n) + b * sin(2 * pi * j / n)) * r * g for j in range(n)]
            f += [(q + i * n + j, q + i * n + (j + 1) % n, q + (i + 1) * n + (j + 1) % n, q + (i + 1) * n + j) for i in range(3) for j in range(n)] + [tuple(q + j for j in range(n)), tuple(q + 3 * n + j for j in range(n))]
        me = bpy.data.meshes.new('sticks'); me.from_pydata(v, [], f); obj('sticks', me, mt, smooth=True)
mud = mat('mud', '#5b4632', .85, 0, '#3f3024', 3, .6, bump=1., bscale=18)
def lodge(x, y, r=1.7, h=1.25, door=True):
    """beaver house: a dome of mud and branches with a dark doorway facing the camera"""
    lump(1, .1, mud, 4, 4, (r * .93, r * .93, h * .93)).location = (x, y, 0); it = []
    for _ in range(620):
        a, e = R.uniform(0, 6.3), math.asin(R.random() ** .8); n = Vector((cos(a) * cos(e) * r, sin(a) * cos(e) * r, sin(e) * h))
        if door and n.y < 0 and abs(n.x) < .42 * r / 1.7 and n.z < .62: continue
        it.append((Vector((x, y, 0)) + n, (R.gauss(0, 1), R.gauss(0, 1) , R.gauss(0, .35) + .5 * (sin(e) < .6) * R.random()), R.uniform(.5, 1.15), R.uniform(.016, .042)))
    sticks(it)
    if door: o = lump(.5, .04, dark, 1, 3, (.82, .55, 1.12)); o.location = (x, y - r * .82, .14); tube([(x - .46, y - r * 1.02, 0), (x - .4, y - r * 1.05, .52), (x, y - r * 1.02, .78), (x + .4, y - r * 1.05, .52), (x + .46, y - r * 1.02, 0)], .055, bite)
def dam(y, x0, x1, h=.8):
    """wall of branches, logs, stones and mud"""
    n = int((x1 - x0) * 120); it = [(Vector((R.uniform(x0, x1), y + R.gauss(0, .24) * (1.2 - t), h * t + .03 * R.gauss(0, 1))), (R.gauss(0, 1.3), R.gauss(0, .55), R.gauss(0, .28)), R.uniform(.6, 1.5), R.uniform(.02, .06)) for t in [R.random() for _ in range(n)]]; sticks(it); o = lump(1, .1, mud, 6, 4, ((x1 - x0) / 2, .3, h * .95)); o.location = ((x0 + x1) / 2, y + .05, 0)
    for _ in range(26): o = lump(R.uniform(.09, .2), .3, R.choice((K.stoneL, K.rock)), _, 2, (1.2, 1, .7)); o.location = (R.uniform(x0, x1), y - .42 + R.gauss(0, .06), .06)
def willowbox(s=1.):
    """basket box woven from willow; -> root, plug that covers the hole"""
    H = K.empty('willow'); H.scale = (s,) * 3; X, Y, Z = 1.15, .8, .82; ms = [mat('wil%d' % i, a, .7, 0, b, 14, .6, bump=.5, bscale=50) for i, (a, b) in enumerate((('#c79a52', '#9c7434'), ('#b5853f', '#80602a'), ('#d8b26c', '#ab8240')))]; plug = K.empty('plug'); plug.parent = H; hole = lambda x, z: ((x + .02) / .33) ** 2 + ((z - .42) / .33) ** 2 < 1
    for face in range(4):
        w = X if face % 2 == 0 else Y; dp = (Y if face % 2 == 0 else X) / 2; F = K.empty('side'); F.parent = H; F.rotation_euler[2] = face * pi / 2; F2 = plug; n = int(w / .1); [tube([(-w / 2 + w * k / n, -dp, 0), (-w / 2 + w * k / n, -dp, Z)], .011, ms[1], F, False, res=2) for k in range(n + 1) if not (face == 0 and abs(-w / 2 + w * k / n + .02) < .31)]
        for j in range(27):
            z = .02 + Z * .97 * j / 26; pts = [(-w / 2 + w * i / 46, -dp + .017 * sin(pi * (w * i / 46) / (w / n) + pi * j), z) for i in range(47)]; run = []
            for p in pts + [None]:
                if p and not (face == 0 and hole(p[0], p[2])): run.append(p)
                else:
                    if len(run) > 1: tube(run, .0145, ms[j % 3], F, res=2)
                    run = []
            if face == 0: q = [p for p in pts if hole(p[0] * .88, .42 + (p[2] - .42) * .92)]; len(q) > 1 and tube(q, .0145, ms[j % 3], plug, res=2)
    for z in (0, Z): tube([(-X / 2, -Y / 2, z), (X / 2, -Y / 2, z), (X / 2, Y / 2, z), (-X / 2, Y / 2, z), (-X / 2, -Y / 2, z)], .028, ms[2], H, False)
    for j in range(24): tube([(-X / 2 + X * i / 40, -Y / 2 + Y * j / 23, Z + .017 * sin(i * 1.1 + pi * j)) for i in range(41)], .0145, ms[j % 3], H, res=2)
    return H, plug
def inside():
    """inside the plane: ribs, rivets, round-cornered windows, big open door, plank floor; back wall at y = 2"""
    w = mat('hullin', '#8fa08c', .55, .1, '#73846f', 3, .5, bump=.1, bscale=40, grime=.8); rib = mat('ribin', '#b9c4ac', .5, .15, '#93a088', 5, .5, grime=.8); B = lambda c, s, m, bv=.01, r=None: box(c, s, m, bv, r); P = [(2.0, 0, 1.15), (2.0, 1.15, 2.0), (2.0, 2.0, 2.9), (1.55, 2.9, 3.5), (.6, 3.5, 3.8), (-.9, 3.8, 3.8)]; door = (.35, 2.05)
    for i, (x0, x1) in enumerate(((-4.4, door[0]), (door[1], 4.4))): B(((x0 + x1) / 2, 2.0, .57), (x1 - x0, .06, 1.15), w); B(((x0 + x1) / 2, 2.0, 2.45), (x1 - x0, .06, .9), w)
    B((0, 2.0, 2.75), (8.8, .06, .3), w); B((0, 1.76, 3.2), (8.8, .06, .78), w, .01, (.62, 0, 0)); B((0, 1.05, 3.62), (8.8, .06, 1.1), w, .01, (1.25, 0, 0)); B((0, -.9, 3.8), (8.8, 3.1, .06), w)
    for o in [B((0, -4.6, 3.8), (8.8, 4.4, .06), w)] + [B((-4.0 + .8 * k, -4.6, 3.74), (.09, 4.4, .1), rib, .015) for k in range(11)]: o.visible_shadow = o.visible_diffuse = o.visible_glossy = False # only for the camera: the light stays as it was
    for x in [-4.0 + .8 * k for k in range(11)]:
        if not door[0] < x < door[1]: B((x, 1.93, 1.45), (.09, .1, 2.9), rib, .015)
        B((x, 1.7, 3.17), (.09, .1, .82), rib, .015, (.62, 0, 0)); B((x, 1.0, 3.55), (.09, .1, 1.15), rib, .015, (1.25, 0, 0)); B((x, -.9, 3.74), (.09, 3., .1), rib, .015); scatter('rv', lump(1, 0, steel, 0, 2), [(Vector((x + d, 1.875, .1 + .09 * k)), 0, 0, .009) for k in range(31) for d in (-.028, .028) if not door[0] < x < door[1]])
    for x in [-3.6 + .8 * k for k in range(10)]:
        if x < door[0] or x > door[1]: [B((x + d, 1.95, 1.57), (.05, .1, .92), rib, .02) for d in (-.33, .33)]; [B((x, 1.95, z), (.7, .1, .05), rib, .02) for z in (1.14, 2.02)]
        if x < door[0] - .3 or x > door[1] + .3: [B((x + d, 2.0, 1.57), (.16, .05, .9), w) for d in (-.4, .4)]
    [B((x, 1.94, 1.45), (.12, .16, 2.9), stripe, .02) for x in door]; B(((door[0] + door[1]) / 2, 1.94, 2.7), (door[1] - door[0], .16, .12), stripe, .02); [B((x, -1.7, -.04), (.27, 9.4, .06), planks[int(x * 9) % 4]) for x in [-4.2 + .285 * k for k in range(30)]]
    [tube([(-4.4, 1.82, z), (0.1, 1.82, z)], .022, m, None, False) for z, m in ((2.55, steel), (2.62, rust), (2.69, navy))]; tube([(-3.4, 1.4, 3.3), (-1, 1.35, 3.18), (1, 1.35, 3.18), (3.4, 1.4, 3.3)], .014, rope); [tube([(x, 1.35, 3.2), (x + .02, 1.33, 2.85)], .01, rope) for x in (-1.6, -.5, 2.6)]
    for x in (-2.7, -1.9): B((x, 1.72, .55), (.7, .42, .06), chuteB); B((x, 1.9, .95), (.7, .06, .7), chuteB)
def chutepack(c, yaw=0, s=1.):
    """folded parachute in its canvas bag"""
    H = K.empty('pack'); H.location = c; H.rotation_euler[2] = yaw; H.scale = (s,) * 3; m = mat('canvas', '#8b8658', .92, 0, '#6b683f', 7, .6, bump=.6, bscale=130, grime=.7); w = mat('webbing', '#7d7a4e', .9, 0, '#5f5c38', 30, .5, bump=.5, bscale=140); b = box((0, 0, .13), (.62, .44, .26), m, .09, None, H); [box((x, 0, .13), (.05, .455, .272), w, .02, None, H) for x in (-.18, .18)]; box((0, 0, .13), (.632, .05, .272), w, .02, None, H); [box((x, -.23, .15), (.075, .014, .06), steel, .005, None, H) for x in (-.18, .18)]; return H
def heart(c, s, m):
    q = [(16 * sin(t) ** 3 / 16, (13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t)) / 16) for t in [2 * pi * k / 48 for k in range(48)]]; H = K.empty('heart'); H.location = c; H.scale = (s,) * 3; plate(q, -.16, .16, m, .13, H); return H
def papermap():
    """relief map on a table: lake with homes at the bottom, wild mountains at the top"""
    tb = [box((x, 4, -.12), (.5, 26, .1), planks[k % 4], .015) for k, x in enumerate([-10.2 + .51 * j for j in range(41)])]; pm = mat('mapP', '#ecd9ac', .9, 0, '#d2b780', 1.4, .6, bump=.3, bscale=30); n = 40; me = bpy.data.meshes.new('map'); me.from_pydata([(-1.9 + 3.8 * i / n, -2.1 + 5.4 * j / n, .012 * abs(sin(pi * 3 * i / n)) + .012 * abs(sin(pi * 4 * j / n)) + .0 + .05 * max(0, abs(i / n - .5) - .44) / .06) for j in range(n + 1) for i in range(n + 1)], [], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]); obj('map', me, pm, smooth=True)
    ct = mat('contour', '#b98f5a', .9); [tube([(cx + r * (1 + .1 * sin(3 * a + s)) * cos(a), cy + .8 * r * (1 + .1 * sin(3 * a + s)) * sin(a), .03) for a in [2 * pi * k / 40 for k in range(41)]], .0045, ct, res=1) for cx, cy, s, N in ((-1., .55, 1, 4), (1.15, .3, 2, 4), (.1, 2.3, 4, 7)) for r in [.16 + .13 * j for j in range(N)]]; bl = mat('mapL', '#4fa3c4', .15, 0, '#3a86aa', 3, .5, coat=.8)
    me = bpy.data.meshes.new('ml'); me.from_pydata([(-.55 + .62 * (1 + .12 * sin(3 * a) + .06 * sin(5 * a)) * cos(a), -1.25 + .4 * (1 + .12 * sin(3 * a) + .06 * sin(5 * a)) * sin(a), .035) for a in [2 * pi * k / 60 for k in range(60)]], [], [tuple(range(60))]); obj('ml', me, bl); tube([(-.3, -.9, .03), (-.6, -.2, .03), (-.9, .2, .03), (-1.5, .5, .03), (-1.9, .7, .03)], .018, bl)
    sn = mat('snowW', '#f7fbff', .8, 0, bump=.4, bscale=30); rk = mat('mrock', '#7b8290', .95, 0, '#565d6a', 5, .6, bump=1., bscale=14)
    for x, y, r, h, s in ((-.55, 2.55, .5, .8, 1), (.35, 2.75, .62, 1.1, 2), (1.15, 2.45, .46, .75, 3), (-1.3, 2.7, .42, .6, 4), (.85, 1.95, .3, .42, 5), (-1.05, 2.0, .3, .4, 6)):
        for m, z0, g in ((rk, 0, 1), (sn, .56, 1.07)): lathe([((1 - t) * r * g * (1 + .08 * sin(t * 21 + s)), h * t) for t in [z0 + (1 - z0) * k / 9 for k in range(10)]], (x, y, 0), m, n=9).rotation_euler[2] = s
    pines([(x, y, .02, R.uniform(.16, .3)) for x, y in [(R.uniform(-1.8, 1.8), R.uniform(.0, 2.4)) for _ in range(260)] if abs(x - .1 * sin(y * 3)) > .28 and not (abs(x) < .85 and .95 < y < 1.95)] + [(R.choice((-1, 1)) * R.uniform(1.1, 1.8), R.uniform(-1.9, 0), .02, R.uniform(.14, .24)) for _ in range(50)])

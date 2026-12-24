"""Real 3D beavers for the parachute film: a solid body under tens of thousands of real hairs. Sits up, faces +X, feet at the origin, about 1.1 m tall (cartoon size)."""
import kit as K, numpy as np
from kit import *
import bmesh
def solid(name, parts, m, parent, voxel=.014):
    """ellipsoids [(centre, radii)] melted into one smooth skin"""
    bm = bmesh.new()
    for c, r in parts: bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1, matrix=Matrix.Translation(c) @ Matrix.Diagonal((*r, 1)))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = obj(name, me, m, parent, True)
    q = o.modifiers.new('r', 'REMESH'); q.mode = 'VOXEL'; q.voxel_size = voxel; q.use_smooth_shade = True; q = o.modifiers.new('s', 'SMOOTH'); q.factor = .5; q.iterations = 9
    me2 = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me2; return o
def furmat():
    """each hair: dark root, coloured shaft, pale tip"""
    if 'fur' in MATS: return MATS['fur']
    m = bpy.data.materials.new('fur'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; a = N.new('ShaderNodeAttribute'); a.attribute_name = 'tint'; h = N.new('ShaderNodeHairInfo'); r = N.new('ShaderNodeValToRGB'); L.new(h.outputs['Intercept'], r.inputs[0]); E = r.color_ramp.elements
    E[0].color = (.42, .38, .36, 1); E[1].color = (1.45, 1.4, 1.3, 1); e = E.new(.45); e.color = (.95, .95, .95, 1); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; L.new(a.outputs[0], x.inputs[6]); L.new(r.outputs[0], x.inputs[7]); L.new(x.outputs[2], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .42; b.inputs['Specular IOR Level'].default_value = .35; b.inputs['Sheen Weight'].default_value = .15; MATS['fur'] = m; return m
def fur(o, n, flow, length, tint, seed=1, lift=.45, r=.0017, k=5):
    """n hairs on mesh o; flow(p, normal) = comb direction, length(p), tint(p) -> rgb; every answer works on whole arrays"""
    g = np.random.default_rng(seed); me = o.data; me.calc_loop_triangles(); T = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', T); T = T.reshape(-1, 3); V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3)
    A, B, C = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; X = np.cross(B - A, C - A); ar = np.linalg.norm(X, axis=1); i = g.choice(len(T), n, p=ar / ar.sum()); u, v = g.random((2, n)); w = u + v > 1; u[w], v[w] = 1 - u[w], 1 - v[w]; P = A[i] + (B - A)[i] * u[:, None] + (C - A)[i] * v[:, None]; Nn = X[i] / ar[i][:, None]
    unit = lambda q: q / np.maximum(1e-9, np.linalg.norm(q, axis=1))[:, None]; clump = lambda f, s: np.stack([np.sin(P @ np.array(q) * f + s + j) for j, q in enumerate(((1, .7, .4), (-.6, 1, .5), (.3, -.5, 1)))], 1)
    D = flow(P, Nn); D = unit(D - Nn * (D * Nn).sum(1)[:, None]); L = (length(P) * g.uniform(.65, 1.2, n))[:, None]; d = unit(D + Nn * lift + .16 * clump(38, 0) + .12 * clump(90, 2) + g.normal(0, .1, (n, 3))); up = (d * Nn).sum(1)[:, None]; d = unit(d + Nn * np.maximum(0, .55 * lift - up)); t = np.linspace(0, 1, k)[:, None, None] # no hair may dive into the skin
    Q = P - Nn * .003 + d * L * t + (D * .5 - Nn * .35 * lift) * L * t ** 2 + .07 * L * clump(60, 5) * t ** 2; Q = Q.transpose(1, 0, 2).reshape(-1, 3)
    c = bpy.data.hair_curves.new('fur'); c.add_curves([k] * n); c.points.foreach_set('position', Q.ravel()); ra = c.attributes.get('radius') or c.attributes.new('radius', 'FLOAT', 'POINT'); ra.data.foreach_set('value', np.tile(r * np.linspace(1, .25, k), n)); co_ = np.ones((n, 4)); co_[:, :3] = tint(P) * g.uniform(.72, 1.28, n)[:, None]; ti = c.attributes.new('tint', 'FLOAT_COLOR', 'CURVE'); ti.data.foreach_set('color', co_.ravel())
    c.materials.append(furmat()); h = bpy.data.objects.new('fur', c); COL.objects.link(h); h.parent = o; return h
COATS = {'geronimo': ('#7f5535', '#d6b083', '#563822'), 'dark': ('#5b3620', '#a0714a', '#3e2414'), 'red': ('#94532a', '#d09a62', '#6b3a1c'), 'sand': ('#9c7146', '#d9b384', '#74502f')}
rgb = lambda h: np.array(srgb(h)[:3]); st = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1)
def tail_(parent, m):
    """flat paddle covered in scales"""
    T = K.empty('tail'); T.parent = parent; n, w = 34, 18; v, f = [], []; half = lambda t: .062 + .115 * sin(pi * min(1, t * 1.02) ** 1.25) ** .8 if t < 1 else .03
    for side in (1, -1): v += [(-.62 * t, half(t) * (2 * j / w - 1), side * (.032 * (1 - .55 * t)) * max(.12, 1 - (2 * j / w - 1) ** 4)) for t in [i / n for i in range(n + 1)] for j in range(w + 1)]
    W = w + 1; O = (n + 1) * W; f = [(i * W + j, i * W + j + 1, (i + 1) * W + j + 1, (i + 1) * W + j) for i in range(n) for j in range(w)]; f += [tuple(O + q for q in reversed(p)) for p in f]; rim = [(i * W, (i + 1) * W, O + (i + 1) * W, O + i * W) for i in range(n)] + [(O + i * W + w, O + (i + 1) * W + w, (i + 1) * W + w, i * W + w) for i in range(n)] + [(n * W + j, n * W + j + 1, O + n * W + j + 1, O + n * W + j) for j in range(w)]
    me = bpy.data.meshes.new('tail'); me.from_pydata(v, [], f + rim); me.validate(); obj('tail', me, m, T, True); sc = []
    for i in range(1, 26):
        t = i / 26.5; h = half(t) * .97; c = max(3, int(h * 2 / .026))
        for j in range(c): y = h * (2 * (j + .5 + .25 * (i % 2 * 2 - 1)) / c - 1); [sc.append((Vector((-.62 * t, y, s * (.0335 * (1 - .55 * t) * max(.12, 1 - (y / half(t)) ** 4)))), 0, 0, 1)) for s in (1, -1) if abs(y) < h]
    s0 = lump(.0145, .05, m, 4, 2, (1.05, .9, .24)); inst = K.scatter('scales', s0, [(p, a, b, .999) for p, a, b, _ in sc]); inst.parent = T; return T
def hand(parent, at, m, claw, s, foot=False):
    """five little fingers, or a big webbed foot"""
    H = K.empty('paw'); H.parent = parent; H.location = at; l, sp, r = (.17, .34, .021) if foot else (.075, .42, .0165); p = lump(.05 if foot else .034, .04, m, 1, 3, (1.35, 1, .55) if foot else (1, 1, .8)); p.parent = H; tips = []
    for k in range(5):
        a = (k - 2) * sp; q = l * (1 - .07 * abs(k - 2)); e = (cos(a) * q, sin(a) * q, -.012); tips.append((cos(a) * q * .84, sin(a) * q * .84, -.008)); tube([(0, 0, 0), (cos(a) * q * .5, sin(a) * q * .5, .016 if foot else .012), e], r, m, H, taper=[1.1, 1, .8]); tube([(e[0] * .94, e[1] * .94, e[2] + .004), (e[0] * 1.12, e[1] * 1.12, e[2] + .004), (e[0] * 1.24, e[1] * 1.24, e[2] - .012)], r * .55, claw, H, taper=[1, .7, .1])
    if foot: me = bpy.data.meshes.new('web'); me.from_pydata([(0, 0, 0)] + [q for a, b in zip(tips, tips[1:]) for q in (a, ((a[0] + b[0]) * .455, (a[1] + b[1]) * .455, -.006))] + [tips[-1]], [], [(0, i, i + 1) for i in range(1, 9)]); obj('web', me, m, H, True).modifiers.new('t', 'SOLIDIFY').thickness = .012
    return H
def goggles(P, o):
    """leather and brass flying goggles pushed up on the forehead"""
    lea = mat('gogL', '#6e4527', .6, 0, '#4a2c18', 14, .6, bump=.6, bscale=110, coat=.15); br = mat('gogB', '#d9a441', .25, 1, '#a87426', 20, .5); gl = mat('gogG', '#9fd0dc', .03, 0, '#5f9fb4', 4, .5, coat=1); G = K.empty('goggles'); G.parent = P; G.location = o(.015, 0, 1.075); G.rotation_euler = (0, -.42, 0)
    b = lathe([(.99, -.02), (1.03, -.021), (1.045, 0), (1.03, .021), (.99, .02)], (-.02, 0, 0), lea, 'Z', 72, G, ring=True); b.scale = (.196, .2, 1); [tube([(-.02 + .2045 * cos(a) , .2085 * sin(a), z) for a in [2 * pi * k / 60 for k in range(61)]], .0016, mat('gogS', '#e0b98a', .8), G, res=1) for z in (-.013, .013)]
    for s in (-1, 1):
        C = K.empty('cup'); C.parent = G; C.location = (.165, s * .064, .002); C.rotation_euler = (0, 0, s * .36); lathe([(.05, -.03), (.058, -.012), (.057, .012), (.047, .014), (.045, -.03)], (0, 0, 0), lea, 'X', 40, C, ring=True); lathe([(.045, .008), (.053, .01), (.054, .02), (.047, .024), (.043, .016)], (0, 0, 0), br, 'X', 40, C, ring=True); lathe([(.046, .012), (.03, .02), (.001, .023)], (0, 0, 0), gl, 'X', 36, C)
        box((-.02 + .03, s * .206, 0), (.034, .012, .036), br, .004, (0, 0, s * -.12), G)
    box((.186, 0, .002), (.012, .034, .014), br, .004, None, G)
def scarf(P, seed):
    """cream pilot's scarf: three soft folds round the neck and two fringed ends"""
    m = mat('scarf', '#f3e6cc', .9, 0, '#dcc7a0', 9, .5, bump=.6, bscale=150, sheen=.4); rs = mat('scarfR', '#c9382e', .9, 0, bump=.5, bscale=150)
    for k, (z, r, w) in enumerate(((.735, .232, .036), (.762, .218, .034), (.71, .238, .03))): tube([(.0 + (r + .012 * sin(5 * a + k)) * cos(a), (r + .01 * sin(4 * a + 2 * k)) * sin(a), z + .012 * sin(3 * a + k) - .035 * cos(a)) for a in [2 * pi * i / 36 for i in range(37)]], w, m, P)
    kn = lump(.05, .12, m, seed, 3, (.8, 1, .9)); kn.parent = P; kn.location = (.235, .03, .69)
    for y0, l, sw in ((.02, .25, .02), (.06, .2, .07)):
        v = [(.245 + .035 * sin(1.8 * t) + .01 * sin(9 * u + 3 * t), y0 + sw * t + (u - .5) * (.075 + .035 * t), .69 - l * t) for t in [i / 14 for i in range(15)] for u in [j / 8 for j in range(9)]]; me = bpy.data.meshes.new('end'); me.from_pydata(v, [], [(i * 9 + j, i * 9 + j + 1, i * 9 + j + 10, i * 9 + j + 9) for i in range(14) for j in range(8)]); e = obj('end', me, m, P, True); me.materials.append(rs); [setattr(p, 'material_index', int(p.index // 8 in (10, 12))) for p in me.polygons]; e.modifiers.new('t', 'SOLIDIFY').thickness = .011
        for j in range(12): q = Vector(v[14 * 9 + int(j * 8 / 11)]); tube([q, q + Vector((.004, .003 * (j % 3 - 1), -.03))], .0026, m, P, res=1)
def beaver(look='geronimo', size=1., seed=1, dense=1., old=False):
    """-> dict of parts, each turning round its own joint; dense = share of the full coat, old = grey muzzle and bushy brows"""
    base, pale, dark_ = (rgb(c) for c in COATS[look]); q = random.Random(seed); H = K.empty('beaver'); H.scale = (size,) * 3; Bd = K.empty('body'); Bd.parent = H; under = mat(look + 'under', COATS[look][2], .9); skin = mat('beaverskin', '#4a3a36', .55, 0, '#33262a', 16, .6, bump=.5, bscale=90, coat=.2); claw = mat('bclaw', '#75604e', .3, 0, '#2a2020', 30, .7, coat=.5); black = mat('eyeB', '#140d12', .08, coat=1); n = lambda k: int(k * dense)
    down = lambda P, N: np.stack([-.25 * np.sign(P[:, 0] + .3), P[:, 1] * .4, -np.ones(len(P))], 1)
    b = solid('trunk', [((-.02, 0, .33), (.30, .325, .315)), ((-.05, 0, .50), (.255, .27, .27)), ((.0, 0, .68), (.195, .205, .2)), ((-.22, 0, .17), (.15, .17, .14))], under, Bd)
    def bt(P): k = (st(P[:, 0], .05, .2) * st(.2 - np.abs(P[:, 1]), 0, .08) * st(P[:, 2], .08, .2))[:, None]; z = st(P[:, 0], .1, -.25)[:, None]; return (base * (1 - z) + dark_ * z) * (1 - k) + pale * k
    fur(b, n(150000), down, lambda P: .056 - .012 * st(P[:, 2], .5, .85), bt, seed, r=.0014); fur(b, n(7000), down, lambda P: .085 + 0 * P[:, 0], lambda P: bt(P) * .62, seed + 9, .6, .0016) # soft coat, then long dark guard hairs
    Hd = K.empty('head'); Hd.parent = Bd; Hd.location = (.0, 0, .80); Hd.scale = (1.24,) * 3; J = Vector((0, 0, .80)); o = lambda x, y, z: Vector((x, y, z)) - J
    h = solid('skull', [(o(.03, 0, .955), (.195, .2, .18)), (o(.17, 0, .915), (.125, .135, .1)), (o(.13, .1, .885), (.1, .085, .085)), (o(.13, -.1, .885), (.1, .085, .085)), (o(0, 0, .82), (.16, .17, .13)), (o(.15, 0, .82), (.085, .08, .05))], under, Hd, .012); grey = np.array((.52, .48, .43))
    def ht(P): e = np.exp(-(((P[:, 0] - .13) / .07) ** 2 + ((np.abs(P[:, 1]) - .1) / .06) ** 2 + ((P[:, 2] - .19) / .07) ** 2))[:, None]; k = (st(P[:, 0], .12, .22) * st(P[:, 2], .16, .1))[:, None]; z = st(P[:, 2], .16, .33)[:, None]; m = pale * .4 + grey * .6 if old else pale; return ((base * (1 - .5 * z) + dark_ * .5 * z) * (1 - k) + m * k) * (1 - .55 * e)
    face = lambda P, N: np.stack([-np.ones(len(P)), P[:, 1] * 2.6, .25 - 1.6 * st(P[:, 2], .16, .02)], 1); fur(h, n(90000), face, lambda P: .046 - .029 * st(P[:, 0], .05, .22), ht, seed + 1, .5, .0011); fur(h, n(3500), face, lambda P: .062 - .044 * st(P[:, 0], .0, .2), lambda P: ht(P) * .6, seed + 8, .75, .0012)
    nose = lump(.045, .05, mat('bnose', '#2b1c20', .28, 0, '#1a1014', 20, .5, bump=.4, bscale=140, coat=.6), 2, 3, (.8, 1.15, .78)); nose.parent = Hd; nose.location = o(.292, 0, .945)
    for s in (-1, 1): nn = lump(.0125, 0, black, 0, 2, (.5, 1, .8)); nn.parent = Hd; nn.location = o(.322, s * .022, .938)
    mouth = lump(.05, .03, mat('bmouth', '#5a2226', .6), 1, 3, (.6, 1.15, .5)); mouth.parent = Hd; mouth.location = o(.238, 0, .843)
    tooth = mat('btooth', '#f2a23a', .25, 0, '#d9791f', 14, .5, bump=.1, bscale=60, coat=.7); [box(o(.246, s * .0205, .828), (.026, .0405, .098), tooth, .008, (0, .1, 0), Hd) for s in (-1, 1)]
    wm = mat('bwhisk', '#efe6d4', .4); [tube([o(.25, s * .07, .905 - .012 * k), o(.27, s * (.16 + .01 * k), .915 - .022 * k), o(.24, s * (.26 - .015 * k), .9 - .042 * k)], .0017, wm, Hd, taper=[1, .8, .2], res=1) for s in (-1, 1) for k in range(4)]
    lids = []
    for s in (-1, 1): # ears, eyes, lids
        c = o(-.035, s * .165, 1.085); e = solid('ear', [(c, (.03, .052, .055))], under, Hd, .008); fur(e, n(3600), lambda P, N: np.stack([-.3 + 0 * P[:, 0], P[:, 1] * 0, 1 + 0 * P[:, 0]], 1), lambda P: .022 + 0 * P[:, 0], lambda P, c=c: np.where((P[:, 0] > c.x + .015)[:, None], pale * .75, dark_), seed + 2, .35, .0013)
        E = K.empty('eye'); E.parent = Hd; E.location = o(.168, s * .098, 1.0); E.rotation_euler = (0, 0, s * .42); E.scale = (1.28,) * 3; w = lump(.047, 0, mat('eyeW', '#ffffff', .15, coat=1), 0, 4); w.parent = E; i = lump(.029, 0, mat('biris', '#8a5320', .12, 0, '#3a1d0a', 95, .9, coat=1), 0, 4, (.5, 1, 1)); lathe([(.026, -.004), (.031, 0), (.026, .005)], (.038, 0, 0), mat('blimb', '#241208', .15, coat=1), 'X', 32, E, ring=True); lathe([(.046, -.006), (.054, .0), (.046, .008)], (.006, 0, 0), under, 'X', 36, E, ring=True); i.parent = E; i.location = (.037, 0, 0); p = lump(.02, 0, black, 0, 3, (.5, 1, 1)); p.parent = E; p.location = (.0465, 0, 0); g = lump(.0066, 0, mat('eyeG', '#ffffff', .1), 0, 2); g.parent = E; g.location = (.054, .009, .012); g = lump(.0036, 0, mat('eyeG', '#ffffff', .1), 0, 2); g.parent = E; g.location = (.056, -.009, -.01)
        L_ = lathe([(.0505 * cos(a), .0505 * sin(a)) for a in [pi / 2 * k / 10 for k in range(10)]], (0, 0, 0), mat(look + 'lid', COATS[look][0], .7, 0, COATS[look][2], 14, .5), n=28, parent=E); L_.rotation_euler = (s * .1, -.95, 0); lids.append(L_)
        if old: br = solid('brow', [((.022, 0, .064), (.02, .042, .011))], under, E, .006); fur(br, n(1500), lambda P, N, s=s: np.stack([.5 + 0 * P[:, 0], s * np.ones(len(P)), -.35 + 0 * P[:, 0]], 1), lambda P: .031 + 0 * P[:, 0], lambda P: np.tile(grey * 1.15, (len(P), 1)), seed + 3, .5, .0016)
    pad = mat('bpad', '#3a241c', .8); [setattr(q_, 'parent', Hd) or setattr(q_, 'location', o(.268 - .012 * j, s * (.05 + .02 * j), .912 - .014 * i)) for s in (-1, 1) for i in range(3) for j in range(3) for q_ in [lump(.0045, 0, pad, 0, 2)]]
    if old: goggles(Hd, o); scarf(Bd, seed)
    A, F_ = [], []
    for s in (-1, 1):
        a = K.empty('arm'); a.parent = Bd; a.location = (.06, s * .17, .66); m = solid('forearm', [((.0, s * .01, -.01), (.075, .06, .08)), ((.05, s * .015, -.09), (.056, .05, .085)), ((.11, s * .0, -.155), (.056, .044, .05))], under, a, .011); fur(m, n(9000), lambda P, N: np.stack([.7 + 0 * P[:, 0], 0 * P[:, 0], -1 + 0 * P[:, 0]], 1), lambda P: .034 - .014 * st(P[:, 0], .05, .15), lambda P: np.tile(base * .85, (len(P), 1)), seed + 4, .3, .0015); hd = hand(a, (.168, -s * .004, -.178), skin, claw, s); hd.rotation_euler = (s * .5, .45, -s * .25); A.append(a)
        l = K.empty('leg'); l.parent = H; l.location = (.03, s * .2, .2); th = solid('thigh', [((.02, s * .03, .0), (.17, .1, .165)), ((.08, s * .035, -.12), (.12, .075, .06))], under, l); fur(th, n(20000), lambda P, N: np.stack([.35 + 0 * P[:, 0], 0 * P[:, 0], -1 + 0 * P[:, 0]], 1), lambda P: .05 + 0 * P[:, 0], lambda P: np.tile(base * .92, (len(P), 1)), seed + 5); ft = hand(l, (.13, s * .04, -.17), skin, claw, s, True); ft.rotation_euler[2] = s * .22; F_.append(l)
    T = tail_(Bd, mat('btail', '#6b554b', .45, 0, '#3b2e2e', 26, .8, bump=.3, bscale=60, coat=.25)); T.location = (-.3, 0, .1); return dict(root=H, body=Bd, head=Hd, arms=A, legs=F_, tail=T, lids=lids)
# ---------------------------------------------------------------- acting
def clone(M):
    """a second beaver that shares all the fur of the first; call before animating"""
    mp = {}
    def c(o, par):
        n = o.copy(); COL.objects.link(n); n.parent = par; mp[o] = n; [c(k, n) for k in o.children]
    c(M['root'], None); return {k: [mp[o] for o in v] if isinstance(v, list) else mp[v] for k, v in M.items()}
def act(M, f, p, yaw, walk=0., wave=0., up=0., look=0., nod=0., chew=0., slap=0., tail=.25, k=0., size=None, tilt=0., roll=0., squash=0., blinks=()):
    """one frame of a beaver: walk = steps per second, wave = left paw, up = both paws, look/nod turn the head, slap = tail beats"""
    t = f / 30; ph = 2 * pi * (walk * t / 2 + k); w = min(1, walk); z = p[2] if len(p) > 2 else height(p[0], p[1]) + .01; H = M['root']; s_ = size or H.scale[0]
    key(H, 'location', (p[0], p[1], z + .03 * w * abs(cos(ph)) * s_), f); key(H, 'rotation_euler', (roll, tilt, yaw), f); key(H, 'scale', (s_ * (1 + squash * .6), s_ * (1 + squash * .6), s_ * (1 - squash)), f)
    b = .008 * sin(t * 3.1 + k * 6); key(M['body'], 'rotation_euler', (.09 * w * sin(ph), .02 * sin(t * 1.9 + k * 4) + .05 * w, .1 * w * sin(ph)), f); key(M['body'], 'scale', (1 + b, 1 + b, 1 + b * .5), f)
    key(M['head'], 'rotation_euler', (.06 * sin(t * 1.7 + k * 5) - .07 * w * sin(ph), nod + .05 * chew * sin(t * 42) + .02 * sin(t * 2.7 + k), look + .05 * sin(t * 1.1 + k * 3)), f)
    for i, a in enumerate(M['arms']): s = (-1, 1)[i]; u = max(up, wave if i == 0 else 0); q = .3 * sin(t * (11 if u else 2) + i * 1.3) * u; key(a, 'rotation_euler', (s * 1.1 * u + s * q, -1.25 * u + .12 * chew * sin(t * 21) + .2 * w * sin(ph + pi * i), s * .35 * u), f)
    for i, l in enumerate(M['legs']): s = (-1, 1)[i]; a = ph + pi * i; key(l, 'location', (.03 + .06 * w * cos(a), s * .2, .2 + .07 * w * max(0, sin(a))), f); key(l, 'rotation_euler', (0, -.3 * w * max(0, sin(a)), 0), f)
    key(M['tail'], 'rotation_euler', (.1 * sin(t * 1.3 + k), tail + .06 * sin(t * 2.2 + k * 2) + .5 * slap * sin(t * 19), .2 * sin(t * 1.7 + k * 3) + .2 * w * sin(ph)), f)
    c = max([sin(pi * (f - x) / 6) for x in blinks if 0 <= f - x <= 6] + [0])
    for i, l in enumerate(M['lids']): key(l, 'rotation_euler', ((-1, 1)[i] * .1, lerp(-.95, .72, c), 0), f)
def bow(M, c='#e8487a'):
    """ribbon and a daisy for the ladies"""
    m = mat('bow' + c, c, .6, 0, bump=.3, bscale=120, sheen=.4); G = K.empty('bow'); G.parent = M['head']; G.location = (-.0, .09, .355); G.rotation_euler = (-.35, 0, 0)
    for s in (-1, 1): o = lump(.06, .06, m, 2, 3, (.42, 1.1, .75)); o.parent = G; o.location = (0, s * .062, 0); o.rotation_euler = (s * .35, 0, 0); e = lump(.045, .05, m, 3, 3, (.25, .5, 1.1)); e.parent = G; e.location = (-.01, s * .035, -.05); e.rotation_euler = (s * .5, 0, 0)
    k = lump(.024, .05, m, 4, 3); k.parent = G; k.location = (.012, 0, 0)
    for s in (-1, 1):
        for j in range(3): tube([(.176 + .008 * j, s * (.108 + .03 * j), .262 - .008 * j), (.196 + .006 * j, s * (.13 + .036 * j), .285 - .004 * j), (.197, s * (.142 + .042 * j), .305 - .008 * j)], .0032, mat('lash', '#1c1216', .5), M['head'], taper=[1.2, 1, .3], res=2)
def mule(seed=3):
    """brown pack mule with real short fur, mane, halter and pack saddle; faces +X, about 1.95 m at the ears; -> dict"""
    H = K.empty('mule'); B = K.empty('mbody'); B.parent = H; u = mat('mund', '#4b3a30', .9); base, pale, dk = rgb('#8a6a50'), rgb('#e6d6bf'), rgb('#3e2c25'); hoof = mat('hoof', '#2c2422', .5, 0, '#4a3c36', 30, .5, bump=.3, bscale=80); hide = lambda P: np.stack([-1 + 0 * P[:, 0], 0 * P[:, 0], -.6 + 0 * P[:, 0]], 1); L_ = lambda P: .02 + 0 * P[:, 0]
    b = solid('mtrunk', [((0, 0, 1.08), (.55, .27, .29)), ((-.38, 0, 1.12), (.29, .27, .29)), ((.36, 0, 1.13), (.27, .25, .3)), ((.56, 0, 1.33), (.17, .13, .25)), ((.66, 0, 1.5), (.13, .1, .2))], u, B, .02)
    def bt(P): z = st(P[:, 2], .98, .82)[:, None]; return base * (1 - z) + pale * z
    fur(b, 90000, lambda P, N: hide(P), L_, bt, seed, .3, .0021, 4); E = K.empty('mhead'); E.parent = B; E.location = (.68, 0, 1.6)
    h = solid('mskull', [((.05, 0, .06), (.16, .12, .15)), ((.2, 0, -.06), (.15, .095, .115)), ((.33, 0, -.16), (.105, .085, .09))], u, E, .013)
    def ht(P): z = st(P[:, 0], .24, .33)[:, None]; return base * (1 - z) + pale * z
    fur(h, 38000, lambda P, N: hide(P), lambda P: .014 + 0 * P[:, 0], ht, seed + 1, .3, .0016, 4); black = mat('eyeB', '#140d12', .08, coat=1); wm = mat('eyeW', '#ffffff', .15, coat=1); lids = []
    for s in (-1, 1):
        e = solid('mear', [((-.03, s * .075, .3), (.026, .042, .17))], u, E, .01); fur(e, 6000, lambda P, N: np.stack([0 * P[:, 0], 0 * P[:, 0], 1 + 0 * P[:, 0]], 1), lambda P: .02 + 0 * P[:, 0], lambda P: np.where((P[:, 0] > -.015)[:, None], pale * .8, base * .8), seed + 2, .3, .0015, 4)
        G = K.empty('meye'); G.parent = E; G.location = (.13, s * .098, .09); G.rotation_euler = (0, 0, s * .75); [setattr(o, 'parent', G) for o in (lump(.042, 0, wm, 0, 3),)]; p = lump(.026, 0, black, 0, 3, (.5, 1, 1)); p.parent = G; p.location = (.034, 0, 0); g = lump(.007, 0, mat('eyeG', '#ffffff', .1), 0, 2); g.parent = G; g.location = (.046, .01, .012); l = lathe([(.045 * cos(a), .045 * sin(a)) for a in [pi / 2 * k / 9 for k in range(9)]], (0, 0, 0), u, n=24, parent=G); l.rotation_euler = (0, .02, 0); lids.append(l)
        n = lump(.018, 0, black, 1, 2, (.6, .6, 1)); n.parent = E; n.location = (.425, s * .042, -.135)
    tube([(.42, -.055, -.21), (.44, 0, -.222), (.42, .055, -.21)], .007, black, E); [box((.385, s * .022, -.235), (.04, .036, .05), mat('mteeth', '#efe3c4', .3, coat=.4), .008, None, E) for s in (-1, 1)]
    for a, r in ((.26, 1.), (.09, 1.28)): o = lathe([(.98, -.012), (1.03, 0), (.98, .012)], (a, 0, -.09 + (.12 if a < .2 else 0)), mat('halter', '#b8382c', .6, 0, bump=.4, bscale=90), 'X', 36, E, ring=True); o.scale = (1, .105 * r, .128 * r)
    q = random.Random(5); mm = mat('mmane', '#2c201c', .7); [tube([(x + q.gauss(0, .01), q.gauss(0, .014), z), (x - .03, q.gauss(0, .03), z + .1), (x - .09, q.gauss(0, .05), z + .12)], .006, mm, B, taper=[1, .8, .3], res=1) for i in range(110) for t in [i / 109] for x, z in [(lerp(.3, .62, t), lerp(1.42, 1.72, t))]]
    T = K.empty('mtail'); T.parent = B; T.location = (-.66, 0, 1.22); [tube([(0, 0, 0), (-.12, q.gauss(0, .02), -.12), (-.15 + q.gauss(0, .02), q.gauss(0, .03), -.45), (-.13 + q.gauss(0, .05), q.gauss(0, .05), -.72)], .006, mm, T, taper=[1.4, 1.2, 1, .3], res=1) for _ in range(46)]; legs = []
    for i, (x, y) in enumerate(((.4, -.14), (.4, .14), (-.42, -.15), (-.42, .15))):
        l = K.empty('mleg'); l.parent = H; l.location = (x, y, .98); o = solid('mshank', [((0, 0, -.06), (.12, .085, .2)), ((.0, 0, -.32), (.065, .06, .22)), ((.0, 0, -.5), (.056, .054, .08)), ((0, 0, -.68), (.042, .042, .2)), ((.01, 0, -.86), (.052, .05, .06))], u, l, .012); fur(o, 14000, lambda P, N: np.stack([0 * P[:, 0], 0 * P[:, 0], -1 + 0 * P[:, 0]], 1), lambda P: .016 + 0 * P[:, 0], lambda P: np.where((P[:, 2] < -.6)[:, None], dk, base), seed + 4 + i, .3, .0018, 4); lathe([(.075, -.985), (.07, -.96), (.054, -.88)], (.018, 0, 0), hoof, n=24, parent=l); legs.append(l)
    bl = mat('blanket', '#c9553a', .95, 0, '#e3b25a', 5, .8, bump=.7, bscale=70, stretch=(9, .2, .2)); v = [((i / 10 - .5) * .82, .315 * sin(a), 1.09 + .335 * cos(a)) for i in range(11) for a in [-1.75 + 3.5 * j / 20 for j in range(21)]]; me = bpy.data.meshes.new('bl'); me.from_pydata(v, [], [(i * 21 + j, i * 21 + j + 1, i * 21 + j + 22, i * 21 + j + 21) for i in range(10) for j in range(20)]); obj('bl', me, bl, B, True).modifiers.new('t', 'SOLIDIFY').thickness = .025
    return dict(root=H, body=B, head=E, tail=T, legs=legs, lids=lids)
def mule_act(M, f, p, yaw, walk=0., buck=0., shake=0., nod=0.):
    t = f / 30; ph = 2 * pi * walk * t; w = min(1, walk); z = height(p[0], p[1]); key(M['root'], 'location', (p[0], p[1], z + .02 * w * abs(sin(ph * 2))), f); key(M['root'], 'rotation_euler', (0, .16 * buck, yaw), f)
    key(M['body'], 'rotation_euler', (.02 * w * sin(ph) + .06 * shake * sin(t * 40), 0, 0), f); key(M['head'], 'rotation_euler', (.1 * shake * sin(t * 33), nod + .08 * w * sin(ph * 2) + .03 * sin(t * 2), .28 * shake * sin(t * 21) + .3), f); key(M['tail'], 'rotation_euler', (.5 * sin(t * 4) * (1 + shake), -.3 * buck, 0), f)
    for i, l in enumerate(M['legs']): a = ph + (0, pi, pi, 0)[i]; key(l, 'rotation_euler', (0, .38 * w * sin(a) + (.9 * buck if i > 1 else 0), 0), f); key(l, 'location', ((.4, .4, -.42, -.42)[i], (-.14, .14, -.15, .15)[i], .98 + .06 * w * max(0, cos(a)) + (.12 * buck if i > 1 else 0)), f)

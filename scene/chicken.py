"""Real 3D chickens for the Mike film: a lofted body covered in thousands of modelled feathers. Faces +X; feet at the origin; about 1.15 m tall (cartoon size)."""
import kit as K
from kit import *
import bmesh
SPINE = [(-.44, .84, .05, .05), (-.34, .77, .16, .17), (-.17, .66, .255, .26), (.03, .60, .285, .295), (.2, .635, .25, .265), (.315, .76, .185, .19), (.355, .91, .13, .135), (.37, 1.04, .098, .1), (.375, 1.14, .08, .082)] # x, z, half width, half height
def spline(u):
    """point and radii at u (0 = tail, 1 = neck top)"""
    n = len(SPINE) - 1; f = max(0, min(n - 1e-6, u * n)); i = int(f); t = f - i; P = [SPINE[max(0, min(n, i + k))] for k in (-1, 0, 1, 2)]
    return [.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(*P)]
def skin(u, a, grow=1.):
    """point, outward normal and head-to-tail direction on the body; a = angle, 0 = back/top, pi = belly"""
    x, z, w, h = spline(u); p, q = spline(min(1, u + .01)), spline(max(0, u - .01)); t = Vector((p[0] - q[0], 0, p[1] - q[1])).normalized(); up = Vector((-t.z, 0, t.x)); sd = Vector((0, 1, 0))
    h *= 1 - .5 * max(0, cos(a)) * math.exp(-((u - .66) / .12) ** 2) # no fold where the neck meets the back
    c = Vector((x, 0, z)) + (up * cos(a) * h + sd * sin(a) * w) * grow; n = (up * cos(a) / h + sd * sin(a) / w).normalized(); return c, n, -t
class Plume:
    """collects feathers into one mesh; the UV map carries across (u) and along (v), so one material shades every barb"""
    def __init__(s): s.v, s.f, s.uv, s.tone = [], [], [], []
    def add(s, root, along, normal, l, w, bend=0., cup=.25, round_=.5, sag=0., n=7, tone=None):
        """bend curls the feather towards its normal, sag curls it down; round_ = how blunt the tip is"""
        along = along.normalized(); side = normal.cross(along).normalized(); nn = along.cross(side); k0 = len(s.v); tone = R.random() if tone is None else tone; p = Vector(root); d = along.copy()
        for i in range(n + 1):
            v = i / n; prof = (sin(pi * min(1, v * 1.02 + .04) ** (.62 + .5 * round_))) ** (.75 - .25 * round_) if v < 1 else .12
            for j in (-1, -.5, 0, .5, 1): s.v.append(p + side * j * w * .5 * prof + nn * (-cup * w * .5 * j * j * prof)); s.uv.append(((j + 1) / 2, v)); s.tone.append(tone)
            d = (d + nn * bend / n + Vector((0, 0, -sag / n))).normalized(); nn = (nn - d * nn.dot(d)).normalized(); p = p + d * l / n
        s.f += [(k0 + i * 5 + j, k0 + i * 5 + j + 1, k0 + i * 5 + j + 6, k0 + i * 5 + j + 5) for i in range(n) for j in range(4)]
    def done(s, name, m, parent=None, at=(0, 0, 0)):
        me = bpy.data.meshes.new(name); at = Vector(at); me.from_pydata([v - at for v in s.v], [], s.f); uv = me.uv_layers.new(name='uv'); at_ = me.attributes.new('tone', 'FLOAT', 'POINT'); at_.data.foreach_set('value', s.tone); uv.data.foreach_set('uv', [c for l in me.loops for c in s.uv[l.vertex_index]])
        o = obj(name, me, m, parent, True); o.location = at; return o
def feather(name, base, edge, tip=None, lace=.5, sheen=0.):
    """feather material: soft centre, laced edge, pale shaft, fine diagonal barbs, tone varies per feather"""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; N, L = T.nodes, T.links; b = N['Principled BSDF']; uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'uv'; xyz = N.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0], xyz.inputs[0]); tn = N.new('ShaderNodeAttribute'); tn.attribute_name = 'tone'
    def ma(op, a, c=None, d=None):
        x = N.new('ShaderNodeMath'); x.operation = op
        for i, q in enumerate((a, c, d)):
            if q is not None: L.new(q, x.inputs[i]) if hasattr(q, 'links') else setattr(x.inputs[i], 'default_value', q)
        return x.outputs[0]
    def ramp(f, lo, hi, a=0., c=1.): x = N.new('ShaderNodeMapRange'); L.new(f, x.inputs[0]); [setattr(x.inputs[i + 1], 'default_value', q) for i, q in enumerate((lo, hi, a, c))]; return x.outputs[0]
    def mix(f, a, c):
        x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(f, x.inputs[0])
        for s_, q in ((x.inputs[6], a), (x.inputs[7], c)): L.new(q, s_) if hasattr(q, 'links') else setattr(s_, 'default_value', srgb(q))
        return x.outputs[2]
    ac = ma('ABSOLUTE', ma('SUBTRACT', xyz.outputs[0], .5)); v = xyz.outputs[1]
    rim = ma('MAXIMUM', ramp(ac, .5 - .28 * lace, .47), ramp(v, 1 - .24 * lace, .96)) # laced edge
    barb = ma('SINE', ma('MULTIPLY', ma('SUBTRACT', ma('MULTIPLY', v, 1.6), ma('MULTIPLY', ac, 1.5)), 150.))
    c = mix(rim, base, edge); c = mix(ramp(tn.outputs[2], .45, 1.3), c, tip or edge); c = mix(ramp(barb, -.2, 1, 0, .2), c, edge); c = mix(ramp(ac, .045, .02, 0, .5), c, '#fff6e4')
    L.new(c, b.inputs['Base Color']); b.inputs['Roughness'].default_value = .55 if not sheen else .32; b.inputs['Sheen Weight'].default_value = .25; b.inputs['Coat Weight'].default_value = sheen; b.inputs['Coat Roughness'].default_value = .3; b.inputs['Coat Tint'].default_value = srgb('#6fd0b0') if sheen else (1, 1, 1, 1)
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .35; bp.inputs['Distance'].default_value = .002; L.new(barb, bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); MATS[name] = m; return m
LOOKS = {'mike': (('#fff8ea', '#a98a63', '#f0dcb6'), ('#f0b548', '#a8641e', '#e09a30'), ('#30504c', '#10191f', '#22363a')), 'red': (('#b5602c', '#5a2614', '#94441f'), ('#d98b3a', '#7d3a18', '#c26f28'), ('#3a2a2c', '#17100f', '#4a2c22')), 'grey': (('#e9e6e0', '#3b3a42', '#c9c6c2'), ('#f3f0ea', '#4a4850', '#d8d5d0'), ('#4a4a55', '#1c1b22', '#33323c'))}
def leg(parent, y, m, claw, lift=0.):
    """thigh joint -> shank with scale rings -> three front toes and one behind"""
    G = K.empty('leg'); G.parent = parent; G.location = (.02, y, .44); tube([(0, 0, .05), (-.035, 0, -.1), (-.045, 0, -.2)], .034, m, G); tube([(-.045, 0, -.19), (-.02, 0, -.31), (.0, 0, -.415)], .023, m, G)
    for k in range(11): lathe([(.0235, -.006), (.0268, 0), (.0235, .006)], (-.045 + .045 * (k / 10) ** 1.2, 0, -.2 - .0205 * k), m, n=14, parent=G)
    for a, l in ((0, .17), (.62, .15), (-.62, .15), (pi, .09)):
        c, s = cos(a), sin(a); pt = [(c * l * t, s * l * t, -.415 + .018 * sin(pi * min(1, t * 1.15)) - .008 * t) for t in (0, .33, .66, 1)]; tube(pt, .0165, m, G, taper=[1.25, 1.05, .95, .7])
        for t in (.3, .5, .7, .86): lathe([(.0165, -.004), (.0195, 0), (.0165, .004)], (c * l * t, s * l * t, -.413 + .018 * sin(pi * min(1, t * 1.15)) - .008 * t), m, 'X', 10, G, (0, 0, a))
        e = pt[-1]; tube([e, (e[0] + c * .022, e[1] + s * .022, e[2] + .004), (e[0] + c * .043, e[1] + s * .043, e[2] - .01)], .011, claw, G, taper=[1, .7, .1])
    return G
def chicken(look='mike', head=False, size=1., seed=1, tail=1.):
    """-> dict of parts: root, neck, wings, legs, tail (each turns round its own joint)"""
    q = random.Random(seed); G = lambda s: q.gauss(0, s); H = K.empty('chicken'); H.scale = (size,) * 3; Bd = K.empty('body'); Bd.parent = H; B, C, T = (feather(f'{look}{k}', *c, lace=[.75, .8, .3][k], sheen=[0, 0, .6][k]) for k, c in enumerate(LOOKS[look])); under = mat(look + 'skin', LOOKS[look][0][2], .9)
    v, f = [], []; nu, na = 40, 28
    for i in range(nu + 1): v += [skin(i / nu, 2 * pi * j / na, lerp(.93, .8, clamp((i / nu - .5) / .2)))[0] for j in range(na)]
    for i in range(nu): f += [(i * na + j, i * na + (j + 1) % na, (i + 1) * na + (j + 1) % na, (i + 1) * na + j) for j in range(na)]
    f += [tuple(range(na)), tuple(nu * na + j for j in range(na))]; me = bpy.data.meshes.new('core'); me.from_pydata(v, [], f); obj('core', me, under, Bd, True)
    P, N_ = Plume(), Plume(); rows = 52
    for r in range(rows): # body feathers, tail to neck, each row covering the roots of the one behind it
        u = .05 + .93 * r / (rows - 1); _, _, w, h = spline(u); neck = clamp((u - .62) / .25); l = lerp(.14, .15, neck); wd = lerp(.092, .05, neck); n = int(2 * pi * max(w, h) / (wd * .5)); 
        for j in range(n):
            a = 2 * pi * (j + .5 * (r % 2) + G(.12)) / n; p, nn, d = skin(u, a); fl = .5 - .5 * cos(a) # fluffier on the belly
            (N_ if u > .74 else P).add(p - nn * .006, d + nn * (.16 + .1 * fl + .14 * clamp((u - .5) / .12) + G(.05)) + Vector((0, G(.06), 0)), nn, l * q.uniform(.85, 1.15), wd * q.uniform(.9, 1.1), bend=lerp(-.22, .02, clamp((u - .5) / .12)), cup=.35, round_=lerp(.8, .15, neck), sag=.25 * fl, n=6, tone=q.random() * .75)
    for s in (-1, 1): # thigh fluff
        for k in range(150): a, z = q.uniform(0, 6.3), q.uniform(0, 1); rr = lerp(.115, .045, z); P.add(Vector((.0 + cos(a) * rr * 1.1, s * .13 + sin(a) * rr, .47 - .16 * z)), Vector((cos(a) * .25, sin(a) * .25, -1)), Vector((cos(a), sin(a), .1)), q.uniform(.07, .1), .05, bend=-.3, n=5, tone=q.random() * .75)
    P.done('plumage', B, Bd); J = (.36, 0, .92)
    if not head: # the neck ends in a neat fluffy tuft: no wound, no blood
        c0, _, _ = skin(1, 0, 0)
        for k in range(210): a = q.uniform(0, 6.3); o = q.uniform(0, 1) ** .6; r_ = Vector((cos(a), sin(a), 0)); N_.add(c0 + r_ * .062 * o + Vector((0, 0, -.015)), Vector((0, 0, 1)) + r_ * (.15 + 1.25 * o * o) + Vector((G(.1), G(.1), 0)), r_ + Vector((0, 0, .1)), q.uniform(.07, .105) * (1.1 - .3 * o), .03, bend=.5 * o, round_=.2, n=5, tone=q.random() * .75)
    E = K.empty('neck'); E.parent = Bd; E.location = J; hk = N_.done('hackle', C, E, (0, 0, 0)); hk.location = -Vector(J)
    if head: head_(E, Vector((.395, 0, 1.2)) - Vector(J), C, q, look)
    W = []
    for s in (-1, 1): # folded wing: small coverts in front, long flight feathers behind
        w = Plume(); at = Vector((.2, s * .235, .7))
        for row, (n, x0, x1, z0, z1, l, wd) in enumerate(((9, -.02, .1, .47, .52, .32, .075), (9, .0, .15, .51, .59, .25, .075), (9, .03, .19, .55, .66, .18, .07), (9, .07, .22, .59, .71, .13, .065), (8, .12, .25, .63, .75, .1, .058), (6, .17, .27, .67, .77, .085, .05))):
            for k in range(n): t = k / (n - 1); y = .283 + .012 * row - .07 * abs(t - .4) ** 1.5; w.add(Vector((lerp(x0, x1, t) - .02, s * y, lerp(z0, z1, t))), Vector((-1, s * -.12, .1 - .42 * (1 - t) + G(.03))), Vector((0, s, .12)), l * q.uniform(.93, 1.07), wd, bend=-.18, cup=.3, round_=.75, n=8, tone=q.random() * .6 + (.25 if row < 2 else 0))
        W.append(w.done('wing', B, Bd, at))
    t = Plume(); at = Vector((-.36, 0, .78))
    for k in range(int(39 * tail)): # arching tail: three layers, the outer feathers curl over
        a = (k % 13) / 12 - .5; lay = k // 13; t.add(at + Vector((.07 - .03 * lay, a * .12, .02 - .04 * lay)), Vector((-.42 - .3 * lay, a * .7, 1.1 - .3 * lay - abs(a) * .45)), Vector((-.8, a * .8, -.35)), q.uniform(.5, .66) * (1 - .17 * lay), .115, bend=.55, cup=.3, round_=.4, sag=.95 - .1 * lay, n=14, tone=q.random())
    for k in range(40): t.add(at + Vector((.06, G(.05), G(.03) + .03)), Vector((-1, G(.4), .55 + G(.25))), Vector((-.2, 0, 1)), q.uniform(.12, .2), .055, bend=-.3, round_=.6, n=6, tone=q.random())
    ta = t.done('tail', T, Bd, at); sk = mat('shank', '#f0b03c', .45, 0, '#d98a24', 14, .6, bump=.5, bscale=120, grime=.7, coat=.2); claw = mat('claw', '#5c4634', .4); return dict(root=H, body=Bd, neck=E, wings=W, tail=ta, legs=[leg(H, s * .12, sk, claw) for s in (-1, 1)])
def head_(E, c, C, q, look):
    """head for the birds that still have one"""
    comb = mat('comb', '#d8362c', .5, 0, '#b3221f', 12, .6, bump=.8, bscale=70, coat=.25); beak = mat('beak', '#eeb04a', .35, 0, '#c9822a', 9, .5, bump=.2, bscale=40, coat=.4); P = Plume()
    o = lump(.088, .03, mat('hskin', LOOKS[look][1][2], .9), 3, 3, (1.08, .92, 1.)); o.parent = E; o.location = c
    for k in range(260):
        n = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized()
        if n.x > .62 or (abs(n.y) > .75 and n.x > .1): continue
        P.add(c + Vector((n.x * .093, n.y * .08, n.z * .087)), Vector((-1, 0, -.55)) - n * Vector((-1, 0, -.55)).dot(n) + n * .12, n, q.uniform(.045, .07), .032, bend=-.2, n=5, tone=q.random() * .75)
    P.done('headf', C, E)
    for i, (a, h) in enumerate(((-.075, .05), (-.035, .075), (.01, .085), (.05, .07), (.085, .045))): l = lump(.03, .12, comb, i, 3, (.85, .42, h / .03 * .62)); l.parent = E; l.location = c + Vector((a, 0, .083 + h * .3)); l.rotation_euler[1] = -.25 + a * 2
    for s in (-1, 1):
        l = lump(.034, .12, comb, 8, 3, (.8, .4, 1.45)); l.parent = E; l.location = c + Vector((.07, s * .024, -.095)); l = lump(.036, .1, comb, 9, 3, (1.1, .3, 1.)); l.parent = E; l.location = c + Vector((.035, s * .076, .008))
        w = lump(.034, 0, mat('eyeW', '#ffffff', .15, coat=1), 0, 3); w.parent = E; w.location = c + Vector((.045, s * .082, .024)); b = lump(.017, 0, mat('eyeB', '#140d12', .08, coat=1), 0, 3); b.parent = E; b.location = c + Vector((.055, s * .108, .026)); g = lump(.0055, 0, mat('eyeG', '#ffffff', .1), 0, 2); g.parent = E; g.location = c + Vector((.053, s * .1235, .034))
    for z, h, k in ((.0, .034, 1), (-.028, .02, .82)): o = lathe([(h, 0), (h * .9, .03), (h * .6, .065 * k), (h * .12, .1 * k)], c + Vector((.078, 0, z)), beak, 'X', 20, E, (0, .22, 0)); o.scale = (1, .8, 1)
HIP = Vector((.02, 0, .44))
def act(M, f, p, yaw, walk=0., peck=0., flap=0., breathe=0., sit=0., k=0., size=None, shake=0.):
    """one frame of a chicken: walk = steps per second, peck/flap/sit 0..1, breathe = swelling; p = (x, y[, z])"""
    t = f / 30; ph = 2 * pi * (walk * t / 2 + k); w = min(1, walk); z = (p[2] if len(p) > 2 else height(p[0], p[1])) + .012; b = M['body']; s_ = size or M['root'].scale[0]
    key(M['root'], 'location', (p[0], p[1], z), f); key(M['root'], 'rotation_euler', (0, 0, yaw + .12 * shake * sin(t * 38)), f); key(M['root'], 'scale', (s_,) * 3, f)
    e = Euler((.07 * w * sin(ph) , .85 * peck + .02 * sin(t * 1.7 + k * 5) - .1 * w, .05 * w * sin(ph))); o = HIP - e.to_matrix() @ HIP; key(b, 'rotation_euler', e, f); key(b, 'location', (o.x, o.y, o.z - .3 * sit + .022 * w * abs(cos(ph)) + .004 * sin(t * 3 + k)), f); key(b, 'scale', (1 + breathe * .5, 1 + breathe, 1 + breathe * .6), f)
    key(M['neck'], 'rotation_euler', (0, .12 * w * cos(2 * ph) + .05 * sin(t * 2.3 + k * 3), .1 * sin(t * 1.3 + k * 4)), f); key(M['tail'], 'rotation_euler', (0, .05 * sin(t * 2.6 + k), .1 * sin(t * 3.1 + k * 2) + .12 * w * sin(ph)), f)
    for i, q in enumerate(M['wings']): s = (-1, 1)[i]; key(q, 'rotation_euler', (s * flap * (.75 + .6 * sin(t * 24)), 0, -s * .25 * flap), f)
    for i, l in enumerate(M['legs']): a = ph + pi * i; key(l, 'rotation_euler', (0, -.5 * w * sin(a) + 1.2 * sit, 0), f); key(l, 'location', (.02, (-.12, .12)[i], .44 + .05 * w * max(0, cos(a)) - .28 * sit), f)
def metal(M, m):
    """the same bird as a statue"""
    todo = [M['root']]
    while todo:
        o = todo.pop(); todo += list(o.children)
        if o.data and hasattr(o.data, 'materials'): o.data.materials.clear(); o.data.materials.append(m)
    return M

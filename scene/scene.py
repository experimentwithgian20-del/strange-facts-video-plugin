# Hero scene for our own short (Emu War): 1930s army truck, Lewis gun, crates, outback, flat cartoon cast. Blender Z-up,
# metres, truck at the origin heading +X. usage: python scene.py out.png <width> <samples>
import bpy, math, random, sys, os
from math import sin, cos, pi, radians, atan2
from mathutils import Vector, Matrix, noise, Euler
HERE = os.path.dirname(os.path.abspath(__file__))
OUT, W, SPP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
R = random.Random(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; COL = S.collection

# ---------------------------------------------------------------- materials
def srgb(h):
    h = h.lstrip('#'); return tuple(((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))) + (1,)
MATS = {}
def mat(name, col, rough=.5, metal=0, col2=None, scale=6, amt=.5, bump=0, bscale=40, coat=0, dirt=0, grime=0, detail=6, stretch=None, sheen=0):
    """painted/organic material: two-colour noise, fine bump, dust that gathers low and on top faces, dark grime in creases"""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N.get('Principled BSDF')
    if b is None:
        N.clear(); b = N.new('ShaderNodeBsdfPrincipled'); o = N.new('ShaderNodeOutputMaterial'); L.new(b.outputs[0], o.inputs[0])
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .12
    tc = N.new('ShaderNodeTexCoord'); vec = tc.outputs['Object']
    if stretch:
        mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch; L.new(vec, mp.inputs[0]); vec = mp.outputs[0]
    def noi(sc, d=6, r=.6):
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = d; n.inputs['Roughness'].default_value = r; L.new(vec, n.inputs['Vector']); return n.outputs[0]
    def ramp(f, a, c):
        r = N.new('ShaderNodeMapRange'); r.inputs[1].default_value = a; r.inputs[2].default_value = c; L.new(f, r.inputs[0]); return r.outputs[0]
    def mixc(f, a, c):
        x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(f, x.inputs[0]) if not isinstance(f, float) else setattr(x.inputs[0], 'default_value', f)
        for s, v in ((x.inputs[6], a), (x.inputs[7], c)):
            if isinstance(v, tuple): s.default_value = v
            else: L.new(v, s)
        return x.outputs[2]
    c = srgb(col)
    if col2: c = mixc(ramp(noi(scale, detail), .5 - amt / 2, .5 + amt / 2), c, srgb(col2))
    if grime:
        ao = N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = .14; ao.samples = 4; c = mixc(ramp(ao.outputs[1], .25, .85 + .1 * (1 - grime)), srgb('#2a1d1c'), c)
    if dirt:
        g = N.new('ShaderNodeNewGeometry'); xyz = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], xyz.inputs[0]); lo = ramp(xyz.outputs[2], 1.05, .15)
        mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(lo, mu.inputs[0]); L.new(ramp(noi(9, 8, .7), .3, .72), mu.inputs[1]); m2 = N.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; m2.use_clamp = True; L.new(mu.outputs[0], m2.inputs[0]); m2.inputs[1].default_value = dirt * 1.05
        c = mixc(m2.outputs[0], c, srgb('#c98d5c')); L.new(ramp(m2.outputs[0], -(rough) / max(.01, .85 - rough), 1), b.inputs['Roughness']) if rough < .8 else None
        if rough < .8:
            mr = N.new('ShaderNodeMapRange'); L.new(m2.outputs[0], mr.inputs[0]); mr.inputs[3].default_value = rough; mr.inputs[4].default_value = .85; L.new(mr.outputs[0], b.inputs['Roughness'])
    if isinstance(c, tuple): b.inputs['Base Color'].default_value = c
    else: L.new(c, b.inputs['Base Color'])
    if bump:
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .02; L.new(noi(bscale, 8, .65), bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    MATS[name] = m; return m
paint = mat('paint', '#4c7a50', .3, 0, '#5b8d5a', 2.5, .6, coat=.7, dirt=.75, grime=.9)
paintD = mat('paintD', '#2d4a3a', .35, 0, '#38584a', 3, .6, coat=.5, dirt=.8, grime=.9)
cream = mat('cream', '#ead9ae', .4, 0, '#dcc794', 3, .6, coat=.3, dirt=.6, grime=.7)
chrome = mat('chrome', '#e8e2d8', .16, 1, '#cfc4b4', 8, .5, dirt=.35)
brass = mat('brass', '#e0a83e', .22, 1, '#c98a2c', 9, .5, grime=.6)
iron = mat('iron', '#33363f', .38, .85, '#454852', 9, .6, bump=.15, bscale=90, dirt=.45, grime=.7)
gunm = mat('gunm', '#2c313c', .3, .9, '#3f4654', 10, .5, bump=.08, bscale=120, grime=.8)
rubber = mat('rubber', '#26232a', .75, 0, '#35302f', 8, .6, bump=.25, bscale=60, dirt=.9)
wood = mat('wood', '#a8703f', .62, 0, '#7d4c2a', 3.5, .7, bump=.35, bscale=9, dirt=.3, grime=.9, stretch=(.5, 9, 9))
woodY = mat('woodY', '#a8703f', .62, 0, '#7d4c2a', 3.5, .7, bump=.35, bscale=9, dirt=.3, grime=.9, stretch=(9, .5, 9))
crate = mat('crate', '#c9975a', .65, 0, '#a5733d', 3, .7, bump=.35, bscale=8, grime=.9, stretch=(.6, 8, 8))
leather = mat('leather', '#7b4327', .45, 0, '#5d2f1c', 7, .6, bump=.3, bscale=70, grime=.8)
canvas = mat('canvas', '#b9a26f', .9, 0, '#9d8757', 8, .6, bump=.5, bscale=140, grime=.7, dirt=.2)
rope = mat('rope', '#d3b27a', .9, 0, '#a98650', 40, .5, bump=.8, bscale=90)
red = mat('red', '#b8382c', .35, 0, coat=.5, grime=.6)
rock = mat('rock', '#b56a42', .9, 0, '#8d4a30', 3, .6, bump=.8, bscale=14, grime=.5); stoneL = mat('stoneL', '#d79f72', .9, 0, '#b97850', 3, .6, bump=.6, bscale=20); stoneD = mat('stoneD', '#8a4c36', .9, 0, '#6d3b2d', 3, .6, bump=.6, bscale=20)
bark = mat('bark', '#e2d6c4', .8, 0, '#a98f7a', 4, .6, bump=.5, bscale=16, stretch=(3, 3, .6))
def leafmat(name, a, b_):
    m = mat(name, a, .6, 0, b_, 1.3, .7); p = m.node_tree.nodes['Principled BSDF']; p.inputs['Transmission Weight'].default_value = 0; p.inputs['Subsurface Weight'].default_value = 0; return m
leafA = leafmat('leafA', '#6f9446', '#94b455'); leafB = leafmat('leafB', '#4f7539', '#7c9a47'); grassM = leafmat('grass', '#b9a84a', '#d8c66c'); wheatM = leafmat('wheat', '#e2ad3f', '#f3cf6e')
def emit(name, col, k):
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; N.clear(); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = srgb(col); e.inputs[1].default_value = k; o = N.new('ShaderNodeOutputMaterial'); m.node_tree.links.new(e.outputs[0], o.inputs[0]); return m
glass = bpy.data.materials.new('glass'); glass.use_nodes = True
_g = glass.node_tree.nodes; _g.clear(); _a = _g.new('ShaderNodeBsdfTransparent'); _a.inputs[0].default_value = (.62, .78, .84, 1); _b = _g.new('ShaderNodeBsdfGlossy'); _b.inputs['Roughness'].default_value = .03; _m = _g.new('ShaderNodeMixShader'); _f = _g.new('ShaderNodeFresnel'); _f.inputs[0].default_value = 1.6; _o = _g.new('ShaderNodeOutputMaterial')
for a, b in ((_f.outputs[0], _m.inputs[0]), (_a.outputs[0], _m.inputs[1]), (_b.outputs[0], _m.inputs[2]), (_m.outputs[0], _o.inputs[0])): glass.node_tree.links.new(a, b)

# ---------------------------------------------------------------- modelling helpers
def obj(name, me, m, parent=None, smooth=False):
    o = bpy.data.objects.new(name, me); COL.objects.link(o)
    if m: me.materials.append(m)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    if parent: o.parent = parent
    return o
def bevel(o, w, seg=3):
    if w: b = o.modifiers.new('b', 'BEVEL'); b.width = w; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = radians(35); b.harden_normals = False
    for p in o.data.polygons: p.use_smooth = True
    n = o.modifiers.new('wn', 'WEIGHTED_NORMAL'); n.keep_sharp = False; return o
def box(c, s, m, bv=.012, rot=None, parent=None):
    x, y, z = (v / 2 for v in s); v = [(i * x, j * y, k * z) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new('box'); me.from_pydata(v, [], f); o = obj('box', me, m, parent); o.location = c
    if rot: o.rotation_euler = rot
    return bevel(o, min(bv, min(s) * .45))
def lathe(prof, c, m, axis='Z', n=40, parent=None, rot=None, ring=False):
    """revolve [(radius, height), ...] round an axis; ring = hollow band (closed profile) instead of a capped solid"""
    v, f = [], []
    if ring: prof = prof + prof[:1]
    for r, h in prof:
        for i in range(n): a = 2 * pi * i / n; v.append((r * cos(a), r * sin(a), h))
    for j in range(len(prof) - 1):
        for i in range(n): k = (i + 1) % n; f.append((j * n + i, j * n + k, (j + 1) * n + k, (j + 1) * n + i))
    if not ring: f.append(tuple(range(n))[::-1]); f.append(tuple((len(prof) - 1) * n + i for i in range(n)))
    me = bpy.data.meshes.new('lathe'); me.from_pydata(v, [], f)
    if axis == 'X': me.transform(Matrix.Rotation(pi / 2, 4, 'Y'))
    if axis == 'Y': me.transform(Matrix.Rotation(-pi / 2, 4, 'X'))
    o = obj('lathe', me, m, parent); o.location = c
    if rot: o.rotation_euler = rot
    e = o.modifiers.new('es', 'EDGE_SPLIT'); e.split_angle = radians(38)
    for p in me.polygons: p.use_smooth = True
    return o
def cyl(c, r, d, m, axis='Z', bv=.008, n=36, parent=None, rot=None):
    b = min(bv, r * .4, d * .4); return lathe([(r - b, -d / 2), (r, -d / 2 + b), (r, d / 2 - b), (r - b, d / 2)], c, m, axis, n, parent, rot)
def tube(pts, r, m, parent=None, smooth=True, taper=None, res=6):
    cu = bpy.data.curves.new('tube', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = res; cu.use_fill_caps = True; s = cu.splines.new('NURBS' if smooth and len(pts) > 2 else 'POLY'); s.points.add(len(pts) - 1)
    for i, p in enumerate(pts): s.points[i].co = (*p, 1); s.points[i].radius = taper[i] if taper else 1
    if smooth and len(pts) > 2: s.use_endpoint_u = True; s.order_u = 3
    cu.materials.append(m); o = bpy.data.objects.new('tube', cu); COL.objects.link(o)
    if parent: o.parent = parent
    return o
def plate(outline, y0, y1, m, bv=.01, parent=None, hole=None):
    """side-view outline in XZ pushed from y0 to y1 (curved body panels); the outline may carry one window hole"""
    cu = bpy.data.curves.new('plate', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = abs(y1 - y0) / 2 - bv; cu.bevel_depth = bv; cu.bevel_resolution = 2
    for o_ in [outline] + ([hole] if hole else []):
        s = cu.splines.new('POLY'); s.points.add(len(o_) - 1); s.use_cyclic_u = True
        for i, (x, z) in enumerate(o_): s.points[i].co = (x, z, 0, 1)
    cu.materials.append(m); o = bpy.data.objects.new('plate', cu); COL.objects.link(o); o.rotation_euler = (pi / 2, 0, 0); o.location = (0, (y0 + y1) / 2, 0)
    if parent: o.parent = parent
    return o
def rrect(x0, z0, x1, z1, r, n=6):
    return [(cx + r * cos(a0 + pi / 2 * i / n), cz + r * sin(a0 + pi / 2 * i / n)) for cx, cz, a0 in ((x1 - r, z1 - r, 0), (x0 + r, z1 - r, pi / 2), (x0 + r, z0 + r, pi), (x1 - r, z0 + r, 1.5 * pi)) for i in range(n + 1)]
def bolts(pts, axis='Y', r=.013, m=None):
    for p in pts: lathe([(r, 0), (r * .92, r * .5), (r * .5, r * .85), (.001, r)], p, m or iron, axis, 10)
def scatter(name, child, items):
    """instance `child` on tiny quads: each item = (position, yaw, tilt, size); real instances, so tens of thousands are cheap"""
    v, f = [], []
    for p, yaw, tilt, s in items:
        M = Matrix.Translation(p) @ Euler((tilt, 0, yaw), 'ZYX').to_matrix().to_4x4(); k = len(v)
        for a, b in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5)): v.append(M @ Vector((a * s, b * s, 0)))
        f.append((k, k + 1, k + 2, k + 3))
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); o = obj(name, me, None); child.parent = o; o.instance_type = 'FACES'; o.use_instance_faces_scale = True; o.show_instancer_for_render = False; return o
def lump(r, amt, m, seed=0, sub=3, sq=(1, 1, 1), f=1.6):
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
    for v in bm.verts:
        n = noise.fractal(v.co * f + Vector((seed * 7.1, seed * 3.3, 0)), 1, 2, 4); v.co = Vector((v.co.x * sq[0], v.co.y * sq[1], v.co.z * sq[2])) * r * (1 + amt * n)
    me = bpy.data.meshes.new('lump'); bm.to_mesh(me); bm.free(); return obj('lump', me, m, smooth=sub > 2)

# ---------------------------------------------------------------- the truck
_before = set(bpy.data.objects)
def wheel(x, y, side):
    e = bpy.data.objects.new('wheel', None); COL.objects.link(e); e.location = (x, y, .47); o = side
    lathe([(.33, -.09), (.40, -.115), (.455, -.1), (.47, -.06), (.47, .06), (.455, .1), (.40, .115), (.33, .09)], (0, 0, 0), rubber, 'Y', 64, e, ring=True)
    for i in range(34):
        a = 2 * pi * i / 34
        for k in (-1, 1): box((.472 * cos(a), k * .05, .472 * sin(a)), (.03, .075, .05), rubber, .008, (0, -a, k * .35), e)
    for r_ in (.345, .355): lathe([(r_, -.1), (r_ + .012, -.1), (r_ + .012, .1), (r_, .1)], (0, 0, 0), cream, 'Y', 48, e, ring=True)
    lathe([(.30, -.05), (.34, -.075), (.34, .075), (.30, .05)], (0, 0, 0), cream, 'Y', 48, e, ring=True)
    for i in range(12):
        a = 2 * pi * i / 12; tube([(.07 * cos(a), 0, .07 * sin(a)), (.2 * cos(a), 0, .2 * sin(a)), (.315 * cos(a), 0, .315 * sin(a))], .022, cream, e, taper=[1.3, .9, 1.1])
    lathe([(.13, 0), (.13, o * .05), (.1, o * .085), (.085, o * .14), (.05, o * .165), (.001, o * .17)][::o if o > 0 else 1], (0, 0, 0), chrome, 'Y', 32, e)
    for i in range(6): a = 2 * pi * i / 6 + .3; cyl((.105 * cos(a), o * .075, .105 * sin(a)), .013, .03, iron, 'Y', .003, 6, e)
for x in (1.55, -1.55):
    for s in (-1, 1): wheel(x, s * .8, s)
cyl((1.55, 0, .47), .045, 1.5, iron, 'Y'); cyl((-1.55, 0, .47), .055, 1.5, iron, 'Y'); lathe([(.05, -.14), (.17, -.05), (.17, .05), (.05, .14)], (-1.55, 0, .47), iron, 'Y')
for s in (-1, 1):
    box((0, s * .42, .66), (4.5, .09, .15), iron, .015)
    for x in (1.55, -1.55): # leaf springs
        for k in range(4): tube([(x - .48 + k * .09, s * .5, .62 - k * .012), (x, s * .5, .53 - k * .02), (x + .48 - k * .09, s * .5, .62 - k * .012)], .016, iron, res=3)
    bolts([(x_, s * .467, .66 + dz) for x_ in [i * .3 - 2 for i in range(14)] for dz in (-.04, .04)], 'Y', .011, chrome)
def fender(xc, m=paintD):
    for s in (-1, 1):
        a0, a1, n = radians(8), radians(172), 18; ro, ri = .60, .565
        arc = [(xc + ro * cos(a0 + (a1 - a0) * i / n), .47 + ro * sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)] + [(xc + ri * cos(a1 - (a1 - a0) * i / n), .47 + ri * sin(a1 - (a1 - a0) * i / n)) for i in range(n + 1)]
        plate(arc, s * .62, s * 1.0, m, .012); tube([(xc + ro * cos(a0 + (a1 - a0) * i / n), s * 1.0, .47 + (ro - .008) * sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)], .017, m)
fender(1.55)
for s in (-1, 1): # running board with ribs, tool box, jerry can
    box((.32, s * .86, .47), (1.35, .3, .045), paintD, .015)
    for k in range(7): box((.32, s * (.75 + k * .036), .497), (1.28, .012, .012), chrome, .004)
    box((-.1, s * .88, .62), (.46, .2, .22), leather if s > 0 else iron, .02)
for k in (-.14, .14): box((-.1 + k, -.985, .62), (.045, .012, .1), brass, .004)
# bonnet: rounded shell with hinge line, louvres, handles; radiator, grille, lamps, bumper
def shell(x0, x1, w0, w1, z0, h0, h1, m, n=16):
    v, f = [], []
    for x, w, h in ((x0, w0, h0), (x1, w1, h1)):
        for i in range(n + 1):
            t = i / n; a = pi * t; q = 3.2; cx, cz = cos(a), sin(a); v.append((x, w * math.copysign(abs(cx) ** (2 / q), cx), z0 + h * abs(cz) ** (2 / q)))
    for i in range(n): f.append((i, i + 1, n + 2 + i, n + 1 + i))
    f += [tuple(range(n + 1))[::-1], tuple(range(n + 1, 2 * n + 2))]
    me = bpy.data.meshes.new('shell'); me.from_pydata(v, [], f); o = obj('shell', me, m); return bevel(o, .02)
shell(1.12, 2.32, .52, .43, .78, .74, .66, paint)
tube([(1.13, 0, 1.522), (2.32, 0, 1.442)], .011, chrome, smooth=False)
for s in (-1, 1):
    tube([(1.14, s * .50, 1.27), (2.31, s * .425, 1.22)], .008, chrome, smooth=False)
    for k in range(11): box((1.3 + k * .085, s * (.512 - k * .0064), 1.04), (.034, .03, .25), paint, .012, (0, 0, s * .35))
    for x in (1.35, 2.1): box((x, s * (.525 - (x - 1.12) * .075), .84), (.1, .03, .035), chrome, .008)
R_ = rrect(-.45, .72, .45, 1.5, .16)
def yz(o): o.rotation_euler = (pi / 2, 0, pi / 2); return o
sh = plate(R_, 0, .13, chrome, .02, hole=rrect(-.355, .82, .355, 1.39, .1)); yz(sh); sh.location = (2.36, 0, 0)
core = plate(rrect(-.36, .8, .36, 1.4, .1), 0, .03, gunm, .005); yz(core); core.location = (2.34, 0, 0)
for k in range(15): cyl((2.395, -.31 + k * .0443, 1.1), .008, .56, chrome, 'Z', .002, 10)
for z in (.98, 1.22): cyl((2.4, 0, z), .008, .7, chrome, 'Y', .002, 10)
lathe([(.055, 0), (.06, .03), (.03, .05), (.03, .07), (.055, .085), (.05, .11), (.001, .12)], (2.36, 0, 1.5), brass)
cyl((2.445, 0, 1.33), .055, .015, brass, 'X'); cyl((2.455, 0, 1.33), .04, .012, red, 'X')
for s in (-1, 1): # headlamps
    lathe([(.02, -.17), (.09, -.14), (.145, -.06), (.158, .02), (.158, .05), (.146, .055)], (2.36, s * .62, 1.16), paint, 'X', 40); lathe([(.144, 0), (.165, .005), (.165, .035), (.144, .04)], (2.4, s * .62, 1.16), chrome, 'X', 40, ring=True)
    lathe([(.148, 0), (.12, .022), (.07, .035), (.001, .04)], (2.42, s * .62, 1.16), glass, 'X', 32); lathe([(.14, 0), (.06, -.05), (.001, -.06)], (2.415, s * .62, 1.16), chrome, 'X', 32); lump(.03, 0, emit('bulb', '#fff0c8', 9), sub=2).location = (2.405, s * .62, 1.16)
    tube([(2.33, s * .62, 1.02), (2.3, s * .6, .9), (2.2, s * .5, .8)], .022, iron)
tube([(2.33, -.62, 1.04), (2.34, 0, 1.0), (2.33, .62, 1.04)], .014, chrome)
box((2.7, 0, .66), (.05, 1.75, .13), paintD, .02); box((2.728, 0, .66), (.012, 1.7, .035), chrome, .005)
for s in (-1, 1): box((2.5, s * .4, .66), (.4, .07, .06), iron); bolts([(2.727, s * .4 + d, .66 + e) for d in (-.03, .03) for e in (-.04, .04)], 'X', .013, chrome); tube([(2.72, s * .7, .6), (2.8, s * .7, .54), (2.76, s * .7, .47), (2.68, s * .7, .5)], .018, iron)
box((2.735, -.42, .84), (.012, .42, .15), cream, .02)
# cab
CX0, CX1, CY = .02, 1.1, .74
for s in (-1, 1):
    side = [(CX0, .76), (CX1, .76), (CX1, 1.52), (CX1 - .1, 2.18), (CX0, 2.18)]
    plate(side, s * (CY - .025), s * (CY + .025), paint, .012, hole=rrect(CX0 + .15, 1.46, CX1 - .21, 2.04, .1))
    tube([(CX0 + .15 + x_, s * (CY + .028), z_) for x_, z_ in [(x - CX0 - .15, z) for x, z in rrect(CX0 + .15, 1.46, CX1 - .21, 2.04, .1)] + [(CX1 - .21 - CX0 - .15, 1.95)]], .013, chrome)
    for x in (CX0 + .1, CX1 - .1): box((x, s * (CY + .027), 1.12), (.012, .012, .62), paintD, .004)
    for z in (.82, 1.42): box(((CX0 + CX1) / 2, s * (CY + .027), z), (CX1 - CX0 - .2, .012, .012), paintD, .004)
    box((CX0 + .24, s * (CY + .06), 1.33), (.17, .022, .03), chrome, .01)
    for z in (.95, 1.3): cyl((CX1 - .09, s * (CY + .035), z), .018, .1, iron)
    bolts([(CX0 + .05 + k * .098, s * (CY + .026), .79) for k in range(11)], 'Y', .011, paintD)
box((CX0, 0, 1.13), (.05, 1.44, .74), paint); box((CX0, 0, 2.1), (.05, 1.44, .16), paint); box((CX1 - .02, 0, 1.45), (.07, 1.46, .16), paint, .03)
for s in (-1, 0, 1): tube([(CX1, s * .7, 1.52), (CX1 - .1, s * .7, 2.17)], .028 if s else .014, paint if s else chrome, smooth=False)
w = box((CX1 - .05, 0, 1.845), (.012, 1.36, .64), glass, .002, (0, -.152, 0)); box((CX1 - .09, 0, 2.14), (.06, 1.46, .09), paint, .02)
shr = shell(CX0 - .1, CX1 + .16, .82, .82, 2.17, .15, .12, paintD)
for k in range(5): tube([(CX0 + .03 + k * .24, .8 * cos(pi * i / 12), 2.185 + .135 * abs(sin(pi * i / 12)) ** .62) for i in range(13)], .011, paintD)
lathe([(.2, -.012), (.215, 0), (.2, .012)], (.78, .34, 1.52), rubber, 'X', 40, rot=(0, .5, 0), ring=True); box((.35, 0, 1.0), (.5, 1.3, .2), leather, .06); box((.13, 0, 1.3), (.14, 1.3, .5), leather, .06)
lathe([(.018, 0), (.022, .16), (.05, .24), (.085, .3), (.088, .31)], (1.0, .9, 1.62), brass, 'X')
text = bpy.data.curves.new('num', 'FONT'); text.body = 'G7'; text.size = .42; text.extrude = .004; text.offset = .012; text.align_x = 'CENTER'; text.materials.append(cream); to = bpy.data.objects.new('num', text); COL.objects.link(to); to.location = (.56, -(CY + .03), .95); to.rotation_euler = (pi / 2, 0, 0)
tp = bpy.data.curves.new('pl', 'FONT'); tp.body = 'WA 1932'; tp.size = .1; tp.extrude = .003; tp.offset = .004; tp.align_x = 'CENTER'; tp.align_y = 'CENTER'; tp.materials.append(gunm); t2 = bpy.data.objects.new('pl', tp); COL.objects.link(t2); t2.location = (2.743, -.42, .84); t2.rotation_euler = (pi / 2, 0, pi / 2)
# flatbed: planks, slatted sides, iron brackets, bolts
for k in range(9): box((-1.3, -.84 + k * .21, .98), (2.5, .196, .05), wood, .008, (0, 0, R.uniform(-.003, .003)))
for x in (-2.2, -1.6, -.95, -.35): box((x, 0, .9), (.1, 1.75, .11), woodY, .01)
for s in (-1, 1):
    for k in range(3): box((-1.3 + R.uniform(-.01, .01), s * .93, 1.09 + k * .165), (2.5, .035, .14), wood, .008)
    for x in (-2.45, -1.7, -.9, -.15): box((x, s * .965, 1.2), (.075, .035, .62), iron, .008); bolts([(x, s * .985, 1.09 + k * .165) for k in range(3)], 'Y', .016, chrome)
for k in range(3): box((-2.55, 0, 1.09 + k * .165), (.035, 1.84, .14), woodY, .008)
fender(-1.55, paintD)
# load: ammo crates, canvas roll, rope, spare wheel, lantern
def ammo(x, y, z, yaw=0, tag=True):
    e = bpy.data.objects.new('ammo', None); COL.objects.link(e); e.location = (x, y, z); e.rotation_euler[2] = yaw
    for k in range(3):
        for s in (-1, 1): box((0, s * .165, .055 + k * .105), (.6, .02, .1), crate, .005, parent=e); box((s * .29, 0, .055 + k * .105), (.02, .32, .1), crate, .005, parent=e)
    for k in range(3): box((0, -.115 + k * .115, .325), (.63, .11, .022), crate, .005, parent=e)
    for s in (-1, 1):
        for q in (-.24, .24): box((q, s * .182, .16), (.05, .02, .31), crate, .005, parent=e)
        tube([(s * .31, -.07, .2), (s * .35, 0, .16), (s * .31, .07, .2)], .012, rope, e)
    if tag:
        t = bpy.data.curves.new('t', 'FONT'); t.body = '.303 AMMO'; t.size = .085; t.extrude = .001; t.offset = .004; t.align_x = 'CENTER'; t.materials.append(gunm); q = bpy.data.objects.new('t', t); COL.objects.link(q); q.parent = e; q.location = (0, -.1765, .13); q.rotation_euler = (pi / 2, 0, 0)
ammo(-2.05, -.45, 1.005, .05); ammo(-2.08, .1, 1.005, -.08); ammo(-2.05, -.28, 1.345, .2)
cyl((-2.35, .62, 1.12), .11, .5, canvas, 'X', .03); [lathe([(.112, -.012), (.12, 0), (.112, .012)], (-2.35 + d, .62, 1.12), leather, 'X') for d in (-.14, .14)]
# Lewis gun on a post: finned barrel jacket, pan magazine, receiver, spade butt, sights
G = bpy.data.objects.new('gun', None); COL.objects.link(G); G.location = (-.42, -.12, 2.56); G.rotation_euler = (0, .02, -.36)
lathe([(.09, 0), (.07, .05), (.045, .12), (.04, .78), (.06, .84)], (-.42, -.12, 1.0), iron); tube([(-.42, -.12, 1.78), (-.42, -.12, 2.52)], .04, chrome, smooth=False)
cyl((.55, 0, 0), .068, .82, gunm, 'X', .012, 40, G); [lathe([(.069, -.006), (.079, -.004), (.079, .004), (.069, .006)], (.2 + k * .05, 0, 0), gunm, 'X', 32, G) for k in range(15)]
lathe([(.05, 0), (.05, .1), (.03, .13), (.03, .24), (.037, .25), (.037, .28), (.02, .285)], (.95, 0, 0), gunm, 'X', 28, G); box((-.05, 0, 0), (.36, .1, .13), gunm, .012, parent=G)
lathe([(.165, 0), (.185, .008), (.185, .05), (.17, .06), (.06, .062), (.055, .08), (.001, .085)], (-.02, 0, .075), gunm, 'Z', 56, G); [box((-.02 + .125 * cos(a), .125 * sin(a), .137), (.07, .012, .008), iron, .003, (0, 0, a), G) for a in [2 * pi * k / 18 for k in range(18)]]
box((-.37, 0, -.03), (.32, .055, .11), leather, .025, (0, .12, 0), G); box((-.2, 0, -.1), (.05, .04, .12), leather, .015, (0, -.25, 0), G); tube([(-.16, 0, -.07), (-.1, 0, -.12), (-.03, 0, -.07)], .008, gunm, G); box((-.18, 0, .13), (.012, .04, .1), gunm, .004, parent=G); box((1.05, 0, .06), (.012, .012, .05), gunm, .003, parent=G)
for s in (-1, 1): bolts([(-.18 + k * .09, s * .051, .03) for k in range(4)], 'Y', .01, chrome) if False else None

TRUCK_PARTS = [o for o in bpy.data.objects if o not in _before and o.parent is None]

# ---------------------------------------------------------------- the land
CAM = Vector((5.35, -3.45, 1.02)); TGT = Vector((.55, -.28, 1.5)); FW = (TGT - CAM).normalized(); RT = FW.cross(Vector((0, 0, 1))).normalized()
def at(f, r, z=0): p = CAM + Vector((FW.x, FW.y, 0)).normalized() * f + Vector((RT.x, RT.y, 0)) * r; return Vector((p.x, p.y, z))
def height(x, y):
    d = max(0, math.hypot(x, y) - 9); rut = sum(-.035 * math.exp(-((y - s * .8 - .08 * sin(x * .4)) / .13) ** 2) for s in (-1, 1)); return rut + .03 * noise.noise(Vector((x * .7, y * .7, 0))) + min(1.2, d * .015) * noise.noise(Vector((x * .06, y * .06, 3)))
def grid(x0, x1, y0, y1, n, m):
    v = [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * j / n) for j in range(n + 1) for i in range(n + 1)]; me = bpy.data.meshes.new('g'); me.from_pydata([(x, y, height(x, y)) for x, y in v], [], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]); return obj('g', me, m, smooth=True)
soil = mat('soil', '#c4763f', .95, 0, '#e0a066', .9, .5, bump=1, bscale=22, detail=10)
grid(-14, 14, -14, 14, 240, soil); far = grid(-260, 260, -260, 260, 150, soil); far.location.z = -.06
peb = [lump(1, .35, m, i, 2, (1.2, 1, .6)) for i, m in enumerate((stoneL, rock, stoneD))]
def rnd_near(rmax=9): f, r = 1.1 + (rmax - 1.1) * R.random() ** 1.5, 0; r = R.uniform(-.62, .62) * (f + .6); return at(f, r)
for i, p in enumerate(peb):
    it = []
    for _ in range((13000, 7000, 3500)[i]): q = rnd_near(13); it.append((Vector((q.x, q.y, height(q.x, q.y) + .002)), R.uniform(0, 6), R.uniform(-.3, .3), .004 + .021 * R.random() ** 6))
    scatter('peb%d' % i, p, it)
for k in range(26): q = rnd_near(16); s = .05 + .12 * R.random() ** 2; o = lump(s, .4, rock if k % 2 else stoneL, k + 9, 3, (1.3, 1, .7)); o.location = (q.x, q.y, height(q.x, q.y) + s * .2); o.rotation_euler[2] = k
def tuft(m, n, h, spread, wd, ear=False, seed=1):
    r = random.Random(seed); v, f = [], []
    for i in range(n):
        a = r.uniform(0, 2 * pi); l = h * r.uniform(.6, 1.1); lean = spread * r.uniform(.2, 1); bx, by = .05 * r.uniform(-1, 1), .05 * r.uniform(-1, 1); px, py = -sin(a) * wd, cos(a) * wd; k0 = len(v)
        for t in (0, .4, .75, 1): w_ = 1 - t * .85; x, y, z = bx + cos(a) * lean * t * t, by + sin(a) * lean * t * t, l * (t - .18 * t * t * lean / max(h, .01)); v += [(x - px * w_, y - py * w_, z), (x + px * w_, y + py * w_, z)]
        f += [(k0 + 2 * j, k0 + 2 * j + 1, k0 + 2 * j + 3, k0 + 2 * j + 2) for j in range(3)]
        if ear:
            tx, ty, tz = bx + cos(a) * lean, by + sin(a) * lean, l * (1 - .18 * lean / h)
            for q in range(7):
                for s in (-1, 1): k1 = len(v); z0 = tz - .09 + q * .024; v += [(tx, ty, z0), (tx + s * px * 5, ty + s * py * 5, z0 + .02), (tx, ty, z0 + .045)]; f.append((k1, k1 + 1, k1 + 2))
    me = bpy.data.meshes.new('tuft'); me.from_pydata(v, [], f); return obj('tuft', me, m)
g1, g2 = tuft(grassM, 60, .32, .24, .006, seed=2), tuft(leafA, 46, .26, .22, .006, seed=5)
def ok(p, m=.4): return not (-3.2 < p.x < 3.4 and abs(p.y) < 1.35 + m)
for o, n, sd in ((g1, 150, 1), (g2, 60, 2)):
    it = []
    while len(it) < n:
        q = at(2.2 + 24 * R.random() ** 1.3, 0); f = (q - CAM).to_2d().length; q = at(f, R.uniform(-.62, .62) * (f + 1.5))
        if ok(q) and not (f < 4.5 and abs((q - CAM).dot(RT)) < 1.6): it.append((Vector((q.x, q.y, height(q.x, q.y))), R.uniform(0, 6), 0, R.uniform(.6, 1.5)))
    scatter('gr', o, it)
wh = [tuft(wheatM, 16, .95, .2, .006, True, s) for s in (3, 4, 6)]
for k, o in enumerate(wh):
    it = []
    for _ in range(15000):
        f = 6 + 40 * R.random() ** 1.25; q = at(f, R.uniform(-.55, .55) * f)
        if q.y < 3.7 or math.hypot(q.x - at(33, -3.6).x, q.y - at(33, -3.6).y) < 5.5: continue
        it.append((Vector((q.x, q.y, height(q.x, q.y) - .05)), R.uniform(0, 6), 0, R.uniform(.8, 1.15) * (1 + max(0, f - 20) * .02)))
    scatter('wheat%d' % k, o, it)
for k in range(-9, 10): # wire fence between the road and the wheat
    p = Vector((-10 + k * 2.4, 3.3, 0)); h = height(p.x, p.y); box((p.x, p.y, h + .6), (.11, .11, 1.35), wood, .02, (R.uniform(-.05, .05), R.uniform(-.05, .05), R.random()))
    if k < 9:
        q = Vector((-10 + (k + 1) * 2.4, 3.3, 0))
        for z in (.45, .8, 1.12): tube([(p.x, p.y, h + z), ((p.x + q.x) / 2, (p.y + q.y) / 2, h + z - .05), (q.x, q.y, height(q.x, q.y) + z)], .008, iron, res=2)
def gum(p, s, seed):
    r = random.Random(seed); base = Vector((p.x, p.y, height(p.x, p.y) - .1)); top = base + Vector((r.uniform(-.5, .5), r.uniform(-.5, .5), 3)) * s; tube([base, base + Vector((.12, .05, 1.4)) * s, top], .22 * s, bark, taper=[1.4, 1, .75]); it = {0: [], 1: []}
    for i in range(6):
        a = i / 6 * 2 * pi + r.random(); d = 1.5 + r.random(); tip = top + Vector((cos(a) * d, sin(a) * d, 1.1 + 1.5 * r.random())) * s; tube([top, top.lerp(tip, .5) + Vector((0, 0, -.12 * s)), tip], .1 * s, bark, taper=[1, .7, .3])
        for c, rad in ((tip, 1.0), (tip + Vector((r.uniform(-.8, .8), r.uniform(-.8, .8), .4)) * s, .75)):
            for _ in range(620): u = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized() * rad * r.uniform(.72, 1.05) * s; u.z *= .62; it[r.random() < .4].append((c + u, r.uniform(0, 6), r.uniform(-1.2, 1.2), .3 * s * r.uniform(.6, 1.2)))
            lump(rad * .78 * s, .2, leafB, seed + i, 3, (1, 1, .62)).location = c
    for k, m in ((0, leafA), (1, leafB)):
        me = bpy.data.meshes.new('leaf'); me.from_pydata([(-.5, 0, 0), (-.1, -.2, .04), (.5, 0, 0), (-.1, .2, .04)], [], [(0, 1, 2, 3)]); scatter('leaves', obj('leaf', me, m), it[k])
gum(at(27, 7.2), 1.45, 3); gum(at(36, -9.5), 1.6, 8); gum(at(46, 1.5), 1.5, 5)
# homestead and windmill in the distance
hp = at(33, -3.6); H = bpy.data.objects.new('house', None); COL.objects.link(H); H.location = (hp.x, hp.y, height(hp.x, hp.y)); H.rotation_euler[2] = .55
for k in range(15): box((0, 0, .15 + k * .2), (7, 4.4, .19), cream, .02, parent=H)
roofm = mat('roof', '#b8402f', .45, 0, '#9c3427', 2, .6)
for s in (-1, 1):
    for k in range(32): box((-3.75 + k * .242, s * 1.35, 3.75), (.12, 3.1, .07), roofm, .03, (-s * .5, 0, 0), H)
    box((0, s * 1.35, 3.72), (7.7, 3.1, .05), roofm, .01, (-s * .5, 0, 0), H)
box((-1.8, .3, 4.6), (.6, .6, 1.8), rock, .03, parent=H); [box((x, -2.23, 1.6), (.9, .06, 1.1), iron, .02, parent=H) for x in (-2, 2)]; box((0, -2.23, 1.1), (.9, .06, 2.1), red, .02, parent=H)
mp = at(29, -7.4); z0 = height(mp.x, mp.y)
for a in range(4):
    c, s_ = cos(a * pi / 2 + .6), sin(a * pi / 2 + .6); tube([(mp.x + c * 1.1, mp.y + s_ * 1.1, z0), (mp.x + c * .15, mp.y + s_ * .15, z0 + 8.5)], .05, iron, smooth=False)
    for k in range(5):
        r0, r1 = 1.1 - k * .2, 1.1 - (k + 1) * .2; c2, s2 = cos((a + 1) * pi / 2 + .6), sin((a + 1) * pi / 2 + .6); tube([(mp.x + c * r0, mp.y + s_ * r0, z0 + k * 1.75), (mp.x + c2 * r1, mp.y + s2 * r1, z0 + (k + 1) * 1.75)], .022, iron, smooth=False); tube([(mp.x + c * r1, mp.y + s_ * r1, z0 + (k + 1) * 1.75), (mp.x + c2 * r1, mp.y + s2 * r1, z0 + (k + 1) * 1.75)], .022, iron, smooth=False)
F = bpy.data.objects.new('fan', None); COL.objects.link(F); F.location = (mp.x, mp.y, z0 + 8.9); F.rotation_euler = (0, 0, atan2(-FW.y, -FW.x) + .35)
for k in range(18): a = 2 * pi * k / 18; box((.05, cos(a) * .95, sin(a) * .95), (.02, .24, 1.15), chrome, .005, (a - pi / 2, 0, 0), F)
# mesas with banded rock
def mesa(p, w, h, seed):
    n, m_ = 150, 34; v, f = [], []
    for j in range(m_ + 1):
        t = j / m_; prof = [1.45, 1.22, 1.06, 1.0, .97, .93][min(5, int(t * 5.99))] if t < 1 else .9; prof = 1.5 - .5 * min(1, t / .45) if t < .45 else 1.0 - .07 * (t - .45) / .55
        for i in range(n):
            a = 2 * pi * i / n; r = w * prof * (1 + .22 * noise.noise(Vector((cos(a) * 1.6, sin(a) * 1.6, seed))) + .07 * noise.noise(Vector((cos(a) * 9, sin(a) * 9, seed + t * 1.2))) + (.02 if j % 5 < 2 and t > .45 else 0)); v.append((p.x + cos(a) * r, p.y + sin(a) * r * .7, h * (min(1, t / .45) * .42 if t < .45 else .42 + .58 * (t - .45) / .55) + (h * .04 * noise.noise(Vector((cos(a) * 3, sin(a) * 3, seed))) if t > .9 else 0) - 1))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m_) for i in range(n)]; f.append(tuple(m_ * n + i for i in range(n)))
    me = bpy.data.meshes.new('mesa'); me.from_pydata(v, [], f); obj('mesa', me, mesaM, smooth=True)
mesaM = mat('mesa', '#c8643c', .95, 0, '#e39a63', .16, .5, bump=.8, bscale=1.2, stretch=(.25, .25, 4.5))
mesa(at(185, 42), 46, 34, 1); mesa(at(230, -50), 62, 40, 2); mesa(at(260, 4), 40, 25, 3); mesa(at(215, 110), 50, 30, 4)

# ---------------------------------------------------------------- cast (flat cartoon cards that take the scene's light and throw shadows)
def card(name, p, hgt, flip=False, yaw=None, glow=.22):
    im = bpy.data.images.load(f'{HERE}/{name}.png'); w = hgt * im.size[0] / im.size[1]; b = -.04 * hgt
    me = bpy.data.meshes.new(name); me.from_pydata([(-w / 2, 0, b), (w / 2, 0, b), (w / 2, 0, b + hgt), (-w / 2, 0, b + hgt)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); uvs = [(0, 0), (1, 0), (1, 1), (0, 1)]
    for i, l in enumerate(uv.data): u, v_ = uvs[i]; l.uv = (1 - u if flip else u, v_)
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; N.clear(); t = N.new('ShaderNodeTexImage'); t.image = im; d = N.new('ShaderNodeBsdfDiffuse'); e = N.new('ShaderNodeEmission'); e.inputs[1].default_value = glow; ad = N.new('ShaderNodeAddShader'); tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); o = N.new('ShaderNodeOutputMaterial')
    for a, c in ((t.outputs[0], d.inputs[0]), (t.outputs[0], e.inputs[0]), (d.outputs[0], ad.inputs[0]), (e.outputs[0], ad.inputs[1]), (t.outputs[1], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (ad.outputs[0], mx.inputs[2]), (mx.outputs[0], o.inputs[0])): L.new(a, c)
    q = obj(name, me, m); q.location = p; q.rotation_euler[2] = atan2(CAM.y - p[1], CAM.x - p[0]) + pi / 2 if yaw is None else yaw; return q
ep = at(3.0, -.78); EMU = card('emu', (ep.x, ep.y, height(ep.x, ep.y)), 2.55)
SOLD = card('soldier', (-1.12, -.42, 1.62), 2.75); SBOX = box((-1.1, -.3, 1.31), (.9, 1.0, .62), crate, .015)
MAJ = card('major', (.36, -.6, .92), 1.9, yaw=.3, glow=.5)
HERD = [card('emu', (x, y, height(x, y) + .1), 3, k % 2 == 0) for k, (x, y) in enumerate(((-5.6, 5.0), (-8.4, 6.2), (-3.2, 6.4), (-11.5, 5.1), (-13.5, 8), (.6, 7), (-7, 8.6), (-17, 6.4), (-20, 9)))]
# foreground still life: a burst ammo crate, spilled .303 rounds with copper tips, a dropped slouch hat's worth of story
cp = at(2.35, .62); ammo(cp.x, cp.y, height(cp.x, cp.y), .5); copper = mat('copper', '#d98a5a', .25, 1)
def round_():
    a = lathe([(.0125, 0), (.0125, .003), (.0105, .005), (.012, .008), (.0115, .058), (.0085, .066), (.0085, .076)], (0, 0, 0), brass, 'X', 14); b_ = lathe([(.0082, .074), (.0078, .09), (.005, .106), (.0012, .114)], (0, 0, 0), copper, 'X', 14); return a, b_
def rounds(items):
    for q in round_():
        for md in list(q.modifiers): q.modifiers.remove(md)
        q.scale = (1, 1, 1); scatter('rounds', q, items)
it = []
for k in range(95):
    a = R.uniform(0, 6.3); r = .2 + .55 * R.random() ** 1.4; q = Vector((cp.x, cp.y, 0)) + Vector((-RT.x, -RT.y, 0)) * .3 + Vector((cos(a) * r, sin(a) * r * .8, 0)); it.append((Vector((q.x, q.y, height(q.x, q.y) + .016)), R.uniform(0, 6.3), 0, 1.25))
rounds(it)
TUFTS = []
for k, (f, r, sc) in enumerate(((2.05, -.15, .8), (2.7, 1.05, 1.1), (3.6, -1.75, 1.3), (1.9, .95, .8))):
    q = at(f, r); o =  tuft(grassM, 70, .3 * sc, .24 * sc, .005, seed=20 + k); o.location = (q.x, q.y, height(q.x, q.y)); TUFTS.append(o)
# dust rolling off the wheels: soft cards
def dust(p, s, a, seed, keep=None):
    m = bpy.data.materials.new('dust'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; N.clear(); tc = N.new('ShaderNodeTexCoord'); gr = N.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'; mp_ = N.new('ShaderNodeMapping'); mp_.inputs['Scale'].default_value = (2 / s,) * 3; n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 3.2 / s; n.inputs['Detail'].default_value = 7; mp2 = N.new('ShaderNodeMapping'); mp2.inputs['Location'].default_value = (seed * 3.7, seed, 0)
    mr = N.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .32; mr.inputs[2].default_value = .75; mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; m2 = N.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; m2.inputs[1].default_value = a; tr = N.new('ShaderNodeBsdfTransparent'); d = N.new('ShaderNodeBsdfTranslucent'); d.inputs[0].default_value = srgb('#f0c79c'); d2 = N.new('ShaderNodeEmission'); d2.inputs[0].default_value = srgb('#f3cfa4'); d2.inputs[1].default_value = .55; ad = N.new('ShaderNodeAddShader'); mx = N.new('ShaderNodeMixShader'); o = N.new('ShaderNodeOutputMaterial')
    for x, y in ((tc.outputs['Object'], mp_.inputs[0]), (mp_.outputs[0], gr.inputs[0]), (tc.outputs['Object'], mp2.inputs[0]), (mp2.outputs[0], n.inputs['Vector']), (n.outputs[0], mr.inputs[0]), (gr.outputs[1], mu.inputs[0]), (mr.outputs[0], mu.inputs[1]), (mu.outputs[0], m2.inputs[0]), (m2.outputs[0], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (d.outputs[0], ad.inputs[0]), (d2.outputs[0], ad.inputs[1]), (ad.outputs[0], mx.inputs[2]), (mx.outputs[0], o.inputs[0])): L.new(x, y)
    me = bpy.data.meshes.new('dust'); h = s / 2; me.from_pydata([(-h, 0, -h), (h, 0, -h), (h, 0, h), (-h, 0, h)], [], [(0, 1, 2, 3)]); q = obj('dust', me, m); q.location = p; q.rotation_euler[2] = atan2(CAM.y - p[1], CAM.x - p[0]) + pi / 2; q.visible_shadow = False
    if keep is not None: keep.append((q, m2.inputs[1], mp2.inputs['Location']))
if '--anim' not in sys.argv:
  for i, (x, y, z, s, a) in enumerate(((-2.4, -1.2, .5, 2.2, 1.5), (-3.2, -.9, .9, 3.2, 1.4), (-4.3, -.4, 1.3, 4.4, 1.2), (-5.6, .3, 1.7, 5.6, 1.0), (1.1, -1.15, .25, 1.1, 1.0), (-1.0, -1.2, .3, 1.4, 1.0))): dust((x, y, z), s, a, i + 1)

# ---------------------------------------------------------------- light, sky, lens
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 5.4; sun.angle = radians(1.2); sun.color = (1, .8, .56); so = bpy.data.objects.new('sun', sun); COL.objects.link(so)
d = (RT * .75 + Vector((-FW.x, -FW.y, 0)) * .8 + Vector((0, 0, .72))).normalized(); so.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
rim = bpy.data.lights.new('rim', 'AREA'); rim.energy = 260; rim.size = 3; rim.color = (.55, .72, 1); ro = bpy.data.objects.new('rim', rim); COL.objects.link(ro); ro.location = at(9, -4.5, 4.5); ro.rotation_euler = (Vector(ro.location) - Vector((0, 0, 1))).to_track_quat('Z', 'Y').to_euler()
wd = bpy.data.worlds.new('w'); S.world = wd; wd.use_nodes = True; N = wd.node_tree.nodes; L = wd.node_tree.links; N.clear()
tc = N.new('ShaderNodeTexCoord'); xyz = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], xyz.inputs[0]); cr = N.new('ShaderNodeValToRGB'); L.new(xyz.outputs[2], cr.inputs[0]); E = cr.color_ramp.elements
E[0].position = 0; E[0].color = srgb('#ffe0b0'); E[1].position = .62; E[1].color = srgb('#2f78c8'); e = E.new(.13); e.color = srgb('#b7dcf0'); e = E.new(.32); e.color = srgb('#62abe4')
mp_ = N.new('ShaderNodeMapping'); mp_.inputs['Scale'].default_value = (1, 1, 2.6); mp_.inputs['Location'].default_value = (3.1, .4, 0); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.7; n.inputs['Detail'].default_value = 9; n.inputs['Roughness'].default_value = .52; L.new(tc.outputs['Generated'], mp_.inputs[0]); L.new(mp_.outputs[0], n.inputs['Vector']); mr = N.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .53; mr.inputs[2].default_value = .64; L.new(n.outputs[0], mr.inputs[0]); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(mr.outputs[0], mx.inputs[0]); L.new(cr.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = srgb('#fff3e2'); bg = N.new('ShaderNodeBackground'); bg.inputs[1].default_value = .8; L.new(mx.outputs[2], bg.inputs[0]); o = N.new('ShaderNodeOutputWorld'); L.new(bg.outputs[0], o.inputs[0])
cd = bpy.data.cameras.new('cam'); co = bpy.data.objects.new('cam', cd); COL.objects.link(co); S.camera = co; co.location = CAM; co.rotation_euler = (TGT - CAM).to_track_quat('-Z', 'Y').to_euler(); cd.sensor_fit = 'HORIZONTAL'; cd.lens = 45; cd.clip_end = 900
cd.dof.use_dof = True; cd.dof.focus_distance = 3.9; cd.dof.aperture_fstop = 5.6
S.render.engine = 'CYCLES'; C = S.cycles; C.samples = SPP; C.use_adaptive_sampling = True; C.adaptive_threshold = .03; C.use_denoising = True; C.denoiser = 'OPENIMAGEDENOISE'; C.max_bounces = 5; C.diffuse_bounces = 2; C.glossy_bounces = 3; C.transparent_max_bounces = 24; C.caustics_reflective = C.caustics_refractive = False; C.sample_clamp_indirect = 6
S.render.resolution_x = W; S.render.resolution_y = W * 16 // 9; S.render.resolution_percentage = 100; S.view_settings.view_transform = 'AgX'
try: S.view_settings.look = 'AgX - Medium High Contrast'
except Exception as ex: print(ex)
S.view_settings.exposure = .35; S.render.threads_mode = 'AUTO'; S.render.filepath = OUT; S.render.image_settings.file_format = 'PNG'
if '--save' in sys.argv: bpy.ops.wm.save_as_mainfile(filepath=OUT.replace('.png', '.blend'))
if '--anim' not in sys.argv: bpy.ops.render.render(write_still=True)

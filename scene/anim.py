# 5-second moving test: the truck races in, skids to a halt, the emu does not care; push in on its face at "and lost".
# usage: python anim.py <outdir> <width> <samples> <first> <last> [step]   (skips frames that already exist)
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); args = sys.argv[1:]
sys.argv = ['scene.py', args[0] + '/x.png', args[1], args[2], '--anim']
exec(compile(open(HERE + '/scene.py').read(), 'scene.py', 'exec'))
FPS, N = 30, 150; T0 = 1.95; D = 10.8                      # seconds to the halt, metres covered
S.render.fps = FPS; S.frame_start, S.frame_end = 0, N
clamp = lambda x: max(0., min(1., x)); ease = lambda u: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(clamp(u))
def tx(t):                                                  # rolls in, brakes hard over the last 0.95 s
    tb = .95; v = D / (T0 - tb / 2); return -D + v * t if t < T0 - tb else (0 if t >= T0 else -v * (T0 - t) ** 2 / (2 * tb))
def nose(t): return .045 * ease((t - (T0 - .95)) / .25) if t < T0 else .05 * math.exp(-4.2 * (t - T0)) * cos(13 * (t - T0))
bounce = lambda t: (.030 * abs(sin(t * 17)) + .014 * sin(t * 29)) * (1 - ease((t - 1.5) / .6))
E = lambda n: (lambda o: (COL.objects.link(o), o)[1])(bpy.data.objects.new(n, None))
TR, BO = E('truck'), E('body'); BO.parent = TR; BO.location = (0, 0, .5); WH = [o for o in TRUCK_PARTS if o.name.startswith('wheel')]
bpy.context.view_layer.update()
for o in TRUCK_PARTS + [SOLD, MAJ, SBOX]:
    if o in WH: o.parent = TR
    else: o.parent = BO; o.matrix_parent_inverse = Matrix.Translation((0, 0, -.5))
def key(o, path, val, f, i=-1): setattr(o, path, val) if i < 0 else getattr(o, path).__setitem__(i, val); o.keyframe_insert(path, index=i, frame=f)
yaw_s = SOLD.rotation_euler[2]; emu_z = EMU.location.z
for f in range(-1, N + 2):
    t = f / FPS; x = tx(t); mv = 1 - ease((t - 1.6) / .5)
    key(TR, 'location', (x, 0, 0), f); key(BO, 'location', (0, 0, .5 + bounce(t)), f); key(BO, 'rotation_euler', (.012 * sin(t * 13) * mv, nose(t), 0), f)
    skid = x if t < T0 - .5 else tx(T0 - .5) + (x - tx(T0 - .5)) * .25           # wheels lock and slide at the end
    for w_ in WH: key(w_, 'rotation_euler', skid / .47, f, 1)
    lag = nose(t - .06) * 3.2 + .03 * sin(t * 15) * mv                             # the gunner lurches after the truck
    key(SOLD, 'rotation_euler', (0, lag, atan2(CAM.y + .42, CAM.x - (x - 1.12)) + pi / 2), f); key(SOLD, 'location', (-1.12, -.42, 1.62 + .05 * abs(sin(t * 15 + 1)) * mv), f)
    key(MAJ, 'rotation_euler', (0, nose(t - .04) * 1.6 + .02 * sin(t * 16) * mv, .3), f)
    gust = .10 * math.exp(-2.2 * max(0, t - T0 - .05)) * ease((t - T0 + .1) / .2)       # dust wave ruffles the emu
    key(EMU, 'scale', (1 - .008 * sin(t * 3.4) + gust * .1, 1, 1 + .013 * sin(t * 3.4) - gust * .12), f); key(EMU, 'rotation_euler', gust * .5 * sin(t * 20), f, 1)
    for k, o in enumerate(TUFTS): key(o, 'rotation_euler', (.05 * sin(t * 2.6 + k) + gust * 2.2 * sin(t * 24 + k), .04 * sin(t * 2.1 + k * 2) - gust * 2, 0), f)
    for k, o in enumerate(HERD): key(o, 'rotation_euler', .035 * sin(t * 2.4 + k * 1.7), f, 1)
    key(F, 'rotation_euler', (t * 2.6, 0, F.rotation_euler[2]), f)
    u = ease((t - 3.05) / .6); kick = .022 * math.exp(-7 * max(0, t - T0)) * (t >= T0) * (1 if f % 2 else -1)
    head = Vector((ep.x, ep.y, emu_z + 1.24)); p = CAM + FW * (.10 * t) * (1 - u) + (at(.98, -.16, CAM.z + .25) - CAM) * u; q = TGT + Vector((0, 0, kick)) + (head + RT * .20 + Vector((0, 0, -.12)) - TGT) * u
    key(co, 'location', p, f); key(co, 'rotation_euler', (q - p).to_track_quat('-Z', 'Y').to_euler(), f); cd.lens = 45 + 31 * u; cd.keyframe_insert('lens', frame=f)
    cd.dof.focus_distance = 3.7 + (head - p).dot((q - p).normalized()) * u - 3.7 * u; cd.dof.keyframe_insert('focus_distance', frame=f)
# dust: puffs born at the wheels, carried forward, swelling and fading; a big one rolls over the emu at the halt
born = [(.12 * k, .55) for k in range(1, 14)] + [(T0 - .5 + .055 * k, .8) for k in range(12)]
for k, (tb, a) in enumerate(born):
    keep = []; wx = (-1.7, 1.5)[k % 2]; x0 = tx(tb) + wx - .35; v0 = (tx(tb + .02) - tx(tb - .02)) / .04; dust((x0, -1.05 - .12 * (k % 3), .3), 2, 0, k + 11, keep); o, al, loc = keep[0]; o.rotation_euler[2] = atan2(CAM.y + 1, CAM.x - x0) + pi / 2
    for f, hid in ((-1, True), (max(0, int(tb * FPS) - 1), False), (int((tb + (1.5 if k < 13 else 2.3)) * FPS) + 3, True)): o.hide_render = hid; o.keyframe_insert('hide_render', frame=f)   # unseen puffs cost rays
    for f in range(-1, N + 2, 3):
        t = f / FPS - tb; life = 1.5 if k < 13 else 2.3; g = max(0, t); s_ = .35 + 1.25 * (1 - math.exp(-1.7 * g)) * (1 if k < 13 else 1.35)
        key(o, 'location', (x0 + v0 * .38 * (1 - math.exp(-1.6 * g)) + .3 * g, -1.05 - .12 * (k % 3) - .28 * g, .22 + .42 * s_), f); key(o, 'scale', (s_,) * 3, f)
        al.default_value = 0 if t < 0 else a * 1.5 * min(1, g * 9) * max(0, 1 - g / life) ** 1.3; al.keyframe_insert('default_value', frame=f); loc.default_value = (k * 3.7, k, -.5 * g); loc.keyframe_insert('default_value', frame=f)
# stones kicked up by the locked wheels
for k in range(18):
    o = lump(R.uniform(.015, .038), .4, stoneL if k % 2 else rock, k + 60, 2); tb = T0 - .55 + .03 * k; x0 = tx(tb) + (1.6, -1.5)[k % 2]; vx, vy, vz = R.uniform(1, 3.6), R.uniform(-2.2, -.4), R.uniform(1.4, 3)
    for f in range(-1, N + 2):
        t = max(0, f / FPS - tb); h = 2 * vz / 9.8; q = min(t, h) + .12 * max(0, min(t - h, .4)); key(o, 'location', (x0 + vx * q, -.9 + vy * q, .02 + max(0, vz * min(t, h) - 4.9 * min(t, h) ** 2) if t > 0 else -1), f); key(o, 'rotation_euler', (9 * q, 7 * q, 0), f)
# same flowers, leaves and birds as the later shots, in their own namespace so nothing above is touched
ns = dict(globals()); ns.update(empty=E, on=lambda x, y, dz=0: Vector((x, y, height(x, y) + dz)), bush=None)
exec(compile('\n'.join(l for l in open(HERE + '/dress.py').read().split('\n') if 'kit' not in l or not l.startswith(('import', 'from'))), 'dress.py', 'exec'), ns)
def bank(lo=.3, hi=.6):
    while True:
        f = ns['U'](1.7, 6.5); p = at(f, ns['RD'].choice((-1, 1)) * ns['U'](lo, hi) * (f + .4) * .72)
        if ok(p) and math.hypot(p.x - cp.x, p.y - cp.y) > 1.0: return p.x, p.y
ns['flowers'](420, bank); ns['litter'](1300, lambda: (lambda p: (p.x, p.y))(rnd_near(7))); ns['spinifex'](16, bank, .35, .75); b_ = at(60, -9, 17); ns['birds'](8, b_, 3.2, RT * 4.2)
def curves(ad):                                            # straight lines between per-frame keys, no overshoot
    try: return ad.action.fcurves
    except AttributeError: return [fc for l in ad.action.layers for st in l.strips for bag in st.channelbags for fc in bag.fcurves]
for blk in list(bpy.data.objects) + list(bpy.data.cameras) + [m.node_tree for m in bpy.data.materials if m.node_tree]:
    if blk.animation_data and blk.animation_data.action:
        for fc in curves(blk.animation_data):
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT' if fc.data_path == 'hide_render' else 'LINEAR'
# faces: which drawing each character shows on each frame
IM = {n[:-4]: bpy.data.images.load(f'{HERE}/cards/{n}') for n in sorted(os.listdir(HERE + '/cards'))}
def tex(o): return next(n for n in o.data.materials[0].node_tree.nodes if n.type == 'TEX_IMAGE')
def lid(f, blinks): return next(((1, 2, 2, 1)[f - b] for b in blinks if 0 <= f - b < 4), 0)
def slow(f, b): return 0 if f < b or f >= b + 14 else (1 if f < b + 3 or f >= b + 11 else 2)            # the long unimpressed blink
def faces(f):
    t = f / FPS; tex(EMU).image = IM['emu_%d%d' % (0 if t < .5 else 2 if t < 2.75 else 1, max(lid(f, (22, 82)), slow(f, 118)))]
    tex(SOLD).image = IM['soldier_s'] if .8 < t < 2.7 and not lid(f, (70,)) else IM['soldier_%d%d' % (0, lid(f, (12, 70, 100, 131)))]
    tex(MAJ).image = IM['major_s'] if 1.05 < t < 2.3 else IM['major_%d%d' % (1 if t < 3.3 else 0, lid(f, (20, 88, 126)))]
    for k, o in enumerate(HERD): tex(o).image = IM['emu_1%d' % lid(f, (10 + k * 7, 70 + k * 9))]
S.render.use_motion_blur = True; S.render.motion_blur_shutter = .45; S.render.use_persistent_data = True; C.transparent_max_bounces = 32; C.adaptive_threshold = .06
import time
for f in range(int(args[3]), int(args[4]) + 1, int(args[5]) if len(args) > 5 else 1):
    p = f'{args[0]}/{f:04d}.png'
    if os.path.exists(p): continue
    t1 = time.time(); S.frame_set(f); faces(f); q_ = f'{args[0]}/.{f:04d}.png'; S.render.filepath = q_; bpy.ops.render.render(write_still=True); os.replace(q_, p); print('FRAME', f, round(time.time() - t1, 1), flush=True)

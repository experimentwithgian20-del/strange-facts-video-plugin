# Every shot of the parachuting beavers film: 3D animals, flat cartoon people. Frames are global (30 fps, voice-timed).
# usage: python beavers.py <shot> <outdir> <width> <samples> [frame | first last step | f,f,f]   existing frames are skipped
import sys, os, time
from math import sin, cos, pi, exp
import kit as K
from kit import *
SHOTS = {'open': (0, 126), 'homes': (126, 333), 'map': (333, 429), 'mule': (429, 592), 'idea': (592, 702), 'surplus': (702, 798), 'willow': (798, 1025), 'pops': (1025, 1129), 'name': (1129, 1244), 'again': (1244, 1411), 'real': (1411, 1555), 'count': (1555, 1608), 'reward': (1608, 1727), 'dams': (1727, 1823), 'end': (1823, 1965)}
name, out, W, SPP = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); A, B = SHOTS[name]
S.frame_start, S.frame_end = A, B; R = random.Random(sum(map(ord, name))); K.R = R; FR = range(A - 1, B + 2); U = R.uniform
import dress as D
from beaver_sets import *
from beaver import beaver, act, clone, bow, mule, mule_act
from mike_sets import goldP, straw
from wojtek_sets import tent
lid = lambda f, *b: next(((1, 2, 2, 1)[f - x] for x in b if 0 <= f - x < 4), 0)
kick = lambda t, t0, amp=.03: amp * exp(-7 * (t - t0)) * (1 if int(t * 30) % 2 else -1) if t >= t0 else 0
pop = lambda t, t0: 1 - exp(-7 * (t - t0)) * cos(13 * (t - t0)) if t > t0 else 0
squash = lambda t, t0, a=.16: a * exp(-7 * (t - t0)) * cos(20 * (t - t0)) if t > t0 else 0
go = lambda t, a, b: ease((t - a) / (b - a)) # 0 before a, 1 after b
hump = lambda t, a, b: sin(pi * clamp((t - a) / (b - a))) ** 2
two = lambda f, k=0, n=5: (f // n + k) % 2
step = lambda f, k=0, v=1.6: int((f / 30 * v + k) * 8) % 8
CAM = Vector((0, -7)) # the cards look here
def path(keys, extra=None):
    """camera keys [(time, pos, target, mm, focus)], smooth glide between them"""
    for f in FR: t = f / 30; i = max(0, min(len(keys) - 2, sum(t >= k[0] for k in keys) - 1)); a, b = keys[i], keys[i + 1]; k = ease((t - a[0]) / (b[0] - a[0])); K.lens(f, L3(a[1], b[1], k), L3(a[2], b[2], k) + Vector((0, 0, extra(t) if extra else 0)), lerp(a[3], b[3], k), lerp(a[4], b[4], k))
    cd.dof.aperture_fstop = 10
def pose(o, f, p, dz=0, tilt=0, sq=0): key(o, 'location', (p[0], p[1], (p[2] if len(p) > 2 else height(p[0], p[1])) + dz), f); key(o, 'rotation_euler', (0, tilt, face(p, CAM)), f); key(o, 'scale', (1 + sq, 1, 1 - sq), f)
def idle(o, f, p, k=0, dz=0, sq=0): t = f / 30; pose(o, f, p, dz, .018 * sin(t * 2.1 + k * 1.9), sq - .008 * sin(t * 3.2 + k * 2))
def march(o, f, p, k=0, v=1.6): t = f / 30; pose(o, f, p, .06 * abs(sin((t * v + k) * 2 * pi)), .04 * sin((t * v + k) * 2 * pi))
burst = lambda t, p, n=6, s=1.: [puff(t + .015 * k, (p[0] + .2 * cos(k * 6.28 / n), p[1] - .1, p[2] if len(p) > 2 else .1), (1.6 * cos(k * 6.28 / n), .5 * sin(k * 6.28 / n), .3), s, .38, .7) for k in range(n)]
F1 = {} # card -> function(frame) that names its picture
def person(n, f_at, look, hgt=3.05): o = cast(n + '_0', hgt=hgt); [f_at(o, f) for f in FR]; F1[o] = look; return o
def faces(f): [show(o, g(f, f / 30)) for o, g in F1.items()]
def grow(o, s): [key(o, 'scale', (max(.001, s(f / 30)),) * 3, f) for f in FR]
def sign3d(s, size, m, t0, p, t1=None):
    o = text(s, p, size, m, ext=.05)
    for f in FR: t = f / 30; k = pop(t, t0) * (1 - go(t, t1, t1 + .12) if t1 else 1); key(o, 'scale', (max(.001, k),) * 3, f); key(o, 'rotation_euler', (pi / 2, .06 * sin(t * 3 + p[0]), 0), f)
    return o
def flecks(t0, p, n, m, l=.1, v=1.7, life=1.3, w=.012):
    """bits thrown up in a fountain: straw, wood chips"""
    for i in range(n):
        o = box((0, 0, 0), (l * U(.5, 1.2), w * U(.7, 1.5), w * .7), m, .002); a, r, h = U(0, 6.3), U(.2, 1) * v, U(.8, 1.7) * v
        for f in FR: g = max(0, f / 30 - t0); key(o, 'location', (p[0] + r * cos(a) * g, p[1] + .6 * r * sin(a) * g, max(.02, p[2] + 1.6 * h * g - 4.4 * g * g)), f); key(o, 'rotation_euler', (g * 7 + i, g * 5, a + g * 3), f); key(o, 'scale', (1 if 0 < g < life else 0,) * 3, f)
def confetti(t0, n=140, z=3.2):
    cs = [mat('cf%d' % i, c, .7) for i, c in enumerate(('#e0453a', '#f3c03c', '#3f8fc4', '#4fa86a', '#f4efe2', '#b05ac0'))]
    for i in range(n):
        x, y, v, w = U(-2.6, 2.6), U(-2.4, 2.2), U(1.2, 2.), U(3, 8); d = U(0, 1.); o = D.flat('cf', [[(-.035, -.022, 0), (.035, -.022, 0), (.035, .022, 0), (-.035, .022, 0)]], cs[i % 6])
        for f in FR: g = f / 30 - t0; key(o, 'location', (x + .12 * sin(w * g), y, z + d * 1.6 - v * max(0, g)), f); key(o, 'rotation_euler', (w * g, w * g * .7, i), f); key(o, 'scale', (1 if g > 0 else 0,) * 3, f)
def wild(kind='day', az=146, pond=(.2, 13.5, 5.2, 4.2), hut=True, props=True, clear=1.5, front=True, birds_=True):
    """the approved valley with lake, cabin, ferns, mushrooms and chewed stumps"""
    light(kind, (0, 1), az); valley(side=6.2); meadow(clear, front, pond); pond and lake(*pond); hut and cabin(-6.6, 13, .5, .92); ferns(120, lambda: (R.choice((-1, 1)) * U(4, 11), U(5, 20)), .9, 1.6)
    if props: gnawed(1.95, .3, .15, .55); gnawed(-2.0, .8, .12, .42); gnawed_log(2.5, 1.5, 1.5, .5); mushrooms(1.42, -2.45, 5); mushrooms(-1.45, -2.3, 4, capB, .9); ferns(26, lambda: (R.choice((-1, 1)) * U(1.6, 3.2), U(-2.4, 1.8))); clover(110, lambda: (R.gauss(0, 1.5), U(-4.3, -3.3))); clover(60, lambda: (R.choice((-1, 1)) * U(1.3, 2.6), U(-3, .5)))
    if birds_: D.birds(5, (4, 60, 27), 3, (4, .6, .2), A)
def fly(p0, v, yaw, bank=.3, s=1.):
    """the plane crossing the shot with turning propellers"""
    P, pr = plane(); P.scale = (s,) * 3
    for f in FR: t = (f - A) / 30; key(P, 'location', Vector(p0) + Vector(v) * t + Vector((0, 0, .12 * sin(t * 2.3))), f); key(P, 'rotation_euler', (bank + .04 * sin(t * 1.7), -.06, yaw), f); [key(q, 'rotation_euler', (f * 2.1 + i, 0, 0), f) for i, q in enumerate(pr)]
    return P
def hang(c, f, p, k=0, amp=.09): t = f / 30; key(c, 'location', p, f); key(c, 'rotation_euler', (amp * sin(t * 1.5 + k), amp * sin(t * 1.9 + k * 2), k * 1.3 + .1 * sin(t * .7)), f)
def flock(P, v=-.7, full=False):
    """boxes under parachutes; P = (x, y, z, size)"""
    a = parachute(1.5, full=full); L = [a] + [cl(a) for _ in P[1:]]
    for k, (c, (x, y, z, s)) in enumerate(zip(L, P)): c.scale = (s,) * 3; [hang(c, f, (x + .25 * sin(f / 30 * .8 + k), y, z + v * (f - A) / 30), k) for f in FR]
def cl(o, par=None): n = o.copy(); COL.objects.link(n); n.parent = par; [cl(c, n) for c in o.children]; return n
def basket(M, s=1.):
    """open box hanging on a parachute with a beaver riding in it; -> root for hang()"""
    G = parachute(1.5, 2.75, False); H, top = dropbox(1, 1.); H.parent = G; top.rotation_euler[0] = -2.9; [tube([(x, y, .3), (0, 0, .95)], .012, rope, G, False) for x in (-.47, .47) for y in (-.31, .31)]; M['root'].parent = G; M['tail'].scale = (.001,) * 3; G.scale = (s,) * 3; return G

if name == 'open': # beavers fall from the sky; the old one drifts right past us and waves
    light('day', (0, 1), 146); valley(); pines([(x, y, height(x, y) - .05, U(.8, 1.5)) for x, y in [(U(-9, 9), U(6, 30)) for _ in range(330)]]); M = beaver('geronimo', .82, old=True); Q = beaver('red', .72, 4, .5); G, G2 = basket(M), basket(Q); fly((-2, 46, 38), (-3.2, 0, 0), pi + .3, .3)
    path([(0, (0, -7.6, 12.2), (0, 0, 13.2), 38, 7.4), (2.2, (0, -6.4, 9.6), (0, 0, 10.9), 40, 6.2), (4.3, (0, -4.9, 8.6), (.02, 0, 9.35), 42, 4.7)])
    flock([(-4.6, 9, 18.5, 1), (4.2, 13, 21, 1), (-2.2, 20, 26, 1), (5.4, 24, 17, 1), (-8, 27, 17.5, 1), (1.2, 32, 27, 1), (9.5, 34, 26, 1), (-6, 38, 29, 1)], -.8)
    for f in FR: t = f / 30; hang(G, f, (.12 * sin(t), 0, 14.6 - 6.2 * (1 - exp(-.75 * t)) * 1.06), 0, .06); hang(G2, f, (-2.7, 5.5, 14.2 - 1.05 * t), 2, .08); act(M, f, (0, 0, .13), -pi / 2, 0, wave=go(t, 2.6, 3.0), up=1 - go(t, 1.6, 2.2), nod=.25 * (1 - go(t, 1.8, 2.4)), blinks=(66, 100)); act(Q, f, (0, 0, .13), -1.3, 0, up=.9, k=.4, blinks=(40,))
if name == 'homes': # new homes at the lake; the beavers bring the water
    light('day', (0, 1), 140); valley(side=6.6); meadow(1.4, True, (0, 13.5, 6.4, 4.4)); lake(0, 13.5, 6.4, 4.4); T1 = 9.55; h = K.house(-3.4, 7.6, .32); h.scale = (.72,) * 3; X0, Y0 = 3.0, 6.6; [box((X0 + a, Y0 + b, 1.2), (.11, .11, 2.4), boxW) for a in (-1.6, -.8, 0, .8, 1.6) for b in (-1, 1)]; [box((X0, Y0 + b, z), (3.4, .1, .12), planks[1]) for b in (-1, 1) for z in (.1, 1.25, 2.4)]; [box((X0 + a, Y0 + s * .5, 2.95), (.1, 1.5, .12), planks[2], .01, (-s * .82, 0, 0)) for a in (-1.6, -.8, 0, .8, 1.6) for s in (-1, 1)]; [box((X0 + 1.0, Y0 - 1.6, .06 + .1 * k), (1.7, .25, .08), planks[k % 4]) for k in range(4)]
    L_ = [beaver('red', .95, 2, .8), beaver('sand', .56, 3, .6), beaver('dark', .8, 5, .6)]; w = obj('flood', D.flat('fl', [[(-24, -9, 0), (24, -9, 0), (24, 9.4, 0), (-24, 9.4, 0)]], lakeM).data, None); gnawed(1.7, -.4, .15, .5); gnawed(-1.75, -.9, .12, .42); mushrooms(1.45, -2.2); lv = lambda t: lerp(-.35, .34, go(t, 9.2, 10.7)); lg = K.empty('float'); gnawed_log(0, 0, 1.7, 0, .15); g = [o for o in S.objects if o.name.startswith('glog')][-1]; g.parent = lg; g.location = (0, 0, 0)
    path([(4.2, (.5, -6.3, 1.9), (0, 3, 1.75), 36, 7), (7.4, (0, -5.8, 1.45), (0, 1, 1.45), 38, 5.6), (8.9, (0, -5.5, 1.25), (0, 0, 1.3), 39, 4.6), (11.1, (0, -5.3, 1.35), (0, 0, 1.25), 39, 4.4)])
    for n_, x, k in (('otto', -1.14, 0), ('nina', 1.14, 1)): person(n_, lambda o, f, x=x, k=k: idle(o, f, (x, .15), k, .1 * hump(f / 30, 9.5, 9.9), squash(f / 30, T1)), lambda f, t, n_=n_, k=k: f'{n_}U_{two(f, k, 4)}' if t > 9.9 else f'{n_}O_{lid(f, 262 + 8 * k)}' if t > 8.0 else f'{n_}W_{two(f, k, 7)}' if t > 5.3 and k or t > 6.4 else f'{n_}_{lid(f, 150 + 9 * k)}')
    for f in FR:
        t = f / 30; key(w, 'location', (0, 0, lv(t)), f); i = go(t, 7.5, 8.5); r = go(t, 9.3, 10.5); z = max(0, lv(t) - .02); key(lg, 'location', (lerp(-3.4, 1.25, r), -1.2, max(.13, lv(t) + .02 + .03 * sin(t * 5))), f); key(lg, 'rotation_euler', (0, .05 * sin(t * 4), .12), f)
        act(L_[0], f, (lerp(-3, -.12, i), -1.95, .01 + z * .8 + .03 * sin(t * 6) * (z > 0)), lerp(-.3, -1.35, go(t, 8.2, 8.8)), 2.6 * (t < 8.4), chew=.8 * (8.8 < t < 9.4), up=go(t, 9.9, 10.2), slap=(t > 9.5) * .6, blinks=(270, 310)); act(L_[1], f, (lerp(-3.6, 1.05, r), -1.2, max(.13, lv(t) + .08)), -1.1, 0, wave=1, k=.3, blinks=(300,)); act(L_[2], f, (lerp(4, 1.95, i), 1.6, .01 + z), -2.2, 2.4 * (t < 8.5), chew=1, k=.6)
if name == 'map': # the plan: from the lake to the wild
    light('day', (0, 1), 150); papermap(); c = cabin(-.75, -1.72, .2, .085); c.location.z = .02; c = K.house(-.1, -1.72, -.2); c.scale = (.055,) * 3; c.location.z = .02; M = beaver('geronimo', .5, old=True); M['tail'].scale = (1,) * 3; Q = [(lerp(-.2, .1, k / 15) + .22 * sin(k * .55), lerp(-.75, 1.0, k / 15)) for k in range(16)]
    for k, (x, y) in enumerate(Q): o = box((x, y, .035), (.045, .115, .012), capR, .004, (0, 0, .3 * cos(k * .55) * -1)); grow(o, lambda t, k=k: pop(t, 12.05 + .085 * k))
    [text(s_, (x, y, .03), z, ink, (0, 0, a), ext=.002) for s_, x, y, z, a in (('PAYETTE LAKE', .62, -1.02, .13, 0), ('IDAHO', .68, -1.62, .24, 0), ('THE WILD', -.1, 1.7, .28, 0))]
    path([(11.0, (0, -3.5, 2.3), (-.05, -.75, .2), 44, 3.3), (12.4, (0, -3.3, 2.9), (0, -.3, .2), 40, 4.2), (14.4, (0, -1.9, 3.5), (0, .95, .2), 38, 4.4)])
    for f in FR: t = f / 30; k = go(t, 12.2, 13.9) * 15; i = min(14, int(k)); a, b = Q[i], Q[i + 1]; u = k - i; hop = abs(sin(t * 9)) * .07 * (12.3 < t < 13.8); act(M, f, (lerp(a[0], b[0], u) + .1, lerp(a[1], b[1], u) - .15, .03 + hop), lerp(-1.5, -1.15, go(t, 12, 12.4)), 3 * (12.3 < t < 13.8), up=go(t, 13.8, 14.0), look=.2 * sin(t * 2), blinks=(350, 392))
if name == 'mule': # no roads, one unhappy mule
    light('day', (0, 1), 135); valley(side=3.6); K.stones(5200, lambda: (R.gauss(0, 2), U(-4.2, 6)), 34); meadow(1.9, True); ferns(40, lambda: (R.choice((-1, 1)) * U(2, 4.5), U(-2.5, 6))); M = mule(); M['root'].scale = (1.3,) * 3; T1 = 17.0; T2 = 18.35
    for k, (x, y, s) in enumerate(((-2.6, 2.6, .8), (2.7, 3.0, .95), (-3.2, 5.4, 1.2), (3.6, 6.4, 1.3))): o = lump(s, .4, K.rock, k + 3, 4, (1.2, 1, .95)); o.location = on(x, y, s * .3)
    Qs = [beaver('red', .74, 2, .8), beaver('dark', .7, 6, .5)]; bx = []
    for s, q in zip((-1, 1), Qs): H, top = dropbox(1, .74); H.parent = M['body']; H.location = (0, s * .56, .88); H.rotation_euler = (0, 0, 0 if s < 0 else pi); top.scale = (1, 1, .001); q['root'].parent = H; q['tail'].scale = (.001,) * 3; [tube([(x, .25, .3), (x, .55, .5)], .014, rope, H) for x in (-.25, .25)]
    path([(14.2, (.5, -6.6, 1.5), (0, 0, 1.45), 37, 6.2), (15.8, (.2, -5.9, 1.3), (.1, 0, 1.4), 38, 5.4), (17.4, (0, -5.6, 1.3), (.1, 0, 1.4), 38, 5.2), (19.8, (-.05, -4.6, 1.55), (0, 0, 1.5), 40, 4.1)], lambda t: kick(t, T1, .02))
    person('elmo', lambda o, f: (march if f / 30 < 15.9 else idle)(o, f, (lerp(2.9, 1.3, go(f / 30, 14.1, 15.9)), .35)), lambda f, t: f'elmoM_{step(f)}' if t < 15.9 else f'elmoO_{lid(f, 520)}' if t < 18.3 else f'elmoF_{lid(f, 560)}')
    for f in FR: t = f / 30; x = lerp(.4, -.42, go(t, 14.1, 15.9)); mule_act(M, f, (x, -.45), pi + .62, 1.3 * (1 - go(t, 15.4, 15.9)), buck=hump(t, 16.9, 17.4) + .8 * hump(t, 17.45, 17.9), shake=.25 * go(t, 16, 16.3) + .75 * hump(t, 16.6, 19.4), nod=-.15 * go(t, 16, 16.4)); [key(l, 'rotation_euler', (0, .02 + .75 * go(t, 16.0, 16.4), 0), f) for l in M['lids']]; [act(q, f, (0, 0, .12), -pi / 2, 0, up=.9 * hump(t, 16.9, 19.6), look=.4 * sin(t * 3 + k), chew=1, k=k * .4, blinks=(470, 540)) for k, q in enumerate(Qs)]
    gm = emit('stink', '#9ccf4a', .55)
    for k in range(7):
        o = tube([(0, 0, 0), (.05, 0, .1), (-.05, 0, .2), (.05, 0, .3), (0, 0, .42)], .016, gm, taper=[.3, 1, 1.2, 1, .2]); x0, y0 = U(-.75, .75), U(-1.1, -.7)
        for f in FR: g = f / 30 - T2 - .13 * k; g = g % 1.1 if g > 0 else -1; key(o, 'location', (x0 + .05 * sin(g * 8 + k), y0 - .2, 1.75 + .7 * g), f); key(o, 'scale', (max(.001, hump(g, 0, 1.1)),) * 3, f)
if name == 'idea': # Elmo thinks, a plane goes over: what if they fly?
    wild(); T1 = 21.5; M = beaver('geronimo', 1., old=True); P, pr = plane(); mats_ = K.mat('bglass', '#fff2b0', .1, 0, coat=1); b = mats_.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = srgb('#ffd54a'); b.inputs['Emission Strength'].default_value = 1.7; G = K.empty('bulb'); lathe([(.001, .3), (.1, .27), (.155, .16), (.14, .05), (.08, -.05), (.07, -.09)], (0, 0, 0), mats_, parent=G); [lathe([(.07, z), (.078, z - .014), (.07, z - .028)], (0, 0, 0), steel, parent=G) for z in (-.09, -.12, -.15)]; lathe([(.06, -.178), (.02, -.21)], (0, 0, 0), dark, parent=G); [tube([(cos(a) * .22, 0, .13 + sin(a) * .22), (cos(a) * .31, 0, .13 + sin(a) * .31)], .013, mats_, G) for a in [pi * k / 6 for k in range(-1, 8)]]
    path([(19.7, (0, -5.9, 1.3), (0, 0, 1.35), 40, 5.2), (21.4, (0, -4.9, 1.45), (-.1, 0, 1.6), 40, 4.6), (22.3, (0, -4.9, 1.3), (-.1, 0, 1.75), 39, 4.6), (23.5, (0, -5.3, .95), (.1, 0, 2.35), 36, 4.9)])
    person('elmo', lambda o, f: idle(o, f, (-.55, -.4), 0, .16 * hump(f / 30, T1, T1 + .3), squash(f / 30, T1)), lambda f, t: f'elmoU_{two(f, 0, 5)}' if t > 22.5 else f'elmoO_0' if t > T1 else f'elmo_{lid(f, 610, 630)}' if t > 20.4 else f'elmoW_{two(f, 0, 6)}')
    for f in FR: t = f / 30; k = pop(t, T1) * (1 - go(t, 22.6, 22.8)); key(G, 'scale', (max(.001, 1.15 * k),) * 3, f); key(G, 'location', (-.55, -.5, 2.42 + .03 * sin(t * 5)), f); act(M, f, (.72, -1.5), -1.35 , 0, look=.35 * sin(t * 1.4), up=go(t, 22.9, 23.1), nod=-.5 * go(t, 22.2, 22.6), blinks=(612, 655)); u = t - 21.9; key(P, 'location', (15 - 11.5 * u, 24 - 2 * u, 13.8 + .3 * u), f); key(P, 'rotation_euler', (.36, -.05, pi + .12), f); [key(q, 'rotation_euler', (f * 2.1 + i, 0, 0), f) for i, q in enumerate(pr)]
if name == 'surplus': # after the war: a yard full of parachutes
    wild(hut=False, pond=None, props=False); tent(-3.4, 6.4, .3); tent(3.6, 7.0, -.3); it = [(x, y, z) for z, n, m in ((0, 5, 2), (1, 4, 2), (2, 3, 1), (3, 2, 1)) for x in range(n) for y in range(m)]; T1 = 25.0
    for sd in (-1, 1): [chutepack(((sd * 1.75) + (x - (4 - z) / 2) * .66, .9 + .5 * y, .27 * z), U(-.08, .08)) for x, y, z in it]
    for x in (-1.2, 1.15): H, top = dropbox(1, .95, False); H.location = on(x, -1.7); H.rotation_euler[2] = -.12 * x; [chutepack((x + .1 * k, -1.7, .12 + .13 * k), .3 * k, .7) for k in range(2)]
    G = K.empty('sign'); G.location = (0, 2.6, 0); [box((s * 1.1, .05, 1.7), (.12, .12, 3.4), boxW, .02, None, G) for s in (-1, 1)]; [box((0, 0, 2.75 + .24 * k), (2.7, .06, .225), planks[k], .012, None, G) for k in range(3)]; text('ARMY SURPLUS', (0, -.045, 3.12), .27, ink, parent=G, ext=.004); text('PARACHUTES', (0, -.045, 2.82), .27, labelR, parent=G, ext=.004)
    path([(23.4, (.2, -6.3, 1.8), (0, 1, 2.0), 37, 5.8), (25.0, (0, -5.9, 1.35), (0, 0, 1.85), 38, 5.3), (26.7, (0, -5.5, 1.2), (0, 0, 2.0), 38, 5.0)], lambda t: kick(t, T1, .02)); person('elmo', lambda o, f: idle(o, f, (0, -.6), 0, .2 * hump(f / 30, T1, T1 + .35), squash(f / 30, T1)), lambda f, t: f'elmoU_{two(f, 0, 4)}' if t > T1 else f'elmo_{lid(f, 722)}'); a = parachute(1.5, 2.6, False); Cs = [a] + [cl(a) for _ in range(4)] # copy before moving: later copies would share the movement
    for k, (x, y, z, s) in enumerate(((-1.2, -1.7, 2.1, .52), (1.15, -1.7, 2.3, .52), (-2.1, 2., 3.6, .8), (2.1, 2.3, 3.9, .8), (.2, 5, 5.4, .9))):
        c = Cs[k]
        for f in FR: t = f / 30; g = t - T1 - .12 * k; u = 1 - exp(-3.2 * max(0, g)); hang(c, f, (x * (1 + .1 * u), y, .5 + (z - .5 + .15 * max(0, g)) * u - 1.4 * s), k, .1); key(c, 'scale', (max(.001, s * pop(t, T1 + .12 * k)),) * 3, f)
    burst(T1, (-1.2, -1.9, .5), 5, .7); burst(T1 + .12, (1.15, -1.9, .5), 5, .7)
if name == 'willow': # the willow box: a snack, inside the plane
    light('day', (0, 1), 158); valley(); [setattr(o, 'location', o.location + Vector((0, 0, -13))) for o in list(S.objects) if not o.parent and o.type != 'CAMERA' and o.type != 'LIGHT']; inside(); [lampglow(x, -2.6, 3.2, 95, (1, .93, .8), .5) for x in (-1.6, 1.6)]; H, plug = willowbox(1.05); M = beaver('geronimo', .82, old=True); H.location = (-.55, -.35, 0); T1 = 31.0; T2 = 32.95; P2, _ = dropbox(0, .8, False); P2.location = (-2.6, .6, 0); [chutepack((1.9 + .1 * k, .9, .27 * k), .1 * k, .9) for k in range(3)]; ey = beaver('dark', .7, 6, .5)
    path([(26.5, (.3, -5.4, 1.6), (-.1, 0, 1.35), 38, 5.0), (28.6, (-.2, -4.3, 1.2), (-.25, 0, 1.05), 40, 3.9), (31.0, (-.4, -3.5, .95), (-.45, 0, .75), 42, 3.0), (32.2, (-.35, -3.9, 1.05), (-.3, 0, .85), 40, 3.2), (33.0, (0, -5.0, 1.45), (0, 0, 1.4), 37, 4.6), (34.2, (0, -5.1, 1.4), (0, 0, 1.4), 37, 4.4)], lambda t: kick(t, T1, .02) + .004 * sin(t * 37))
    person('elmo', lambda o, f: idle(o, f, (.8, .75, 0), 0, .15 * hump(f / 30, T2, T2 + .3), squash(f / 30, T2)), lambda f, t: f'elmoU_{two(f, 0, 3)}' if t > 33.6 else f'elmoO_{lid(f, 985)}' if t > 32.3 else f'elmoF_{lid(f, 930)}' if t > 30 else f'elmoW_{two(f, 0, 7)}' if t < 28.6 else f'elmo_{lid(f, 870)}')
    for f in FR:
        t = f / 30; g = max(0, t - T1); q = go(t, T1, T1 + .3); key(plug, 'location', (0, -.42 * q, .4 * q), f); key(plug, 'rotation_euler', (1.5 * q, 0, 0), f); sh = .02 * sin(t * 40) * (29.8 < t < 31); key(H, 'rotation_euler', (0, sh, sh), f); o_ = go(t, 32.5, 33.2); r_ = go(t, 33.2, 34.1)
        act(M, f, (lerp(-.57, -.45, o_) + 0 * r_, lerp(-.38, -1.55, o_), 0), -pi / 2 + .25 * sin(t * 2), 3 * (32.4 < t < 33.2), chew=(29.8 < t < 32.3) + .8 * (t > 33.3), up=.55 * go(t, 33.2, 33.4), nod=.12 * (t < 32), size=lerp(.62, .92, o_), blinks=(925, 948, 1004)); act(ey, f, (-2.5, .35, .02), -1.2, 0, look=.3 * sin(t * 2), k=.6)
    flecks(T1, (-.57, -1.0, .45), 46, bite, .1, 1.5); [flecks(t0, (-.57, -.9, .42), 9, bite, .06, .8, .6) for t0 in (30.0, 30.35, 30.7)]; tw = tube([(-.16, 0, 0), (0, 0, .02), (.17, 0, -.01)], .017, bite); [key(tw, 'location', (-.45 + .03 * sin(f / 30 * 30), -1.98, .74), f) or key(tw, 'scale', (1 if f / 30 > 33.25 else 0,) * 3, f) for f in FR]
if name == 'pops': # the wooden box: falls, lands, pops open
    wild(); T1 = 36.0; H, top = dropbox(0, 1.02); C = parachute(1.5, 2.6, False); C.scale = (.86,) * 3; X, Y = .42, -1.5; z = lambda t: max(0, 5.2 * (1 - clamp((t - 34.0) / (T1 - 34.0)))) ; sack = lump(.2, .1, mat('sackB', '#c9b184', .95, 0, '#a48c5e', 9, .6, bump=.7, bscale=120), 3, 3, (1.3, .85, .7)); sack.parent = H; sack.location = (0, 0, .18)
    path([(34.1, (.1, -6.4, 1.6), (.2, 0, 3.4), 36, 5.2), (35.9, (.1, -5.8, 1.3), (.1, 0, 1.45), 38, 4.6), (37.7, (.15, -5.0, 1.25), (.05, 0, 1.2), 39, 3.8)], lambda t: kick(t, T1, .05)); person('elmo', lambda o, f: idle(o, f, (-.95, -.2), 0, .1 * hump(f / 30, T1, T1 + .25), squash(f / 30, T1)), lambda f, t: f'elmoU_{two(f, 0, 4)}' if t > 36.5 else f'elmoO_{lid(f, 1050)}')
    for f in FR: t = f / 30; q = go(t, T1 + .05, T1 + 1.1); key(H, 'location', (X, Y, z(t) + .01), f); key(H, 'rotation_euler', (0, .1 * sin(t * 3) * (t < T1), .12), f); key(top, 'rotation_euler', (-2.35 * pop(t, T1 + .02), 0, 0), f); hang(C, f, (X + .7 * q, Y + 2.6 * q, z(t) - .9 * q), 0, .05 * (1 - q)); key(C, 'scale', (.86 * (1 + .15 * q), .86 * (1 + .15 * q), .86 * (1 - .62 * q)), f)
    burst(T1, (X, Y, .1), 11, 1.1); flecks(T1 + .03, (X, Y, .3), 60, straw, .13, 1.7, 1.5, .007)
if name == 'name': # meet Geronimo
    wild(); T1 = 39.05; T2 = 40.45; M = beaver('geronimo', 1.2, old=True); Q = [beaver('red', .78, 4, .5), beaver('sand', .74, 5, .5)]; G = K.empty('sign'); G.location = on(0, -.35); [box((s * .95, .06, 1.35), (.11, .1, 2.7), boxW, .02, None, G) for s in (-1, 1)]; [box((0, 0, 2.28 + .23 * k), (2.3, .06, .215), planks[k + 1], .012, None, G) for k in range(2)]; text('GERONIMO', (0, -.05, 2.4), .36, goldP, parent=G, ext=.03)
    path([(37.6, (0, -6.1, 1.25), (0, 0, 1.3), 39, 5), (39.0, (0, -5.6, 1.2), (0, 0, 1.25), 40, 4.2), (40.2, (0, -4.7, 1.2), (0, 0, 1.4), 40, 3.2), (41.5, (0, -4.9, 1.15), (0, 0, 1.6), 38, 3.2)], lambda t: kick(t, T2, .025)); burst(T2, (0, -.6, .3), 8, .9)
    person('elmo', lambda o, f: idle(o, f, (lerp(-.75, -1.42, go(f / 30, 39.4, 39.9)), lerp(-.3, -.6, go(f / 30, 39.4, 39.9))), 0, 0, squash(f / 30, T1, .1)), lambda f, t: f'elmoU_{two(f, 0, 4)}' if t > T2 else f'elmoW_{two(f, 0, 5)}' if t > 38.4 else f'elmo_{lid(f, 1140)}')
    for f in FR: t = f / 30; key(G, 'location', (0, -.35, lerp(-3, 0, pop(t, T2 - .1))), f); act(M, f, (lerp(.45, .1, go(t, 39.4, 40.0)), -1.6), -1.4 - .15 * go(t, 39.5, 40), 2.5 * (39.4 < t < 40), wave=go(t, 40.6, 40.9), look=.3 * sin(t * 2) * (t < 39), blinks=(1158, 1186, 1190, 1222), squash=squash(t, T2, .1)); [act(q, f, (x, y), a, 0, up=go(t, T2, T2 + .2), k=k * .4, look=.3 * sin(t + k), blinks=(1150 + 20 * k,)) for k, (q, x, y, a) in enumerate(zip(Q, (1.75, 1.35), (.4, 1.7), (-2.0, -1.8)))]
if name == 'again': # again, and again, and again; then he simply walks back in
    wild(); L_ = (42.1, 42.85, 43.55); H, top = dropbox(0, 1.02); C = parachute(1.5, 2.6, False); C.scale = (.66,) * 3; M = beaver('geronimo', .86, old=True); X, Y = -.15, -1.45; Q = beaver('sand', .72, 5, .5); T3 = 46.45
    path([(41.4, (.1, -5.9, 1.4), (0, 0, 2.1), 38, 4.6), (43.8, (0, -5.5, 1.25), (0, 0, 1.55), 38, 4.1), (44.6, (.05, -5.3, 1.05), (.1, 0, 1.15), 39, 3.9), (47.1, (0, -4.6, 1.05), (0, 0, 1.0), 40, 3.2)], lambda t: sum(kick(t, q, .04) for q in L_)); [burst(q, (X, Y, .1), 7, .8) or flecks(q + .02, (X, Y, .4), 22, straw, .12, 1.4, .6, .007) for q in L_]
    [sign3d(str(k + 1), .85, goldP, q, (1.12, -1.7, 1.5), L_[k + 1] - .1 if k < 2 else 44.3) for k, q in enumerate(L_)]; person('elmo', lambda o, f: idle(o, f, (-1.22, .25), 0, 0, squash(f / 30, L_[int(f / 30 > L_[1]) + int(f / 30 > L_[2])], .1)), lambda f, t: f'elmoO_{lid(f, 1330)}' if 44.3 < t < 46.5 else f'elmoU_{two(f, 0, 4)}' if t > 46.5 else f'elmoW_{two(f, 0, 4)}')
    for f in FR:
        t = f / 30; n = next((q for q in L_ if t < q + .5), None); u = clamp((n - t) / .24) if n else 0; h = 4.6 * u; op = pop(t, n) if n else pop(t, L_[2]); cls = go(t, T3, T3 + .18); out_ = go(t, 44.0, 44.5); bk = go(t, 45.05, 46.05); gone = 1 if n else 1 - go(t, 43.9, 44.5)
        key(H, 'location', (X, Y, h + .01), f); key(H, 'rotation_euler', (0, 0, .06), f); key(top, 'rotation_euler', (-2.35 * op * (1 - cls), 0, 0), f); dr = 0 if u else go(t, n or 0, (n or 0) + .4); hang(C, f, (X + .75 * dr, Y + 1.5 * dr, h - .25 * (not u)), 0, .05); key(C, 'scale', (max(.001, .66 * gone),) * 3, f)
        if t < 43.95: act(M, f, (X, Y, h + .13 + .42 * hump(t, n, n + .45) if n else .13), -pi / 2, 0, up=1, size=max(.001, .8 * clamp(op * 1.4)) if not u else .001, nod=-.1)
        else: p = lerp(X, 1.0, out_ - bk); hp = .45 * (hump(t, 44.0, 44.4) + hump(t, 45.75, 46.15)); act(M, f, (p, Y - .28 * sin(pi * clamp(abs(p - X) / 1.15)), .13 * (abs(p - X) < .55) + .01 + hp), lerp(-pi / 2, -pi + .45, hump(t, 45.0, 46.0)), 3 * (45.05 < t < 45.8), size=.8 * (1 - .28 * cls), nod=.16 * hump(t, 44.4, 45.1), blinks=(1337, 1346, 1352), squash=.5 * cls)
        key(M['tail'], 'scale', (max(.001, clamp((abs(M['root'].location.x - X) - .5) * 4)),) * 3, f); act(Q, f, (1.75, .7), -2.1, 0, look=.2 * sin(t * 3), up=sum(hump(t, q, q + .5) for q in L_), blinks=(1300, 1370))
if name == 'real': # seventy-six beavers
    wild(kind='day', az=150); M = beaver('geronimo', .8, old=True); G = basket(M); Q = beaver('red', .78, 3, .6); G2 = basket(Q); fly((9, 40, 33), (-3.4, 0, 0), pi + .25, .3)
    path([(47.0, (0, -6.2, 1.5), (0, 0, 4.2), 33, 9), (49.4, (0, -6.2, 1.6), (0, 0, 3.9), 33, 8), (51.9, (0, -6.0, 1.5), (0, 0, 2.7), 35, 6)])
    P = [((((k * .618) % 1) * 2 - 1) * .34 * (y + 6), y, 1.2 + (.12 + .72 * ((k * .755) % 1)) * (y + 6), U(.85, 1.1)) for k in range(44) for y in [7 + 36 * (k / 44) ** 1.1]]; flock(P, -.62); sign3d('76', 1.25, goldP, 48.35, (0, -1.2, .75), 50.3)
    for f in FR: t = f / 30; hang(G, f, (-.95 + .1 * sin(t), .3, 7.4 - 1.35 * (t - 47)), 0, .06); hang(G2, f, (1.25, 1.6, 9.6 - 1.45 * (t - 47)), 1, .07); act(M, f, (0, 0, .13), -1.45, 0, wave=1, blinks=(1450, 1500, 1530)); act(Q, f, (0, 0, .13), -1.7, 0, up=1, k=.4, blinks=(1470, 1520))
if name == 'count': # seventy-five made it
    wild(); T1 = 52.0; Ms = [beaver('geronimo', .95, old=True)] + [beaver(l, .8, k + 3, .5) for k, l in enumerate(('red', 'sand', 'dark'))]; Ms += [clone(Ms[1 + k % 3]) for k in range(9)]; P = [(0, -1.7, .95), (-1.15, -1.0, .82), (1.15, -1.05, .82), (.62, .2, .8), (-.6, .15, .78), (-1.75, .6, .8), (1.8, .5, .78), (0, 1.5, .8), (-1.2, 2.1, .8), (1.25, 2.0, .8), (-2.4, 2.8, .8), (2.4, 2.9, .8), (.2, 3.4, .8)]
    path([(51.8, (0, -5.9, 1.5), (0, 0, 1.65), 38, 4.6), (53.7, (0, -5.4, 1.4), (0, 0, 1.65), 38, 4.1)], lambda t: kick(t, T1 + .1, .02)); sign3d('75', 1.35, goldP, T1, (0, .9, 2.65)); confetti(T1, 170)
    for f in FR: t = f / 30; [act(m, f, (x, y, .01 + .22 * abs(sin(t * 7.5 + k * 1.3)) * (t > T1)), -pi / 2 + .25 * sin(k * 2.1), 0, up=go(t, T1, T1 + .15), k=k * .23, size=s, blinks=(1560 + 5 * (k % 7),)) for k, (m, (x, y, s)) in enumerate(zip(Ms, P))]
if name == 'reward': # a home and three lady beavers
    wild(pond=(-1.4, 9.5, 5.4, 3.6), hut=False, props=True); lodge(1.35, 3.0, 1.55, 1.75); M = beaver('geronimo', 1.0, old=True); La = [beaver(l, .86, k + 3, .75) for k, l in enumerate(('red', 'sand', 'dark'))]; [bow(q, c) for q, c in zip(La, ('#e8487a', '#4f8fd8', '#f0b429'))]; T = (55.95, 56.25, 56.6); hm = mat('heart', '#e8364f', .3, 0, coat=.8); sg = K.empty('hs'); sg.location = on(-1.55, .9, .5); box((0, .05, .3), (.09, .08, 1.6), boxW, .02, None, sg); [box((0, 0, .9 + .2 * k), (1.25, .05, .185), planks[k], .01, None, sg) for k in range(2)]; text('HOME', (0, -.035, 1.09), .24, ink, parent=sg, ext=.004); text('SWEET HOME', (0, -.035, .89), .14, labelR, parent=sg, ext=.004)
    path([(53.5, (0, -5.9, 1.2), (0, 0, 1.25), 39, 4.7), (55.3, (.15, -5.4, 1.2), (.1, 0, 1.3), 39, 4.0), (56.2, (0, -5.3, 1.15), (0, 0, 1.2), 38, 3.9), (57.7, (0, -4.9, 1.1), (0, 0, 1.15), 38, 3.4)]); P = ((-1.0, -1.35, -1.0), (1.22, -1.75, -2.15), (.74, -.6, -1.9)); S0 = ((-3.4, -1.2), (3.4, -1.3), (1.35, 1.2))
    for k in range(9):
        o = heart((0, 0, 0), .001, hm); x0 = U(-1.1, 1.1); t0 = 56.7 + .1 * k
        for f in FR: g = f / 30 - t0; key(o, 'location', (x0 + .08 * sin(g * 5 + k), U(-1.2, -1.2), 1.35 + .85 * max(0, g)), f); key(o, 'scale', (max(.001, .13 * pop(g, 0) * (1 - go(g, .9, 1.3))),) * 3, f); key(o, 'rotation_euler', (0, .25 * sin(g * 4 + k), 0), f)
    for f in FR: t = f / 30; act(M, f, (-.02, -1.85), -pi / 2 + .3 * sin(t * 1.8) * (t < 55), 0, up=hump(t, 54.4, 55.3) + go(t, 57.0, 57.2) * .0, look=-.45 * go(t, 55.9, 56.1) + .9 * go(t, 56.2, 56.45) - .45 * go(t, 56.8, 57.0), nod=.1 * go(t, 57, 57.3), slap=.9 * (t > 56.8), blinks=(1640, 1702, 1708, 1714)); [act(q, f, (lerp(s0[0], p[0], u), lerp(s0[1], p[1], u)), p[2], 3 * (0 < u < 1), wave=go(t, t0 + .3, t0 + .6) * (k != 1), k=k * .3, blinks=(1695 + 6 * k, 1716)) for k, (q, p, s0, t0) in enumerate(zip(La, P, S0, T)) for u in [go(t, t0 - .5, t0 + .25)]]
if name == 'dams': # one year later
    light('day', (0, 1), 140); valley(side=6.4); meadow(1.9, True, (0, 8.2, 8, 8.6)); lake(0, 8.4, 8.2, 8.2); dam(-.9, -3.4, 3.4, .72); lodge(-1.55, 4.6, 1.5, 1.6); lodge(2.6, 8.5, 1.4, 1.4); w = obj('pondf', D.flat('pf', [[(-3.4, -.85, 0), (3.4, -.85, 0), (6, 6, 0), (-6, 6, 0)]], lakeM).data, None); w.location.z = .42; fall = mat('fallw', '#d9f1f7', .15, 0, '#9fd3e3', 14, .7, bump=.8, bscale=30, stretch=(6, 6, .5), coat=1); b = D.flat('fw', [[(.35, -1.22, .52), (.95, -1.22, .5), (1.02, -1.5, .02), (.3, -1.5, .02)], [(.35, -1.22, .52), (.95, -1.22, .5), (.95, -.7, .5), (.35, -.7, .52)]], fall); s_ = D.flat('stream', [[(.62 + .22 * sin(y * 1.7) + d * (.42 + .07 * sin(y * 3.1 + d)), y, .025) for d, Y in ((-1, range(24)), (1, range(23, -1, -1))) for y in [-1.42 - .2 * j for j in Y]]], lakeM); [K.stones(900, lambda: next((.62 + .22 * sin(y * 1.7) + R.choice((-1, 1)) * U(.46, .8), y) for y in [U(-4.6, -1.45)]), 20)]
    Ms = [beaver('red', .8, 3, .8), beaver('geronimo', .85, old=True), beaver('sand', .68, 5, .6)]; Ms += [clone(Ms[0]), clone(Ms[2])]; lg = K.empty('carry'); gnawed_log(0, 0, 1.0, 0, .07); g = [o for o in S.objects if o.name.startswith('glog')][-1]; g.parent = lg; g.location = (0, 0, 0); gnawed(-1.9, -2.2, .13, .48); ferns(30, lambda: (R.choice((-1, 1)) * U(1.9, 3.6), U(-3, -1.3))); mushrooms(-1.35, -2.9); D.birds(5, (4, 60, 24), 3, (4, .6, .2), A)
    path([(57.5, (-.2, -6.6, 2.5), (0, 1.0, 1.15), 37, 6.2), (60.8, (.1, -5.7, 1.9), (0, 0, 1.0), 38, 5.0)])
    for f in FR: t = f / 30; x = lerp(-2.2, -.35, go(t, 57.4, 59.6)); act(Ms[0], f, (x, -1.75), lerp(-.35, -1.3, go(t, 59.5, 59.9)), 2.6 * (t < 59.5), up=.62, k=.1, blinks=(1770, 1805)); key(lg, 'location', (x + .3 * cos(M_ := lerp(-.35, -1.3, go(t, 59.5, 59.9))), -1.75 + .3 * sin(M_), .55 + .02 * sin(t * 8)), f); key(lg, 'rotation_euler', (0, .1 * sin(t * 4), M_ + pi / 2 - .25), f); act(Ms[1], f, (1.55, -.95, .72), -1.7, 0, wave=go(t, 59.4, 59.7), look=.25 * sin(t * 2), slap=.4, blinks=(1750, 1800)); act(Ms[2], f, (-1.55, 4.2, 1.5), -1.5, 0, up=go(t, 60.0, 60.2), k=.5); act(Ms[3], f, (lerp(3.6, 1.0, go(t, 57.3, 61)), 3.2, .22), pi, 0, k=.7, size=.75); act(Ms[4], f, (-1.2, -.85, .68), -1.2, 0, chew=1, up=.3, k=.2)
if name == 'end': # still there today, at sunset; and one last flight
    wild('golden', 128, pond=(-.6, 9.5, 6.6, 5.2), hut=False); lodge(-1.9, 8.2, 1.7, 1.7); Ms = [beaver('red', .95, 3, .85), beaver('sand', .85, 5, .75)]; bow(Ms[1]); Ks = [clone(Ms[0]), clone(Ms[0]), beaver('dark', .45, 7, .45)]; Ks += [clone(Ks[2])]; M = beaver('geronimo', .82, old=True); G = basket(M); T1 = 64.3
    path([(60.7, (.3, -6.4, 1.2), (0, 0, 1.25), 39, 5.2), (63.2, (0, -5.6, 1.1), (0, 0, 1.2), 39, 4.4), (64.2, (0, -5.7, 1.15), (0, 0, 1.75), 37, 4.4), (65.6, (0, -5.5, 1.2), (0, 0, 1.9), 37, 4.2)]); flock([(-5, 24, 19, 1), (5.5, 28, 23, 1), (1, 34, 27, 1), (8, 36, 18, 1)], -.6)
    P = ((-1.0, -1.05, .95, -1.35), (1.0, -1.1, .87, -1.8), (-.42, -1.65, .48, -1.4), (.36, -1.75, .44, -1.75), (-1.55, -1.75, .42, -1.1), (1.6, -1.8, .45, -2.1))
    for f in FR: t = f / 30; [act(q, f, (x, y, .01 + .12 * abs(sin(t * 7 + k)) * (t > T1) * (k > 1)), a, 0, wave=go(t, 62.6 + .1 * k, 62.9 + .1 * k) * (k < 2), up=go(t, T1, T1 + .2) * (k > 1), look=.3 * sin(t * 1.5 + k * 2), nod=-.35 * go(t, 63.7, 64.1) * (k < 2), size=s, k=k * .21, blinks=(1840 + 9 * k, 1885 + 7 * k, 1930)) for k, (q, (x, y, s, a)) in enumerate(zip(Ms + Ks, P))]; hang(G, f, (.1 * sin(t), -.15, 1.75 + 6 * exp(-1.9 * max(0, t - 63.3)) ), 0, .05); act(M, f, (0, 0, .13), -pi / 2, 0, wave=1, blinks=(1915, 1945))

next(n for n in S.world.node_tree.nodes if n.type == 'MAPPING').inputs['Location'].default_value = (U(0, 9), U(0, 9), U(0, 3)) # other clouds in every scene
[setattr(o_, 'visible_shadow', False) for o_ in S.objects if o_.name.startswith('canopy')]
straighten(); engine(W, SPP); fr_ = sys.argv[5] if len(sys.argv) > 5 else None
frames = [int(x) for x in fr_.split(',') if x] if fr_ and ',' in fr_ else range(int(fr_), int(sys.argv[6]), int(sys.argv[7])) if fr_ and len(sys.argv) > 6 else [int(fr_)] if fr_ else range(A, B)
for f in frames:
    p = f'{out}/{f:04d}.png'
    if os.path.exists(p): continue
    t1 = time.time(); S.frame_set(f); faces(f); q_ = f'{out}/.{f:04d}.png'; S.render.filepath = q_; bpy.ops.render.render(write_still=True); os.replace(q_, p); print('FRAME', name, f, round(time.time() - t1, 1), flush=True)

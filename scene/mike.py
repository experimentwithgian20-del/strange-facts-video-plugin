# Every shot of the Mike film: 3D animals, flat cartoon people. Frames are global (30 fps, voice-timed).
# usage: python mike.py <shot> <outdir> <width> <samples> [first last step | f,f,f]   existing frames are skipped
import sys, os, time, random, math
from math import sin, cos, pi, radians, exp
import kit as K
from kit import *
SHOTS = {'open': (0, 84), 'dinner': (84, 288), 'axe': (288, 396), 'morning': (396, 452), 'feed': (452, 604), 'how': (604, 657), 'lab': (657, 860), 'stem': (860, 978), 'tour': (978, 1169), 'grow': (1169, 1285), 'night': (1285, 1509), 'forgot': (1509, 1563), 'festival': (1563, 1748), 'record': (1748, 1813), 'end': (1813, 1950)}
name, out, W, SPP = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); A, B = SHOTS[name]
S.frame_start, S.frame_end = A, B; R = random.Random(sum(map(ord, name))); K.R = R; FR = range(A - 1, B + 2); U = R.uniform
import dress as D
from mike_sets import *
import chicken as CH
from chicken import chicken, act, metal, Plume, feather
lid = lambda f, *b: next(((1, 2, 2, 1)[f - x] for x in b if 0 <= f - x < 4), 0)
kick = lambda t, t0, amp=.03: amp * exp(-7 * (t - t0)) * (1 if int(t * 30) % 2 else -1) if t >= t0 else 0
pop = lambda t, t0: 1 - exp(-7 * (t - t0)) * cos(13 * (t - t0)) if t > t0 else 0
squash = lambda t, t0, a=.16: a * exp(-7 * (t - t0)) * cos(20 * (t - t0)) if t > t0 else 0
go = lambda t, a, b: ease((t - a) / (b - a)) # 0 before a, 1 after b
hump = lambda t, a, b: sin(pi * clamp((t - a) / (b - a))) ** 2
def path(keys, extra=None):
    """camera keys [(time, pos, target, mm, focus)], smooth glide between them"""
    for f in FR:
        t = f / 30; i = max(0, min(len(keys) - 2, sum(t >= k[0] for k in keys) - 1)); a, b = keys[i], keys[i + 1]; k = ease((t - a[0]) / (b[0] - a[0])); K.lens(f, L3(a[1], b[1], k), L3(a[2], b[2], k) + Vector((0, 0, extra(t) if extra else 0)), lerp(a[3], b[3], k) * ZOOM, lerp(a[4], b[4], k))
    cd.dof.aperture_fstop = 8
ZOOM = {'tour': 1.13, 'night': 1.12, 'forgot': 1.12, 'festival': 1.1}.get(name, 1)
CAM = Vector((0, -7)) # the cards look here
def pose(o, f, p, dz=0, tilt=0, sq=0): key(o, 'location', (p[0], p[1], (p[2] if len(p) > 2 else height(p[0], p[1])) + dz), f); key(o, 'rotation_euler', (0, tilt, face(p, CAM)), f); key(o, 'scale', (1 + sq, 1, 1 - sq), f)
def idle(o, f, p, k=0, dz=0, sq=0): t = f / 30; pose(o, f, p, dz, .018 * sin(t * 2.1 + k * 1.9), sq - .008 * sin(t * 3.2 + k * 2))
def march(o, f, p, k=0, v=1.6): t = f / 30; pose(o, f, p, .06 * abs(sin((t * v + k) * 2 * pi)), .04 * sin((t * v + k) * 2 * pi))
step = lambda f, k=0, v=1.6: int((f / 30 * v + k) * 8) % 8
two = lambda f, k=0, n=5: (f // n + k) % 2
burst = lambda t, p, n=6, s=1.: [puff(t + .015 * k, (p[0] + .2 * cos(k * 6.28 / n), p[1] - .1, p[2] if len(p) > 2 else .1), (1.6 * cos(k * 6.28 / n), .5 * sin(k * 6.28 / n), .3), s, .38, .7) for k in range(n)]
def fluff(t0, p, n=26, v=1.6, look='mike', life=2.6):
    """loose feathers thrown up and rocking down"""
    m = feather(look + '0', *CH.LOOKS[look][0], lace=.75)
    for i in range(n):
        P = Plume(); P.add((0, 0, 0), Vector((1, 0, 0)), Vector((0, 0, 1)), U(.1, .17), U(.05, .07), bend=.5, n=6); o = P.done('fluff', m); a, r, h, w = U(0, 6.3), U(.3, 1) * v, U(.7, 1.5) * v, U(3, 6)
        for f in FR: g = max(0, f / 30 - t0); q = 1 - exp(-2.2 * g); z = p[2] + h * q * .75 - .42 * g; key(o, 'location', (p[0] + r * cos(a) * q + .1 * sin(w * g), p[1] + .6 * r * sin(a) * q, max(.03, z)), f); key(o, 'rotation_euler', (.9 * sin(w * g + i), .7 * cos(w * g), a + g), f); key(o, 'scale', (1 if 0 < g < life else 0,) * 3, f)
def confetti(t0, n=140, z=4.):
    cs = [mat('cf%d' % i, c, .7) for i, c in enumerate(('#e0453a', '#f3c03c', '#3f8fc4', '#4fa86a', '#f4efe2', '#b05ac0'))]
    for i in range(n):
        x, y, v, w = U(-2.6, 2.6), U(-2.4, 2.2), U(.9, 1.5), U(3, 8); d = U(0, 1.6); o = D.flat('cf', [[(-.03, -.02, 0), (.03, -.02, 0), (.03, .02, 0), (-.03, .02, 0)]], cs[i % 6])
        for f in range(A - 1, B + 2, 3): g = f / 30 - t0; key(o, 'location', (x + .12 * sin(w * g), y, z + d * 1.6 - v * max(0, g)), f); key(o, 'rotation_euler', (w * g, w * g * .7, i), f)
def sign3d(s, size, m, t0, p, spin=0):
    o = text(s, p, size, m, ext=.05)
    for f in FR: k = pop(f / 30, t0); key(o, 'scale', (max(.001, k),) * 3, f); key(o, 'rotation_euler', (pi / 2, .12 * sin(f / 30 * 3 + p[0]), spin), f); key(o, 'location', (p[0], p[1], p[2] + .05 * sin(f / 30 * 2.4 + p[0] * 2)), f)
    return o
def farm(kind='day', az=125, front=True):
    country(); light(kind, (0, 1), az); near = lambda: (R.gauss(0, 2.4), R.gauss(-1.6, 1.8)); side = lambda a, b, c, d: (lambda: (R.choice((-1, 1)) * U(a, b), U(c, d)))
    stones(9000, near, 8); D.litter(500, near); barn(2.5, 9.5, -.12); coop(-3.3, 4.6, .32); railfence(6.4, -15, -4.9); railfence(6.4, 6.6, 15); [sunflower(-2.0 + .34 * k + U(-.1, .1), 6.9 + U(-.25, .25), U(1.7, 2.5), k) for k in range(8)]; K.windmill(-6.5, 17, .5)
    for x, y, z, r in ((3.0, 4.0, 0, .1), (4.1, 4.15, 0, -.08), (3.5, 4.1, .43, .05), (4.5, 3.4, 0, 1.2)): hay(x, y, z, r)
    trough(-1.0, 6.2, .1); milkcan(1.75, 3.4); milkcan(2.12, 3.6, .92); plants('green', 420, side(2.6, 9, -1, 9), .5, 1.2); plants('grass', 420, side(1.9, 9, -3, 12), .45, 1.2); plants('green', 160, lambda: (R.gauss(0, 2.2), R.gauss(-2.3, .8)), .15, .4); D.flowers(170, side(1.3, 5, -3.2, 5)); K.gum(on(-9, 14), 1.1, 3); K.gum(on(12, 17), 1.3, 5); D.birds(6, (-5, 60, 20), 3.2, (4, .6, .2), A)
    if front: fg = lambda: (R.choice((-1, 1)) * U(.85, 1.8), U(-3.7, -2.9)); plants('green', 40, fg, .5, 1.0); D.flowers(60, fg)
def hens(P):
    """background hens: scratch, look round, peck; P = (look, x, y, yaw, size)"""
    for i, (l, x, y, yaw, s) in enumerate(P):
        M = chicken(l, True, s, i + 3); [act(M, f, (x, y), yaw + .25 * sin(f / 30 * .9 + i * 2), .0, max(0, sin(f / 30 * 2.2 + i * 2.1)) ** 6 * .8, k=i * .37) for f in FR]
hand = lambda x, y, s=1: (x + s * .70, y - .06, 1.2) # raised hand of a waving card 3.0 m high
def dropper():
    H = K.empty('dropper'); lathe([(.002, 0), (.012, .03), (.016, .12), (.034, .15), (.034, .3), (.0338, .31)], (0, 0, 0), mat('labglass', '#d9ecf0', .08, 0, coat=1), parent=H, n=20); lathe([(.024, .02), (.028, .13)], (0, 0, .03), mat('milk', '#fffdf4', .4), parent=H, n=16).scale = (.9, .9, 1); lathe([(.036, .3), (.042, .32), (.05, .38), (.045, .45), (.01, .48)], (0, 0, 0), red, parent=H, n=20); return H
F1 = {} # card -> function(frame) that names its picture
def person(n, f_at, hgt=3.0, flip=False, look=None):
    """flat person: f_at(o, f) places it, look(f, t) names the picture"""
    o = cast(n + '_0', hgt=hgt, flip=flip); [f_at(o, f) for f in FR]; F1[o] = look or (lambda f, t: f'{n}_{lid(f, A + 20 + len(n) * 7, A + 95 + len(n) * 11)}'); return o
def faces(f): [show(o, g(f, f / 30)) for o, g in F1.items()]

if name == 'open': # a chicken struts in; then we see it: no head
    farm(); hens((('red', 1.9, 1.3, 3.7, .8), ('grey', -1.9, 2.0, -.4, .78))); M = chicken('mike'); T1 = 2.34
    path([(0, (.3, -5.6, .8), (-.1, 0, 1.0), 40, 3.6), (1.5, (.1, -5.3, .95), (0, 0, 1.05), 42, 3.3), (2.2, (.42, -4.0, 1.28), (.3, -1.9, 1.12), 44, 1.9), (3, (.42, -3.95, 1.28), (.3, -1.9, 1.12), 44, 1.9)], lambda t: kick(t, T1, .015)); fluff(T1, (.33, -2.1, 1.15), 9, .7)
    for f in FR: t = f / 30; k = go(t, -.7, 1.75); act(M, f, (lerp(-1.4, 0, k), -1.95), -.35 - .25 * k, 2.6 * (1 - go(t, 1.1, 1.75)), flap=hump(t, T1, T1 + .6), shake=hump(t, T1 - .1, T1 + .3))
if name == 'dinner': # Lloyd comes out of the barn and picks one
    farm(); hens((('red', 1.7, .9, 3.6, .8), ('grey', -1.75, .6, -.3, .78), ('red', .4, 2.9, -2.6, .75))); bucket(-1.35, -1.1); kernels(260, lambda: (R.gauss(.5, .5), R.gauss(-1.9, .35))); M = chicken('mike', True)
    path([(2.8, (-.6, -6.6, 1.9), (.4, 3, 1.9), 34, 8), (5.6, (0, -5.9, 1.3), (0, 0, 1.35), 38, 5.4), (7.9, (0, -5.7, 1.2), (0, 0, 1.3), 40, 4.6), (8.7, (.55, -4.3, 1.15), (.45, -1.3, 1.02), 44, 3.0), (9.7, (.6, -4.0, 1.15), (.45, -1.3, 1.02), 44, 2.7)])
    def at(o, f): t = f / 30; k = go(t, 3.0, 6.8); p = (lerp(1.6, -.62, k), lerp(6.5, .1, k)); march(o, f, p, 0, 1.5) if t < 6.6 else idle(o, f, p, 0, 0, squash(t, 8.02, .08))
    person('lloyd', at, look=lambda f, t: 'lloydM_%d' % step(f, 0, 1.5) if t < 6.6 else 'lloydW_%d' % two(f, 0, 6) if 8.0 < t < 9.1 else 'lloyd_%d' % lid(f, 215, 240))
    for f in FR: t = f / 30; act(M, f, (.35, -1.4), lerp(-.3, -.75, go(t, 8.3, 8.8)), 0, .8 * max(0, sin(t * 3.3)) ** 4 * (t < 8.0), shake=hump(t, 8.8, 9.3))
if name == 'axe': # the swing stays above the frame edge; a flash of dust and feathers, and he walks out
    farm(front=False); hens((('red', 2.1, 1.9, 3.6, .8), ('grey', -2.1, 1.6, -.3, .78))); stump(0, -1.35, False); X = axe_(); M = chicken('mike'); T1 = 10.42; bucket(1.5, -.2)
    path([(9.6, (0, -5.0, 1.5), (0, 0, 1.55), 42, 5), (10.3, (0, -4.8, 1.5), (0, 0, 1.6), 42, 4.9), (10.8, (0, -4.9, 1.35), (0, 0, 1.35), 42, 4.5), (11.9, (0, -5.0, 1.15), (0, 0, 1.2), 42, 4.0), (13.2, (.1, -5.2, 1.0), (.1, 0, 1.12), 42, 3.2)], lambda t: kick(t, T1, .05)); burst(T1, (0, -1.6, .55), 10, 1.25); fluff(T1, (0, -1.5, .6), 44, 1.9)
    person('lloyd', lambda o, f: idle(o, f, (0, -.3), 0, 0, squash(f / 30, T1, .12)), look=lambda f, t: 'lloydU_0' if t < T1 - .06 else 'lloyd_1' if t < 10.9 else 'lloydO_%d' % lid(f, 340, 352) if t < 12.35 else 'lloydU_%d' % two(f, 0, 3))
    for f in FR: t = f / 30; k = clamp((t - T1 + .16) / .16) ** 2; key(X, 'location', Vector((.62, -.4, 1.95)).lerp(Vector((.02, -1.35, .5)), k) + Vector((0, 0, .05 * sin(t * 5) * (1 - k) + .12 * hump(t, 9.7, 10.25))), f); key(X, 'rotation_euler', (0, lerp(-2.0, -.62, k), .25 * k), f); g = go(t, 11.9, 12.9); act(M, f, (lerp(-.35, .85, g), lerp(-.75, -2.0, g)), -.55, 2.8 * hump(t, 11.7, 13.1), flap=hump(t, 12.7, 13.3), size=.9 if t > 11.2 else .001, sit=1 - go(t, 11.6, 12.0))
if name == 'morning': # sunrise: still there
    farm('golden', 72, False); hens((('red', 2.0, 1.2, 3.6, .8),)); M = chicken('mike'); T1 = 14.3; [box(on(x, -1.5, .06 + .11 * k), (.05 if abs(x - .1) > .5 else 1.1, .75, .1), K.crate, .01) for x in (-.45, .65) for k in range(3)]; [box(on(.1, -1.5 + s * .375, .06 + .11 * k), (1.15, .04, .1), K.crate, .01) for s in (-1, 1) for k in range(3)]; text('APPLES', on(.1, -1.9, .17), .15, red); it = [(on(.1 + U(-.48, .48), -1.5 + U(-.32, .32), U(.12, .24)), U(0, 6), U(-.5, .5), U(.5, 1)) for _ in range(500)]; scatter('st', D.flat('s', [[(-.1, -.006, 0), (.1, -.006, .01), (.1, .006, .01), (-.1, .006, 0)]], straw), it)
    path([(13.2, (.5, -5.6, 1.1), (.1, 0, 1.1), 41, 4.1), (14.2, (.1, -5.1, 1.1), (.05, 0, 1.15), 42, 3.6), (15.1, (.05, -4.9, 1.1), (.05, 0, 1.15), 42, 3.4)], lambda t: kick(t, T1, .015)); fluff(T1, (.1, -1.5, .9), 12, .9)
    for n, x, k in (('lloyd', -.85, 0), ('clara', .98, 1)): person(n, lambda o, f, x=x, k=k: idle(o, f, (x, .2), k, .12 * hump(f / 30, T1, T1 + .3), squash(f / 30, T1)), look=lambda f, t, n=n, k=k: f'{n}U_{two(f, k, 3)}' if t > T1 else f'{n}O_{lid(f, 408 + 6 * k)}')
    for f in FR: t = f / 30; act(M, f, (.0, -1.5, .12), -.45, 0, flap=go(t, 14.2, 14.4), sit=.55 * (1 - go(t, 14.0, 14.35)), shake=hump(t, 13.5, 13.9))
if name == 'feed': # his name, then dinner by eyedropper
    farm(); hens((('grey', -2.2, 2.2, -.3, .78),)); M = chicken('mike'); X = dropper(); LX = -.75; NX = .05; T1 = 16.2; G = bigsign(.42, -1.75, .2, .95, .36, [('MIKE', .27, 0)], '#8a5a34', False); b = on(-1.35, -1.5); lathe([(.07, 0), (.075, .02), (.075, .2), (.035, .3), (.035, .36), (.045, .37)], b, mat('milk', '#fffdf4', .4)); cyl(b + Vector((0, 0, .39)), .036, .05, K.paintD); bucket(-1.0, -1.2); kernels(160, lambda: (R.gauss(-.8, .35), R.gauss(-1.8, .2)))
    path([(15.0, (.2, -5.4, 1.2), (.1, 0, 1.3), 41, 5), (16.8, (.15, -5.0, 1.2), (.1, 0, 1.28), 42, 4.6), (18.3, (.15, -3.8, 1.5), (.06, -.5, 1.22), 44, 3.2), (20.2, (.12, -3.3, 1.6), (.04, -.5, 1.16), 45, 2.7)]); [key(G, 'scale', (max(.001, pop(f / 30, T1) * (1 - go(f / 30, 17.1, 17.6))),) * 3, f) for f in FR]; burst(T1, (.45, -1.5, .3), 5, .6)
    person('lloyd', lambda o, f: idle(o, f, (LX, -.2), 0), look=lambda f, t: 'lloydW_1' if t > 17.0 else 'lloyd_%d' % lid(f, 480)); person('clara', lambda o, f: idle(o, f, (1.15, .55), 1, 0, squash(f / 30, T1, .1)), look=lambda f, t: 'claraW_%d' % two(f, 1, 6) if 16.1 < t < 17.4 else 'clara_%d' % lid(f, 470, 540, 580))
    for f in FR:
        t = f / 30; h = Vector(hand(LX, -.2)); q = go(t, 16.9, 17.5); d = .035 * hump(t, 18.3, 18.9) + .035 * hump(t, 19.0, 19.6); key(X, 'location', h + Vector((.05, -.12, -.12 - d)), f); key(X, 'scale', (max(.001, q),) * 3, f); key(X, 'rotation_euler', (0, .12, 0), f); act(M, f, (.37, -.34), pi + .35, 0, size=.86, flap=.6 * hump(t, 16.2, 16.9) + .5 * hump(t, 19.7, 20.3), breathe=.03 * hump(t, 19.0, 19.7))
    for t0 in (18.45, 19.15): # drops of milk
        o = lump(.017, 0, mat('milk', '#fffdf4', .4), 0, 2)
        for f in FR: g = f / 30 - t0; key(o, 'location', Vector(hand(LX, -.2)) + Vector((.05, -.12, -.17 - .5 * max(0, g) ** 2 * 9)), f); key(o, 'scale', (1 if 0 <= g < .17 else 0,) * 3, f)
if name == 'how': # question marks
    farm(); hens((('red', 2.0, 1.6, 3.6, .8), ('grey', -2.1, 2.0, -.4, .78))); M = chicken('mike'); Q = mat('qm', '#ffcf3a', .3, 0, coat=.8); [sign3d('?', s, Q, t, p) for t, s, p in ((20.45, .8, (-1.0, -1.0, 1.95)), (20.68, 1.05, (.12, -.9, 2.2)), (21.1, .75, (1.05, -1.1, 1.85)))]
    path([(20.1, (0, -5.2, 1.0), (0, 0, 1.35), 41, 3.5), (21.9, (0, -4.6, 1.05), (0, 0, 1.38), 41, 2.8)])
    person('lloyd', lambda o, f: idle(o, f, (-1.25, .6), 0), look=lambda f, t: 'lloydO_%d' % lid(f, 615, 640)); person('clara', lambda o, f: idle(o, f, (1.25, .6), 1), look=lambda f, t: 'claraO_%d' % lid(f, 622, 645))
    for f in FR: t = f / 30; act(M, f, (-.12, -1.8), -1.1 + .5 * sin((t - 20.2) * 3.4), 0, flap=hump(t, 20.9, 21.7))
if name in ('lab', 'stem'):
    lab(); light('day', (0, 1), 150); next(o for o in S.objects if o.type == 'LIGHT' and o.data.type == 'SUN').data.energy = 2.6; M = chicken('mike'); G = drawing(-.38, 2.93, 2.55, .84); text('blood clot', (1.05, 2.93, 2.42), .15, chalkR, ext=.002); text('missed vein', (1.05, 2.93, 2.18), .15, chalkB, ext=.002); text('brain stem', (1.05, 2.93, 3.0), .17, chalk, ext=.002); c = lump(.045, .1, chalkR, 0, 3); c.location = (.05, 2.91, 2.98); c.scale = (1, .3, 1)
    if name == 'lab':
        path([(21.9, (.5, -5.9, 1.7), (0, 0, 1.75), 37, 6), (24.0, (0, -5.0, 1.6), (0, 0, 1.6), 38, 5.2), (24.6, (0, -4.6, 1.7), (0, .5, 1.7), 38, 4.9), (26.0, (0, -.75, 2.45), (0, 2.9, 2.68), 40, 3.6), (28.7, (0, -.35, 2.55), (0, 2.9, 2.72), 40, 3.2)])
        for n, x, y, k in (('sciA', -1.18, 1.05, 0), ('sciB', 1.12, 1.05, 1)): person(n, lambda o, f, x=x, y=y, k=k: idle(o, f, (x * (1 + .45 * go(f / 30, 24.4, 25.3)), y, 0), k, 0, squash(f / 30, 23.5 + .1 * k, .1)), look=lambda f, t, n=n, k=k: f'{n}O_{lid(f, 700 + 9 * k)}' if 22.9 < t < 24.6 else f'{n}_{lid(f, 672 + 9 * k)}')
        person('lloyd', lambda o, f: march(o, f, (lerp(-2.9, -1.95, go(f / 30, 21.7, 22.6)), -.55, 0), 0) if f < 676 else idle(o, f, (-1.95 - 1.2 * go(f / 30, 24.4, 25.2), -.55, 0)), look=lambda f, t: 'lloydM_%d' % step(f) if t < 22.5 else 'lloydW_%d' % two(f, 0, 6) if t < 24 else 'lloyd_0')
        for f in FR: t = f / 30; act(M, f, (-.1, .3, .77), -.5, 0, size=.82, flap=hump(t, 23.4, 24.1)); key(G, 'scale', (.001,) * 3, f); s = pop(t, 27.0); key(c, 'scale', (max(.001, s * 1.6), .4, max(.001, s * 1.6)), f)
    else:
        path([(28.6, (.22, -.3, 2.8), (.22, 2.9, 2.85), 39, 3.2), (30.0, (.18, .0, 2.85), (.18, 2.9, 2.88), 39, 2.9), (30.9, (.1, -2.6, 2.0), (0, .4, 1.75), 40, 2.9), (32.7, (.1, -3.1, 1.75), (0, .4, 1.55), 40, 3.4)])
        person('sciA', lambda o, f: idle(o, f, (-1.3, 1.05, 0), 0), look=lambda f, t: 'sciA_%d' % lid(f, 930)); person('sciB', lambda o, f: idle(o, f, (1.25, 1.05, 0), 1), look=lambda f, t: 'sciBU_%d' % two(f, 1, 5) if t > 31.8 else 'sciB_%d' % lid(f, 940))
        for f in FR: t = f / 30; b = .5 - .5 * cos((t - 30.3) * 2 * pi / 1.1) if t > 30.3 else 0; act(M, f, (-.12, .3, .77), -.6, 0, size=.82, breathe=.09 * b, flap=.8 * hump(t, 31.9, 32.6)); s = pop(t, 29.3) * (1.25 + .25 * sin(t * 9)); key(G, 'scale', (max(.001, s), .3, max(.001, s)), f)
        c.scale = (1.6, .4, 1.6)
if name == 'tour': # night show
    country(); light('golden', (0, 1), 205); night(); tent(0, 4.6, 3.4, 2.7); bigsign(0, -.1 + 1.5, 3.12, 3.3, .95, [('MIKE', .42, .2), ('THE HEADLESS CHICKEN', .22, -.22)]); [cyl((x, 1.55, 1.5), .06, 3.4, K.woodY) for x in (-1.55, 1.55)]; M = chicken('mike'); T1 = 34.95; T2 = 37.7
    lathe([(.95, 0), (.95, .3), (.9, .34)], on(0, -.55), mat('strR', '#c8362c', .8), n=48); lathe([(.97, .0), (.99, .03), (.97, .06)], on(0, -.55, .27), gold, n=48, ring=False); [box(on(.96 * cos(a), -.55 + .96 * sin(a), .15), (.05, .05, .24), gold, .01, (0, 0, a)) for a in [k * pi / 9 for k in range(18)]]; [lightstring((s * 1.6, 1.4, 3.6), (s * 4.6, -1.5, 3.3), .5, 11) for s in (-1, 1)]; lightstring((-1.6, 1.4, 3.75), (1.6, 1.4, 3.75), -.25, 9); lampglow(0, -2.8, 3.4, 330, (1, .82, .58), .5); lampglow(-2.4, -1.6, 3.0, 60); lampglow(2.4, -1.6, 3.0, 60); stones(3500, lambda: (R.gauss(0, 2.4), R.gauss(-1.6, 1.8)), 6); D.litter(500, lambda: (R.gauss(0, 2.4), R.gauss(-1.6, 1.8)))
    path([(32.6, (.6, -7.4, 1.9), (0, 0, 2.05), 36, 7), (34.4, (0, -6.4, 1.5), (0, 0, 1.75), 37, 5.9), (36.9, (0, -5.7, 1.4), (0, 0, 1.6), 38, 5.2), (39.1, (0, -5.4, 1.35), (0, 0, 1.6), 38, 4.6)], lambda t: kick(t, T1, .02)); sign3d('25¢', .5, goldP, T1, (0, -1.7, 1.8)); burst(T1, (0, -1.6, 1.9), 6, .5)
    C = (('oldA', -1.5, -1.0), ('oldB', 1.5, -1.0), ('oldC', -2.0, -.1), ('oldA', 2.05, -.05), ('oldC', 1.25, .7), ('oldB', -1.2, .7))
    for k, (n, x, y) in enumerate(C): person(n, lambda o, f, x=x, y=y, k=k: (march if f / 30 < 34 + .15 * k else idle)(o, f, (x * (1 + .9 * (1 - go(f / 30, 32.3 + .1 * k, 34 + .15 * k))), y), k * .3), 2.8, look=lambda f, t, n=n, k=k: f'{n}M_{step(f, k * .3)}' if t < 34 + .15 * k else f'{n}U_{two(f, k, 4)}' if t > 36.3 and k % 3 != 1 else f'{n}O_{lid(f, 1040 + 9 * k)}' if 34.9 < t < 36 else f'{n}_{lid(f, 1035 + 11 * k, 1110 + 9 * k)}')
    mg = cast('magazine', hgt=1.55)
    for f in FR: t = f / 30; act(M, f, (-.12 + .1 * sin(t * 1.4), -.6, .34), -.6 + .8 * sin(t * 1.1), 1.2 * (t < 34.3), flap=hump(t, 33.4, 34.3) + hump(t, 36.2, 37), size=.98); k = pop(t, T2); key(mg, 'location', (0, -2.55, lerp(-1.8, .52, k)), f); key(mg, 'rotation_euler', (-.05, lerp(.5, -.05, k), 0), f)
if name == 'grow': # the shop scale: 2.5 to almost 8 pounds
    farm(front=False); hens((('grey', -2.2, 1.9, -.3, .78),)); N = scale_(.25, -.6); M = chicken('mike'); path([(39.0, (.2, -5.6, 1.1), (.1, 0, 1.4), 41, 4.9), (40.6, (.2, -5.0, 1.2), (.15, 0, 1.4), 41, 4.3), (42.9, (.2, -5.1, 1.2), (.15, 0, 1.42), 41, 4.3)], lambda t: kick(t, 42.35, .025)); burst(42.32, (.25, -.75, .25), 7, .8)
    person('lloyd', lambda o, f: idle(o, f, (-1.2, .3), 0, 0, squash(f / 30, 42.35, .1)), look=lambda f, t: 'lloydU_%d' % two(f, 0, 4) if t > 42.3 else 'lloydO_%d' % lid(f, 1230) if t > 41 else 'lloyd_%d' % lid(f, 1190)); person('clara', lambda o, f: idle(o, f, (1.55, .5), 1), look=lambda f, t: 'claraU_%d' % two(f, 1, 4) if t > 42.45 else 'claraO_%d' % lid(f, 1240) if t > 41.3 else 'clara_%d' % lid(f, 1200))
    for f in FR: t = f / 30; g = lerp(0, .06, go(t, 39.4, 40.6)) + .94 * go(t, 41.1, 42.35); act(M, f, (lerp(.12, -.02, g), -.68, .175), -.35, 0, size=lerp(.56, 1.02, g) * (1 + squash(t, 42.35, .05)), flap=hump(t, 42.3, 42.9)); key(N, 'rotation_euler', (0, needle(lerp(2.5, 7.9, g)) + .06 * sin(t * 16) * exp(-2 * abs(t - 42.4)), 0), f)
if name == 'night': # a motel in Arizona; one feather goes up to the stars
    country(); light('golden', (0, 1), 160); night(); motel(.6, 4.6); neon(-3.0, 3.1, 3.2); saguaro(-4.6, 6, 2.6); saguaro(6.3, 9, 3.4, 2); TR = K.truck(False)[0]; TR.location = on(4.0, 2.0); TR.rotation_euler[2] = 2.6; [setattr(c, 'body', 'FRUITA') for c in bpy.data.curves if getattr(c, 'body', '') == 'WA 1932']; stones(6000, lambda: (R.gauss(0, 2.6), R.gauss(-1.4, 2)), 10); D.spinifex(40, lambda: (R.choice((-1, 1)) * U(2.4, 7), U(-2, 3)), .6, 1.2); lampglow(.2, 2.6, 2.2, 90); lampglow(-1.0, -3.6, 3.0, 260, (1, .84, .64), .6); M = chicken('mike'); hay(.55, -.95, 0, .1); X = dropper()
    path([(42.9, (-1.2, -7.4, 2.0), (-.7, 0, 2.2), 35, 8), (46.6, (0, -6.1, 1.4), (0, 0, 1.6), 38, 5.3), (48.2, (.1, -5.0, 1.35), (.1, 0, 1.4), 41, 4.1), (49.6, (.1, -4.8, 1.3), (.1, 0, 1.4), 41, 3.9), (50.4, (.1, -5.0, 1.35), (.1, 0, 1.75), 40, 4.1)])
    def at(o, f): t = f / 30; k = go(t, 42.6, 46.4); p = (lerp(-2.6, -.75, k), lerp(1.6, -.45, k)); march(o, f, p, 0, 1.3) if t < 46.2 else idle(o, f, p, 0, -.02, .02 * go(t, 49.4, 50))
    person('lloyd', at, look=lambda f, t: 'lloydM_%d' % step(f, 0, 1.3) if t < 46.2 else 'lloydO_%d' % lid(f, 1450) if 47.9 < t < 49.2 else 'lloydF_%d' % (lid(f, 1410) if t < 49.6 else 1) if t > 47.4 else 'lloyd_%d' % lid(f, 1400)); m = feather('mike0', *CH.LOOKS['mike'][0], lace=.75); P = Plume(); P.add((0, 0, 0), Vector((1, 0, 0)), Vector((0, 0, 1)), .2, .085, bend=.6, n=8); fe = P.done('one', m)
    for f in FR: t = f / 30; act(M, f, (.5, -.95, .43), -.55, 0, flap=.45 * hump(t, 47.6, 48.6), shake=.5 * hump(t, 47.6, 48.8), sit=go(t, 48.6, 49.9), size=.88, peck=.28 * go(t, 49.0, 50.0), breathe=.03 * sin(t * 4) * (t < 48.5)); g = clamp((t - 49.0) / 1.5); key(fe, 'location', (.62 + .16 * sin(g * 7), -1.25, 1.35 + 1.5 * g), f); key(fe, 'rotation_euler', (.5 * sin(g * 9), .4, g * 3), f); key(fe, 'scale', (1 if t > 49 else 0,) * 3, f)
    X.location = on(-.35, -1.5, .03); X.rotation_euler = (0, pi / 2, .4)
if name in ('forgot', 'festival', 'record'):
    street(); light('day', (0, 1), 125); D.birds(6, (-5, 60, 20), 3.2, (4, .6, .2), A)
if name in ('forgot', 'festival'):
    ZP = plinth(0, 1.0); STM = metal(chicken('mike', size=1.25), bronze); STM['root'].location = on(-.1, 1.0, ZP); STM['root'].rotation_euler[2] = -.45; T1 = 51.6
if name == 'forgot': # the cloth comes off the statue
    n = 72; cl = mat('cloth', '#f2ead8', .85, 0, '#dccfb4', 3, .5, bump=.4, bscale=90, grime=.4); v = []; H_ = ((0, 1.62, 0), (.18, 1.58, .02), (.36, 1.3, .05), (.52, .85, .08), (.66, .35, .12), (.76, -.02, .17)); v = [((r_ + w * sin(9 * 2 * pi * i / n + r_ * 4)) * cos(2 * pi * i / n), (r_ + w * sin(9 * 2 * pi * i / n + r_ * 4)) * sin(2 * pi * i / n), z) for r_, z, w in H_ for i in range(n)]; me = bpy.data.meshes.new('cl'); me.from_pydata(v, [], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(5) for i in range(n)]); C_ = obj('cl', me, cl, smooth=True); C_.modifiers.new('s', 'SUBSURF').render_levels = 1
    path([(50.3, (0, -6.0, 1.3), (0, 0, 1.6), 39, 6.6), (52.2, (0, -5.4, 1.2), (0, 0, 1.65), 39, 6)]); confetti(T1, 150)
    for f in FR: g = max(0, f / 30 - T1); key(C_, 'location', on(.05 + 2.2 * g * g * 3, 1.0, ZP + 5.5 * g + 8 * g * g), f); key(C_, 'rotation_euler', (0, 2.2 * g, .6 * g), f); key(C_, 'scale', (1 + .4 * g, 1, 1 - .3 * min(1, g)), f)
    for k, (n_, x, y) in enumerate((('runA', -1.35, .1), ('runC', 1.35, .1), ('runB', -2.05, .9), ('runD', 2.05, .9))): person(n_, lambda o, f, x=x, y=y, k=k: idle(o, f, (x, y), k, .1 * abs(sin((f / 30 - T1) * 9 + k)) * (f / 30 > T1)), 2.8, look=lambda f, t, n_=n_, k=k: f'{n_}U_{two(f, k, 4)}' if t > T1 else f'{n_}_{lid(f, 1520 + 7 * k)}')
if name == 'festival': # statue, banner, then the race
    T1 = 55.3; bigsign(0, 2.6, 4.0, 5.2, .8, [('MIKE THE HEADLESS CHICKEN', .28, .16), ('FESTIVAL', .3, -.18)], '#2f5f86', False); [cyl((s * 2.66, 2.6, 2.2), .07, 4.5, K.woodY) for s in (-1, 1)]; confetti(53.9, 170)
    path([(52.1, (.7, -4.2, 1.2), (0, 1, 1.75), 42, 5.2), (53.8, (.3, -4.8, 1.3), (0, 1, 1.9), 39, 5.8), (55.0, (0, -7.0, 1.5), (0, 0, 2.05), 36, 7.6), (58.3, (0, -7.2, 1.4), (0, 0, 1.95), 36, 6)])
    for k, (n_, x, y0, t0) in enumerate((('runA', -1.25, -1.6, 0), ('runC', 1.25, -1.3, .15), ('runB', -2.0, -.3, .35), ('runD', 2.05, -.1, .5))): person(n_, lambda o, f, x=x, y0=y0, t0=t0, k=k: march(o, f, (x + .12 * sin(f / 30 * 2 + k), lerp(12 + k, y0, clamp((f / 30 - T1 - t0) / 2.3))), k * .27, 2.4), 2.8, look=lambda f, t, n_=n_, k=k, t0=t0: f'{n_}M_{step(f, k * .27, 2.4)}' if t < 57.65 + .1 * k else f'{n_}U_{two(f, k, 3)}')
    for i, (l, x, y0, t0) in enumerate((('red', -.45, -2.6, .1), ('grey', .55, -2.9, .3))):
        M = chicken(l, True, .8, i + 3)
        for f in FR: t = f / 30; act(M, f, (x, lerp(11 + i, y0, clamp((t - T1 - t0) / 2.4))), -pi / 2 + .15 * sin(t * 3 + i), 4.5, flap=.7, k=i * .3)
if name == 'record': # champion
    T1 = 59.75; M = chicken('mike'); g_ = mat('podA', '#f2ead8', .6, 0, grime=.5); [box((x, -.1, h / 2), (1.05, 1.0, h), g_, .03) for x, h in ((0, .8), (-1.08, .5), (1.08, .35))]; [text(s, (x, -.63, h), z, m) for s, x, h, z, m in (('1', 0, .42, .5, red), ('2', -1.08, .25, .32, K.paintD), ('3', 1.08, .17, .25, K.paintD))]; H = chicken('red', True, .72, 3); G = chicken('grey', True, .72, 4); Q = cup(.62, -.35, .8, .95); confetti(58.3, 200)
    path([(58.2, (.4, -5.6, 1.3), (0, 0, 1.45), 41, 5.1), (59.6, (0, -5.0, 1.35), (0, 0, 1.4), 41, 4.5), (60.5, (0, -4.8, 1.35), (0, 0, 1.4), 41, 4.3)], lambda t: kick(t, T1, .025));
    for f in FR: t = f / 30; act(M, f, (-.12, -.1, .8), -.5, 0, flap=.9 * go(t, 59.6, 59.8) + .4 * hump(t, 58.4, 59.2), size=.92); act(H, f, (-1.2, -.1, .5), -.4, 0, .5 * hump(t, 59.7, 60.3), k=.3); act(G, f, (1.2, -.1, .35), pi + .4, 0, .5 * hump(t, 59.8, 60.4), k=.6); key(Q, 'scale', (max(.001, .95 * pop(t, 58.9)),) * 3, f)
    for k, (n_, x) in enumerate((('runA', -1.75), ('runD', 1.75))): person(n_, lambda o, f, x=x, k=k: idle(o, f, (x, 1.3), k, .1 * abs(sin(f / 30 * 8 + k))), 2.9, look=lambda f, t, n_=n_, k=k: f'{n_}U_{two(f, k, 4)}')
if name == 'end': # dinner? no: a legend
    farm("golden", 74, False); hens((('red', 2.1, 1.7, 3.6, .8), ('grey', -2.2, 1.9, -.3, .78))); T1 = 62.55; L_ = cloche(0, -1.3, .8); L_.scale[2] = .86; M = chicken('mike'); cy = lathe([(1.02, .74), (1.05, .76), (1.05, .78), (1.02, .8)], on(0, -1.3), mat('tcl', '#f6efe0', .85, 0, bump=.3, bscale=90), n=64); n = 80; me = bpy.data.meshes.new('tc'); me.from_pydata([((r_ + w * sin(11 * 2 * pi * i / n)) * cos(2 * pi * i / n), (r_ + w * sin(11 * 2 * pi * i / n)) * sin(2 * pi * i / n) - 1.3, z) for r_, w, z in ((1.045, 0, .79), (1.07, .02, .6), (1.16, .06, .03)) for i in range(n)], [], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(2) for i in range(n)]); obj('tc', me, mat('check', '#c8453a', .85, 0, bump=.3, bscale=90), smooth=True); cyl((0, -1.3, .37), .07, .74, K.woodY); lathe([(.7, 0), (.72, .015), (.55, .02)], (0, -1.3, .8), cream, n=64)
    for s in (-1, 1): tube([(s * .84, -1.62, .82), (s * .84, -1.2, .82)], .012, steel); box((s * .84, -1.08, .82), (.05, .2, .012), steel, .005)
    path([(60.4, (0, -5.5, 1.35), (0, 0, 1.4), 41, 4.2), (62.3, (0, -4.9, 1.35), (0, 0, 1.42), 41, 3.6), (63.0, (0, -4.9, 1.3), (0, 0, 1.55), 40, 3.6), (65.1, (0, -5.6, 1.2), (0, 0, 1.65), 40, 4.3)], lambda t: kick(t, T1, .025)); burst(T1, (0, -1.4, 1.0), 9, .8); fluff(T1, (0, -1.3, 1.2), 26, 1.5); sign3d('LEGEND', .5, goldP, 63.36, (0, -.6, 2.72))
    for k, (n_, x) in enumerate((('lloyd', -1.35), ('clara', 1.35))): person(n_, lambda o, f, x=x, k=k: idle(o, f, (x, -.35), k, .08 * abs(sin((f / 30 - 63.4) * 9 + k)) * (f / 30 > 63.4), squash(f / 30, T1, .12)), look=lambda f, t, n_=n_, k=k: f'{n_}U_{two(f, k, 4)}' if t > 63.3 else f'{n_}O_0' if t > T1 else f'{n_}_{lid(f, 1830 + 8 * k, 1862)}')
    for f in FR: t = f / 30; g = max(0, t - T1); key(L_, 'location', (1.5 * g * g, -1.3, .8 + 5.2 * g), f); key(L_, 'rotation_euler', (0, 2.4 * g, 0), f); act(M, f, (-.1, -1.3, .83), -.5 + .3 * sin(g * 1.2), 0, size=lerp(.5, .95, clamp(g * 6)), sit=.6 * (g == 0), flap=hump(t, T1 + .05, T1 + 1.0) + .8 * hump(t, 63.5, 64.6))

next(n for n in S.world.node_tree.nodes if n.type == 'MAPPING').inputs['Location'].default_value = (U(0, 9), U(0, 9), U(0, 3)) # other clouds in every scene
straighten(); engine(W, SPP); fr_ = sys.argv[5] if len(sys.argv) > 5 else None
frames = [int(x) for x in fr_.split(',')] if fr_ and ',' in fr_ else range(int(fr_), int(sys.argv[6]), int(sys.argv[7])) if fr_ and len(sys.argv) > 6 else [int(fr_)] if fr_ else range(A, B)
for f in frames:
    p = f'{out}/{f:04d}.png'
    if os.path.exists(p): continue
    t1 = time.time(); S.frame_set(f); faces(f); q_ = f'{out}/.{f:04d}.png'; S.render.filepath = q_; bpy.ops.render.render(write_still=True); os.replace(q_, p); print('FRAME', name, f, round(time.time() - t1, 1), flush=True)

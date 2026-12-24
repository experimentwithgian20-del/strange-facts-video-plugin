# sound for the 5 s test: voice line 1, comic pizzicato march, engine -> skid -> dust, scoreboard ding, sad brass on "lost"
import sys, os; A = os.path.dirname(os.path.abspath(__file__)) + "/../audio"; sys.path.insert(0, A)
import numpy as np
from scipy.signal import resample_poly
from dsp import SR, ns, rng, pan, place, dbg, integrated, read_wav, write_wav, colored, lp, hp, bp, fades
import instruments as I
N = ns(5.0); F = I.m2f; r = rng(5); mus, sfx, vo = (np.zeros((2, N)) for _ in range(3)); HALT = 1.95
for k in range(12):                                         # light march until the reveal
    t = k * .25; b = [41, 48, 41, 48, 36, 43][k % 6]
    if k % 2 == 0: place(mus, pan(I.pluck(F(b), .7, r, .5, .3), -.1), t)
    else: [place(mus, pan(I.pluck(F(m), .42, r, .3, .6), .2), t) for m in (57, 60, 65)]; place(mus, pan(I.brush(.35, r), .15), t)
for t, m in ((0, 77), (.5, 81), (.75, 79), (1, 77), (1.5, 84), (2, 82), (2.25, 81), (2.5, 77)): place(mus, pan(I.fife(F(m), .2, .4, r), .25), t)
for i, m in enumerate((65, 64, 63, 60)): place(mus, pan(I.brass(F(m), .19 if i < 3 else .75, .6, r, "horn", fall=-3. if i == 3 else 0.), .1), 3.52 + i * .2)
n = ns(HALT + .9); t = np.arange(n) / SR                    # engine: firing pulses that climb closer, then die
rpm = np.interp(t, [0, 1.0, 1.5, HALT, HALT + .9], [34, 44, 40, 20, 13]); ph = np.cumsum(rpm) / SR; pulse = (np.maximum(0, np.sin(2 * np.pi * ph)) ** 6) * (1 + .5 * np.sin(np.pi * ph))
eng = lp(colored(n, r, -.6), 420) * pulse * 5 + lp(np.sin(2 * np.pi * ph * 2) * pulse, 300); place(sfx, pan(fades(eng * np.interp(t, [0, 1.6, HALT + .3, HALT + .9], [.12, .9, .5, 0]), .05, .1), -.2), 0)
m = ns(.85); q = np.arange(m) / SR; sk = bp(colored(m, r, 0), 500, 2600) * np.interp(q, [0, .08, .5, .85], [0, 1, .7, 0]) * (1 + .4 * np.sin(2 * np.pi * 31 * q)); place(sfx, pan(sk * .75, 0), HALT - .55)
place(sfx, pan(lp(I.snare(.9, r, .3, tune=.45, snappy=.1), 260) * 2.2, 0), HALT)                                # suspension thump
w = ns(1.7); place(sfx, pan(hp(lp(colored(w, r, -.5), 1500), 160) * np.interp(np.arange(w) / SR, [0, .25, 1.7], [0, .5, 0]), .1), HALT + .1)   # dust rolling past
for k in range(9): place(sfx, pan(I.snare(.22, r, .04, tune=3.5 + r.random(), snappy=.05), float(r.uniform(-.4, .6))), HALT - .3 + k * .07)      # flying stones
z = ns(.4); place(sfx, pan(colored(z, r, -.5) * np.sin(np.linspace(0, np.pi, z)) ** 2 * .35, 0), 3.05)
for m_ in (88, 95): place(sfx, pan(I.glock(F(m_), .8, r, 1.0), .1), 3.6)
v, sr = read_wav(A + "/../voice/voice.wav"); v = resample_poly(v[0], 2, 1)[:ns(3.95)]; place(vo, pan(fades(v, .002, .03), 0), .02)
L = integrated(vo); mus *= dbg(L - 12 - integrated(mus)); sfx *= dbg(L - 10 - integrated(sfx)); x = vo + mus + sfx; x *= dbg(-14 - integrated(x)); x = fades(np.tanh(x * 1.1) / 1.1, .005, .2); write_wav("assets/mix.wav", x)
print("LUFS", round(integrated(x), 1), "peak dBFS", round(20 * np.log10(np.abs(x).max()), 1))

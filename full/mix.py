# soundtrack of the full film: score from the first mix (it follows the voice), new effects placed on the new shots (times in s)
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); A = HERE + "/../audio"; os.chdir(A); import sys; sys.path.insert(0, A)
src = open("full_mix.py").read().split("# ---- voice")[0].replace("droop(3.15)", "droop(3.52, (65, 64, 63, 60))"); assert "droop(3.52" in src
exec(src); sfx[:] = 0; r = rng(5)
t5 = open(HERE + "/../test5/mix.py").read(); a, b = t5.index("n = ns(HALT + .9)"), t5.index("v, sr ="); HALT = 1.95; exec(t5[a:b])  # approved opening: engine, skid, dust, stones, ding
CUTS = [4.03, 12.7, 19.1, 24.4, 30.67, 38.53, 43.93, 52.1]
def low(t, g, tune=.45, cut=260): place(sfx, pan(lp(I.snare(.9, r, .3, tune=tune, snappy=.1), cut) * g, 0), t)
def tick(t, p=.1): place(sfx, pan(I.glock(F(93), .45, r, .5), p), t)
def gun(t, g): place(sfx, pan(I.snare(g, r, .12, tune=1.4, snappy=.6), .1), t)
def cluck(t): n = ns(.09); place(sfx, pan(bp(colored(n, r, 0.0), 700, 1800) * np.hanning(n) * 1.4, .2), t)
def crackle(t, d, g): n = ns(d); place(sfx, pan(fades(hp(lp(colored(n, r, -.5), 1500), 160) * g, .1, d * .6), 0), t)
for c in CUTS: whoosh(c, .5, .4)
patter(4.3, 9.1, 40, .1, .8); [low(t, .8) for t in (7.45, 7.7, 8.0, 8.4, 8.75)]                       # herd, landings after the fence
patter(9.25, 11.0, 9, .5, .5, 1000); low(10.45, 2.4, .7, 900); crackle(10.45, .7, .4)                     # pecking, fence post falls
patter(11.05, 12.6, 9, .25, .25, 700)                                                                    # farmers hopping
for k in range(6): low(12.8 + k * .3125, .7, .8, 700)                                                    # boots until 14.45
for t in (13.4, 14.14, 15.04, 15.92): tick(t)                                                            # labels
patter(15.3, 16.2, 40, .3, .1, 5000)                                                                    # cartridges clink
for k in range(12): gun(16.95 + k * .16, .4); low(17.03 + k * .16, .35, .9, 900)                         # burst falls short
patter(19.2, 21.0, 12, .25, .25, 3000); patter(20.0, 22.6, 45, .15, .5)                                  # leaves, then the flock arrives
place(sfx, pan(I.snare(.9, r, .08, tune=3.5, snappy=.1), .1), 23.42); low(23.5, 1.6, .6, 800); crackle(23.5, .8, .35); [place(sfx, pan(I.snare(.5, r, .06, tune=4.0, snappy=.05), .1), 23.75 + k * .17) for k in range(3)]
engine(24.4, 29.33, .4); patter(24.5, 29.2, 30, .4, .4); [low(24.6 + k * .4, .9, .5, 400) for k in range(12)]   # bumpy chase
for t in (25.9, 26.05, 26.2, 27.3, 27.45, 28.5, 28.65): gun(t, .35)
whoosh(29.6, .35, .3)                                                                                    # emu leans in
patter(31.0, 34.0, 10, .2, .2, 900); [gun(33.25 + k * .11, .55) for k in range(8)]; low(34.15, 3); whoosh(34.35, .9, .6); patter(34.2, 38.4, 45, .8, .15)
for k in range(9): cluck(38.7 + k * .25 + .05 * (k % 2))
patter(38.6, 40.9, 7, .4, .4, 800); engine(40.93, 43.9, .35); patter(41.0, 43.85, 60, .6, .8)
for t, d in ((42.62, .2), (42.9, .35)): place(sfx, pan(I.brass(F(46), d, .8, r, "stab"), 0), t)          # honk honk
for k in range(9): low(44.0 + k * .555, .6, .8, 700)                                                     # tired boots
for t in (45.0, 46.55): tick(t)
for t in (50.75, 50.9): cluck(t)
low(52.05, 1.6); tick(52.35, .2); whoosh(53.0, .5, .5); low(53.02, 3.2); patter(53.1, 55.4, 18, .3, .05, 6000); tick(55.35)   # shield, star, emu lands on 1, confetti
v, sr = read_wav("../voice/voice.wav"); v = resample_poly(v[0], SR // 1000, sr // 1000)[:N]; voice = np.zeros((2, N)); place(voice, pan(v, 0), 0)
vl = integrated(voice); mus *= dbg(vl - 12 - integrated(mus)); sfx *= dbg(vl - 12 - integrated(sfx)); mix = voice + mus + sfx
for _ in range(2): mix = np.tanh(mix * dbg(-14 - integrated(mix)) * 1.1) / 1.1
write_wav(HERE + "/assets/mix.wav", fades(mix, .005, .25)); print("LUFS", round(integrated(mix), 1), "peak dBFS", round(20 * np.log10(np.abs(mix).max()), 1), "sec", mix.shape[1] / SR)

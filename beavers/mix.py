# soundtrack of the beaver film: original score and effects made with the project's own instruments, under the voice (times in s)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); A = HERE + "/../audio"; os.chdir(A); sys.path.insert(0, A)
src = open("full_mix.py").read().split("# ---- L1 hook")[0]; assert "DUR = 1690 / 30" in src; exec(src.replace("DUR = 1690 / 30", "DUR = 1965 / 30"))
def low(t, g, tune=.45, cut=260): place(sfx, pan(lp(I.snare(.9, r, .3, tune=tune, snappy=.1), cut) * g, 0), t)
def tick(t, p=.1): place(sfx, pan(I.glock(F(93), .45, r, .5), p), t)
def boom(t, g, p=0): n = ns(1.6); place(sfx, pan(lp(colored(n, r, -1.0), 220) * np.exp(-tt_(n) / .35) * g * 5, p), t); low(t, g * 2, .4, 300)
tt_ = lambda n: np.arange(n) / SR
def cym(t, v=.5, d=1.6): place(mus, pan(I.cymbal(v, r, d), .2), t)
def pad(t, d, ch, v=.45): place(mus, I.pad([F(m) for m in ch], d, v, r), t)
def pluck(t0, t1, notes, step=.42, v=.5): [place(mus, pan(I.pluck(F(notes[k % len(notes)]), v, r, .6, .3), -.1), t0 + k * step) for k in range(int((t1 - t0) / step))]
def steps(t0, t1, rate, g=.6): [low(t0 + k / rate, g, .8, 600) for k in range(int((t1 - t0) * rate))]
def box(t0, t1, notes, step=.26, v=.35): [place(mus, pan(I.musicbox(F(notes[k % len(notes)]), v, r), .3), t0 + k * step) for k in range(int((t1 - t0) / step))]
def spark(t, notes=(84, 88, 91, 96)): [place(mus, pan(I.glock(F(m), .4, r, 1.0), .3), t + i * .07) for i, m in enumerate(notes)]
def horns(seq, v=.7, d=.45): [chord(ch, t, d, v, "horn") for t, ch in seq]
F1, C1, G1, A1 = [53, 57, 60, 65], [48, 55, 60, 64], [55, 59, 62, 67], [57, 60, 64, 69]
def cluck(t, f=620, g=.5, d=.075, p=0, up=False): # one hen syllable: a buzzy tone that slides down (or up at the end of "ba-GAWK")
    n = ns(d); u = np.arange(n) / n; fr = f * (1 + .5 * u if up else 1.25 - .5 * u); ph = 2 * np.pi * np.cumsum(fr) / SR
    x = sum(np.sin(k * ph) / k ** .7 for k in range(1, 9)) + .5 * r.standard_normal(n); place(sfx, pan(bp(x, 500, 3200) * np.sin(np.pi * u ** .6) * g, p), t)
def hen(t, g=.5, p=0, f=560): [cluck(t + i * .15, f * k, g * v, .07, p) for i, (k, v) in enumerate(((1, .7), (1.06, .8), (.95, .7)))]
def bagawk(t, g=.6, p=0, f=560): cluck(t, f, g * .7, .07, p); cluck(t + .12, f, g * .7, .07, p); cluck(t + .25, f * 1.45, g * 1.1, .26, p, True)
def flap(t, d=.6, g=.5): [place(sfx, pan(lp(I.brush(.6, r, .1), 900) * g, (-1) ** k * .2), t + k * .075) for k in range(int(d / .075))]
def ding(t, v=.5): place(sfx, pan(I.triangle(v, r, 1.6), .2), t)
def crowd(t, d, g=.3): n = ns(d); place(sfx, pan(fades(bp(colored(n, r, -.4), 400, 2400) * (.7 + .3 * np.sin(2 * np.pi * 5.3 * tt_(n))) * g, .15, d * .5), 0), t)
def chew(t, d, g=.5): [place(sfx, pan(lp(hp(I.brush(.8, r, .05), 900), 4200) * g, .1), t + k * .085) for k in range(int(d / .085))]
def drone(t, d, g=.3): n = ns(d); f = 62 + 1.5 * np.sin(2 * np.pi * .9 * tt_(n)); ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(k * ph) / k for k in range(1, 7)) * (1 + .35 * np.sin(2 * np.pi * 11 * tt_(n))) + .4 * lp(r.standard_normal(n), 500); place(sfx, pan(fades(lp(x, 700) * g, min(.6, d / 3), min(.8, d / 3)), 0), t) # propeller plane
def splash(t, d=1.2, g=.6): n = ns(d); place(sfx, pan(fades(bp(colored(n, r, -.6), 250, 3800) * np.exp(-tt_(n) / (d * .35)) * g, .02, .2), 0), t)
def chute(t, g=.7): whoosh(t - .1, .3, g); low(t, 1.6 * g, .7, 500); [place(sfx, pan(lp(I.brush(.6, r, .12), 1100) * g * .6, (-1) ** k * .2), t + .08 + k * .07) for k in range(4)]
def squeak(t, g=.4, up=True, p=0): n = ns(.16); u = np.arange(n) / n; ph = 2 * np.pi * np.cumsum(780 * (1 + (.55 * u if up else -.3 * u))) / SR; place(sfx, pan((np.sin(ph) + .35 * np.sin(2 * ph)) * np.sin(np.pi * u) ** .7 * g * .35, p), t) # beaver whine
def bray(t, g=.5): # hee-haw
    for t0, f, d, k in ((t, 520, .28, 1.35), (t + .3, 300, .42, .75)): n = ns(d); u = np.arange(n) / n; ph = 2 * np.pi * np.cumsum(f * (1 + (k - 1) * u) * (1 + .03 * np.sin(2 * np.pi * 26 * tt_(n)))) / SR; place(sfx, pan(bp(sum(np.sin(j * ph) / j ** .6 for j in range(1, 10)) + .4 * r.standard_normal(n), 300, 2800) * np.sin(np.pi * u ** .6) * g * .5, 0), t0)
roll = lambda a, b, g=.55: [place(mus, pan(I.snare(x * .8, r, .12, buzz=True), .1), t) for t, x in I.snare_roll(a, b, .08, g, r)]
for c in (4.2, 11.1, 14.3, 19.73, 23.4, 26.6, 34.17, 37.63, 41.47, 47.03, 51.83, 53.6, 57.57, 60.77): whoosh(c - .1, .5, .35)
# 1 hook: beavers under parachutes, a wave
drone(0, 3.2, .2); chord(C1, 0, .4, .8); pad(0, 2.4, [48, 55, 59, 64], .5); box(.2, 2.4, [84, 79, 76, 72], .2, .35); chord([54, 57, 60, 63], 2.55, .4, .7, "horn"); squeak(2.95, .5); squeak(3.15, .4, False); spark(3.5); banjo(3.45, 4.1, [C1], .16, .5)
# 2 homes by the lake, then the flood
banjo(4.3, 9.3, PROG, .24, .42); tune(4.4, [(0, .4, 72), (.48, .4, 76), (.96, .8, 79), (1.92, .4, 77), (2.4, .8, 76)], "fife", .32); [low(5.0 + k * .48, .8, 1.9, 1200) for k in range(5)]; steps(7.5, 8.4, 5.2, .35); squeak(8.55, .4); chew(8.85, .5, .5); splash(9.4, 1.6, .9); splash(10.0, 1.0, .4); droop(9.6, (58, 57, 55), .45); squeak(10.45, .4, True, .4)
# 3 the plan on the map
pluck(11.15, 13.9, [48, 52, 55, 57, 60, 57, 55, 52], .2, .5); [place(sfx, pan(I.glock(F(76 + k), .35, r, .4), .1), 12.05 + .085 * k) for k in range(16)]; ding(14.0, .5)
# 4 the mule
pluck(14.4, 19.5, [45, 52, 48, 52], .38, .5); steps(14.3, 15.8, 4.5, .5); bray(16.65, .6); low(17.15, 2.5, .8, 700); low(17.68, 2.5, .8, 700); bray(17.75, .45); squeak(17.3, .4, False, .3); droop(18.45, (57, 56, 55, 54), .45)
# 5 the idea and the plane
banjo(19.85, 21.3, [C1, F1], .24, .4); ding(21.5, .8); spark(21.52); chord(C1 + [67], 21.55, .5, .8, "horn"); drone(21.7, 2.2, .4); roll(22.3, 22.85, .5); chord(F1 + [69], 22.9, .5, .9, "horn"); cym(22.9, .4, 1.0)
# 6 army surplus: parachutes pop up
march(23.5, 26.5, [36, 36, 41, 43], .5, True, .4); tune(23.5, [(0, .4, 79), (.42, .2, 78), (.63, .2, 79), (.84, .5, 84)], "fife", .35); [chute(25.0 + .12 * k, .7) for k in range(5)]; horns([(25.02, G1), (25.5, C1)], .7, .35)
# 7 the willow box
drone(26.65, 7.5, .16); pluck(26.8, 29.6, [57, 60, 63, 60], .3, .45); chew(29.8, 1.2, .8); [low(30.0 + .35 * k, .9, 1.4, 1200) for k in range(3)]; low(31.0, 2.5, .8, 900); chord([54, 57, 60, 63], 31.05, .4, .8, "horn"); squeak(31.4, .5); roll(31.9, 32.5, .4); steps(32.45, 33.2, 6, .4); droop(32.95, (60, 58, 57), .45); chew(33.35, .75, .6)
# 8 the box pops open
[place(mus, pan(I.pluck(F(72 - k), .5, r, .25, .6), 0), 34.3 + k * .14) for k in range(12)]; low(36.0, 4, .5, 600); chute(36.05, .5); spark(36.1); chord(C1 + [67], 36.05, .5, .9, "horn"); cym(36.05, .4, 1.2); banjo(36.5, 37.5, [C1, G1], .16, .45)
# 9 Geronimo
banjo(37.7, 39.3, [F1, C1], .24, .4); squeak(39.1, .5, False); steps(39.4, 40.0, 5, .4); roll(39.75, 40.35, .6); low(40.42, 3, .5, 500); chord([53, 60, 65, 69, 72], 40.45, .6, 1.0, "horn"); cym(40.45, .6, 1.4); crowd(40.5, 1.0, .25); squeak(40.95, .4)
# 10 three drops, then he walks back in
for k, t in enumerate((42.1, 42.85, 43.55)): droop(t - .3, (72 + 2 * k, 66 + 2 * k, 60 + 2 * k), .35); low(t, 3, .6, 600); chute(t + .04, .4); place(mus, pan(I.glock(F(84 + 4 * k), .5, r, .8), .2), t); squeak(t + .12, .35, True, .1)
pluck(44.1, 46.3, [48, 50, 52, 53], .27, .5); steps(45.05, 45.85, 6, .5); low(46.45, 2.2, 1.0, 900); ding(46.6, .5); squeak(46.75, .3)
# 11 seventy-six beavers: the big tune
drone(47.1, 4.0, .25); march(47.2, 51.7, [41, 41, 36, 36, 43, 43, 36, 36], .55, True, .42); tune(47.2, [(0, .4, 77), (.42, .4, 81), (.84, .8, 84), (1.7, .4, 82), (2.1, .4, 81), (2.5, .8, 79), (3.4, .4, 81), (3.8, .6, 84)], "fife", .38); pad(47.2, 4.4, F1, .4); chord(F1 + [69], 48.35, .5, .9, "horn"); cym(48.35, .5, 1.4); crowd(48.4, 1.5, .2); [squeak(49.2 + .37 * k, .25, k % 2 == 0, (-1) ** k * .5) for k in range(6)]
# 12 seventy-five
chord([48, 55, 60, 64, 67, 72], 52.0, .8, 1.0, "horn"); cym(52.0, .6, 1.5); low(52.0, 2.2, .5, 500); spark(52.05); crowd(52.0, 1.6, .4); banjo(52.4, 53.4, [C1], .16, .5)
# 13 three lady beavers
box(53.75, 57.4, [72, 76, 79, 84, 81, 77, 79, 76], .3, .4); pad(53.7, 1.9, F1, .4); pad(55.6, 1.9, C1, .4); [spark(t, (84, 91)) for t in (55.95, 56.25, 56.6)]; [low(56.8 + k * .32, 1.4, .5, 220) for k in range(3)]; squeak(56.95, .5); [low(56.8 + k * .16, .8, 1.0, 900) for k in range(5)]
# 14 one year later
banjo(57.7, 60.6, [C1, F1, C1, G1], .24, .42); tune(57.8, [(0, .4, 79), (.48, .4, 81), (.96, .8, 84), (1.92, .8, 83)], "fife", .35); splash(57.6, 3.0, .16); [low(58.2 + k * .48, .9, 1.7, 1000) for k in range(5)]; ding(60.1, .4)
# 15 sunset, the last flight
[pad(60.85 + i * 1.75, 2.0, ch, .45) for i, ch in enumerate((F1, C1))]; box(61.0, 64.2, [84, 79, 76, 79, 81, 77, 72, 77], .4, .32); [squeak(t, .25, True, p) for t, p in ((62.7, -.4), (62.95, .4))]; [place(mus, pan(I.pluck(F(84 - k), .4, r, .3, .6), 0), 63.35 + k * .09) for k in range(9)]; chord([48, 55, 60, 64, 67, 72], 64.34, .7, 1.0, "horn"); cym(64.34, .6, 1.1); spark(64.4); crowd(64.35, 1.0, .3); chord([36, 48, 55, 60, 64], 65.12, .2, .8)
v, sr = read_wav(HERE + "/voice/voice.wav"); v = resample_poly(v[0], SR // 1000, sr // 1000)[:N]; voice = np.zeros((2, N)); place(voice, pan(v, 0), 0)
env = np.sqrt(np.convolve((mus ** 2).mean(0)[::480], np.hanning(300) / np.hanning(300).sum(), "same")); mus *= np.interp(np.arange(N), np.arange(len(env)) * 480, np.maximum(env, env.max() * .03) ** -.6) # lift the calm passages
vl = integrated(voice); mus *= dbg(vl - 12 - integrated(mus)); sfx *= dbg(vl - 13 - integrated(sfx)); mix = voice + mus + sfx
for _ in range(2): mix = np.tanh(mix * dbg(-14 - integrated(mix)) * 1.1) / 1.1
write_wav(HERE + "/assets/mix.wav", fades(mix, .005, .25)); print("LUFS", round(integrated(mix), 1), "peak dBFS", round(20 * np.log10(np.abs(mix).max()), 1), "sec", mix.shape[1] / SR)
if "-v" in sys.argv: # voice against music+effects, second by second
    e = lambda x: [round(20 * np.log10(np.sqrt((x[:, i * SR // 2:(i + 1) * SR // 2] ** 2).mean()) + 1e-6)) for i in range(2 * N // SR)]
    b = mus + sfx; print("music+fx level per half second", e(b)); print("voice", e(voice))

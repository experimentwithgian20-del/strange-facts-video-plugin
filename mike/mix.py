# soundtrack of the Mike film: original score and effects made with the project's own instruments, under the voice (times in s)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); A = HERE + "/../audio"; os.chdir(A); sys.path.insert(0, A)
src = open("full_mix.py").read().split("# ---- L1 hook")[0]; assert "DUR = 1690 / 30" in src; exec(src.replace("DUR = 1690 / 30", "DUR = 1950 / 30"))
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
for c in (2.8, 9.6, 13.2, 15.07, 20.13, 21.9, 28.67, 32.6, 38.97, 42.83, 50.3, 52.1, 58.27, 60.43): whoosh(c, .5, .35)
# 1 hook: he struts in, then the look at the missing head
chord(C1, 0, .25, .8); banjo(0, 2.2, [C1, G1], .21, .5); steps(.1, 1.7, 5.2, .35); chord([54, 57, 60, 63], 2.34, .5, .9, "horn"); low(2.34, 2, .6, 500); flap(2.34, .6); droop(2.36, (58, 57), .4)
# 2 the farm, Lloyd picks one
banjo(2.9, 9.4, PROG, .24, .42); tune(3.1, [(0, 0, 84), (.48, 0, 88), (.96, 0, 91), (1.92, 0, 89), (2.4, 0, 88), (3.36, 0, 84)], "glock", .35); steps(3.0, 6.6, 3.0, .35); hen(4.1, .35, -.4); hen(6.2, .3, .5, 640); tick(8.02, 0); bagawk(8.92, .5)
# 3 the swing
place(mus, pan(I.timpani(F(38), .5, r), 0), 9.7); [place(mus, pan(I.snare(x * .8, r, .12, buzz=True), .1), t) for t, x in I.snare_roll(9.7, 10.38, .08, .6, r)]; whoosh(10.38, .4, .9); low(10.42, 4, .5, 700); cym(10.42, .5, 1.2); flap(10.5, .7, .6)
pluck(11.0, 11.7, [50, 49], .34, .45); droop(11.3, (57, 56, 55), .4); steps(11.95, 13.0, 5.2, .4); banjo(12.3, 13.1, [C1], .2, .5); spark(12.6, (84, 88, 91))
# 4 sunrise
tune(13.25, [(0, .3, 72), (.3, .15, 76), (.45, .5, 79)], "fife", .45); pad(13.2, 1.9, C1, .4); flap(14.3, .7, .6); chord(C1 + [67], 14.34, .4, .85, "horn"); spark(14.4)
# 5 his name, and milk by eyedropper
banjo(15.15, 20.0, [C1, F1, C1, G1], .24, .4); low(16.2, 1.5, .9, 700); spark(16.22, (79, 84, 88)); [place(sfx, pan(I.pluck(F(m), .7, r, .25, .9), .1), t) for t, m in ((18.62, 91), (18.7, 96), (19.32, 91), (19.4, 98))]; low(19.6, .5, 1.6, 900)
# 6 how?
pluck(20.2, 21.8, [57, 60, 63, 66], .2, .5); [place(sfx, pan(I.glock(F(m), .5, r, .7), p), t) for t, m, p in ((20.45, 76, -.4), (20.68, 79, 0), (21.1, 82, .4))]; steps(20.3, 21.6, 3, .3)
# 7 the scientists
box(21.95, 28.5, [72, 79, 76, 79, 74, 79, 77, 79], .25, .32); pluck(22.0, 28.5, [48, 55, 50, 55], .5, .45); flap(23.4, .5, .4); whoosh(25.3, 1.1, .3); [place(sfx, pan(lp(hp(I.brush(.5, r, .16), 1500), 6000) * .7, .2), t) for t in (25.7, 25.95, 26.2)]; low(27.02, 1.4, .8, 700); ding(27.02, .35)
# 8 the brain stem
pad(28.7, 2.0, [48, 55, 59, 64], .4); spark(29.3, (88, 91, 95, 100)); pad(30.4, 2.1, [53, 57, 60, 64], .4); [low(30.4 + k * 1.1 + d, g, .45, 220) for k in range(2) for d, g in ((0, 2.2), (.22, 1.4))]; flap(31.95, .55, .4); chord(C1, 32.08, .4, .7, "horn")
# 9 the show
march(32.7, 38.8, [36, 36, 41, 41, 43, 43, 36, 36], .55, True, .42); tune(32.75, [(0, .4, 79), (.42, .2, 78), (.63, .2, 79), (.84, .4, 84), (1.68, .4, 79), (2.1, .4, 76), (3.4, .4, 77), (3.8, .2, 76), (4.0, .2, 77), (4.2, .5, 81)], "fife", .32); crowd(33.0, 2.2, .16); [ding(34.95 + k * .1, .45) for k in range(3)]; low(34.95, 1.5, .8, 700); crowd(35.0, 1.6, .25); whoosh(37.75, .5, .7); chord(F1 + [69], 37.92, .5, .9, "horn"); cym(37.92, .5); crowd(37.9, 1.1, .25); [place(sfx, pan(I.snare(.5, r, .06, tune=2.2, snappy=1), p), t) for t, p in ((38.2, -.4), (38.45, .4))]
# 10 bigger and bigger
pluck(39.05, 41.0, [48, 50, 52, 53, 55, 57], .32, .5); [place(mus, pan(I.pluck(F(60 + k), .55, r, .3, .6), 0), 41.1 + k * .1) for k in range(12)]; [low(41.1 + k * .24, .7, .9 - k * .07, 600) for k in range(5)]; low(42.35, 4, .4, 400); ding(42.38, .6); chord([48, 55, 60, 64, 67], 42.38, .45, .9, "horn"); flap(42.4, .5)
# 11 the last night: crickets, a slow music box
[place(sfx, pan(hp(np.sin(2 * np.pi * 4300 * tt_(ns(.035))) * np.hanning(ns(.035)) * .05, 2000), p), t0 + j * .055) for t0, p in ((42.95 + k * .62, (-1) ** k * .5) for k in range(12)) for j in range(3)]
[pad(42.95 + i * 1.85, 2.1, ch, .42) for i, ch in enumerate(([45, 52, 57, 60], [41, 48, 53, 57], [38, 45, 50, 53], [40, 47, 52, 56]))]; box(43.1, 47.3, [81, 76, 72, 76, 79, 76, 72, 69], .46, .3); steps(43.0, 46.0, 2.6, .25); [place(mus, pan(I.pluck(F(m), .4, r, 1.0, .3), 0), t) for t, m in ((48.1, 57), (48.6, 53), (49.1, 50), (49.9, 45))]; place(mus, pan(I.musicbox(F(76), .35, r), .2), 49.3); place(mus, pan(I.musicbox(F(81), .3, r), .3), 49.9)
# 12-13 the statue, the festival, the race
pad(50.35, 1.4, F1, .45); [place(mus, pan(I.snare(x * .7, r, .12, buzz=True), .1), t) for t, x in I.snare_roll(50.8, 51.55, .06, .5, r)]; whoosh(51.75, .6, .8); chord(F1 + [69], 51.6, .6, .95, "horn"); cym(51.6, .6, 1.8); spark(51.66); crowd(51.6, 1.4, .3)
march(52.15, 55.2, [41, 41, 36, 36], .55, True, .4); tune(52.2, [(0, .4, 77), (.4, .4, 81), (.8, .7, 84), (1.6, .4, 82), (2.0, .4, 81), (2.4, .6, 79)], "fife", .35); banjo(55.25, 58.1, [F1, C1, G1, C1], .15, .5); patter(55.5, 58.2, 16, .15, .6, 1100); crowd(55.3, 2.9, .25); low(56.5, 1.4, 1.2, 900); hen(56.9, .3, -.3, 600); hen(57.4, .35, .3, 680); bagawk(57.85, .35, -.2, 600)
# 14 world record
horns([(58.35, F1), (58.6, F1), (58.85, G1)], .6, .2); whoosh(58.95, .4, .5); spark(58.95, (79, 84)); [place(mus, pan(I.snare(x * .7, r, .12, buzz=True), .1), t) for t, x in I.snare_roll(59.1, 59.7, .08, .5, r)]; chord([53, 60, 65, 69, 72], 59.76, .6, .95, "horn"); cym(59.76, .6, 1.4); low(59.76, 2); flap(59.78, .6); crowd(59.76, .9, .35)
# 15 dinner? no: a legend
pluck(60.6, 62.4, [48, 52, 55, 52], .3, .5); ding(61.8, .3); whoosh(62.6, .5, .8); low(62.55, 2.5, .5, 500); flap(62.6, .9, .6); place(sfx, pan(I.glock(F(100), .6, r, 1.6), 0), 62.56); [place(mus, pan(I.snare(x * .7, r, .12, buzz=True), .1), t) for t, x in I.snare_roll(62.7, 63.3, .08, .5, r)]
chord([48, 55, 60, 64, 67, 72], 63.36, .9, 1.0, "horn"); cym(63.36, .7, 1.7); low(63.36, 2.5, .5, 500); spark(63.42); crowd(63.4, 1.5, .3); banjo(63.95, 64.6, [C1], .16, .5); chord([36, 48, 55, 60, 64], 64.68, .2, .8)
v, sr = read_wav(HERE + "/voice/voice.wav"); v = resample_poly(v[0], SR // 1000, sr // 1000)[:N]; voice = np.zeros((2, N)); place(voice, pan(v, 0), 0)
env = np.sqrt(np.convolve((mus ** 2).mean(0)[::480], np.hanning(300) / np.hanning(300).sum(), "same")); mus *= np.interp(np.arange(N), np.arange(len(env)) * 480, np.maximum(env, env.max() * .03) ** -.6) # lift the calm passages
vl = integrated(voice); mus *= dbg(vl - 12 - integrated(mus)); sfx *= dbg(vl - 13 - integrated(sfx)); mix = voice + mus + sfx
for _ in range(2): mix = np.tanh(mix * dbg(-14 - integrated(mix)) * 1.1) / 1.1
write_wav(HERE + "/assets/mix.wav", fades(mix, .005, .25)); print("LUFS", round(integrated(mix), 1), "peak dBFS", round(20 * np.log10(np.abs(mix).max()), 1), "sec", mix.shape[1] / SR)
if "-v" in sys.argv: # voice against music+effects, second by second
    e = lambda x: [round(20 * np.log10(np.sqrt((x[:, i * SR // 2:(i + 1) * SR // 2] ** 2).mean()) + 1e-6)) for i in range(2 * N // SR)]
    b = mus + sfx; print("music+fx level per half second", e(b)); print("voice", e(voice))

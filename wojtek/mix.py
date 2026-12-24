# soundtrack of the Wojtek film: original score and effects made with the project's own instruments, under the voice (times in s)
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); A = HERE + "/../audio"; os.chdir(A); sys.path.insert(0, A)
src = open("full_mix.py").read().split("# ---- L1 hook")[0]; assert "DUR = 1690 / 30" in src; exec(src.replace("DUR = 1690 / 30", "DUR = 2040 / 30"))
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
for c in (4.17, 9.43, 13.47, 16.67, 21.53, 26.7, 39.43, 45.77, 50.33, 53.0, 56.67, 63.1): whoosh(c, .5, .35)
# 1 hook: parade march, salute, promotion
chord(F1, 0, .25, .9); cym(0, .45); march(0, 2.7, [41, 41, 36, 36]); tune(0, [(0, .5, 77), (.5, .25, 77), (.75, .25, 79), (1, .5, 81), (1.5, .5, 84), (2, .5, 82), (2.5, .25, 81)]); low(1.5, .5, 1.2, 900)
horns([(2.75, F1), (3.0, F1)], .6, .2); chord(F1 + [69], 3.38, .6, 1.0, "horn"); cym(3.38, .7); spark(3.4); low(3.38, 2)
# 2-3 Iran: a cub, then a big bear
banjo(4.2, 9.3, PROG, .26, .4); tune(4.4, [(0, 0, 84), (.52, 0, 88), (1.04, 0, 91), (2.08, 0, 89), (2.6, 0, 88)], "glock", .4); spark(8.0); patter(8.0, 9.2, 6, .3, .3, 900)
banjo(9.45, 13.4, [F1, C1, G1, C1], .21, .45); patter(9.5, 10.8, 5, .3, .3, 900); whoosh(11.3, .8, .7); low(11.32, 3); chord(F1, 11.32, .3, .8); spark(12.34, (77, 81, 84, 89))
# 4 wrestling and the salute
march(13.5, 14.8, [43, 38], .65, True, .22); patter(13.5, 14.8, 28, .5, .7, 1100); low(14.9, 4, .5, 500); cym(14.9, .4, .8); droop(15.05, (62, 60), .45); low(15.75, .6, 1.2, 900); chord(F1, 16.14, .3, .8); spark(16.16, (89, 93))
# 5 the ship
place(sfx, pan(I.brass(F(34), 1.3, .55, r, "tuba"), -.2), 16.9); place(sfx, pan(I.brass(F(41), 1.3, .45, r, "tuba"), -.2), 16.9); march(16.8, 20.0, [41, 36, 38, 36], .5, False, .4); tune(17.2, [(0, .4, 72), (.4, .4, 77), (.8, .8, 81), (1.6, .4, 79), (2.0, .4, 77), (2.4, .4, 79)], "fife", .35); steps(16.8, 21.4, 2.6, .3)
n_ = ns(4.8); place(sfx, pan(fades(lp(colored(n_, r, -.6), 900) * (.6 + .4 * np.sin(2 * np.pi * .35 * tt_(n_))) * .25, .4, .5), 0), 16.7); droop(20.4, (65, 64, 63, 60), .5)
# 6 signed up: stamp, rank, number, paybook
pluck(21.6, 26.5, [48, 55, 52, 55, 53, 57, 55, 59], .29, .5); low(22.3, 3.5, .7, 900); chord(C1, 22.32, .3, .8); [(tick(t), chord(ch, t, .16, .5)) for t, ch in ((23.95, C1), (24.95, F1), (25.9, G1))]; low(26.12, .5, 1.2, 900)
# 7 Monte Cassino
for t, ch in ((26.75, [38, 45, 50, 53]), (28.6, [34, 41, 46, 50]), (30.4, [36, 43, 48, 51])): pad(t, 2.0, ch, .6)
[place(mus, pan(I.timpani(F(38), .5, r), 0), 26.8 + k * .92) for k in range(6)]; [place(mus, pan(I.snare(v * .7, r, .12, buzz=True), .1), t) for t, v in I.snare_roll(30.2, 32.2, .06, .5, r)]; engine(26.75, 32.3, .35)
[boom(t, g, p) for t, g, p in ((27.3, .5, -.4), (28.35, .4, .4), (29.2, .6, -.2), (30.3, .45, .5), (31.4, .6, .1))]
# 8 the bear carries the ammo
march(32.4, 37.7, [38, 38, 41, 41, 36, 36, 41, 41], .6, True, .5); horns([(32.45, [50, 57, 62]), (34.4, [53, 60, 65]), (35.36, [55, 62, 67]), (36.4, [57, 64, 69]), (37.16, [60, 65, 69])], .55, .8); steps(34.4, 37.4, 3.4, .9); [boom(t, 1.0, .2) for t in (33.1, 35.45, 37.5)]
# 9 wait...
place(mus, pan(I.glock(F(88), .5, r, 1.4), .2), 37.95); place(mus, pan(I.glock(F(91), .45, r, 1.4), .2), 38.75)
# 10 the argument
pluck(39.5, 45.0, [45, 52, 48, 52, 44, 52, 47, 50], .36, .55); patter(39.5, 40.6, 9, .3, .3, 900); [place(mus, pan(I.pluck(F(m), .5, r, .4, .6), .3), t) for t, m in ((41.4, 76), (41.55, 79), (41.7, 76), (41.85, 79), (43.1, 57), (43.3, 56), (43.5, 55))]; [low(t, 1.6, .9, 700) for t in (45.1, 45.35)]; droop(45.1, (58, 53), .5)
# 11 the badge
march(45.85, 48.2, [41, 41, 36, 36], .5, True, .4); [place(mus, pan(I.snare(v, r, .12, buzz=True), .1), t) for t, v in I.snare_roll(47.1, 48.3, .08, .6, r)]; whoosh(48.45, .5, .8); chord(F1 + [69], 48.5, .7, 1.0, "horn"); cym(48.5, .7, 2.0); place(mus, pan(I.timpani(F(41), .8, r), 0), 48.5); spark(48.6); patter(48.6, 50.2, 18, .3, .15, 6000); march(49.1, 50.2, [41, 36], .5, True, .36)
# 12 corporal
horns([(50.45, F1), (50.75, F1), (51.3, G1)], .6, .28); chord([53, 60, 65, 69, 72], 51.76, .8, .95, "horn"); cym(51.76, .6); low(51.76, 2.4); spark(51.8); low(52.28, .6, 1.2, 900)
# 13-14 the zoo and the old friends
banjo(53.1, 56.5, [F1, C1], .26, .38); tune(53.2, [(0, 0, 81), (.52, 0, 84), (1.04, 0, 89), (2.08, 0, 88), (2.6, 0, 84)], "glock", .35)
[pad(56.7 + i * 1.3, 1.5, ch, .4) for i, ch in enumerate((F1, A1, [58, 62, 65], C1))]; box(56.75, 61.0, [77, 81, 84, 89, 84, 81]); steps(56.7, 57.6, 3.2, .4)
whoosh(61.6, .7, .6); low(62.05, 3.2, .5, 500); patter(62.3, 63.0, 26, .5, .6, 1100); march(61.3, 63.0, [43, 38], .55, True, .22)
# 15 the last salute
pad(63.15, 2.6, F1, .45); box(63.2, 65.3, [77, 81, 84, 81], .3, .28); chord([53, 60, 65, 69], 65.55, 1.0, .6, "horn"); cym(65.55, .4, 2.0); low(65.55, .8, 1.2, 900); pad(65.6, 1.4, [50, 57, 62, 65], .4)
[place(mus, pan(I.snare(v * .6, r, .12, buzz=True), .1), t) for t, v in I.snare_roll(66.0, 66.85, .06, .4, r)]; chord([41, 53, 57, 60, 65, 69], 66.9, .8, .8, "horn"); place(mus, pan(I.timpani(F(41), .7, r), 0), 66.9); cym(66.9, .5, 1.1)
v, sr = read_wav(HERE + "/voice/voice.wav"); v = resample_poly(v[0], SR // 1000, sr // 1000)[:N]; voice = np.zeros((2, N)); place(voice, pan(v, 0), 0)
env = np.sqrt(np.convolve((mus ** 2).mean(0)[::480], np.hanning(300) / np.hanning(300).sum(), "same")); mus *= np.interp(np.arange(N), np.arange(len(env)) * 480, np.maximum(env, env.max() * .03) ** -.6) # lift the calm passages
vl = integrated(voice); mus *= dbg(vl - 12 - integrated(mus)); sfx *= dbg(vl - 13 - integrated(sfx)); mix = voice + mus + sfx
for _ in range(2): mix = np.tanh(mix * dbg(-14 - integrated(mix)) * 1.1) / 1.1
write_wav(HERE + "/assets/mix.wav", fades(mix, .005, .25)); print("LUFS", round(integrated(mix), 1), "peak dBFS", round(20 * np.log10(np.abs(mix).max()), 1), "sec", mix.shape[1] / SR)
if "-v" in sys.argv: # voice against music+effects, second by second
    e = lambda x: [round(20 * np.log10(np.sqrt((x[:, i * SR // 2:(i + 1) * SR // 2] ** 2).mean()) + 1e-6)) for i in range(2 * N // SR)]
    b = mus + sfx; print("music+fx level per half second", e(b)); print("voice", e(voice))

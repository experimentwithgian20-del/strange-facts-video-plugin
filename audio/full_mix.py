# The Emu War, full short (1690 frames = 56.33 s): original score + SFX synthesized with the template's instruments,
# mixed under the voice. Each cue follows the shot plan in src/videos/emu/story.ts (times in seconds).
import numpy as np
from scipy.signal import resample_poly
from dsp import SR, ns, rng, pan, place, dbg, integrated, read_wav, write_wav, colored, lp, hp, bp, fades
import instruments as I

DUR = 1690 / 30
N = ns(DUR)
F = I.m2f
mus, sfx = np.zeros((2, N)), np.zeros((2, N))
r = rng(11)

def chord(ms, t, dur, vel, kind="stab", p=0.0):
    for m in ms: place(mus, pan(I.brass(F(m), dur, vel, r, kind), p), t)

def march(t0, t1, roots, vel=0.7, snare=True, beat=0.5, minor=False):
    """oom-pah: tuba on 1/3, brass stab on 2/4, snare on the off beats"""
    for k in range(int((t1 - t0) / beat)):
        t, root = t0 + k * beat, roots[(k // 2) % len(roots)]
        if k % 2 == 0: place(mus, pan(I.brass(F(root), beat * 0.65, vel, r, "tuba"), -0.1), t)
        else: chord([root + 12 + (3 if minor else 4), root + 19, root + 24], t, beat * 0.35, vel * 0.55, "stab", 0.15)
        if snare and k % 2: place(mus, pan(I.snare(0.5 * vel, r), 0.2), t)

def tune(t0, notes, inst="fife", vel=0.55, p=0.25):
    for t, d, m in notes:
        x = I.fife(F(m), d * 0.9, vel, r) if inst == "fife" else I.glock(F(m), vel, r, 1.2) if inst == "glock" else I.pluck(F(m), vel, r, 0.6, 0.6)
        place(mus, pan(x, p), t0 + t)

def banjo(t0, t1, prog, step=0.21, vel=0.5):
    for k in range(int((t1 - t0) / step)):
        t, ch = t0 + k * step, prog[(k // 8) % len(prog)]
        place(mus, pan(I.pluck(F(ch[k % len(ch)] + 12), vel, r, 0.5, 0.65), 0.3 if k % 2 else -0.2), t)
        if k % 4 == 0: place(mus, pan(I.pluck(F(ch[0] - 12), vel + 0.1, r, 0.7, 0.3), 0), t)
        if k % 2: place(mus, pan(I.brush(0.3, r), 0.1), t)

def droop(t, notes=(67, 66, 65), vel=0.6):  # comedic sad brass
    for i, m in enumerate(notes):
        place(mus, pan(I.brass(F(m), 0.2 if i < len(notes) - 1 else 0.55, vel, r, "horn", fall=-3.0 if i == len(notes) - 1 else 0.0), 0.1), t + i * 0.22)

def whoosh(t, dur=0.6, g=0.5):
    n = ns(dur); w = colored(n, r, -0.5) * np.sin(np.linspace(0, np.pi, n)) ** 2
    place(sfx, pan(lp(hp(w, 300), 3500) * g, 0), t - dur * 0.6)

def patter(t0, t1, rate, g0, g1, cut=1400):
    n = int((t1 - t0) * rate)
    for k in range(n):
        u = k / max(1, n - 1)
        place(sfx, pan(lp(I.brush(0.5, r, 0.12), cut) * (g0 + (g1 - g0) * u), float(r.uniform(-0.6, 0.6))), t0 + (t1 - t0) * k / n + 0.01 * r.standard_normal())

def pop(t, g=0.6):  # cartoon gunshot
    place(sfx, pan(I.snare(g, r, 0.12, tune=1.6, snappy=0.5), float(r.uniform(-0.3, 0.3))), t)

def engine(t0, t1, g=0.35):
    n = ns(t1 - t0); x = lp(colored(n, r, -1.0), 180) * (1 + 0.5 * np.sin(2 * np.pi * 11 * np.arange(n) / SR))
    place(sfx, pan(fades(x * g * 6, 0.3, 0.4), 0), t0)

FC, CG, GC, AM = [53, 57, 60, 65], [48, 55, 60, 64], [55, 59, 62, 67], [57, 60, 64, 69]
PROG = [[48, 55, 60, 64], [53, 57, 60, 65], [55, 59, 62, 67], [48, 55, 60, 64]]

# ---- L1 hook (0-3.15): march + fife, stab + cymbal; "and lost" droop; flash at 4.0 ----
chord([53, 57, 60, 65], 0.0, 0.25, 0.9); place(mus, pan(I.cymbal(0.45, r, 1.4), -0.3), 0.0)
march(0.0, 3.1, [41, 41, 36, 36])
tune(0.0, [(0.0, .5, 77), (.5, .25, 77), (.75, .25, 79), (1.0, .5, 81), (1.5, .5, 77), (2.0, .5, 84), (2.5, .25, 82), (2.75, .25, 81)])
droop(3.15)
place(mus, pan(I.cymbal(0.7, r, 2.2, 1.2), 0), 4.0); whoosh(4.0)
pop(0.6, 0.4)
for t in [86 / 30, 92 / 30, 98 / 30]: place(sfx, pan(lp(I.brush(0.7, r, 0.2), 900), 0.4), t)
# ---- L2-L3 (4.0-12.6): outback banjo, glock melody; herd patter, fence crash, farmers ----
banjo(4.05, 12.6, PROG)
tune(4.0, [(0.2, 0, 84), (0.62, 0, 88), (1.04, 0, 91), (1.88, 0, 89), (2.3, 0, 88), (2.72, 0, 86), (3.56, 0, 84), (3.98, 0, 86), (4.4, 0, 88)], "glock", 0.45, 0.35)
patter(4.3, 9.1, 50, 0.15, 0.75)
patter(9.3, 11.0, 10, 0.4, 0.4, 1000)  # pecking
place(sfx, pan(I.snare(0.7, r, 0.3, tune=0.7, snappy=0.2), 0.2), 10.6); place(sfx, pan(I.cymbal(0.25, r, 0.5, 0.6), 0.2), 10.62)  # fence goes down
whoosh(9.2, 0.4, 0.3); whoosh(11.07, 0.4, 0.3)
# ---- L4 (12.73-16.7): the army arrives: full march, stab on "ten thousand bullets" ----
whoosh(12.73, 0.4, 0.3)
march(12.75, 16.6, [41, 41, 36, 36, 34, 34, 36, 36], 0.8)
tune(12.75, [(0, .5, 77), (.5, .5, 81), (1, .5, 84), (1.5, .5, 89), (2, 1, 88), (3, .5, 86), (3.5, .5, 84)])
for k in range(6): place(sfx, pan(lp(I.brush(0.6, r, 0.15), 800), -0.3), 12.8 + k * 0.5)  # boots
chord([53, 57, 60, 65, 69], 15.9, 0.5, 1.0); place(mus, pan(I.cymbal(0.5, r, 1.6), 0.3), 15.9)
# ---- L5 (16.83-19.0): out of range: the march deflates ----
for i, m in enumerate([41, 40, 39, 38, 36]): place(mus, pan(I.brass(F(m), 0.35, 0.7, r, "tuba"), -0.1), 16.85 + i * 0.4)
patter(16.9, 18.9, 22, 0.35, 0.1)
# ---- L6 (19.1-24.28): ambush: tense plucks + rising roll; the jam at 23.25 ----
whoosh(19.1, 0.5, 0.35)
for k in range(int((23.2 - 19.15) / 0.42)): place(mus, pan(I.pluck(F([45, 45, 48, 44][k % 4]), 0.55, r, 0.6, 0.3), -0.1), 19.15 + k * 0.42)
for t, v in I.snare_roll(21.0, 23.2, 0.08, 0.55, r): place(mus, pan(I.snare(v, r, 0.12, buzz=True), 0.1), t)
patter(19.3, 23.0, 14, 0.2, 0.5, 1100)
place(sfx, pan(I.snare(0.9, r, 0.08, tune=3.5, snappy=0.1), 0.1), 23.25); place(sfx, pan(I.snare(0.6, r, 0.2, tune=0.6, snappy=0.1), 0.1), 23.33)  # click... clunk
droop(23.55, (62, 61, 60), 0.55)
# ---- L7 (24.4-29.22): truck chase: fast oom-pah, engine, bumps, gun pops ----
whoosh(24.4, 0.5, 0.4)
march(24.45, 29.1, [43, 38, 43, 38], 0.65, True, 0.25)
banjo(24.45, 29.1, [[55, 59, 62, 67], [50, 54, 57, 62]], 0.125, 0.4)
engine(24.4, 29.3)
for k in range(10): place(sfx, pan(lp(I.snare(0.5, r, 0.18, tune=0.5, snappy=0.0), 400), 0), 24.6 + k * 0.48)  # bumps
for t in [25.2, 25.35, 25.5, 26.6, 26.75, 27.9, 28.05, 28.2]: pop(t, 0.35)
patter(24.5, 29.1, 30, 0.4, 0.4)
# ---- L8 (29.34-30.54): "Wait..." - silence, one glock question ----
place(mus, pan(I.glock(F(88), 0.5, r, 1.4), 0.2), 29.4); place(mus, pan(I.glock(F(91), 0.45, r, 1.4), 0.2), 29.75)
# ---- L9 (30.66-38.43): golden explanation: warm pad + music-box; shots at the split, scatter ----
whoosh(30.66, 0.6, 0.35)
for i, ch in enumerate([[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]]): place(mus, I.pad([F(m) for m in ch], 2.0, 0.4, r), 30.7 + i * 1.9)
for k in range(int((38.3 - 30.7) / 0.24)): place(mus, pan(I.musicbox(F([72, 76, 79, 84, 79, 76][k % 6]), 0.35, r), 0.3), 30.7 + k * 0.24)
for i, t in enumerate([33.8, 33.92, 34.05, 34.15, 34.3, 34.42, 34.55, 34.7]): pop(t, 0.55)
whoosh(34.35, 0.9, 0.5)
patter(34.1, 38.3, 45, 0.7, 0.2)
# ---- L10 (38.55-43.82): one chicken (cluck blips) then twenty thousand + the car horn ----
banjo(38.6, 43.7, [[48, 55, 60, 64], [55, 59, 62, 67]], 0.15, 0.45)
for k in range(9):
    n = ns(0.09); cl = bp(colored(n, r, 0.0), 700, 1800) * np.hanning(n); place(sfx, pan(cl * 1.4, 0.2), 38.7 + k * 0.27 + 0.05 * (k % 2))
whoosh(40.95, 0.5, 0.35)
engine(40.9, 43.8, 0.3)
place(sfx, pan(I.brass(F(46), 0.22, 0.8, r, "stab"), 0), 42.3); place(sfx, pan(I.brass(F(46), 0.35, 0.8, r, "stab"), 0), 42.6)  # honk honk
patter(41.0, 43.8, 60, 0.6, 0.8)
# ---- L11 (43.94-48.78): December: slow minor march home ----
whoosh(43.94, 0.6, 0.3)
march(43.95, 48.7, [38, 38, 33, 33], 0.5, True, 0.6, True)
tune(43.95, [(0, 1.2, 74), (1.2, .6, 72), (1.8, .6, 70), (2.4, 1.2, 69), (3.6, 1.2, 65)], "fife", 0.4, 0.2)
# ---- L12 (48.9-49.94): luckily: warm major pad ----
place(mus, I.pad([F(m) for m in [53, 57, 60, 65]], 1.2, 0.55, r), 48.9)
# ---- L13 (50.06-51.99): unluckily: droop, glock sparkle on the hat emu ----
droop(50.1, (65, 64, 63, 62), 0.6)
for i, m in enumerate([84, 88, 91, 96]): place(mus, pan(I.glock(F(m), 0.4, r, 1.0), 0.3), 51.1 + i * 0.08)
# ---- L14 (52.11-56.33): coat of arms: fanfare, final chord on "belongs" ----
whoosh(52.11, 0.6, 0.35)
for t, ch in [(52.15, [53, 60, 65]), (52.65, [53, 60, 65]), (53.15, [55, 62, 67]), (53.9, [57, 64, 69]), (54.6, [55, 62, 67])]: chord(ch, t, 0.4, 0.75, "horn")
march(52.15, 55.6, [41, 41, 36, 36], 0.55, True)
chord([41, 53, 57, 60, 65, 69], 55.75, 0.55, 1.0, "horn"); place(mus, pan(I.cymbal(0.7, r, 1.2), 0), 55.75); place(mus, pan(I.timpani(F(41), 0.8, r), 0), 55.75)

# ---- voice (24 kHz mono) -> 48 kHz ----
v, sr = read_wav("../voice/voice.wav")
v = resample_poly(v[0], SR // 1000, sr // 1000)[:N]
voice = np.zeros((2, N)); place(voice, pan(v, 0), 0)

# ---- mix: music ~11 dB under the voice, SFX ~15 dB under it, master -14 LUFS, soft limit ----
vl = integrated(voice)
mus *= dbg(vl - 11 - integrated(mus)); sfx *= dbg(vl - 15 - integrated(sfx))
mix = voice + mus + sfx
mix *= dbg(-14 - integrated(mix))
mix = np.tanh(mix * 1.1) / 1.1
mix = fades(mix, 0.005, 0.25)
write_wav("full_mix.wav", mix)
print(f"{DUR:.2f}s, integrated {integrated(mix):.1f} LUFS, peak {20 * np.log10(np.abs(mix).max()):.1f} dBFS")

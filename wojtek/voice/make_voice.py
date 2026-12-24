# Voice every script line with Kokoro (offline), join with short gaps, write voice.wav + lines.json (line start/end s).
import json, re, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
VOICE, SPEED, GAP = sys.argv[1] if len(sys.argv) > 1 else "am_michael", float(sys.argv[2]) if len(sys.argv) > 2 else 1.1, 0.12
lines = [re.sub(r"^\d+\.\s*", "", l).strip() for l in open("../SCRIPT.md").read().split("\n") if re.match(r"^\d+\.", l)]
k = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
out, meta, t = [], [], 0.08
out.append(np.zeros(int(0.08 * 24000), np.float32))
for l in lines:
    a, sr = k.create(l.replace("…", ",").replace("Wojtek", "Voy-tek"), voice=VOICE, speed=SPEED, lang="en-us")
    nz = np.nonzero(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - 240): nz[-1] + 480]  # trim silence
    meta.append({"text": l, "start": round(t, 3), "end": round(t + len(a) / sr, 3)})
    out += [a, np.zeros(int(GAP * sr), np.float32)]; t += len(a) / sr + GAP
sf.write("voice.wav", np.concatenate(out), 24000)
json.dump(meta, open("lines.json", "w"), indent=1)
w = sum(len(m["text"].split()) for m in meta); print(f"{t:.1f}s, {w} words, {w / t:.2f} words/s")

# word timings for the captions: whisper gives the times, the script gives the spelling -> ../words.json
import json, re, difflib, soundfile as sf, numpy as np
from faster_whisper import WhisperModel
a, sr = sf.read("voice.wav", dtype="float32"); n = int(len(a) * 16000 / sr); a = np.interp(np.arange(n) * sr / 16000, np.arange(len(a)), a).astype(np.float32)
segs, _ = WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(a, word_timestamps=True)
W = [w for s in segs for w in s.words]; norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
out = []
for l in json.load(open("lines.json")):
    T = re.sub("…", "… ", l["text"]).split(); H = [w for w in W if l["start"] - .15 <= (w.start + w.end) / 2 <= l["end"] + .15]
    t = [None] * len(T); m = difflib.SequenceMatcher(None, [norm(x) for x in T], [norm(w.word) for w in H], False)
    for b in m.get_matching_blocks():
        for k in range(b.size): t[b.a + k] = (float(H[b.b + k].start), float(H[b.b + k].end))
    i = 0
    while i < len(T):  # words whisper wrote differently share the gap by length
        if t[i]: i += 1; continue
        j = i
        while j < len(T) and not t[j]: j += 1
        s = t[i - 1][1] if i else l["start"]; e = t[j][0] if j < len(T) else l["end"]; L = [len(x) + 1 for x in T[i:j]]; c = s
        for k in range(i, j): d = (e - s) * L[k - i] / sum(L); t[k] = (c, c + d); c += d
        print("guessed:", T[i:j], round(s, 2), round(e, 2)); i = j
    out += [{"word": x, "start": round(max(l["start"], p[0]), 3), "end": round(min(l["end"], p[1]), 3)} for x, p in zip(T, t)]
assert all(q["start"] >= p["start"] and q["end"] >= q["start"] for p, q in zip(out, out[1:])), "times out of order"
json.dump(out, open("../words.json", "w"), indent=0, ensure_ascii=False); print(len(out), "words; heard:", "".join(w.word for w in W)[:1500])

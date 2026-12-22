"""Generate per-line narration with Kokoro and place each line at a target time.
Usage: python3 narrate.py lines.json out.wav total_seconds [voice] [speed]
lines.json: [{"text": "...", "at": 0.3}, ...]
Prints each line's start and end so captions can be checked."""
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

import os
here = os.path.expanduser('~/.kokoro/')
lines = json.load(open(sys.argv[1]))
out, total = sys.argv[2], float(sys.argv[3])
voice = sys.argv[4] if len(sys.argv) > 4 else 'af_heart'
speed = float(sys.argv[5]) if len(sys.argv) > 5 else 1.05
k = Kokoro(here + 'kokoro-v1.0.int8.onnx', here + 'voices-v1.0.bin')
SR = 24000
buf = np.zeros(int(total * SR) + SR, dtype=np.float32)
cursor = 0.0
times = []
def word_times(text, a, t0, t1):
    """Start time of every word: shared by length plus a pause after punctuation, then snapped to nearby real silences."""
    ws = text.split(); wt = [len(w) + 1.5 for w in ws]; ps = [5 if w[-1] in '.!?,…:;' else 0 for w in ws[:-1]] + [0]
    n = SR // 100; e = np.array([np.abs(a[i * n:(i + 1) * n]).max() for i in range(len(a) // n)]) > 0.03; gaps = []; s = None
    for i, on in enumerate(e):
        if not on and s is None: s = i
        if on and s is not None:
            if s > 3 and i - s >= 9: gaps.append(i / 100)
            s = None
    k = (t1 - t0) / (sum(wt) + sum(ps)); est = []; c = 0
    for w, p in zip(wt, ps): est.append(c * k); c += w + p
    anchor = {0: 0.02}  # word index -> real start
    for i in range(1, len(ws)):
        near = [g for g in gaps if abs(g - est[i]) < 0.35 and g > max(anchor.values()) + 0.1]
        if ps[i - 1] and near: anchor[i] = min(near, key=lambda g: abs(g - est[i]))
    ks = sorted(anchor) + [len(ws)]; at = est + [t1 - t0]; out = []
    for x, y in zip(ks, ks[1:]):
        A = anchor[x]; B = anchor.get(y, t1 - t0)
        for i in range(x, y): out.append([ws[i], round(t0 + A + (B - A) * (at[i] - at[x]) / (at[y] - at[x]), 3)])
    return out
for ln in lines:
    a, sr = k.create(ln['text'], voice=voice, speed=speed, lang='en-gb' if voice.startswith('b') else 'en-us')
    # trim leading/trailing silence
    idx = np.where(np.abs(a) > 0.01)[0]
    if len(idx): a = a[max(0, idx[0] - 600): idx[-1] + 1200]
    start = max(ln['at'], cursor + 0.4)
    i = int(start * SR)
    buf[i:i + len(a)] += a[:len(buf) - i]
    cursor = start + len(a) / SR
    times.append({'words': word_times(ln['text'], a, start, cursor), 'start': start, 'end': cursor})
    print(f"{start:6.2f} -> {cursor:6.2f}  {ln['text']}")
buf = buf[:int(total * SR)]
buf = buf / (np.max(np.abs(buf)) + 1e-9) * 0.9
sf.write(out, buf, SR)
if cursor > total: print('WARNING: narration runs past the end')
json.dump(times, open(os.path.splitext(out)[0] + '.json', 'w'))  # word times for story_captions

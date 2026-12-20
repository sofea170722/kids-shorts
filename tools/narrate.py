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
for ln in lines:
    a, sr = k.create(ln['text'], voice=voice, speed=speed, lang='en-gb' if voice.startswith('b') else 'en-us')
    # trim leading/trailing silence
    idx = np.where(np.abs(a) > 0.01)[0]
    if len(idx): a = a[max(0, idx[0] - 600): idx[-1] + 1200]
    start = max(ln['at'], cursor + 0.4)
    i = int(start * SR)
    buf[i:i + len(a)] += a[:len(buf) - i]
    cursor = start + len(a) / SR
    print(f"{start:6.2f} -> {cursor:6.2f}  {ln['text']}")
buf = buf[:int(total * SR)]
buf = buf / (np.max(np.abs(buf)) + 1e-9) * 0.9
sf.write(out, buf, SR)
if cursor > total: print('WARNING: narration runs past the end')

"""Generate per-line narration with Kokoro and place each line at a target time.
Usage: python3 narrate.py lines.json out.wav total_seconds [voice] [speed]
lines.json: [{"text": "But the sky goes *dark*.", "at": 0.3, "mood": "worried"}, ...]
  "gap" instead of "at" (long films): the line starts that many seconds after the one before it.
  mood (optional): one of MOODS below. *stars* around a word stress it. "strength" (optional, default 1) scales the feeling of that line;
  the environment variable EXPRESSION scales the whole script (default 1.6, the strong version the owner chose on 2026-12-24). Same voice always; only melody, pace and loudness change.
Prints each line's start and end so captions can be checked."""
import os, sys, json, numpy as np, soundfile as sf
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
# pitch shift (semitones), melody range (x), speed (x), loudness (dB), glide on the last syllables (semitones)
MOODS = {
    'neutral':   (0.0, 1.15, 1.00,  0.0,  0.0),
    'curious':   (0.8, 1.30, 0.97,  0.0,  2.5),
    'excited':   (1.8, 1.45, 1.06,  1.5,  0.5),
    'surprised': (2.2, 1.55, 1.00,  1.5,  1.5),
    'proud':     (1.2, 1.40, 1.00,  1.0, -0.5),
    'playful':   (1.0, 1.40, 1.02,  0.0,  0.8),
    'worried':   (0.4, 1.10, 0.92, -1.5, -0.8),
    'sad':       (-1.2, 0.80, 0.88, -2.0, -1.5),
    'secret':    (-0.8, 0.90, 0.88, -4.0, -0.5),
    'sleepy':    (-1.6, 0.75, 0.82, -3.0, -1.5),
}
EXPRESSION = float(os.environ.get('EXPRESSION', 1.6))
def express(a, mood, strength, words, stressed):
    """Reshape the melody of one spoken line (Praat overlap-add, keeps the voice itself). Returns audio and a function old time -> new time."""
    import parselmouth
    from parselmouth.praat import call
    sh, rg, _, db, end = MOODS[mood]; sh *= strength; rg = 1 + (rg - 1) * strength; db *= strength; end *= strength
    dur = len(a) / SR; snd = parselmouth.Sound(a.astype(np.float64), SR); man = call(snd, 'To Manipulation', 0.01, 100, 500); pt = call(man, 'Extract pitch tier')
    P = [(call(pt, 'Get time from index', i), call(pt, 'Get value at index', i)) for i in range(1, call(pt, 'Get number of points') + 1)]
    spans = [(words[i], words[i + 1] if i + 1 < len(words) else dur) for i in stressed]
    if len(P) > 3:
        med = float(np.median([f for _, f in P])); last = P[-1][0]; g = min(0.4, last * 0.45); new = call('Create PitchTier', 'p', 0, dur)
        for t, f in P:
            st = float(np.clip(12 * np.log2(f / med), -7, 7)) * rg + sh + end * np.clip((t - last + g) / g, 0, 1) ** 1.5
            for x, y in spans:
                if x <= t < y: st += 1.8 * strength * np.sin(np.pi * (t - x) / (y - x)) ** 0.7
            call(new, 'Add point', t, float(np.clip(med * 2 ** (st / 12), 110, 470)))
        call([man, new], 'Replace pitch tier')
    warp = [(0.0, 0.0)]
    if spans:  # stressed words also last a little longer
        dt = call('Create DurationTier', 'd', 0, dur); k = 1 + 0.16 * strength; new_t = 0.0; pos = 0.0; call(dt, 'Add point', 0, 1)
        for x, y in spans:
            call(dt, 'Add point', max(0.0005, x - 0.005), 1); call(dt, 'Add point', x + 0.005, k); call(dt, 'Add point', max(x + 0.006, y - 0.005), k); call(dt, 'Add point', y + 0.005, 1)
            new_t += x - pos; warp.append((x, new_t)); new_t += (y - x) * k; warp.append((y, new_t)); pos = y
        call([man, dt], 'Replace duration tier'); warp.append((dur, new_t + dur - pos))
    else: warp.append((dur, dur))
    b = call(man, 'Get resynthesis (overlap-add)').values[0] * 10 ** (db / 20); xs, ys = zip(*warp)
    return b.astype(np.float32), lambda t: float(np.interp(t, xs, ys))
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
        for i in range(x, y): out.append([ws[i][0] if len(ws[i]) == 2 and ws[i][1] == ',' else ws[i], round(t0 + A + (B - A) * (at[i] - at[x]) / (at[y] - at[x]), 3)])
    return out
for ln in lines:
    mood = ln.get('mood'); strength = float(ln.get('strength', 1)) * EXPRESSION; text = ln['text'].replace('*', '')
    stressed = [i for i, w in enumerate(ln['text'].split()) if '*' in w]; sp = speed * (1 + (MOODS[mood][2] - 1) * strength) if mood else speed
    spoken = text
    for x, y in ln.get('say', {}).items(): spoken = spoken.replace(x, y)  # "say": {"palindrome": "pallindrome"} fixes how a word is spoken; captions keep the real spelling
    a, sr = k.create(spoken, voice=voice, speed=sp, lang='en-gb' if voice.startswith('b') else 'en-us')
    # trim leading/trailing silence
    idx = np.where(np.abs(a) > 0.01)[0]
    if len(idx): a = a[max(0, idx[0] - 600): idx[-1] + 1200]
    wt = word_times(text, a, 0, len(a) / SR)
    if mood or stressed:
        a, warp = express(a, mood or 'neutral', strength, [t for _, t in wt], stressed); wt = [[w, warp(t)] for w, t in wt]
    start = cursor + ln['gap'] if 'gap' in ln else max(ln['at'], cursor + 0.4)  # long films use "gap": seconds of quiet before the line
    i = int(start * SR)
    buf[i:i + len(a)] += a[:len(buf) - i]
    cursor = start + len(a) / SR
    times.append({'words': [[w, round(start + t, 3)] for w, t in wt], 'start': start, 'end': cursor})
    print(f"{start:6.2f} -> {cursor:6.2f}  [{mood or '-'}] {ln['text']}")
buf = buf[:int(total * SR)]
buf = buf / (np.max(np.abs(buf)) + 1e-9) * 0.9
sf.write(out, buf, SR)
if cursor > total: print('WARNING: narration runs past the end')
json.dump(times, open(os.path.splitext(out)[0] + '.json', 'w'))  # word times for story_captions

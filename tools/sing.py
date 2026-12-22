"""Make the channel voice (Kokoro af_heart) SING: each word is spoken by Kokoro, then the WORLD vocoder
re-pitches it to melody notes and stretches it to the beat. Same voice, sung.
Usage: python3 sing.py song.json out.wav [voice] [total_seconds]
song.json: {"bpm": 100, "start": 0.5, "key": 0,
            "notes": [["A", "C5", 1], ["is", "C5", 0.5], ["for", "D5", 0.5], ["ap-ple", "E5 E5", "1 1"], ["-", null, 1], ...]}
  each note: [word, pitch(es), beats]; a word with several syllables takes several pitches/beat lengths (space separated);
  ["-", null, beats] is a rest. "key" transposes in semitones. Prints when each line starts (for captions)."""
import sys, json, numpy as np, soundfile as sf, pyworld as pw, os
from kokoro_onnx import Kokoro
SR = 24000
NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def hz(n, key=0):
    m = NOTE[n[0]] + (1 if '#' in n else -1 if n[1:2] == 'b' else 0) + 12 * (int(n[-1]) + 1) + key
    return 440 * 2 ** ((m - 69) / 12)
song = json.load(open(sys.argv[1])); out = sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else 'af_heart'
k = Kokoro(os.path.expanduser('~/.kokoro/kokoro-v1.0.int8.onnx'), os.path.expanduser('~/.kokoro/voices-v1.0.bin'))
beat = 60 / song['bpm']; key = song.get('key', 0); cache = {}
def speak(w):
    if w not in cache:
        a, _ = k.create(w.replace('-', ''), voice=voice, speed=0.9, lang='en-us'); a = a.astype(np.float64)
        i = np.where(np.abs(a) > 0.012)[0]; a = a[max(0, i[0] - 240): i[-1] + 480] if len(i) else a
        f0, t = pw.harvest(a, SR, f0_floor=80, f0_ceil=600, frame_period=5.0)
        cache[w] = (f0, pw.cheaptrick(a, f0, t, SR), pw.d4c(a, f0, t, SR))
    return cache[w]
def sing(w, pitches, beats, t0):
    f0, sp, ap = speak(w); n = len(f0); fp = 0.005
    total = sum(beats) * beat * 0.92                         # small gap before the next word
    v = np.where(f0 > 0)[0]; on = v[0] if len(v) else 0; off = v[-1] + 1 if len(v) else n
    on_f = min(on, int(0.12 / fp)); tail = n - off        # keep consonants at natural speed
    mid = max(1, int(total / fp) - on_f - tail)
    idx = np.concatenate([np.arange(on_f) + (on - on_f), np.linspace(on, max(on, off - 1), mid), np.arange(off, n)]).astype(int)
    idx = np.clip(idx, 0, n - 1); F, S, A = f0[idx].copy(), sp[idx], ap[idx]
    # target pitch per frame: split the voiced part among the syllables by beat length
    cum = np.cumsum([0] + list(beats)) / sum(beats); tgt = np.zeros(len(idx)); seg = np.arange(len(idx)) - on_f
    for j, p in enumerate(pitches):
        a, b = int(cum[j] * mid), int(cum[j + 1] * mid); tgt[(seg >= a) & (seg < b)] = hz(p, key)
    tgt[seg < 0] = hz(pitches[0], key); tgt[seg >= mid] = hz(pitches[-1], key)
    sm = np.convolve(np.pad(tgt, 6, mode='edge'), np.ones(13) / 13, mode='valid')     # gentle glide between notes
    tt = np.arange(len(idx)) * fp; vib = 1 + 0.012 * np.sin(2 * np.pi * 5.5 * tt) * np.clip((tt - 0.25) / 0.2, 0, 1)
    F = np.where(F > 0, sm * vib, 0)
    y = pw.synthesize(F, S, A, SR, frame_period=5.0)
    fade = min(len(y), 240); y[-fade:] *= np.linspace(1, 0, fade)
    return y
t = song.get('start', 0.5); parts = []; log = []
for w, p, b in song['notes']:
    bs = [float(x) for x in str(b).split()]
    if w == '-' or p is None: t += sum(bs) * beat; continue
    if w.startswith('|'): log.append((t, w[1:].strip())); w = w[1:].strip().split()[0]   # "|line text" marks a caption line
    parts.append((t, sing(w, p.split(), bs, t))); t += sum(bs) * beat
total = float(sys.argv[4]) if len(sys.argv) > 4 else t + 1
buf = np.zeros(int(total * SR) + SR)
for s, y in parts: i = int(s * SR); buf[i:i + len(y)] += y[:len(buf) - i]
buf = buf[:int(total * SR)]; buf = buf / (np.max(np.abs(buf)) + 1e-9) * 0.9
sf.write(out, buf.astype(np.float32), SR); print(f'sung {len(parts)} words, ends at {t:.2f}s')
for s, l in log: print(f'{s:6.2f}  {l}')

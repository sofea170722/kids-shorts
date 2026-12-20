"""Music bed + sound effects. Usage: python3 music.py DURATION sfx.json out.wav [seed]
sfx.json: [["pop", 1.8], ["whoosh", 3.25], ["ding", 31.6], ["shimmer", 16.8], ["tick", 29.2], ["bonk", 23.4]]
seed changes the melody so episodes don't all sound the same."""
import numpy as np, wave, sys, json

SR, DUR = 44100, float(sys.argv[1])
SEED = int(sys.argv[4]) if len(sys.argv) > 4 else 3
N = int(SR * DUR)
out = np.zeros(N)
rng = np.random.default_rng(SEED)

def add(sig, t0, gain=1.0):
    i = int(t0 * SR); j = min(N, i + len(sig))
    if i < N: out[i:j] += gain * sig[:j - i]

def tone(f, d, decay=6.0, harm=(1.0, 0.0, 0.25, 0.0, 0.08)):
    t = np.arange(int(d * SR)) / SR
    s = sum(a * np.sin(2 * np.pi * f * (k + 1) * t) for k, a in enumerate(harm) if a)
    env = np.exp(-decay * t) * np.minimum(1, t * 400)
    return s * env

def midi(m): return 440 * 2 ** ((m - 69) / 12)

BPM = 112; beat = 60 / BPM
chords = [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]  # C G Am F
mel = list(rng.choice([72, 74, 76, 79, 81], 16)) if SEED != 3 else [72, 76, 79, 76, 74, 71, 74, 79, 72, 76, 81, 79, 77, 76, 74, 72]
bar = 4 * beat
nbars = int(DUR / bar) + 1
for b in range(nbars):
    t0 = b * bar
    ch = chords[b % 4]
    add(tone(midi(ch[0] - 24), bar * 0.9, decay=2.5, harm=(1, 0.3, 0.1)), t0, 0.22)
    add(tone(midi(ch[0] - 24), beat, decay=4, harm=(1, 0.3)), t0 + 2 * beat, 0.16)
    for k in range(4):  # marimba chord stabs on off-beats
        for n in ch:
            add(tone(midi(n), 0.4, decay=10), t0 + k * beat + beat / 2, 0.045)
    for k in range(4):  # melody (two notes per beat, sparse)
        m = mel[(b * 4 + k) % len(mel)]
        add(tone(midi(m), 0.5, decay=7, harm=(1, 0, 0.4, 0, 0.15)), t0 + k * beat, 0.09)
        if k % 2 == 1:
            add(tone(midi(m + 2), 0.3, decay=9), t0 + k * beat + beat / 2, 0.06)
    for k in range(8):  # shaker
        n = rng.standard_normal(int(0.05 * SR)) * np.exp(-np.arange(int(0.05 * SR)) / SR * 80)
        add(np.diff(n, prepend=0), t0 + k * beat / 2, 0.05 if k % 2 else 0.03)

# keep music quieter so a voiceover fits on top
out *= 0.8

def pop():
    t = np.arange(int(0.18 * SR)) / SR
    f = 300 + 900 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 22)

def whoosh(d=0.6, up=True):
    n = rng.standard_normal(int(d * SR))
    k = np.linspace(0, 1, len(n)); env = np.sin(np.pi * k) ** 2
    # crude band sweep: smooth noise with varying window
    sm = np.convolve(n, np.ones(8) / 8, mode='same')
    return (n - sm) * env * 0.6

def ding(f=1320):
    return tone(f, 1.2, decay=3, harm=(1, 0, 0.5, 0, 0.3, 0, 0.2))

def shimmer():
    s = np.zeros(int(1.0 * SR))
    for i, m in enumerate([84, 88, 91, 96, 100]):
        tt = tone(midi(m), 0.6, decay=6); j = int(i * 0.08 * SR)
        s[j:j + len(tt)] += tt[:len(s) - j]
    return s

def tick(): return tone(1800, 0.08, decay=60, harm=(1,))

FX = {'pop': (pop, 0.55), 'whoosh': (lambda: whoosh(0.6), 0.6), 'ding': (lambda: ding(1320), 0.4),
      'shimmer': (shimmer, 0.33), 'tick': (tick, 0.5), 'bonk': (lambda: tone(220, 0.5, decay=5, harm=(1, 0.5)), 0.3)}
for name, t0 in json.load(open(sys.argv[2])):
    fn, g = FX[name]; add(fn(), t0, g)

fade = np.ones(N); fl = int(1.5 * SR); fade[-fl:] = np.linspace(1, 0, fl)
out *= fade
out = out / np.max(np.abs(out)) * 0.89
pcm = (out * 32767).astype(np.int16)
with wave.open(sys.argv[3], 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

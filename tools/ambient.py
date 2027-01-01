"""Calm film music for long documentaries: slow warm chords, soft bells, deep hum and sea sounds. Usage: python3 ambient.py DURATION cues.json out.wav [seed]
cues.json: {"mood": [[t, 0..1], ...]  (0 = bright and sunny, 1 = deep, dark and slow), "sfx": [["ping", t], ["bubbles", t], ["whoosh", t], ["thump", t], ["shine", t], ["snap", t], ["squeak", t], ["splash", t], "roar", "horn", "chirp", "cluck"]}"""
import sys, json, wave, numpy as np
SR = 44100; DUR = float(sys.argv[1]); Q = json.load(open(sys.argv[2])); N = int(SR * DUR); rng = np.random.default_rng(int(sys.argv[4]) if len(sys.argv) > 4 else 5); out = np.zeros(N + SR * 12, np.float32)
mt, mv = zip(*Q['mood']); mood = lambda t: float(np.interp(t, mt, mv)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(s, t, g=1.0):
    i = int(t * SR); s = s[:len(out) - i]; out[i:i + len(s)] += (g * s).astype(np.float32)
def pad(m, d, bright):
    t = np.arange(int(d * SR)) / SR; f = hz(m); e = np.clip(t / 2.2, 0, 1) * np.clip((d - t) / 2.6, 0, 1); e = e * e * (3 - 2 * e); s = 0
    for det in (-0.0016, 0.0019): s = s + sum(a * np.sin(2 * np.pi * f * k * (1 + det) * t + k) for k, a in ((1, 1), (2, 0.35 * bright), (3, 0.16 * bright)))
    return s * e * (1 + 0.12 * np.sin(2 * np.pi * 0.23 * t))
def bell(m, d=3.2, g=1.0): t = np.arange(int(d * SR)) / SR; f = hz(m); return g * np.minimum(1, t * 250) * (np.sin(2 * np.pi * f * t) * np.exp(-1.6 * t) + 0.3 * np.sin(2 * np.pi * f * 2.01 * t) * np.exp(-3 * t) + 0.12 * np.sin(2 * np.pi * f * 3.98 * t) * np.exp(-6 * t))
A = [[48, 55, 64, 67, 71], [45, 52, 60, 64, 67], [41, 53, 60, 64, 69], [43, 55, 62, 67, 71]]; B = [[45, 52, 57, 60, 64], [41, 48, 57, 60, 67], [38, 50, 57, 62, 65], [40, 52, 55, 59, 64]]
t = 0; i = 0
while t < DUR:
    m = mood(t); ch = (B if m > 0.5 else A)[i % 4]; d = 7.2 + 1.6 * m
    for j, n in enumerate(ch): add(pad(n, d + 2.4, 1 - 0.6 * m), t, 0.07 if j else 0.12)
    sc = [n + 12 for n in ch[1:]] + [n + 24 for n in ch[2:4]]; k = int(round(7 - 4 * m)); last = None
    for q in range(k):
        n = int(rng.choice([x for x in sc if x != last])); last = n; b = t + d * q / k + 0.02 * rng.random(); g = 0.085 * (1 - 0.3 * m); s = bell(n, 3.2, g); add(s, b); add(s, b + 0.42, 0.35); add(s, b + 0.84, 0.14)
    t += d; i += 1
T = np.arange(N) / SR; M = np.interp(T, mt, mv); hum = np.sin(2 * np.pi * 49 * T) + 0.5 * np.sin(2 * np.pi * 73.6 * T + np.sin(T * 0.4)); out[:N] += (0.05 * M * hum * (0.7 + 0.3 * np.sin(2 * np.pi * 0.07 * T))).astype(np.float32)
def lp(x, k): c = np.cumsum(np.insert(x, 0, 0)); y = (c[k:] - c[:-k]) / k; return np.pad(y, (0, len(x) - len(y)))
noise = lp(rng.standard_normal(N), 90); out[:N] += (0.5 * noise * (0.55 + 0.45 * np.sin(2 * np.pi * 0.11 * T)) * (1 - 0.55 * M)).astype(np.float32)
def fx(n):
    if n == 'ping': t = np.arange(int(2.6 * SR)) / SR; s = np.sin(2 * np.pi * 1180 * t) * np.exp(-2.4 * t) * np.minimum(1, t * 90); r = s.copy(); r[int(.7 * SR):] += 0.35 * s[:-int(.7 * SR)]; return 0.16 * r
    if n == 'bubbles':
        s = np.zeros(int(2.4 * SR))
        for _ in range(26): d = rng.uniform(0.04, 0.1); t = np.arange(int(d * SR)) / SR; f0 = rng.uniform(380, 1100); q = np.sin(2 * np.pi * (f0 * t + f0 * 3.2 * t * t)) * np.sin(np.pi * t / d) ** 2; j = int(rng.uniform(0, 2.2) * SR); s[j:j + len(q)] += rng.uniform(0.2, 1) * q
        return 0.13 * s
    if n == 'whoosh': k = int(1.5 * SR); return 1.3 * lp(rng.standard_normal(k), 14) * np.sin(np.pi * np.arange(k) / k) ** 2
    if n == 'splash': k = int(1.6 * SR); u = np.arange(k) / SR; return 1.1 * lp(rng.standard_normal(k), 5) * np.minimum(1, u * 40) * np.exp(-3.2 * u)
    if n == 'thump': t = np.arange(int(1.2 * SR)) / SR; return 0.6 * np.sin(2 * np.pi * (52 * t + 9 * (1 - np.exp(-9 * t)))) * np.exp(-5 * t)
    if n == 'snap': t = np.arange(int(0.3 * SR)) / SR; return 0.5 * (rng.standard_normal(len(t)) * np.exp(-90 * t) + np.sin(2 * np.pi * 190 * t) * np.exp(-22 * t))
    if n == 'squeak': t = np.arange(int(0.35 * SR)) / SR; return 0.16 * np.sin(2 * np.pi * (1300 * t + 900 * t * t)) * np.sin(np.pi * t / 0.35) ** 2
    if n == 'roar': t = np.arange(int(1.9 * SR)) / SR; f = 95 - 28 * t; ph = 2 * np.pi * np.cumsum(f * (1 + 0.05 * np.sin(2 * np.pi * 27 * t))) / SR; s = sum(np.sin(k * ph) / k for k in range(1, 12)); return 0.26 * np.tanh(1.5 * s + 2.5 * lp(rng.standard_normal(len(t)), 10)) * np.clip(t / 0.18, 0, 1) * np.clip((1.9 - t) / 0.9, 0, 1)
    if n == 'horn': t = np.arange(int(1.8 * SR)) / SR; f = 98 + 20 * np.clip((t - 0.55) / 0.3, 0, 1) - 14 * np.clip((t - 1.2) / 0.5, 0, 1); ph = 2 * np.pi * np.cumsum(f * (1 + 0.006 * np.sin(2 * np.pi * 5 * t))) / SR; return 0.22 * sum(a * np.sin(k * ph) for k, a in ((1, 1), (2, .7), (3, .5), (4, .3), (5, .15))) * np.clip(t / 0.15, 0, 1) * np.clip((1.8 - t) / 0.5, 0, 1)
    if n == 'chirp':
        s = np.zeros(int(1.3 * SR))
        for q, (f0, f1, d) in enumerate([(3200, 4300, .09), (4200, 3300, .1), (3500, 4700, .08), (4600, 3600, .12), (3900, 4400, .1)]): t = np.arange(int(d * SR)) / SR; x = np.sin(2 * np.pi * (f0 * t + (f1 - f0) * t * t / d / 2)) * np.sin(np.pi * t / d) ** 2; j = int(q * 0.19 * SR); s[j:j + len(x)] += x
        return 0.09 * s
    if n == 'cluck':
        s = np.zeros(int(1.1 * SR))
        for q, (at_, f0, d) in enumerate([(0, 420, .07), (.2, 440, .07), (.38, 430, .07), (.56, 620, .24)]): t = np.arange(int(d * SR)) / SR; ph = 2 * np.pi * (f0 * t + f0 * 0.8 * t * t); x = sum(np.sin(k * ph) / k for k in range(1, 6)) * np.sin(np.pi * t / d) ** 1.2; j = int(at_ * SR); s[j:j + len(x)] += x
        return 0.12 * s
    if n == 'shine':
        s = np.zeros(int(3.4 * SR))
        for q, m in enumerate([76, 79, 83, 86, 91]): b = bell(m, 2.6, 0.09); j = int(q * 0.11 * SR); s[j:j + len(b)] += b[:len(s) - j]
        return s
for n, t in Q['sfx']: add(fx(n), t)
x = out[:N]; f = np.ones(N, np.float32); f[-4 * SR:] = np.linspace(1, 0, 4 * SR); f[:SR // 2] = np.linspace(0, 1, SR // 2); x = x * f; x = x / np.abs(x).max() * 0.85
with wave.open(sys.argv[3], 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())

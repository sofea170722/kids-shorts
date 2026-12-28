"""Adds pouring, hose and splash sounds to the music bed."""
import numpy as np, soundfile as sf
a, SR = sf.read('m0.wav'); a = a if a.ndim == 1 else a.mean(1); r = np.random.default_rng(4)
def lp(x, k): c = np.cumsum(np.insert(x, 0, 0)); y = (c[k:] - c[:-k]) / k; return np.pad(y, (0, len(x) - len(y)))
def noise(t0, t1, k, g, wob=9):
    n = int((t1 - t0) * SR); u = np.arange(n) / SR; x = lp(r.standard_normal(n), k); x /= np.abs(x).max(); e = np.minimum(1, u * 9) * np.minimum(1, (t1 - t0 - u) * 7); i = int(t0 * SR); a[i:i + n] += g * x * e * (1 + .35 * np.sin(2 * np.pi * wob * u))
def bub(t0, t1, step, g):
    t = t0
    while t < t1:
        d = r.uniform(.05, .11); q = np.arange(int(d * SR)) / SR; f = r.uniform(420, 1000); i = int(t * SR); a[i:i + len(q)] += g * np.sin(2 * np.pi * (f * q + 3 * f * q * q)) * np.sin(np.pi * q / d) ** 2; t += step * r.uniform(.6, 1.4)
P = np.abs(a).max()
noise(16.95, 17.75, 6, .16 * P); noise(17.4, 19.9, 5, .22 * P); bub(17, 20, .1, .10 * P); noise(22.75, 26, 6, .09 * P, 17); noise(23.5, 28.7, 30, .12 * P, .7); bub(26, 28.7, .12, .10 * P); bub(38.3, 40.6, .08, .13 * P); noise(42.15, 43.35, 6, .15 * P)
sf.write('music.wav', a / np.abs(a).max() * .85, SR)

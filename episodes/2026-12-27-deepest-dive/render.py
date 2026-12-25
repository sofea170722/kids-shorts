"""Titles, name labels, depth gauge and subtitles over the 3D film (1920x1080). In the work folder: python3 render.py still t.. | part START END in.mp4 out.mp4"""
import sys, json, math, subprocess, os
sys.path.insert(0, '../../tools')
import cairocffi as cairo, numpy as np
from PIL import Image
from kit import text, clamp, ease_io as io, ease_out_back as back, hexc
W, H, FPS = 1920, 1080, 30
TM = json.load(open(os.environ.get('TIMING', 'timing.json'))); L = TM['L']; WD = TM['W']
at = lambda k: L[k][0]; end = lambda k: L[k][1]; k01 = lambda t, a, b: io(clamp((t - a) / (b - a)))
win = lambda t, a, b, e=0.4: k01(t, a, a + e) * (1 - k01(t, b - e, b))
def depth(t):
    d = TM['D']
    if t <= d[0][0]: return 0
    for a, b in zip(d, d[1:]):
        if t < b[0]: return a[1] + (b[1] - a[1]) * io(clamp((t - a[0]) / max(0.01, b[0] - a[0])))
    return d[-1][1]
LAB = [('b2', 'SEA TURTLE', 'breathes air'), ('b3', 'PLANKTON', 'tiny, drifting life'), ('c3', 'LANTERNFISH', 'glows in the dark'), ('c8', 'BARRELEYE FISH', 'about 600 to 800 m'), ('d6', 'ANGLERFISH', 'the light is on her head'), ('e1', 'HYDROTHERMAL VENT', 'a hot spring under the sea'), ('e3', 'GIANT TUBE WORMS', 'no mouth, no stomach'), ('f1', "CUVIER'S BEAKED WHALE", 'deepest dive recorded: 2,992 m'), ('f5', 'MARINE SNOW', 'dinner from above'), ('g1', 'THE TITANIC', 'sank in 1912, found in 1985'), ('h3', 'DUMBO OCTOPUS', 'the deepest-living octopus'), ('h6', 'SEA CUCUMBER', 'an animal, not a salad'), ('i4', 'SNAILFISH', 'filmed at 8,336 m, a record'), ('j3', 'THE TRIESTE', 'first people here, 1960'), ('j6', 'AMPHIPODS', 'little hoppers of the deep')]
def left(c, s, x, y, size, fill='#FFFFFF', alpha=1.0, stroke='#0B1238'):
    c.save(); c.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); c.move_to(x, y); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(size * 0.18); c.set_source_rgba(*hexc(stroke)[:3], alpha); c.stroke_preserve(); c.set_source_rgba(*hexc(fill)[:3], alpha); c.fill(); c.restore()
def rr(c, x, y, w, h, r): c.new_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def gauge(c, t):
    a = k01(t, at('a7') - 0.3, at('a7') + 0.4) * (1 - k01(t, end('k6'), end('k6') + 0.6))
    if a <= 0: return
    d = depth(t); x, y0, y1 = 1812, 150, 800; y = y0 + (y1 - y0) * d / 10935; big = 1 + 0.22 * win(t, at('a7'), end('a7') + 0.4)
    c.push_group(); rr(c, x - 13, y0 - 13, 26, y1 - y0 + 26, 13); c.set_source_rgba(0.03, 0.05, 0.18, 0.6); c.fill()
    g = cairo.LinearGradient(0, y0, 0, y1)
    for f, q in [(0, '#8df1ff'), (0.03, '#2f9ddb'), (0.09, '#17498f'), (0.3, '#0e2460'), (1, '#1a1250')]: g.add_color_stop_rgba(f, *hexc(q)[:3], 1)
    rr(c, x - 7, y0 - 7, 14, y1 - y0 + 14, 7); c.set_source(g); c.fill()
    for m in range(0, 11): c.rectangle(x + 16, y0 + (y1 - y0) * m * 1000 / 10935 - 1.5, 14 if m % 5 else 24, 3); c.set_source_rgba(1, 1, 1, 0.65); c.fill()
    c.new_path(); c.arc(x, y, 17, 0, 6.2832); c.set_source_rgb(*hexc('#FFC91F')[:3]); c.fill_preserve(); c.set_line_width(5); c.set_source_rgb(*hexc('#0B1238')[:3]); c.stroke()
    n = int(round(d)) if d < 200 else int(round(d / 5) * 5) if not any(abs(d - q) < 1 for _, q in TM['D']) else int(round(d)); s = f'{n:,} m'
    c.save(); c.translate(1790, y0 - 78); c.scale(big, big); text(c, s, -10, 0, 52, fill='#FFE14D', stroke='#0B1238', maxw=230); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(a)
VO = []
def split(g):  # one subtitle: up to 50 letters; longer sentences are cut near the middle, best after a comma
    n = sum(len(w) + 1 for w, _ in g)
    if n <= 50: return [g]
    best = min(range(1, len(g)), key=lambda i: abs(sum(len(w) + 1 for w, _ in g[:i]) - n / 2) - (14 if g[i - 1][0][-1] in ',:' else 0) - (4 if g[i][0] in ('and', 'that', 'to', 'in', 'on', 'of', 'like', 'because', 'before', 'for', 'at', 'about') else 0))
    return split(g[:best]) + split(g[best:])
for k in L:
    ss, g = [], []
    for w, s in WD[k]:
        g.append((w, s))
        if w[-1] in '.?!' : ss.append(g); g = []
    if g: ss.append(g)
    size = lambda x: sum(len(w) + 1 for w, _ in x); m = []
    for g in ss:  # very short sentences share a line with their neighbour
        if m and min(size(m[-1]), size(g)) < 22 and size(m[-1]) + size(g) <= 50 and '...' not in m[-1][-1][0]: m[-1] = m[-1] + g
        else: m.append(g)
    for g in m: VO += [[x, 0, end(k)] for x in split(g)]
for i, v in enumerate(VO): v[2] = min(v[2] + 0.5, VO[i + 1][0][0][1] - 0.02 if i + 1 < len(VO) else 1e9); v[1] = v[0][0][1] - 0.05
def subs(c, t):
    for g, a, b in VO:
        if a <= t < b: text(c, ' '.join(w for w, _ in g).replace('*', ''), 960, 1000, 54, stroke='#0B1238', maxw=1560, alpha=k01(t, a, a + 0.12)); return
CUT = [c0 for c0, _, _ in TM['CH']]
def frame(c, t):
    for a, big, small in TM['CH']:  # dip to dark between chapters, then the chapter card
        x = max(0, 1 - abs(t - (a - 0.0)) / 0.45)
        if x > 0: c.set_source_rgba(0.01, 0.02, 0.09, io(x)); c.paint()
        q = win(t, a + 0.35, a + 3.6, 0.45)
        if q > 0:
            y = 300; c.save(); w = 520 * q; c.rectangle(960 - w / 2, y + 62, w, 6); c.set_source_rgba(*hexc('#FFC91F')[:3], q); c.fill(); c.restore()
            text(c, big, 960, y, 112, stroke='#0B1238', alpha=q, maxw=1500); text(c, small, 960, y + 118, 56, fill='#BFEFFF', stroke='#0B1238', alpha=q)
    a3 = end('a3'); q = win(t, a3 + 0.05, at('a4') - 0.45, 0.4)
    if q > 0: text(c, 'THE DEEPEST DIVE', 960, 270, 160, fill='#FFE14D', stroke='#0B1238', alpha=q, pop=0.94 + 0.06 * k01(t, a3, a3 + 3), maxw=1600); text(c, 'A journey to the bottom of the ocean', 960, 410, 66, stroke='#0B1238', alpha=q, maxw=1500)
    for k, big, small in LAB:
        b = at(k) + (1.0 if k not in ('c8', 'h6', 'j6') else 2.2); q = win(t, b, b + 5.2, 0.35)
        if q > 0:
            x = 90 - 60 * (1 - q); c.rectangle(x, 92, 10, 112 * q); c.set_source_rgba(*hexc('#FFC91F')[:3], q); c.fill(); left(c, big, x + 32, 146, 60, alpha=q); left(c, small, x + 34, 198, 38, fill='#BFEFFF', alpha=q)
    gauge(c, t); subs(c, t); left(c, 'KidsStories4u', 44, 1050, 34, alpha=0.6)
    f = max(1 - k01(t, 0, 0.5) if t < 0.5 else 0, k01(t, TM['dur'] - 1.3, TM['dur'] - 0.1))
    if f > 0 and t > 1: c.set_source_rgba(0.01, 0.02, 0.09, f); c.paint()
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            im = np.array(Image.open(f'layer_{ts}.jpg').convert('RGBA').resize((W, H), Image.LANCZOS))[..., [2, 1, 0, 3]].copy(); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H, data=memoryview(im).cast('B')); frame(cairo.Context(s), float(ts)); s.write_to_png(f'still_{ts}.png')
    else:
        a, b, src, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5]
        rd = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', src, '-vf', f'scale={W}:{H}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'], stdout=subprocess.PIPE)
        wr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-tune', 'animation', '-crf', '23', '-pix_fmt', 'yuv420p', '-g', '60', out], stdin=subprocess.PIPE); i = 0
        while True:
            raw = rd.stdout.read(W * H * 4)
            if len(raw) < W * H * 4: break
            buf = bytearray(raw); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H, data=buf); frame(cairo.Context(s), a + i / FPS); s.flush(); wr.stdin.write(buf); i += 1
        wr.stdin.close(); assert wr.wait() == 0 and i == round((b - a) * FPS), (i, a, b)

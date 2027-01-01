"""Titles, name labels, year counter and subtitles over the 3D film (1920x1080). In the work folder: python3 render.py still t.. | part START END in.mp4 out.mp4"""
import sys, json, math, subprocess, os
sys.path.insert(0, '../../tools')
import cairocffi as cairo, numpy as np
from PIL import Image
from kit import text, clamp, ease_io as io, ease_out_back as back, hexc
W, H, FPS = 1920, 1080, 30
TM = json.load(open(os.environ.get('TIMING', 'timing.json'))); L = TM['L']; WD = TM['W']
at = lambda k: L[k][0]; end = lambda k: L[k][1]; k01 = lambda t, a, b: io(clamp((t - a) / (b - a)))
win = lambda t, a, b, e=0.4: k01(t, a, a + e) * (1 - k01(t, b - e, b))
def years(t):  # millions of years ago
    d = TM['D']
    if t <= d[0][0]: return 0
    for a, b in zip(d, d[1:]):
        if t < b[0]: return a[1] + (b[1] - a[1]) * io(clamp((t - a[0]) / max(0.01, b[0] - a[0])))
    return d[-1][1]
LAB = [('b2', 'EORAPTOR', 'about 1 metre long'), ('c1', 'STEGOSAURUS', 'as long as a bus'), ('d2', 'MICRORAPTOR', 'as small as a pigeon'), ('e2', 'PATAGOTITAN', 'more than 30 metres long'), ('f1', 'PARASAUROLOPHUS', 'a trombone on its head'), ('f4', 'MAIASAURA', 'good mother lizard'), ('g2', 'VELOCIRAPTOR', 'as big as a turkey'), ('h0', 'TRICERATOPS', 'three-horned face'), ('h3', 'TYRANNOSAURUS REX', 'about 12 metres long')]
def left(c, s, x, y, size, fill='#FFFFFF', alpha=1.0, stroke='#0B1238'):
    c.save(); c.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); c.move_to(x, y); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(size * 0.18); c.set_source_rgba(*hexc(stroke)[:3], alpha); c.stroke_preserve(); c.set_source_rgba(*hexc(fill)[:3], alpha); c.fill(); c.restore()
def rr(c, x, y, w, h, r): c.new_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def gauge(c, t):
    a = k01(t, at('a7') - 0.3, at('a7') + 0.4) * (1 - k01(t, end('l0') + 0.5, end('l0') + 1.1))
    if a <= 0: return
    d = years(t); big = 1 + 0.16 * win(t, at('a7'), end('a7') + 0.4); n = int(round(d)); x0, x1, y = 1440, 1850, 168; x = x1 - (x1 - x0) * d / 240
    c.push_group(); c.save(); c.translate(1870, 60); c.scale(big, big); c.translate(-1870, -60); rr(c, 1410, 48, 470, 148, 30); c.set_source_rgba(0.06, 0.05, 0.2, 0.62); c.fill()
    text(c, f'{n}' if n else 'TODAY', 1500 if n else 1645, 104, 78 if n else 64, fill='#FFE14D', stroke='#0B1238', maxw=300)
    if n: text(c, 'million', 1710, 84, 38, stroke='#0B1238', maxw=250); text(c, 'years ago', 1710, 124, 38, stroke='#0B1238', maxw=250)
    rr(c, x0, y - 5, x1 - x0, 10, 5); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    for m in (66, 150, 230): c.rectangle(x1 - (x1 - x0) * m / 240 - 1.5, y - 9, 3, 18); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    c.new_path(); c.arc(x, y, 12, 0, 6.2832); c.set_source_rgb(*hexc('#FF7A2E')[:3]); c.fill_preserve(); c.set_line_width(4); c.set_source_rgb(*hexc('#0B1238')[:3]); c.stroke(); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(a)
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
        if w[-1] in '.?!' and w != 'T.': ss.append(g); g = []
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
    a3 = end('a1'); q = win(t, a3 + 0.1, at('a2') - 0.3, 0.4)
    if q > 0: text(c, 'WHERE DID THE DINOSAURS GO?', 960, 250, 128, fill='#FFE14D', stroke='#0B1238', alpha=q, pop=0.94 + 0.06 * k01(t, a3, a3 + 3), maxw=1600); text(c, 'A journey 230 million years back in time', 960, 372, 62, stroke='#0B1238', alpha=q, maxw=1500)
    for k, big, small in LAB:
        b = at(k) + 1.0; q = win(t, b, b + 5.2, 0.35)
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

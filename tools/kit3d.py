"""Captions on top of the 3D layer. Episode render.py: from kit3d import *; def captions(ctx, t): ...; main3d(captions, sys.argv)
  python3 render.py                 -> video.mp4 (reads layer3d.mp4 in the current folder)
  python3 render.py still t1 t2 ... -> still_<t>.png over the 3D frame (needs layer_<t>.jpg from render3d.js 'still layer')"""
from kit import *
from PIL import Image
import numpy as np

def countdown(ctx, t, t0, y=960, step=0.8, col='#FF8A1E'):
    """3-2-1 circle starting at t0."""
    c = t - t0; n = 3 - int(c // step)
    if c < 0 or n < 1: return
    ph = (c % step) / step
    ctx.new_path(); ctx.arc(540, y, 130, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.94); ctx.fill()
    ctx.set_line_width(18); ctx.arc(540, y, 130, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - ph)); ctx.set_source_rgb(*hexc(col)[:3]); ctx.stroke()
    text(ctx, str(n), 540, y, 160, fill='#1A1446', stroke='#FFFFFF', pop=ease_out_back(ph / 0.3))

_VO = None
def story_captions(ctx, t, y=330, size=92, hi='#FFD93B', until=None):
    """Word-by-word captions that follow the voice (reads voice.json written by narrate.py): 2-4 words at a time, spoken word bigger and coloured."""
    global _VO
    if _VO is None:
        import json; _VO = []
        for ln in json.load(open('voice.json')):
            g = []
            for i, (w, s) in enumerate(ln['words']):
                g.append([w, s])
                if w[-1] in '.!?,…:;' or len(g) == 4 or sum(len(x[0]) + 1 for x in g) > 15 or i == len(ln['words']) - 1: _VO.append([g, ln['end']]); g = []
        for a, b in zip(_VO, _VO[1:]): a[1] = min(b[0][0][1], a[1] + 0.35) if b[0][0][1] > a[1] else b[0][0][1]
        _VO[-1][1] += 0.4
    for g, end in _VO:
        if g[0][1] - 0.05 <= t < end:
            ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
            ex = [ctx.text_extents(w) for w, _ in g]; wd = [e[4] for e in ex]; sp = size * 0.3; tot = sum(wd) + sp * (len(g) - 1); k = min(1, 900 / tot); x = 540 - tot * k / 2
            cur = max((i for i, (w, s) in enumerate(g) if t >= s - 0.03), default=0)
            for i in sorted(range(len(g)), key=lambda i: i == cur):
                cx = x + (sum(wd[:i]) + sp * i + wd[i] / 2) * k; on = i == cur; b = 1 + 0.1 * clamp((t - g[i][1]) / 0.08) if on else 1
                text(ctx, g[i][0], cx, y + (0.35 * size + ex[i][1] + ex[i][3] / 2) * k, size * k, fill=hi if on else '#FFFFFF', pop=b * (0.85 + 0.15 * clamp((t - g[0][1] + 0.05) / 0.12)))
            return

def watermark(ctx, label='KidsStories4u', x=44, y=1712, size=40, alpha=0.72):
    """Small channel name in the bottom-left corner (owner's request, 2026-12-24).."""
    ctx.save(); ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size); ctx.push_group(); ctx.move_to(x, y); ctx.text_path(label)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(size * 0.2); ctx.set_source_rgb(*hexc('#1A1446')[:3]); ctx.stroke_preserve(); ctx.set_source_rgb(1, 1, 1); ctx.fill(); ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha); ctx.restore()

def main3d(captions, argv, layer='layer3d.mp4', out='video.mp4'):
    if len(argv) > 1 and argv[1] == 'still':
        for ts in argv[2:]:
            im = np.array(Image.open(f'layer_{ts}.jpg').convert('RGBA').resize((W, H), Image.LANCZOS))[..., [2, 1, 0, 3]].copy()
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H, data=memoryview(im).cast('B')); c = cairo.Context(s); captions(c, float(ts)); watermark(c); s.write_to_png(f'still_{ts}.png')
        return
    rd = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', layer, '-vf', f'scale={W}:{H}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'], stdout=subprocess.PIPE)
    wr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    i = 0; buf = bytearray(W * H * 4); mv = memoryview(buf)
    while True:
        n = 0
        while n < len(buf):
            k = rd.stdout.readinto(mv[n:])
            if not k: break
            n += k
        if n < len(buf): break
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H, data=buf); c = cairo.Context(s); captions(c, i / FPS); watermark(c); s.flush(); wr.stdin.write(buf); i += 1
    wr.stdin.close()
    if wr.wait() or rd.wait() or not i: raise SystemExit('3D caption pass failed')

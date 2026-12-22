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

def main3d(captions, argv, layer='layer3d.mp4', out='video.mp4'):
    if len(argv) > 1 and argv[1] == 'still':
        for ts in argv[2:]:
            im = np.array(Image.open(f'layer_{ts}.jpg').convert('RGBA').resize((W, H), Image.LANCZOS))[..., [2, 1, 0, 3]].copy()
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H, data=memoryview(im).cast('B')); captions(cairo.Context(s), float(ts)); s.write_to_png(f'still_{ts}.png')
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
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H, data=buf); captions(cairo.Context(s), i / FPS); s.flush(); wr.stdin.write(buf); i += 1
    wr.stdin.close()
    if wr.wait() or rd.wait() or not i: raise SystemExit('3D caption pass failed')

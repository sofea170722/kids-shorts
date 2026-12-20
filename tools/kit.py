"""Drawing kit for KidsStories4u Shorts: 1080x1920, 30 fps, cairo.
Reusable: background (ocean), octopus character, hearts, text with outline, pills, easing, main().
New episodes may add their own backgrounds/characters in the episode file."""
import cairocffi as cairo, math, random, subprocess, sys, os

W, H, FPS = 1080, 1920, 30
random.seed(7)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out_back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def ease_io(x):
    x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def hexc(h, a=1.0):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4)) + (a,)
def mix(c1, c2, k): return tuple(lerp(a, b, k) for a, b in zip(c1, c2))

BUBBLES = [(random.uniform(0, W), random.uniform(0, H), random.uniform(6, 22), random.uniform(60, 160), random.uniform(0, 6.28)) for _ in range(28)]

def background(ctx, t, dark=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *mix(hexc('#6FD3FF')[:3], hexc('#1B2A5A')[:3], dark))
    g.add_color_stop_rgb(1, *mix(hexc('#0B3D91')[:3], hexc('#070B1E')[:3], dark))
    ctx.set_source(g); ctx.paint()
    # light rays
    for i in range(5):
        x0 = 120 + i * 230 + 40 * math.sin(t * 0.6 + i)
        ctx.move_to(x0 - 30, 0); ctx.line_to(x0 + 60, 0)
        ctx.line_to(x0 + 260, H * 0.75); ctx.line_to(x0 + 80, H * 0.75); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.05 * (1 - dark)); ctx.fill()
    # sand
    ctx.move_to(0, 1640)
    for x in range(0, W + 1, 40):
        ctx.line_to(x, 1640 + 18 * math.sin(x / 120.0))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgba(*mix(hexc('#F4D58D')[:3], hexc('#3A3550')[:3], dark), 1); ctx.fill()
    # seaweed
    for bx, hgt, col in [(90, 380, '#2ECC71'), (150, 260, '#27AE60'), (960, 420, '#2ECC71'), (1010, 300, '#1E9E57')]:
        ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(bx, 1660)
        for k in range(1, 11):
            yy = 1660 - hgt * k / 10
            xx = bx + 28 * math.sin(t * 1.5 + k * 0.6 + bx) * k / 10
            ctx.line_to(xx, yy)
        ctx.set_source_rgba(*mix(hexc(col)[:3], hexc('#20304A')[:3], dark), 1); ctx.stroke()
    # bubbles
    for (bx, by, r, sp, ph) in BUBBLES:
        y = (by - sp * t) % (H + 100) - 50
        x = bx + 14 * math.sin(t * 2 + ph)
        ctx.arc(x, y, r, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill_preserve()
        ctx.set_line_width(2.5); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.stroke()
        ctx.arc(x - r * 0.35, y - r * 0.35, r * 0.25, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()

def heart_path(ctx, x, y, s):
    for i in range(61):
        a = i / 60 * 2 * math.pi
        hx = 16 * math.sin(a) ** 3
        hy = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
        px, py = x + hx * s / 16, y + hy * s / 16
        (ctx.move_to if i == 0 else ctx.line_to)(px, py)
    ctx.close_path()

def draw_heart(ctx, x, y, s, col, alpha=1.0):
    if s <= 0.5: return
    heart_path(ctx, x, y + 4, s); ctx.set_source_rgba(0, 0, 0, 0.25 * alpha); ctx.fill()
    heart_path(ctx, x, y, s); ctx.set_source_rgba(*col[:3], alpha); ctx.fill_preserve()
    ctx.set_line_width(max(3, s * 0.12)); ctx.set_source_rgba(1, 1, 1, alpha); ctx.stroke()
    ctx.arc(x - s * 0.45, y - s * 0.35, s * 0.18, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.6 * alpha); ctx.fill()

def octopus(ctx, cx, cy, sc, t, body=None, silhouette=False, swim=0.0, blink=True):
    body = body or hexc('#B57BFF')
    dark = mix(body, (0, 0, 0, 1), 0.25)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(sc, sc)
    # tentacles
    order = [1, 3, 5, 7, 0, 2, 4, 6]
    for idx in order:
        back = idx % 2 == 1
        bx = -150 + idx * 300 / 7
        col = (0.05, 0.05, 0.12, 1) if silhouette else (dark if back else body)
        n = 26
        for k in range(n):
            f = k / (n - 1)
            spread = (idx - 3.5) / 3.5
            length = 330 * (1 + 0.35 * swim)
            x = bx + spread * (90 + 120 * (1 - swim)) * f + 30 * math.sin(t * 3 + idx * 0.9 + f * 4) * f * (1 - 0.5 * swim)
            y = 120 + length * f - (1 - swim) * 70 * f * f * abs(spread)
            if swim < 0.5:
                y = 120 + length * f * (1 - 0.35 * abs(spread)) + 60 * f * f * (0.5 - abs(spread))
            r = lerp(44, 12, f)
            ctx.arc(x, y, r, 0, 6.2832)
            ctx.set_source_rgba(*col); ctx.fill()
            if not silhouette and not back and k % 4 == 2 and k < n - 3:
                ctx.arc(x, y, r * 0.32, 0, 6.2832); ctx.set_source_rgba(1, 0.85, 0.95, 0.9); ctx.fill()
    # head
    ctx.save(); ctx.scale(1, 1.12)
    ctx.arc(0, -30, 200, 0, 6.2832); ctx.restore()
    if silhouette:
        ctx.set_source_rgba(0.05, 0.05, 0.12, 1); ctx.fill()
        # glowing question mark eyes
        ctx.restore(); return
    g = cairo.RadialGradient(-60, -140, 20, 0, -30, 240)
    g.add_color_stop_rgba(0, *mix(body, (1, 1, 1, 1), 0.35))
    g.add_color_stop_rgba(1, *body)
    ctx.set_source(g); ctx.fill()
    # spots
    for (sx, sy, sr) in [(-110, -150, 22), (-70, -200, 13), (120, -120, 18), (90, -190, 11)]:
        ctx.arc(sx, sy, sr, 0, 6.2832); ctx.set_source_rgba(*dark[:3], 0.5); ctx.fill()
    # eyes
    bl = 1.0
    if blink:
        ph = (t % 3.3)
        if ph < 0.12: bl = 0.1
    for ex in (-72, 72):
        ctx.save(); ctx.translate(ex, 20); ctx.scale(1, bl)
        ctx.arc(0, 0, 52, 0, 6.2832); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.arc(8, 6, 30, 0, 6.2832); ctx.set_source_rgb(0.1, 0.08, 0.18); ctx.fill()
        ctx.arc(-2, -6, 11, 0, 6.2832); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.restore()
    # cheeks
    for ex in (-130, 130):
        ctx.save(); ctx.translate(ex, 85); ctx.scale(1.4, 1)
        ctx.arc(0, 0, 18, 0, 6.2832); ctx.restore(); ctx.set_source_rgba(1, 0.4, 0.6, 0.55); ctx.fill()
    # smile
    ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.arc(0, 75, 34, 0.15 * math.pi, 0.85 * math.pi); ctx.set_source_rgb(0.25, 0.08, 0.25); ctx.stroke()
    ctx.restore()

def text(ctx, s, x, y, size, fill='#FFFFFF', stroke='#1A1446', pop=1.0, alpha=1.0, weight=cairo.FONT_WEIGHT_BOLD, maxw=960):
    if pop <= 0.01 or alpha <= 0: return
    ctx.save()
    ctx.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, weight)
    ctx.set_font_size(size)
    xb, yb, ew, eh, _, _ = ctx.text_extents(s)
    if ew > maxw:
        size *= maxw / ew; ctx.set_font_size(size); xb, yb, ew, eh, _, _ = ctx.text_extents(s)
    ctx.translate(x, y); ctx.scale(pop, pop)
    ctx.move_to(-ew / 2 - xb, -yb - eh / 2)
    ctx.text_path(s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_width(size * 0.22); ctx.set_source_rgba(*hexc(stroke)[:3], alpha); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(fill)[:3], alpha); ctx.fill()
    ctx.restore()

def pill(ctx, x, y, w, h, col, alpha=1.0, pop=1.0):
    if pop <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.scale(pop, pop)
    r = h / 2; x0, y0 = -w / 2, -h / 2
    ctx.new_path()
    ctx.arc(x0 + r, y0 + r, r, math.pi / 2, 3 * math.pi / 2)
    ctx.arc(x0 + w - r, y0 + r, r, -math.pi / 2, math.pi / 2)
    ctx.close_path(); ctx.set_source_rgba(*hexc(col)[:3], alpha); ctx.fill_preserve()
    ctx.set_line_width(8); ctx.set_source_rgba(1, 1, 1, alpha); ctx.stroke()
    ctx.restore()

RED, BLUE = hexc('#FF3B5C'), hexc('#2F80FF')
P = lambda t, t0, d=0.4: ease_out_back((t - t0) / d) if t >= t0 else 0.0

def main(frame, scenes, argv):
    """argv: ['still', t1, t2, ...] draws PNG stills; otherwise renders scene*.mp4 and joins them to video.mp4"""
    if len(argv) > 1 and argv[1] == 'still':
        for ts in argv[2:]:
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            frame(cairo.Context(surf), float(ts)); surf.write_to_png(f'still_{ts}.png')
        return
    for i, (a, b) in enumerate(scenes):
        _render_scene(frame, a, b, f'scene{i}.mp4')
    with open('list.txt', 'w') as f:
        for i in range(len(scenes)): f.write(f"file 'scene{i}.mp4'\n")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', 'video.mp4'], check=True)

def _render_scene(frame, a, b, out):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    tmp = out[:-4] + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
    for f in range(round((b - a) * FPS)):
        ctx = cairo.Context(surf); frame(ctx, a + f / FPS)
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out)

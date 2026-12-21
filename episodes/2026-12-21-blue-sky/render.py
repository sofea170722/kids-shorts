import sys; sys.path.insert(0, '../../tools')
from kit import *

# Why is the sky blue? — Ollie peeks out of the sea under a big sky.
rnd = random.Random(21)
AIR = [(rnd.uniform(90, 990), rnd.uniform(640, 1260), rnd.uniform(0, 6.28)) for _ in range(46)]
CLOUDS = [(160, 760, 1.0, 14), (820, 640, 0.8, 10), (560, 1150, 0.7, 18)]
RAINBOW = ['#FF3B3B', '#FF8A1E', '#FFD21E', '#3CCB4A', '#1E9BFF', '#4A4BE0', '#9B4DFF']

SKY = {
    'blue':   ('#3FA9FF', '#BDE7FF'),
    'pale':   ('#DCEBFA', '#F7FBFF'),
    'sunset': ('#5B3B9E', '#FF8A3D'),
    'night':  ('#000000', '#08080C'),
}

def sky(ctx, a, b=None, k=0.0):
    ta, ba = SKY[a]
    if b:
        tb, bb = SKY[b]
        top = mix(hexc(ta), hexc(tb), k); bot = mix(hexc(ba), hexc(bb), k)
    else:
        top, bot = hexc(ta), hexc(ba)
    g = cairo.LinearGradient(0, 0, 0, 1560)
    g.add_color_stop_rgb(0, *top[:3]); g.add_color_stop_rgb(1, *bot[:3])
    ctx.set_source(g); ctx.paint()

def cloud(ctx, x, y, s, alpha=1.0, tint=(1, 1, 1)):
    if s <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for dx, dy, r in [(-90, 10, 60), (-30, -30, 80), (50, -15, 70), (110, 15, 50), (0, 25, 70)]:
        ctx.arc(dx, dy, r, 0, 6.2832); ctx.new_sub_path()
    ctx.set_source_rgba(*tint, alpha); ctx.fill()
    ctx.restore()

def clouds(ctx, t, alpha=1.0, tint=(1, 1, 1)):
    for (x, y, s, sp) in CLOUDS:
        cloud(ctx, (x + sp * t) % 1300 - 110, y, s, alpha, tint)

def sun(ctx, x, y, r, col='#FFE14D', t=0.0, glow=True):
    if glow:
        for i in range(4, 0, -1):
            ctx.arc(x, y, r * (1 + 0.28 * i + 0.03 * math.sin(t * 3 + i)), 0, 6.2832)
            ctx.set_source_rgba(*hexc(col)[:3], 0.08); ctx.fill()
    ctx.arc(x, y, r, 0, 6.2832); ctx.set_source_rgb(*hexc(col)[:3]); ctx.fill()

def sea(ctx, t, col='#1C6FD1', dark=0.0):
    c = mix(hexc(col), hexc('#0A1530'), dark)
    ctx.move_to(0, 1575)
    for x in range(0, W + 1, 20):
        ctx.line_to(x, 1575 + 12 * math.sin(x / 70.0 + t * 2.2))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgb(*c[:3]); ctx.fill()
    # foam line + sparkles
    ctx.set_line_width(7); ctx.set_source_rgba(1, 1, 1, 0.75 * (1 - dark))
    ctx.move_to(0, 1575)
    for x in range(0, W + 1, 20):
        ctx.line_to(x, 1575 + 12 * math.sin(x / 70.0 + t * 2.2))
    ctx.stroke()
    for i in range(9):
        sx = (i * 131 + 40 * t) % W; sy = 1650 + (i * 57) % 220
        ctx.set_line_width(5); ctx.move_to(sx - 25, sy); ctx.line_to(sx + 25, sy)
        ctx.set_source_rgba(1, 1, 1, 0.35 * (1 - dark)); ctx.stroke()

def moon_ground(ctx):
    ctx.move_to(0, 1560)
    for x in range(0, W + 1, 30):
        ctx.line_to(x, 1560 + 25 * math.sin(x / 160.0) + 10 * math.sin(x / 47.0))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgb(*hexc('#9A9AA6')[:3]); ctx.fill()
    for (cx, cy, r) in [(150, 1700, 50), (520, 1820, 70), (880, 1680, 40), (760, 1860, 30)]:
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.4)
        ctx.arc(0, 0, r, 0, 6.2832); ctx.restore(); ctx.set_source_rgb(*hexc('#7C7C88')[:3]); ctx.fill()

def ollie(ctx, x, y, sc, t, glasses=0.0, helmet=False, wave=0.0, scratch=0.0, tint=0.0):
    body = mix(hexc('#B57BFF'), hexc('#FF9E6B'), tint)
    octopus(ctx, x, y, sc, t, body=body)
    if scratch > 0:  # a tentacle curls up to scratch his head
        ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
        for k in range(18):
            f = k / 17
            ax = 190 + 60 * math.sin(f * 2.6) ; ay = 60 - 300 * f * scratch
            ax += 18 * math.sin(t * 10) * f * scratch
            ctx.arc(ax, ay, lerp(40, 14, f), 0, 6.2832); ctx.set_source_rgba(*body); ctx.fill()
        ctx.restore()
    if wave > 0:  # high-five tentacle
        ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
        for k in range(20):
            f = k / 19
            ax = -190 - 120 * f; ay = 40 - 380 * f * wave + 40 * math.sin(f * 3)
            ctx.arc(ax, ay, lerp(42, 20, f), 0, 6.2832); ctx.set_source_rgba(*body); ctx.fill()
        tip = (-310, 40 - 380 * wave + 40 * math.sin(3))
        ctx.restore()
        return (x + tip[0] * sc, y + tip[1] * sc)
    if glasses > 0:
        ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
        gy = lerp(-260, 20, ease_io(glasses))
        for ex in (-72, 72):
            ctx.save(); ctx.translate(ex, gy); ctx.scale(1.25, 1)
            ctx.arc(0, 0, 50, 0, 6.2832); ctx.restore()
            ctx.set_source_rgb(0.08, 0.06, 0.14); ctx.fill()
            ctx.arc(ex - 18, gy - 15, 10, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
        ctx.set_line_width(12); ctx.move_to(-20, gy - 5); ctx.line_to(20, gy - 5)
        ctx.set_source_rgb(0.08, 0.06, 0.14); ctx.stroke()
        ctx.restore()
    if helmet:
        ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
        ctx.arc(0, -10, 270, 0, 6.2832)
        ctx.set_source_rgba(0.75, 0.9, 1, 0.18); ctx.fill_preserve()
        ctx.set_line_width(12); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.stroke()
        ctx.arc(-130, -150, 40, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
        ctx.restore()

def wave_path(ctx, pts, s0, s1, period, amp, col, width=12, alpha=1.0):
    """Draw a wiggly light wave along a polyline, from arc length s0 to s1."""
    segs = []; tot = 0
    for (a, b) in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); segs.append((a, b, tot, L)); tot += L
    s0 = max(0, s0); s1 = min(tot, s1)
    if s1 <= s0: return
    first = True; s = s0
    while s <= s1:
        for (a, b, st, L) in segs:
            if st <= s <= st + L:
                f = (s - st) / L
                px = lerp(a[0], b[0], f); py = lerp(a[1], b[1], f)
                nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
                o = amp * math.sin(2 * math.pi * s / period)
                (ctx.move_to if first else ctx.line_to)(px + nx * o, py + ny * o); first = False
                break
        s += 4
    ctx.set_line_width(width); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(*hexc(col)[:3], alpha); ctx.stroke()

def air_bits(ctx, t, alpha=1.0, n=46):
    for (x, y, ph) in AIR[:n]:
        ctx.arc(x + 8 * math.sin(t * 1.7 + ph), y + 8 * math.cos(t * 1.3 + ph), 9, 0, 6.2832)
        ctx.set_source_rgba(0.55, 0.68, 0.85, 0.9 * alpha); ctx.fill()

def opening_bg(ctx, t):
    sky(ctx, 'blue'); sun(ctx, 880, 820, 85, t=t); clouds(ctx, t); sea(ctx, t)

def frame(ctx, t):
    # ---------- Scene 1: hook 0-3.9 ----------
    if t < 3.9:
        opening_bg(ctx, t)
        ollie(ctx, 540, 1465, 0.6, t)
        sea(ctx, t)
        text(ctx, "Hey friends! It's Ollie!", 540, 1260, 64, fill='#FFE14D', pop=P(t, 0.2) * (1 - P(t, 1.75, 0.2) if t > 1.75 else 1))
        text(ctx, 'WHY is the sky', 540, 330, 100, pop=P(t, 1.9))
        s = P(t, 3.0) * (1 + 0.04 * math.sin(t * 8))
        text(ctx, 'BLUE?', 540, 520, 210, fill='#2F80FF', stroke='#FFFFFF', pop=s)
        return
    # ---------- Scene 2: guess pause 3.9-6.4 ----------
    if t < 6.4:
        lt = t - 3.9
        opening_bg(ctx, t)
        ollie(ctx, 540, 1465, 0.6, t, scratch=ease_io(lt / 0.5))
        sea(ctx, t)
        text(ctx, 'Can YOU guess?', 540, 330, 100, fill='#FFE14D', pop=P(lt, 0.0))
        bob = 20 * math.sin(lt * 4)
        cloud(ctx, 540, 870 + bob, 1.8 * P(lt, 0.5, 0.5))
        text(ctx, '?', 540, 860 + bob, 260, fill='#2F80FF', stroke='#FFFFFF', pop=P(lt, 0.8))
        return
    # ---------- Scene 3: sunlight hides all the colours 6.4-10.2 ----------
    if t < 10.2:
        lt = t - 6.4
        sky(ctx, 'blue', 'pale', ease_io(lt / 0.6))
        sun(ctx, 170, 760, 110, col='#FFF6C8', t=t)
        sea(ctx, t, dark=0.0)
        ollie(ctx, 540, 1465, 0.6, t)
        sea(ctx, t)
        # white beam
        bx = lerp(260, 520, ease_io((lt - 0.3) / 0.8))
        ctx.set_line_width(46); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(260, 800); ctx.line_to(bx, 920); ctx.set_source_rgba(1, 1, 1, 1); ctx.stroke()
        ctx.set_line_width(46); ctx.set_source_rgba(0.85, 0.85, 0.7, 0.6)
        # fan of colours, unzipping one by one
        for i, c in enumerate(RAINBOW):
            k = ease_io((lt - 1.5 - i * 0.1) / 0.6)
            if k <= 0: continue
            ey = 700 + i * 75
            ctx.set_line_width(26); ctx.move_to(520, 920)
            ctx.line_to(lerp(520, 1000, k), lerp(920, ey, k))
            ctx.set_source_rgb(*hexc(c)[:3]); ctx.stroke()
        text(ctx, 'Sunlight looks WHITE...', 540, 310, 80, pop=P(lt, 0.1))
        text(ctx, 'but it hides ALL', 540, 450, 80, pop=P(lt, 1.6))
        text(ctx, 'the rainbow colours!', 540, 570, 80, fill='#FF8A1E', stroke='#FFFFFF', pop=P(lt, 2.3))
        return
    # ---------- Scene 4: tiny bits of air, blue bounces 10.2-17.4 ----------
    if t < 17.4:
        lt = t - 10.2
        sky(ctx, 'pale')
        sun(ctx, 120, 680, 90, col='#FFF6C8', t=t)
        air_bits(ctx, t, alpha=P(lt, 0.4, 0.6) if lt < 1 else 1.0)
        ollie(ctx, 540, 1465, 0.6, t)
        sea(ctx, t)
        if lt < 2.6:
            text(ctx, 'Our air is full of', 540, 310, 80, pop=P(lt, 0.1))
            text(ctx, 'TINY, tiny bits!', 540, 440, 96, fill='#1E9BFF', stroke='#FFFFFF', pop=P(lt, 0.9))
        else:
            l2 = lt - 2.6
            # red: long lazy wave going straight through
            wave_path(ctx, [(120, 700), (1100, 1180)], -300 + 380 * l2, 0 + 380 * l2, 150, 26, '#FF3B3B', 16)
            # blue: short wiggly wave bouncing from bit to bit
            bpts = [(120, 700)] + [(AIR[i][0], AIR[i][1]) for i in (3, 11, 7, 20, 15, 30, 25)]
            head = 420 * l2
            wave_path(ctx, bpts, head - 420, head, 34, 16, '#1E6BFF', 13)
            if lt < 5.1:
                text(ctx, 'BLUE light bounces', 540, 310, 84, fill='#1E6BFF', stroke='#FFFFFF', pop=P(l2, 0.1))
                text(ctx, 'off them the MOST!', 540, 430, 84, pop=P(l2, 0.6))
            else:
                l3 = lt - 5.1
                text(ctx, 'Its waves are SHORT', 540, 310, 84, pop=P(l3, 0.0))
                text(ctx, 'and wiggly!', 540, 430, 96, fill='#1E6BFF', stroke='#FFFFFF', pop=P(l3, 0.7))
            # silly moment: a blue wiggle bonks Ollie
            if lt > 5.9:
                l4 = lt - 5.9
                text(ctx, 'boing!', 300, 1300, 60, fill='#FFE14D', pop=P(l4, 0.0) * (1 - clamp((l4 - 1.0) / 0.3)))
        return
    # ---------- Scene 5: blue from all over 17.4-20.3 ----------
    if t < 20.3:
        lt = t - 17.4
        sky(ctx, 'pale', 'blue', ease_io(lt / 1.2))
        sun(ctx, 120, 680, 90, col='#FFF6C8', t=t)
        clouds(ctx, t, alpha=ease_io(lt / 1.2))
        # blue sparkles streaming in from everywhere toward Ollie
        for i in range(30):
            ang = i / 30 * math.pi + math.pi  # upper half
            f = (lt * 0.7 + i * 0.137) % 1
            r = 900 * (1 - f) + 140
            sx = 540 + r * math.cos(ang); sy = 1420 + r * math.sin(ang) * 1.1
            ctx.arc(sx, sy, 12 + 6 * (1 - f), 0, 6.2832); ctx.set_source_rgba(0.15, 0.45, 1, 0.9); ctx.fill()
            ctx.arc(sx, sy, 5, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
        ollie(ctx, 540, 1465, 0.6 * (1 + 0.05 * math.sin(lt * 8) * math.exp(-lt)), t)
        sea(ctx, t)
        text(ctx, 'So blue comes at you', 540, 310, 80, pop=P(lt, 0.1))
        text(ctx, 'from ALL over', 540, 440, 104, fill='#FFE14D', pop=P(lt, 0.9))
        text(ctx, 'the sky!', 540, 585, 104, fill='#FFE14D', pop=P(lt, 1.3))
        return
    # ---------- Scene 6: sunset 20.3-26.6 ----------
    if t < 26.6:
        lt = t - 20.3
        k = ease_io((lt - 0.4) / 2.5)
        sky(ctx, 'blue', 'sunset', k)
        sy = lerp(760, 1500, k)
        sun(ctx, 540, sy, lerp(85, 130, k), col='#FFE14D' if k < 0.3 else '#FF6A2E', t=t)
        clouds(ctx, t, alpha=1.0, tint=tuple(mix((1, 1, 1, 1), hexc('#FFB38A'), k)[:3]))
        sea(ctx, t, col='#1C6FD1', dark=0.35 * k)
        # thick band of air near the horizon, blue bounced away upward
        if lt > 0.8:
            a = clamp((lt - 0.8) / 0.6)
            for i in range(20):
                x = 60 + i * 50; y = 1250 + 30 * math.sin(i * 1.3 + t)
                ctx.arc(x, y, 9, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.7 * a); ctx.fill()
        if lt > 3.0:
            for j in range(4):
                l2 = lt - 3.0 - j * 0.3
                if l2 > 0:
                    x0 = 250 + j * 190
                    wave_path(ctx, [(x0, 1250), (x0 - 80, 650)], 420 * l2 - 200, 420 * l2, 34, 12, '#1E6BFF', 9, alpha=clamp(1.6 - l2 * 0.6))
        ollie(ctx, 540, 1465, 0.6, t, glasses=clamp((lt - 4.0) / 0.6), tint=0.0)
        sea(ctx, t, col='#1C6FD1', dark=0.35 * k)
        if lt < 2.8:
            text(ctx, 'At SUNSET...', 540, 310, 96, fill='#FFE14D', pop=P(lt, 0.1))
            text(ctx, 'light travels', 540, 450, 80, pop=P(lt, 0.8))
            text(ctx, 'through MORE air!', 540, 570, 80, fill='#FFE14D', pop=P(lt, 1.4))
        else:
            l2 = lt - 2.8
            text(ctx, 'Blue gets bounced away...', 540, 310, 70, pop=P(l2, 0.0))
            text(ctx, 'so we see', 540, 440, 80, pop=P(l2, 1.5))
            text(ctx, 'ORANGE & RED!', 540, 570, 104, fill='#FF8A1E', stroke='#FFFFFF', pop=P(l2, 2.0))
            if lt > 4.6:
                text(ctx, 'Ooh, fancy!', 540, 1260, 56, fill='#FFFFFF', stroke='#5B3B9E', pop=P(lt, 4.6) * (1 - clamp((lt - 5.9) / 0.3)))
        return
    # ---------- Scene 7: quiz 26.6-36.0 ----------
    if t < 36.0:
        lt = t - 26.6
        if lt < 6.5:
            # question: a twilight sky with the Moon, answer not shown yet
            sky(ctx, 'sunset')
            ctx.set_source_rgba(0.1, 0.05, 0.25, 0.45); ctx.paint()
            mr = 190 * P(lt, 1.0, 0.6)
            if mr > 1:
                ctx.arc(540, 960, mr, 0, 6.2832); ctx.set_source_rgb(*hexc('#E6E6EE')[:3]); ctx.fill()
                for (dx, dy, r) in [(-60, -50, 38), (70, 20, 30), (-10, 90, 24), (80, -90, 18)]:
                    ctx.arc(540 + dx * mr / 190, 960 + dy * mr / 190, r * mr / 190, 0, 6.2832)
                    ctx.set_source_rgb(*hexc('#C3C3CF')[:3]); ctx.fill()
            sea(ctx, t, dark=0.45)
            ollie(ctx, 540, 1465, 0.6, t)
            sea(ctx, t, dark=0.45)
            text(ctx, 'QUICK QUIZ!', 540, 300, 104, fill='#FFE14D', pop=P(lt, 0.1))
            text(ctx, 'The Moon has NO air.', 540, 440, 74, pop=P(lt, 1.0))
            if lt > 2.3:
                pill(ctx, 540, 600, 940, 120, '#5B3B9E', pop=P(lt, 2.3))
                text(ctx, "What colour is its sky?", 540, 600, 66, pop=P(lt, 2.3))
            if lt >= 4.1:
                c = lt - 4.1; n = 3 - int(c // 0.8)
                if n >= 1:
                    ph = (c % 0.8) / 0.8
                    ctx.arc(540, 960, 130, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.92); ctx.fill()
                    ctx.set_line_width(16); ctx.arc(540, 960, 130, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - ph))
                    ctx.set_source_rgb(*hexc('#FF8A1E')[:3]); ctx.stroke()
                    text(ctx, str(n), 540, 960, 160, fill='#1A1446', stroke='#FFFFFF', pop=ease_out_back(ph / 0.3))
        else:
            l2 = lt - 6.5
            # answer: on the Moon, black sky, Earth far away, Ollie in a helmet
            sky(ctx, 'night')
            if l2 < 0.3:
                pass
            ex, ey = 800, 900
            ctx.arc(ex, ey, 70, 0, 6.2832); ctx.set_source_rgb(*hexc('#2F80FF')[:3]); ctx.fill()
            for (dx, dy, r) in [(-20, -15, 26), (25, 25, 18)]:
                ctx.arc(ex + dx, ey + dy, r, 0, 6.2832); ctx.set_source_rgb(*hexc('#3CCB4A')[:3]); ctx.fill()
            sun(ctx, 200, 820, 60, col='#FFFFFF', t=t, glow=False)
            moon_ground(ctx)
            hop = 30 * abs(math.sin(l2 * 3))
            ollie(ctx, 540, 1380 - hop, 0.55, t, helmet=True)
            if l2 < 0.3:
                ctx.set_source_rgba(1, 1, 1, 1 - l2 / 0.3); ctx.paint()
            text(ctx, "It's BLACK!", 540, 330, 130, fill='#FFFFFF', stroke='#2F80FF', pop=P(l2, 0.0))
            text(ctx, 'No air...', 540, 500, 84, pop=P(l2, 1.1))
            text(ctx, 'no blue sky!', 540, 620, 84, fill='#FFE14D', pop=P(l2, 1.8))
        return
    # ---------- Scene 8: high five, back to the opening sky 36.0-39.2 ----------
    lt = t - 36.0
    opening_bg(ctx, t)
    tip = ollie(ctx, 540, 1465, 0.6, t, wave=ease_out_back(clamp((lt - 1.3) / 0.5)) if lt > 1.3 else 0.0)
    sea(ctx, t)
    if lt < 0.3:
        ctx.set_source_rgba(1, 1, 1, 1 - lt / 0.3); ctx.paint()
    text(ctx, 'Learn something new?', 540, 330, 84, pop=P(lt, 0.1))
    text(ctx, 'HIGH FIVE!', 540, 500, 150, fill='#FFE14D', pop=P(lt, 1.2))
    if lt > 1.8 and tip:
        l2 = lt - 1.8
        for i in range(8):
            a = i / 8 * 6.2832; r = 40 + 120 * ease_io(l2 / 0.5)
            ctx.arc(tip[0] + r * math.cos(a), tip[1] + r * math.sin(a), 10 * (1 - clamp(l2 / 0.9)), 0, 6.2832)
            ctx.set_source_rgb(*hexc('#FFE14D')[:3]); ctx.fill()

SCENES = [(0, 3.9), (3.9, 6.4), (6.4, 10.2), (10.2, 17.4), (17.4, 20.3), (20.3, 26.6), (26.6, 36.0), (36.0, 39.2)]

if __name__ == '__main__':
    main(frame, SCENES, sys.argv)

import sys; sys.path.insert(0, '../../tools')
from kit import *

def frame(ctx, t):
    # ---------- Scene 1: hook 0-3.5 ----------
    if t < 3.5:
        background(ctx, t, dark=0.65)
        wob = 1 + 0.03 * math.sin(t * 6)
        octopus(ctx, 540, 1150, 1.15 * wob, t, silhouette=True)
        text(ctx, '?', 540, 1080, 200, fill='#FFE14D', pop=P(t, 0.3))
        text(ctx, 'DID YOU KNOW?', 540, 330, 92, fill='#FFE14D', pop=P(t, 0.1))
        text(ctx, 'This animal has', 540, 520, 84, pop=P(t, 0.7))
        s = P(t, 1.3) * (1 + 0.05 * math.sin(t * 10))
        text(ctx, '3 HEARTS!', 540, 680, 150, fill='#FF3B5C', stroke='#FFFFFF', pop=s)
        for i, hx in enumerate((340, 540, 740)):
            draw_heart(ctx, hx, 860, 70 * P(t, 1.8 + i * 0.25), RED)
        return
    # ---------- Scene 2: reveal 3.5-8 ----------
    if t < 8:
        lt = t - 3.5
        background(ctx, t)
        bounce = 1 + 0.06 * math.sin(lt * 5) * math.exp(-lt * 0.8)
        octopus(ctx, 540, 1150, 1.15 * bounce * (0.7 + 0.3 * ease_out_back(lt / 0.5)), t)
        if lt < 0.35:
            ctx.set_source_rgba(1, 1, 1, 1 - lt / 0.35); ctx.paint()
        text(ctx, "IT'S AN", 540, 360, 90, pop=P(lt, 0.2))
        text(ctx, 'OCTOPUS!', 540, 520, 170, fill='#B57BFF', stroke='#FFFFFF', pop=P(lt, 0.45))
        text(ctx, 'Let\'s find all 3 hearts...', 540, 700, 62, fill='#FFE14D', pop=P(lt, 2.4))
        return
    # ---------- Scene 3: hearts 8-16 ----------
    if t < 16:
        lt = t - 8
        background(ctx, t)
        octopus(ctx, 540, 1250, 1.0, t)
        beat = 1 + 0.08 * max(0, math.sin(t * 7))
        # gill hearts (left, right) and body heart (middle)
        draw_heart(ctx, 330, 860, 80 * P(lt, 0.5) * beat, RED)
        draw_heart(ctx, 750, 860, 80 * P(lt, 1.1) * beat, RED)
        draw_heart(ctx, 540, 820, 110 * P(lt, 4.3) * beat, RED)
        if lt < 4.1:
            pill(ctx, 540, 300, 900, 120, '#FF3B5C', pop=P(lt, 0.2))
            text(ctx, '2 GILL HEARTS', 540, 300, 74, stroke='#7A0019', pop=P(lt, 0.2))
            text(ctx, 'pump blood to the gills', 540, 470, 66, pop=P(lt, 1.6))
            text(ctx, 'so it can breathe!', 540, 580, 66, fill='#FFE14D', pop=P(lt, 2.4))
        else:
            pill(ctx, 540, 300, 900, 120, '#FF3B5C', pop=P(lt, 4.1))
            text(ctx, '1 BODY HEART', 540, 300, 74, stroke='#7A0019', pop=P(lt, 4.1))
            text(ctx, 'pumps blood to', 540, 470, 66, pop=P(lt, 5.0))
            text(ctx, 'the whole body!', 540, 580, 66, fill='#FFE14D', pop=P(lt, 5.6))
        return
    # ---------- Scene 4: blue blood 16-22 ----------
    if t < 22:
        lt = t - 16
        background(ctx, t)
        k = ease_io((lt - 0.8) / 1.0)
        col = mix(RED, BLUE, k)
        octopus(ctx, 540, 1250, 1.0, t)
        beat = 1 + 0.08 * max(0, math.sin(t * 7))
        draw_heart(ctx, 330, 860, 80 * beat, col)
        draw_heart(ctx, 750, 860, 80 * beat, col)
        draw_heart(ctx, 540, 820, 110 * beat, col)
        # flowing blood dots
        if k > 0.5:
            for i in range(14):
                f = ((t * 0.6 + i / 14) % 1)
                ang = f * 2 * math.pi
                x = 540 + 260 * math.cos(ang); y = 840 + 90 * math.sin(ang)
                ctx.arc(x, y, 12, 0, 6.2832); ctx.set_source_rgba(*BLUE[:3], 0.9); ctx.fill()
        if lt < 3.2:
            text(ctx, 'And its blood is', 540, 320, 80, pop=P(lt, 0.1))
            text(ctx, 'BLUE!', 540, 500, 190, fill='#2F80FF', stroke='#FFFFFF', pop=P(lt, 1.0) * (1 + 0.04 * math.sin(t * 9)))
        else:
            pill(ctx, 540, 300, 760, 120, '#2F80FF', pop=P(lt, 3.2))
            text(ctx, 'It uses COPPER', 540, 300, 74, stroke='#0B2A6B', pop=P(lt, 3.2))
            text(ctx, 'not iron like ours,', 540, 470, 66, pop=P(lt, 3.8))
            text(ctx, 'so it turns blue!', 540, 580, 66, fill='#FFE14D', pop=P(lt, 4.3))
        return
    # ---------- Scene 5: swimming 22-28 ----------
    if t < 28:
        lt = t - 22
        background(ctx, t)
        if lt < 3.2:
            sw = ease_io(lt / 0.6)
            y = 1250 - 120 * ease_io(lt / 2.5) + 20 * math.sin(lt * 6)
            octopus(ctx, 540, y, 0.95, t, swim=sw)
            beat_ok = lt < 1.0
            draw_heart(ctx, 540, y - 400, 90, mix(BLUE, hexc('#8A93A8'), ease_io((lt - 1.0) / 0.5)))
            if lt > 1.4:
                text(ctx, 'PAUSE', 540, y - 400, 34, fill='#FFFFFF', stroke='#20304A', pop=P(lt, 1.4))
            text(ctx, 'When it SWIMS...', 540, 300, 84, pop=P(lt, 0.1))
            text(ctx, 'its body heart', 540, 430, 70, pop=P(lt, 1.2))
            text(ctx, 'STOPS beating!', 540, 550, 90, fill='#FF3B5C', stroke='#FFFFFF', pop=P(lt, 1.6))
        else:
            l2 = lt - 3.2
            x = 260 + 560 * ease_io(l2 / 2.6)
            octopus(ctx, x, 1300 - 18 * abs(math.sin(l2 * 6)), 0.85, t)
            draw_heart(ctx, x, 1300 - 420, 90 * (1 + 0.08 * max(0, math.sin(t * 7))), BLUE)
            text(ctx, "That's tiring!", 540, 300, 84, pop=P(l2, 0.0))
            text(ctx, 'So it likes to', 540, 480, 74, pop=P(l2, 0.6))
            text(ctx, 'CRAWL instead!', 540, 600, 110, fill='#FFE14D', pop=P(l2, 1.0))
        return
    # ---------- Scene 6: quiz + outro 28-35 ----------
    lt = t - 28
    background(ctx, t, dark=0.2 if lt < 3.6 else 0.0)
    text(ctx, 'QUICK QUIZ!', 540, 300, 100, fill='#FFE14D', pop=P(lt, 0.1))
    text(ctx, 'How many hearts', 540, 480, 82, pop=P(lt, 0.5))
    text(ctx, 'do YOU have?', 540, 590, 82, pop=P(lt, 0.8))
    if lt < 3.6:
        n = 3 - int((lt - 1.2) // 0.8) if lt >= 1.2 else 3
        if lt >= 1.2 and n >= 1:
            ph = ((lt - 1.2) % 0.8) / 0.8
            ctx.arc(540, 1050, 170, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
            ctx.set_line_width(18); ctx.arc(540, 1050, 170, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - ph))
            ctx.set_source_rgb(*hexc('#FF3B5C')[:3]); ctx.stroke()
            text(ctx, str(n), 540, 1050, 200, fill='#1A1446', stroke='#FFFFFF', pop=ease_out_back(ph / 0.3))
        octopus(ctx, 200, 1500, 0.45, t)
    else:
        l2 = lt - 3.6
        draw_heart(ctx, 540, 880, 170 * P(l2, 0.0, 0.5) * (1 + 0.07 * max(0, math.sin(t * 7))), RED)
        text(ctx, 'JUST ONE!', 540, 1130, 130, fill='#FF3B5C', stroke='#FFFFFF', pop=P(l2, 0.2))
        text(ctx, 'The octopus wins: 3 to 1!', 540, 1260, 56, pop=P(l2, 0.8))
        pill(ctx, 540, 1400, 860, 110, '#B57BFF', pop=P(l2, 1.6))
        text(ctx, 'A new fun fact every day!', 540, 1400, 54, pop=P(l2, 1.6))

SCENES = [(0, 3.5), (3.5, 8), (8, 16), (16, 22), (22, 28), (28, 35)]

if __name__ == '__main__':
    main(frame, SCENES, sys.argv)

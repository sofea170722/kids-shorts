import sys; sys.path.insert(0, '/home/claude/kids-shorts/tools')
from kit3d import *
Y = '#FFE14D'; GR = '#A5F06A'
P = lambda t, a, d=.3: ease_out_back(clamp((t - a) / d))
def win(t, a, b): return a <= t < b
def tick(c, x, y, s, col=GR, cross=False):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for w, k in ((46, '#241447'), (24, col)):
        c.new_path()
        if cross: c.move_to(x - 38 * s, y - 38 * s); c.line_to(x + 38 * s, y + 38 * s); c.move_to(x + 38 * s, y - 38 * s); c.line_to(x - 38 * s, y + 38 * s)
        else: c.move_to(x - 48 * s, y); c.line_to(x - 12 * s, y + 38 * s); c.line_to(x + 54 * s, y - 46 * s)
        c.set_line_width(w * s); c.set_source_rgb(*hexc(k)[:3]); c.stroke()
def captions(c, t):
    if t < 5.5:  # the whole question from the first frame: it is also the cover
        text(c, 'ONE cup or TEN cups?', 540, 250, 92, fill=Y); text(c, 'Which plant is happier?', 540, 370, 80)
    else: story_captions(c, t, y=290)
    countdown(c, t, 11.4, y=505)
    if t < 7.4 or win(t, 10.1, 20.9): text(c, '1 cup', 215, 1285, 84, fill=Y); text(c, '10 cups', 850, 1285, 84, fill=Y)
    if win(t, 31.0, 35.35): text(c, '1 cup', 215, 1285, 84, fill=GR)
    if win(t, 32.6, 35.35): text(c, '10 cups', 850, 1285, 84, fill='#FF9C8A')
    if win(t, 31.9, 35.35): tick(c, 215, 1400, P(t, 31.9))
    if win(t, 33.7, 35.35): tick(c, 850, 1400, P(t, 33.7), '#FF6B6B', True)
    if win(t, 36.15, 38.1): text(c, 'water', 300, 1440, 84, fill='#7FD4FF', pop=P(t, 36.15))
    if win(t, 37.1, 41.0): text(c, 'air', 300, 1550, 96, pop=P(t, 37.1))
    if win(t, 38.7, 41.0): text(c, 'no air!', 790, 1550, 96, fill='#FF9C8A', pop=P(t, 38.7))
    if win(t, 42.0, 43.95): text(c, '1 cup', 300, 1500, 100, fill=GR, pop=P(t, 42.0))
if __name__ == '__main__': main3d(captions, sys.argv)

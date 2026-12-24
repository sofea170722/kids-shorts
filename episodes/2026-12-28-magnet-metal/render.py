import sys; sys.path.insert(0, '../../tools')
from kit3d import *
def captions(c, t):
    if t < 5.0:  # the whole question from the first frame: it is also the cover
        text(c, 'Does a MAGNET', 540, 265, 116, fill='#FFE14D'); text(c, 'stick to ALL metal?', 540, 395, 92); return
    if 43.95 < t < 45.3: text(c, 'CLANG!', 540, 330, 190, fill='#FFD23A', pop=P(t, 43.95, 0.25)); return
    story_captions(c, t)
    countdown(c, t, 10.2, y=390)
if __name__ == '__main__': main3d(captions, sys.argv)

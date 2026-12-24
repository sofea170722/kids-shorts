import sys; sys.path.insert(0, '../../tools')
from kit3d import *
Y = '#FFE14D'
def captions(c, t):
    if t < 5.45:  # the whole question from the first frame: it is also the cover
        text(c, 'Which is HEAVIER?', 540, 270, 104, fill=Y); text(c, 'Feathers or rocks?', 540, 400, 92); return
    story_captions(c, t)
    countdown(c, t, 9.6, y=560)
    if 43.0 < t < 44.6: text(c, 'ACHOO!', 540, 380, 190, fill=Y, pop=P(t, 43.0, 0.25))
if __name__ == '__main__': main3d(captions, sys.argv)

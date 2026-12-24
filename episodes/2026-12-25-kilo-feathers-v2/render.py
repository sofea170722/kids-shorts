import sys; sys.path.insert(0, '../../tools')
from kit3d import *
Y = '#FFE14D'
def captions(c, t):
    if t < 5.3:  # the whole question from the first frame: it is also the cover
        text(c, 'Which is HEAVIER?', 540, 270, 104, fill=Y); text(c, 'Feathers or rocks?', 540, 400, 92); return
    story_captions(c, t)
    countdown(c, t, 11.5, y=390)
    if 45.4 < t < 47.0: text(c, 'ACHOO!', 540, 380, 190, fill=Y, pop=P(t, 45.4, 0.25))
if __name__ == '__main__': main3d(captions, sys.argv)

import sys; sys.path.insert(0, '../../tools')
from kit3d import *
def captions(c, t):
    if t < 7.4:  # the whole question from the first frame: it is also the cover
        text(c, 'More NECK BONES:', 540, 265, 98, fill='#FFE14D'); text(c, 'you or a giraffe?', 540, 392, 92); return
    story_captions(c, t)
    countdown(c, t, 12.4, y=390)
if __name__ == '__main__': main3d(captions, sys.argv)

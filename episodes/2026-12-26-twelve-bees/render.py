import sys; sys.path.insert(0, '../../tools')
from kit3d import *
def captions(c, t):
    if t < 5.9:  # the whole question from the first frame: it is also the cover
        text(c, 'How many BEES', 540, 265, 118, fill='#FFE14D'); text(c, 'make ONE spoon of honey?', 540, 395, 76); return
    story_captions(c, t)
    countdown(c, t, 11.0, y=390)
if __name__ == '__main__': main3d(captions, sys.argv)

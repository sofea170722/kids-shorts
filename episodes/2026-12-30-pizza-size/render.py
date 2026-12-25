import sys; sys.path.insert(0, '../../tools')
from kit3d import *
def captions(c, t):
    if t < 7.6:  # the whole question from the first frame: it is also the cover
        text(c, 'More PIZZA:', 540, 265, 116, fill='#FFE14D'); text(c, '1 big or 2 small?', 540, 398, 98); return
    if not 13.38 <= t < 15.9: story_captions(c, t)  # no words under the countdown
    countdown(c, t, 13.4, y=390)
if __name__ == '__main__': main3d(captions, sys.argv)

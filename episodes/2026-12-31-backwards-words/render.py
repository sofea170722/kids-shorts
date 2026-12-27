import sys; sys.path.insert(0, '../../tools')
from kit3d import *
def captions(c, t):
    if t < 5.0:  # the whole question from the first frame: it is also the cover
        text(c, 'Same BACKWARDS:', 540, 265, 104, fill='#FFE14D'); text(c, 'BANANA or RACECAR?', 540, 398, 88); return
    if not (13.08 <= t < 15.55 or 47.6 <= t): story_captions(c, t)  # no words under the countdown or the big WOW
    countdown(c, t, 13.1, y=390)
if __name__ == '__main__': main3d(captions, sys.argv)

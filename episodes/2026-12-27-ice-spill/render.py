import sys; sys.path.insert(0, '../../tools')
from kit3d import *
def captions(c, t):
    if t < 6.0:  # the whole question from the first frame: it is also the cover
        text(c, 'The ICE melts.', 540, 265, 112, fill='#FFE14D'); text(c, 'Does the FULL glass spill?', 540, 395, 80); return
    story_captions(c, t)
    countdown(c, t, 10.6, y=390)
    if 41.35 < t < 43.0: text(c, 'SPLASH!', 540, 380, 190, fill='#7FDBFF', pop=P(t, 41.35, 0.25))
if __name__ == '__main__': main3d(captions, sys.argv)

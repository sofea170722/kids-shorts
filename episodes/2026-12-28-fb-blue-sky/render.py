import sys; sys.path.insert(0, '../../tools')
from kit3d import *
Y = '#FFE14D'

def captions(c, t):
    if t < 4.45:  # full text from the first frame: it is also the cover
        text(c, '"Why is the', 540, 300, 128); text(c, 'sky blue?"', 540, 440, 140, fill=Y)
        if t > 2.0: pill(c, 540, 590, 860, 110, '#7B3FE4', pop=P(t, 2.05)); text(c, 'An answer your kids will love', 540, 590, 56, pop=P(t, 2.05))
        return
    if 31.5 < t < 34.3:
        text(c, 'BLACK!', 540, 330, 170, stroke='#2F80FF', pop=P(t, 31.6)); text(c, 'Even in the daytime.', 540, 490, 84, fill=Y, pop=P(t, 32.2)); return
    story_captions(c, t, y=350, size=96)
    if 26.9 < t < 31.4:
        pill(c, 540, 520, 900, 120, '#7B3FE4', pop=P(t, 26.9)); text(c, "The Moon's sky is...?", 540, 520, 70, pop=P(t, 26.9))
        countdown(c, t, 28.95, y=830)

if __name__ == '__main__': main3d(captions, sys.argv)

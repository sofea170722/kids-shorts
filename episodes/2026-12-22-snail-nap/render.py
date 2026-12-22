import sys; sys.path.insert(0, '../../tools')
from kit3d import *
Y, G, O, B = '#FFE14D', '#4CD964', '#FF8A1E', '#3FA9FF'

def captions(c, t):
    T = lambda s, y, z, t0, **k: text(c, s, 540, y, z, pop=P(t, t0), **k)
    if t < 4.0:
        if t < 2.2: T("Hey friends! It's Ollie!", 330, 80, 0.4, fill=Y)
        else: T('This snail can nap', 310, 92, 2.3); T('for MONTHS!', 440, 130, 3.2, fill=Y)
    elif t < 6.4: T('How does it', 320, 100, 4.6); T('do that?', 445, 120, 5.0, fill=Y)
    elif t < 11.0: T('When it gets', 300, 84, 6.5); T('HOT and DRY...', 415, 104, 7.2, fill=O, stroke='#FFFFFF'); T('it hides INSIDE its shell!', 545, 74, 8.7)
    elif t < 13.9: T('Then it shuts the door', 300, 80, 11.1); T('with dried SLIME!', 425, 100, 12.4, fill=Y)
    elif t < 15.6: T('Ew!', 300, 120, 14.0, fill=G, stroke='#FFFFFF'); T('But so CLEVER!', 440, 100, 14.6, fill=Y)
    elif t < 17.9: T('A teeny HOLE', 300, 104, 15.7, fill=Y); T('lets in fresh air!', 425, 88, 16.4)
    elif t < 20.7: T('Snug and safe...', 300, 88, 18.0); T('it waits for MONTHS!', 420, 92, 19.0, fill=Y)
    elif t < 23.2: T('Some DESERT snails', 300, 88, 20.8, fill=O, stroke='#FFFFFF'); T('wait for YEARS!', 425, 110, 21.8, fill=Y)
    elif t < 25.5: T('Wow...', 300, 110, 23.3, fill=Y); T('what a long nap!', 430, 96, 23.9)
    elif t < 33.1:
        T('QUICK QUIZ!', 300, 108, 25.6, fill=Y); T('What wakes the snail up?', 430, 78, 26.3)
        if t > 28.2: pill(c, 540, 560, 900, 120, '#7B3FE4', pop=P(t, 28.2)); T('Sunshine or rain?', 560, 76, 28.3)
        countdown(c, t, 30.4, y=830)
    elif t < 36.2: T("It's RAIN!", 320, 140, 33.2, fill=B, stroke='#FFFFFF'); T('Wet and happy,', 480, 86, 34.4); T('out it pops!', 590, 96, 35.0, fill=Y)
    else: T('Learn something new?', 310, 86, 36.5); T('HIGH FIVE!', 470, 160, 37.5, fill=Y)

if __name__ == '__main__': main3d(captions, sys.argv)

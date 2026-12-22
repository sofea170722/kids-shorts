import sys; sys.path.insert(0, '../../tools')
from kit3d import *
Y, B, O = '#FFE14D', '#1E6BFF', '#FF7A1E'

def captions(c, t):
    T = lambda s, y, z, t0, **k: text(c, s, 540, y, z, pop=P(t, t0), **k)
    if t < 3.9:
        if t < 1.95: T("Hey friends! It's Ollie!", 330, 80, 0.4, fill=Y)
        else: T('WHY is the sky', 320, 100, 2.2); T('BLUE?', 500, 200, 3.4, fill=B, stroke='#FFFFFF')
    elif t < 6.4: T('Can YOU guess?', 320, 108, 4.3, fill=Y)
    elif t < 10.2: T('Sunlight looks WHITE...', 300, 82, 6.5); T('but it hides ALL', 420, 82, 8.2); T('the RAINBOW colours!', 540, 86, 8.9, fill=O, stroke='#FFFFFF')
    elif t < 12.8: T('Our air is full of', 310, 86, 10.3); T('TINY, tiny bits!', 440, 104, 11.2, fill=Y)
    elif t < 15.3: T('BLUE light bounces', 310, 92, 12.9, fill=B, stroke='#FFFFFF'); T('off them the MOST!', 435, 88, 13.8)
    elif t < 17.4: T('Its waves are SHORT', 310, 88, 15.35); T('and WIGGLY!', 440, 108, 16.2, fill=B, stroke='#FFFFFF')
    elif t < 20.3: T('So blue comes at you', 300, 84, 17.6); T('from ALL over', 430, 104, 18.5, fill=Y); T('the sky!', 560, 104, 19.0, fill=Y)
    elif t < 23.1: T('At SUNSET...', 310, 104, 20.4, fill=Y); T('light travels through', 440, 78, 21.2); T('MORE air!', 555, 96, 22.0, fill=Y)
    elif t < 26.6: T('Blue gets bounced away...', 300, 74, 23.15); T('so we see', 415, 80, 24.7); T('ORANGE and RED!', 535, 100, 25.2, fill=O, stroke='#FFFFFF')
    elif t < 33.1:
        T('QUICK QUIZ!', 300, 108, 26.7, fill=Y); T('The Moon has NO air.', 430, 82, 27.5)
        if t > 29: pill(c, 540, 565, 960, 120, '#7B3FE4', pop=P(t, 29.0)); T('What colour is its sky?', 565, 70, 29.0)
        countdown(c, t, 30.7, y=830)
    elif t < 36.0: T("It's BLACK!", 320, 136, 33.2, stroke='#2F80FF'); T('No air...', 480, 86, 34.4); T('no blue sky!', 595, 90, 35.1, fill=Y)
    else: T('Learn something new?', 310, 86, 36.4); T('HIGH FIVE!', 470, 160, 37.5, fill=Y)

if __name__ == '__main__': main3d(captions, sys.argv)

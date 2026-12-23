import sys; sys.path.insert(0, '../../tools')
from kit3d import *
def captions(c, t):
    story_captions(c, t)
    countdown(c, t, 47.10, y=1000)
if __name__ == '__main__': main3d(captions, sys.argv)

import sys, json, os; sys.path.insert(0, '../../tools')
from kit3d import *
CD = None
def captions(c, t):
    global CD
    if CD is None: V = json.load(open('voice.json')); CD = (V[3]['end'] + 0.35, V[1]['start'] - 0.1)
    if t < CD[1]:  # the whole question from the first frame: it is also the cover
        text(c, 'Is the Moon', 540, 262, 112, fill='#FFFFFF'); text(c, 'FOLLOWING YOU?', 540, 396, 108, fill='#FFE14D'); return
    if not CD[0] - 0.05 <= t < CD[0] + 2.45: story_captions(c, t)
    countdown(c, t, CD[0], y=390)
if __name__ == '__main__': main3d(captions, sys.argv)

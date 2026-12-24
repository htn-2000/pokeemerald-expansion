"""The dance beat shared by the two lighter brother themes (songs/rival_tate, songs/rival_kip), a match for Heston's "Big Brother":
four-to-the-floor kick, claps, off-beat hats, a galloping bass and a short chugging guitar. No booms, no long low notes."""
from boss_lib import *
def beat(S, t, n, k=1, kick="0 1 2 3", back="s 1 3", hat=.25, crash=True, fill=True):
    for i in range(n):
        S.hits(t+4*i, f"k {kick}|{back}" + ("|c 0" if crash and i % 8 == 0 else "") + ("|t 3.25 3.5|T 3.75" if fill and i % 8 == 7 else ""), k*.95)
        for j in range(int(4/hat)):
            o = j*hat; S.add("hats", t+4*i+o, hat*.5, 84, (106 if o % 1 == .5 else 58)*k)
def gallop(S, t, chs, k=1, gtr=True, step=4):
    for i, n in enumerate(chs):
        c = C(n); lo = c.bass(31); x = t + i*step
        for h in range(int(step/2)):
            for o, d, q in ((.5,.23,0),(.75,.23,0),(1,.4,0),(1.5,.23,12),(1.75,.23,0)) if h % 2 else ((0,.4,0),(.5,.23,0),(.75,.23,0),(1.25,.23,0),(1.5,.4,12)): S.add("bass", x+2*h+o, d, lo+q, (112 if o in (0,1) else 96)*k)
            if gtr:
                for o, d in ((0,.55),(.75,.55),(1.5,.35)): S.add("guitar", x+2*h+o, d, c.bass(40), 106*k)
def stabs(S, tr, t, chs, v, lo=60, at=(.5,1.5,2.5,3.5), d=.3, step=4, n=2):
    for i, c in enumerate(chs):
        for o in at:
            if o < step:
                for p in C(c).up(lo, n): S.add(tr, t+i*step+o, d, p, v)

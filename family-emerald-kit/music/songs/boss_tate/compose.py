"""Tate (Elite Four #3, Ground; Heston's brother): Dvorak, Symphony No. 9 "From the New World", finale (1893, public domain), as a boss fight.
Tunes, runway and harmony follow the score (../new_world); the grooves, the climb, the dive and the landing are Claude's.
Character: cool, city-loving, high-flying, "Don't cry when I bury you". Shape: he takes off and comes down on you. Dvorak's opening is
the runway. The main theme, a cool night drive, then a sunny view from above. After that the tune climbs and the floor is taken away
under it: drums go, then bass, until one violin hangs in the air. It dives, and the peak is the LANDING, the theme at its very lowest."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/.."]
from boss_lib import *
S = Song(4, dict(drums=(0,118,0,2), trumpet=(56,112,8,1), violins=(41,108,14,1), trombone=(57,96,-14,1), lead=(39,88,4,1), bass=(38,92,0,1), solo=(40,112,-6,1), piano=(1,108,10,3), guitar=(30,84,-4,1), hats=(127,84,-12,1)))   # most important first
TH = ["E5 1|E5 1|F#5 1|G5 1", "F#5 1|F#5 .5|E5 .5|E5 2", "E5 1|E5 1|D5 1|B4 .5|D5 .5", "E5 1|E5 2|E5 1", "E5 1|E5 1|F#5 1|G5 1", "F#5 1|F#5 .5|E5 .5|E5 2", "E5 1|G5 .25|E5 .25|G5 .5|B5 1|B4 1", "E5 2.5|R 1.5"]
THC = ["Em Em", "Am Am", "Em G/D", "Em Em", "Em Em/G", "Am Am", "G B7", "Em Em"]
def tune(tr, t, bars, v, o=0): S.line(tr, t, "|".join(bars), v, o)
def bed(t, chs, k, style, fill=True):
    for i, two in enumerate(chs):
        x = t + 4*i; c2 = [C(c) for c in two.split()]
        for h, c in enumerate(c2):
            y = x + 2*h; lo = c.bass(28)
            if style == "charge":
                for o, d, q in ((0,.45,0),(.5,.2,0),(.75,.2,0),(1,.45,0),(1.5,.45,12)): S.add("bass", y+o, d, lo+q, (116 if o == 0 else 96)*k)
                S.add("guitar", y, 1.4, c.bass(40), 102*k); S.add("guitar", y+1.5, .4, c.bass(40), 90*k)
                for o in (0, 1): 
                    for p in c.up(55, 3): S.add("piano", y+o, .4, p, (104 if o == 0 else 84)*k)
            elif style == "drive":                                    # half time, off the beat: a car at night
                for o, d, q in (((0,1.2,0),(1.5,.45,12)) if h == 0 else ((.5,.45,0),(1,.7,0))): S.add("bass", y+o, d, lo+q, 106*k)
                u = c.up(57, 4)
                for j, q in enumerate((0,2,1,3)): S.add("piano", y+j*.5, .7, u[q], (84 if j % 2 == 0 else 68)*k)
            elif style == "air":
                u = c.up(60, 5)
                for j, q in enumerate((0,1,2,3)): S.add("piano", y+j*.5, .9, u[q], (78 if j == 0 else 62)*k)
            elif style == "stomp":
                for o in (0, 1): S.add("bass", y+o, .8, lo, 122*k); S.add("piano", y+o, .7, lo+12, 118*k); S.add("piano", y+o, .7, lo+24, 104*k)
        if style == "charge": S.hits(x, "k 0 .75 2 2.75|s 1 3" + ("|t 3.25 3.5|T 3.75" if fill and i % 4 == 3 else ""), k); S.hats(x, .5, 8, 100*k, 58*k)
        if style == "drive": S.hits(x, "k 0 2.5|s 2|o 2" + ("|k 3.5" if i % 2 else ""), k*.95); S.hats(x, .25, 16, 84*k, 40*k, 4)
        if style == "stomp": S.hits(x, "k 0 1 2 3|x 0 2|s 1 3" + ("|T 3.33 3.67" if i % 4 == 3 else ""), k); S.hats(x, .5, 8, 60*k, 104*k)
t = S.sec("runway", 9)
def step(x, d, p, v, up=0):
    S.add("bass", t+x, d, 28 + (p - 28) % 12, v); S.add("piano", t+x, d, p - 12, v); S.add("trombone", t+x, d, p, v*.9); up and S.add("violins", t+x, d, p + 12, v); up and S.add("piano", t+x, d, p, v*.9)
for x, d in ((0,1.5),(4,1.5),(8,1),(10,1)): step(x, d, 47, 88 + 2*x); step(x + d, .5, 48, 96 + 2*x); S.hits(t+x, "k 0|b 0" if x < 8 else "k 0", .8 + x*.015)
for j, p in enumerate((48,49,51,52,54,55,57,58)): step(12+j, .5, 47, 100 + 2*j, 1); step(12.5+j, .25, p, 104 + 2*j, 1); S.hits(t+12+j, "k 0|T .5", .88 + j*.012)
for j, p in enumerate((60,60,61,63)): step(20+2*j, 1, 59, 112 + 2*j, 1); step(21+2*j, .5, p, 116 + 2*j, 1); S.hits(t+20+2*j, "k 0|s 1|x 0")
for x in (29,30,31): S.hits(t+x, "k 0|s 0|x 0"); [S.add(tr, t+x, .5, p, 120) for tr, p in (("trumpet",75),("violins",79),("trombone",58),("bass",39),("guitar",51),("piano",63),("piano",67))]
for tr, p in (("trumpet",75),("violins",78),("trombone",57),("bass",35),("guitar",47)): S.add(tr, t+32, 3.4, p, 112)
S.hits(t+32, "c 0|" + "T " + " ".join(f"{j*.25:g}" for j in range(4, 14)), .95)
t = S.sec("theme", 16)
for r in (0, 1):
    q = t + 32*r; v = 98 + 7*r; bed(q, THC, .82 + .06*r, "charge"); tune("trumpet", q, TH, v); tune("trombone", q, TH, v*.8, -1); S.hits(q, "c 0")
    if r: tune("violins", q, TH, v, 0)
    else:
        for i in range(8): S.hits(q+4*i, "x 0", .8)
CITY = ["B4 2|C5 1|D5 1", "C5 1.5|B4 .5|B4 2", "B4 2|A4 1|G4 .5|A4 .5", "B4 3|B4 1"]; CC = ["Em D7", "Am Em", "Em Am", "B7 B7"]
C2 = ["E5 2|F#5 1|G5 1", "F#5 1.5|E5 .5|E5 2", "E5 2|D5 1|B4 .5|D5 .5", "E5 3|E5 1", "E5 2|F#5 1|G5 1", "A5 1.5|A5 .5|B5 2", "E5 2|F#5 1|D#5 1", "E5 2|F#5 1|D#5 1"]
C2C = ["Em Em", "Am Am", "Em G", "Em Em", "Em Em", "Am Em", "C B7", "C B7"]
t = S.sec("night drive", 16)
bed(t, CC*2, .88, "drive"); tune("solo", t, CITY*2, 100); tune("lead", t+16, CITY, 84)
bed(t+32, C2C, .98, "drive"); tune("violins", t+32, C2, 108); tune("solo", t+32, C2, 96, -1); tune("lead", t+48, C2[4:], 96); S.hits(t+32, "c 0", .9)
t = S.sec("rooftop", 8)
tune("solo", t, ["R 4", "R 1|G4 1|F#4 1|E4 1", "E4 3|D4 1", "D4 1|B4 1|A4 1|G4 1", "D5 1|B4 1|A4 1|G4 1", "F#5 1|E5 1|D5 1|C5 1", "B4 2|D5 2", "B4 2|A4 2"], (84, 108))
bed(t, ["B7 B7", "Em Em", "Am Am", "G G", "G G", "C Am", "G G", "D D7"], 1.0, "air")
for i, c in enumerate("B Em Am G G C G D".split()): S.add("trombone", t+4*i, 3.8, C(c).up(50, 1)[0], 58 + 3*i); S.add("bass", t+4*i, 3.6, C(c).bass(35), 60 + 4*i)
S.hits(t+24, "k 0 2 4 5 6 7", .8)
F1 = ["G4 1.5|B4 .5|A4 1.5|G4 .5", "A4 1.5|C5 .5|B4 1.5|A4 .5", "|".join(["B4 .5"]*8), "B4 1|A4 1|G4 2"]; F2 = ["G5 1.5|F#5 .5|G5 1.5|B4 .5", "A4 1|C5 1|B4 1|A4 1"]*2
t = S.sec("flying", 12); FC = ["G G", "D7 D7", "Em Em", "D G"]
bed(t, FC*2 + ["G G", "D7 G", "G G", "D7 D7"], .98, "charge"); tune("trumpet", t, F1*2 + F2, 114); tune("lead", t, F1*2 + F2, 108, 1); tune("violins", t+16, F1 + F2, 110, 1); S.hits(t, "c 0"); S.hits(t+32, "c 0")
# the floor goes away: each step is higher and has less under it
t = S.sec("lift-off", 8)
UP = [("E5 1|E5 1|F#5 1|G5 1|F#5 1|F#5 .5|E5 .5|E5 2", "Em"), ("G5 1|G5 1|A5 1|B5 1|A5 1|A5 .5|G5 .5|G5 2", "C"), ("B5 1|B5 1|C6 1|D6 1|C6 1|C6 .5|B5 .5|B5 2", "G"), ("D6 1|D6 1|E6 1|F#6 1|E6 1|E6 .5|D#6 .5|D#6 2", "B7")]
for i, (l, c) in enumerate(UP):
    x = t + 8*i; S.line("solo", x, l, 114 - 4*i); c = C(c)
    if i < 3: S.line("violins", x, l, (112, 96, 74)[i], -1 if i else 0)
    if i < 2: S.line("trumpet", x, l, 106 - 26*i, 0 if i == 0 else -1)
    if i == 0: bed(x, ["Em Em", "Em Em"], .92, "charge", False)
    if i == 1:
        for j in range(8): S.hits(x+j, "k 0", .8 - .05*j); S.add("bass", x+j, .8, c.bass(40), 92 - 7*j)
    for j in range(16): S.add("piano", x+j*.5, .8, c.up(60 + 3*i, 4)[(0,1,2,3,2,3,1,2)[j % 8]], (80, 78, 68, 56)[i])
t = S.sec("dive", 2)
S.add("solo", t, 4, 90, 92); S.add("piano", t, 3, 87, 44)
run = [p for p in range(88, 27, -1) if p % 12 in (4,6,7,9,11,0,3)][:32]
for j in range(24):
    p = run[j]; x = t + 4 + j/6; S.add("solo" if p > 57 else "trombone", x, .2, p, 88 + j*1.5); j > 5 and S.add("piano", x, .2, p - 12 if p > 40 else p, 88 + j*1.5)
S.hits(t+6, "T 0 .33 .67|t 1 1.25 1.5 1.75", .95)
t = S.sec("landing", 16)
bed(t, THC, 1.06, "stomp"); tune("trombone", t, TH, 124, -1); tune("guitar", t, TH, 118, -1); tune("violins", t, TH, 104, -1); S.hits(t, "c 0|b 0"); S.hits(t+16, "c 0|b 0")
q = t + 32; bed(q, THC, 1.08, "charge"); tune("trumpet", q, TH, 125); tune("lead", q, TH, 122); tune("trombone", q, TH, 118, -1); S.hits(q, "c 0|b 0"); S.hits(q+16, "c 0")
for i, two in enumerate(THC):                                        # Dvorak's galloping triplets on top
    for h, c in enumerate(two.split()):
        u = C(c).up(76, 3)
        for j in range(6): S.add("violins", q+4*i+2*h+j/3, .3, u[(2,1,0,1,2,1)[j]], 112 if j % 3 == 0 else 92)
t = S.sec("runway again", 4)
for x, d, v in ((0,1.5,112),(4,1.5,100),(8,1,92),(10,1,96)): step(x, d, 47, v); step(x+d, .5, 48, v); S.hits(t+x, "k 0|b 0", v/118)
for j, p in enumerate((48,51,54,57)): step(12+j, .5, 47, 100+4*j, 1); step(12.5+j, .25, p, 104+4*j, 1); S.hits(t+12+j, "k 0|T .5", .9+.03*j)
S.save(H, "boss_tate", "Tate: Dvorak New World finale, boss remix", 156, S.at["theme"], "custom_brothers")

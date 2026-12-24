"""Original Elite Four theme for G. Sandy, version 3: "Porch Light" (E minor to G and A major). Hook = a gentle climb up the porch steps.
Shape: the fight comes FIRST. The loud showdown is in the first half, then the gallop rides off and leaves the hook alone on harmonica. The real climax
grows out of that quiet over sixteen bars with no drums, only more and more people singing, slows down as it arrives, and is all warmth."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
S = Song([("in","Em Em"), ("V","Em C G D Em C Am B"), ("H2","Em C Em D Em C D Em"), ("W","Em C Am B"), ("L","G C G D G C D G"), ("U","G Em C D Em C D E"),
          ("K","A D F#m E A D E A"), ("O","F#m D Em B")])
C1 = "D4 .5|G4 .5|B4 1.5|A4 .5|G4 1|"
HOOK = C1+"E4 .5|G4 .5|C5 3|D4 .5|G4 .5|B4 1.5|A4 .5|B4 1|A4 3|R 1|"+C1; E1 = "E4 .5|G4 .5|E5 3|D5 .5|C5 .5|B4 1|A4 1|F#4 1|G4 3|R 1"
BIG = "D4 .5|G4 .5|D5 1.5|C5 .5|B4 1|E4 .5|G4 .5|G5 3|D4 .5|G4 .5|B4 1.5|A4 .5|B4 1|A4 3|R 1|D4 .5|G4 .5|D5 1.5|C5 .5|B4 1|E4 .5|C5 .5|A5 3|G5 .5|F#5 .5|D5 1|A4 1|F#4 1|G4 3|R 1"
S.put("gtr","in",118,"E3 .5|G3 .5|B3 1.5|A3 .5|G3 1|E3 .5|G3 .5|B3 3")
S.put("whis","V",104,"E5 2|G5 1|F#5 1|E5 1.5|D5 .5|C5 2|B4 2|D5 1|G5 1|F#5 3|R 1|E5 2|G5 1|B5 1|A5 1|G5 1|E5 2|E5 1.5|D5 .5|C5 1|A4 1|D#5 1|F#5 1|B4 2")
S.put("fid","V",84,"E3 4|G3 4|D4 4|A3 4|B3 4|C4 4|C4 2|A3 2|B3 2|D#4 2")
S.put("tpt","H2",112,HOOK+E1); S.put("fid","H2",100,HOOK+E1,1)
S.put("whis","W",84,"R 2|E5 1|D5 1|C5 4|R 2|C5 1|A4 1|B4 4")
S.put("harm","L",96,HOOK+E1)
RISE = "D4 .5|G4 .5|B4 1.5|A4 .5|G4 1|E4 .5|G4 .5|B4 3|E4 .5|G4 .5|C5 1.5|B4 .5|A4 1|F#4 .5|A4 .5|D5 3|G4 .5|B4 .5|E5 1.5|D5 .5|B4 1|G4 .5|C5 .5|E5 3|A4 .5|D5 .5|F#5 1.5|E5 .5|D5 1|B4 .5|E5 .5|G#5 3"
S.put("fid","U",112,RISE); S.harm("fid","harm","U",88)
S.put("fid","K",127,BIG,shift=2); S.put("tpt","K",112,HOOK+E1,shift=2); S.harm("fid","harm","K",112)
S.put("gtr","O",100,"E3 .5|A3 .5|C#4 1.5|B3 .5|A3 1|D3 .5|A3 .5|D4 3|E3 .5|G3 .5|B3 1.5|A3 .5|G3 1|F#3 .5|B3 .5|D#4 3")
GAL = [(0,0),(.5,-18),(.75,-10),(1,-4),(1.5,-18),(1.75,-10),(2,-2),(2.5,-18),(2.75,-10),(3,-4),(3.5,-14),(3.75,-6)]
for k, (s, i, c) in enumerate(S.bars):
    t = k*4; b = c.bass(31); five = b+7 if b+7 < 43 else b-5
    base = {"in":92,"V":112,"H2":126,"W":104-20*i,"K":104,"O":[0,0,62,84][i%4]}.get(s, 0)
    if base: S.hits("gallop", t, 56, [(o, max(24, base+d)) for o, d in GAL] if s != "K" else [(0,120),(1.5,92),(2,112),(3,100),(3.5,92)], .3)
    if s in ("in","L","O"): S.add("bass", t, 3.6, b, 86)
    elif s == "W": S.add("bass", t, 1.8, b, 104-8*i); S.add("bass", t+2, 1.8, five, 92-8*i)
    elif s == "U": S.add("bass", t, 1.9, b, 84+5*i); S.add("bass", t+2, 1.9, five, 78+5*i)
    elif s == "K": S.add("bass", t, 1.4, b, 124); S.add("bass", t+1.5, .4, five, 108); S.add("bass", t+2, 1.9, b, 120)
    else:
        for o, d, n, v in ((0,.45,b,120),(.5,.22,b,96),(.75,.22,b,100),(1,.9,five,108),(2,.45,b,118),(2.5,.22,b,96),(2.75,.22,b,100),(3,.9,five,110)): S.add("bass", t+o, d, n, v)
    if s == "L": pick = [(0,0,76),(1,2,58),(2,1,68),(3,2,58)]
    elif s in ("U","K"): pick = [(j*.5, (0,2,3,4,3,2,1,2)[j], (72+5*i if s == "U" else 112) - (0 if j%4==0 else 18)) for j in range(8)]
    elif s in ("V","H2","W"): pick = [(j*.5+x, n, (104 if x == 0 else 80) - (18*i if s == "W" else 0)) for j, n in enumerate((0,2,3,2,1,2,3,2)) for x in ((0,.25) if j%2 else (0,))]
    else: pick = []
    for o, x, v in pick: S.add("gtr", t+o, .7, c.tone(x, 45), v)
    if s in ("V","H2","U","K"): S.add("choir", t, 4, c.tone(1 if s != "K" else 2, 57), {"V":84,"H2":92,"U":52+9*i,"K":124}[s])
    if s == "in" or (s in ("V","H2","K") and i%4 == 0): S.add("bell", t, 3.5, c.tone(0, 64), 112)
    if s == "K" and i in (1,5): S.add("bell", t, 3.5, c.tone(2, 76), 104)
    if s == "H2":
        S.hits("drums", t+.001, 38, [(1,118),(3,118),(3.75,80)]); S.hits("drums", t, 36, [(0,122),(1.5,100),(2,118),(2.75,100)])
        if i in (0,4): S.add("drums", t, 1, 57, 116)
    elif s == "V": S.hits("drums", t, 38, [(1,84),(3,88)])
    elif s == "K": S.hits("drums", t, 36, [(0,116),(2.5,96)]); S.hits("drums", t, 38, [(2,104)]); [S.add("drums", t, 2, 57, 118) for _ in (0,) if i in (0,1,5)]
S.save(H + "/gsandy3-source.mid", 104, ["tpt","fid","harm","whis","gtr","bass","choir","gallop","drums","bell"])

"""Original Gym 1 theme for Salman, version 3: "Falcon over Dhahran" (D Hijaz). Hook = a leap of a fifth and a tumble down the Hijaz scale.
Shape: a wedding dance that will not slow down. The quiet part is the opening, one oud, slow. From then on the tempo itself is the build:
120 beats a minute, then an acceleration from 120 to 156 while oud and strings trade the hook, a finish at full speed and a dead stop."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
HK = "D D Eb D D Cm Eb D"
S = Song([("S","D D D D"), ("H1",HK), ("V","Gm F Eb D Gm Cm Gm D"), ("H2",HK), ("X","D D Eb Eb D D Cm D D Eb D D"), ("K1","G G Ab G G Fm Ab G"), ("K2",HK), ("Q","D D")])
C1 = "D4 .5|A4 1|Bb4 .25|A4 .25|G4 .5|F#4 .5|Eb4 .5|D4 .5|"; T1 = "R .5|F#4 .5|G4 .5|F#4 .5|Eb4 .5|D4 1.5|"
HOOK = C1+T1+"Eb4 .5|Bb4 1|C5 .25|Bb4 .25|A4 .5|G4 .5|F#4 .5|Eb4 .5|"+T1+C1+"R .5|Eb4 .5|G4 .5|C5 .5|Bb4 .5|G4 1.5|"
E1 = "G4 .5|Eb5 1|D5 .25|C5 .25|Bb4 .5|A4 .5|G4 .5|F#4 .5|"+T1.rstrip("|"); E2 = "G4 .5|G5 1|F#5 .25|Eb5 .25|D5 .5|C5 .5|Bb4 .5|A4 .5|D5 .5|F#5 .5|G5 .5|F#5 .5|Eb5 .5|D5 1.5"
S.put("oud","S",108,C1+T1+"D3 1|A3 .5|Bb3 .25|A3 .25|G3 .5|F#3 .5|Eb3 1|D3 3|R 1")
S.put("oud","H1",116,HOOK+E1); S.put("oud","H2",108,HOOK+E1); S.put("strings","H2",110,HOOK+E1,1)
S.put("ney","V",108,"D5 3|C5 .5|Bb4 .5|C5 2|A4 2|Bb4 3|A4 .5|G4 .5|A4 4|G4 2|Bb4 2|C5 3|D5 .5|Eb5 .5|D5 3|C5 .5|Bb4 .5|A4 4")
# the trade: two bars each, then one bar, then half a bar, then together
S.put("oud","X",118,C1+T1+"R 4|R 4|"+C1+"R 4|Eb4 .5|G4 .5|C5 .5|G4 .5|R 2|D4 .5|A4 1|Bb4 .25|A4 .25|R 2|D4 .5|A4 .5|R 1|D4 .5|A4 .5|R 1|Eb4 .5|Bb4 .5|R 1|Eb4 .5|Bb4 .5|R 1|"+C1+C1.rstrip("|"))
S.put("strings","X",116,"R 4|R 4|Eb5 .5|Bb5 1|C6 .25|Bb5 .25|A5 .5|G5 .5|F#5 .5|Eb5 .5|R .5|G5 .5|Bb5 .5|G5 .5|F#5 .5|Eb5 1.5|R 4|D5 .5|A5 1|Bb5 .25|A5 .25|G5 .5|F#5 .5|Eb5 .5|D5 .5|R 2|G5 .5|Eb5 .5|C5 .5|G4 .5|R 2|G5 .5|F#5 .5|Eb5 .5|D5 .5|R 1|Bb5 .5|A5 .5|R 1|Bb5 .5|A5 .5|R 1|C6 .5|Bb5 .5|R 1|C6 .5|Bb5 .5|D5 .5|A5 1|Bb5 .25|A5 .25|G5 .5|F#5 .5|Eb5 .5|D5 .5|D5 .5|A5 1|Bb5 .25|A5 .25|G5 .5|F#5 .5|Eb5 .5|D5 .5")
S.put("lead","K1",122,HOOK+E1,shift=5); S.put("strings","K1",118,HOOK+E1,shift=5); S.put("oud","K1",112,HOOK+E1,shift=5); S.put("leadc","K1",112,HOOK+E1,1,shift=5)
S.put("lead","K2",127,HOOK+E2,1); S.put("strings","K2",122,HOOK+E2); S.put("oud","K2",112,HOOK+E1); S.put("leadc","K2",118,HOOK+E1,1)
Z = "D4 .25|D4 .25|D4 .5|R 1|D4 .25|D4 .25|D4 .5|R 1|A4 .25|Bb4 .25|A4 .25|G4 .25|F#4 .25|G4 .25|F#4 .25|Eb4 .25|D4 .5|R 1.5"
S.put("oud","Q",122,Z); S.put("strings","Q",118,Z)
HAND = [(0,60,124),(.5,62,108),(.75,64,64),(1.25,64,60),(1.5,62,110),(2,60,118),(2.5,64,70),(2.75,64,60),(3,62,114),(3.25,64,64),(3.5,65,84),(3.75,64,72)]
MALF = [(0,60,124),(.75,62,108),(1.5,62,112),(1,65,60),(1.25,64,64),(2,60,120),(2.75,62,108),(3.5,62,112),(3,65,64),(3.25,64,66)]        # malfuf, the faster dance beat
for k, (s, i, c) in enumerate(S.bars):
    t = k*4; b = c.bass(33); top = s in ("K1","K2")
    if s in ("H1","V","H2"): [S.add("hand", t+o, .25, n, v if s != "V" else int(v*.8)) for o, n, v in HAND]
    elif s == "X" or top: [S.add("hand", t+o, .25, n, min(127, v + (0 if top else i-8))) for o, n, v in MALF]
    elif s == "Q": [S.add("hand", t+o, .25, 60, 124) for o in ((0,.25,.5,2,2.25,2.5) if i == 0 else (0,.5,1,1.5,2))]
    if s in ("H1","V"):
        for o, d in ((0,1.4),(1.5,.45),(2,.9),(3,.9)): S.add("bass", t+o, d, b, 100 if s == "V" else 112)
    elif s == "H2" or s == "X" and i < 8: S.hits("bass", t, b, [(0,120),(.75,100),(1.5,108),(2,116),(2.75,100),(3.5,108)], .4)
    elif top or s == "X":
        for j, x in enumerate((0,None,0,12,None,0,12,0,0,None,0,12,None,0,7,0)):
            if x is not None: S.add("bass", t+j*.25, .22, b+x, 124 - (0 if j%4==0 else 16))
    elif s == "Q": S.hits("bass", t, 38, [(0,122),(.5,118),(2,122),(2.5,118)] if i == 0 else [(0,120),(2,127)], .3)
    if s == "H2" or s == "X" and i < 8: S.hits("drums", t, 36, [(0,112),(2,108)]); S.hits("drums", t, 39, [(1,88),(3,92)])          # hand claps
    elif s == "X" or top:
        S.hits("drums", t, 36, [(o,122) for o in range(4)]); S.hits("drums", t+.001, 38, [(1,118),(3,118)] + ([(1.75,84),(3.75,90)] if top else []))
        if i == 0: S.add("drums", t, 1, 57, 112)
    if s == "X" and i >= 4 or top:
        for j in range(16): S.add("arp", t+j*.25, .2, c.tone((0,1,2,3,2,1)[(i*16+j)%6], 62 if s != "K1" else 67), (64+4*i if s=="X" else 108) - (0 if j%4==0 else 26))
    if s == "V" or top:
        for x in (1,2): S.add("pad", t, 4, c.tone(x, 55), 76 if s == "V" else 108)
S.save(H + "/salman4-source.mid", 120, ["oud","strings","ney","lead","leadc","pad","bass","arp","hand","drums"])

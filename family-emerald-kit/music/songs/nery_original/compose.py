"""Original Elite Four theme for Nery (2.0, Tate's and Kip's routes): "The House Is Mine" (C minor, 98 bpm).
The caretaker's kitchen tune, on a soft guitar in C major, turns without warning into a salsa battle in C minor: same tune, new face.
Latin side: montuno piano, tumbao bass that lands ahead of the beat, 3-2 clave, congas, trumpets, a flamenco-coloured guitar verse.
Battle side: distorted guitar, synth, four-on-the-floor kick.
Shape: surprises. A cha-cha-cha ending that fools you, the kitchen tune again as if nothing had happened, then everything returns a third higher."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
HK = "Cm Fm G7 Cm Cm Ab Fm G7"
S = Song([("home","C F"), ("H1",HK), ("V","G Ab G Ab Fm G Ab G"), ("H2",HK), ("M","Cm Cm Fm G7 Cm Cm Ab G7"), ("FE","Cm C F G7"),
          ("K","Ebm Abm Bb7 Ebm Ebm B Abm Bb7"), ("T","Ab Bb Cm G7")])
C1 = "G4 .5|C5 .25|Eb5 .5|D5 .25|C5 .5|G5 1.25|R .75|"
HOOK = C1 + """F5 .5|Eb5 .25|D5 .5|C5 .25|Ab4 .5|C5 1|R 1|B4 .5|D5 .25|F5 .5|Eb5 .25|D5 .5|Ab5 1.25|R .75|G5 .5|F5 .25|Eb5 .5|D5 .25|B4 .5|C5 1|R 1|""" + C1
E1 = "Ab5 .5|G5 .25|F5 .5|Eb5 .25|C5 .5|Eb5 1|R 1|F5 .5|G5 .25|Ab5 .5|G5 .25|F5 .5|C5 1|Ab4 1|G4 .5|B4 .25|D5 .5|F5 .25|D5 .5|G5 1|R 1"
E2 = "Ab5 .5|G5 .25|F5 .5|Eb5 .25|C5 .5|Eb5 1|R 1|F5 .5|G5 .25|Ab5 .5|G5 .25|F5 .5|C6 1|Ab5 1|G5 .5|F5 .25|D5 .5|B4 .25|D5 .5|G5 1|R 1"
KITCHEN = "G4 .5|C5 .25|E5 .5|D5 .25|C5 .5|G5 1.25|R .75|F5 .5|E5 .25|D5 .5|C5 .25|A4 .5|"
S.put("gtr","home",100,KITCHEN+"C5 1|R 1"); S.put("gtr","FE",100,KITCHEN+"C5 1|R 1|G4 .5|B4 .25|D5 .5|F5 .25|D5 .5|R 2",bar=1,bars=3)
S.put("tpt","H1",104,HOOK+E1)
S.put("tpt","H2",116,HOOK+E1); S.put("syn","H2",110,HOOK+E1); S.put("chip","H2",104,HOOK+E1,1)
S.put("tpt","K",124,HOOK+E1,shift=3); S.put("syn","K",124,HOOK+E2,shift=3); S.put("chip","K",116,HOOK+E1,1,shift=3)
S.put("gtr","V",118,"""G4 .25|Ab4 .25|B4 .25|C5 .25|D5 .5|C5 .25|B4 .25|C5 .25|B4 .25|Ab4 .5|G4 1|C5 .75|Eb5 .25|C5 .5|Ab4 .5|Bb4 .5|C5 .5|Ab4 1
B4 .25|C5 .25|D5 .25|Eb5 .25|F5 .5|Eb5 .25|D5 .25|Eb5 .25|D5 .25|C5 .5|B4 1|Eb5 .75|F5 .25|Eb5 .5|C5 .5|Ab4 .5|Bb4 .5|C5 1
F5 .75|Ab5 .25|G5 .5|F5 .5|Eb5 .25|F5 .25|Eb5 .25|C5 .25|Ab4 1|D5 .75|F5 .25|Eb5 .5|D5 .5|C5 .25|D5 .25|C5 .25|B4 .25|G4 1
C5 .25|Eb5 .25|Ab5 .5|G5 .25|F5 .25|Eb5 .5|C5 .5|Eb5 .5|F5 1|G5 .5|G5 .5|F5 .5|D5 .5|B4 1|R 1""")
# mambo: trumpets call, synth answers in the gaps; the second time both crowd in
S.put("tpt","M",120,"""R .5|C5 .25|C5 .25|Eb5 .5|G5 .5|R 2|R .5|C5 .25|C5 .25|Eb5 .5|G5 .5|R 2|R .5|C5 .25|C5 .25|F5 .5|Ab5 .5|R 2|R .5|D5 .25|D5 .25|F5 .5|G5 .5|R 2
R .5|C5 .25|C5 .25|Eb5 .5|G5 .5|R .5|C5 .25|C5 .25|Eb5 .5|G5 .5|R .5|C5 .25|C5 .25|Eb5 .5|G5 .5|R .5|C5 .25|C5 .25|Eb5 .5|G5 .5|R .5|Eb5 .25|Eb5 .25|Ab5 .5|C6 .5|R .5|Ab5 .25|Ab5 .25|Eb5 .5|C5 .5|B4 .5|D5 .5|F5 .5|Ab5 .5|G5 1|R 1""")
S.put("syn","M",112,"""R 2|C5 .25|Bb4 .25|G4 .25|F4 .25|G4 .5|R .5|R 2|C5 .25|Bb4 .25|G4 .25|F4 .25|G4 .5|R .5|R 2|Ab4 .25|C5 .25|Bb4 .25|Ab4 .25|F4 .5|R .5|R 2|B4 .25|D5 .25|C5 .25|B4 .25|G4 .5|R .5
G4 2|Eb4 2|G4 2|C5 2|Ab4 2|C5 2|G4 .5|B4 .5|D5 .5|F5 .5|D5 1|R 1""")
S.put("gtr","T",108,"C5 .75|Eb5 .25|Ab5 .5|G5 .5|Eb5 1|C5 1|D5 .75|F5 .25|Bb5 .5|Ab5 .5|F5 1|D5 1|Eb5 .75|D5 .25|C5 .5|G4 .5|Eb5 1|C5 1|B4 .5|D5 .5|F5 .5|G5 .5|B4 1|R 1")
CONGA = [(0,64,50),(.5,62,96),(1,64,56),(1.5,61,108),(1.75,61,100),(2,64,54),(2.5,62,98),(3,64,58),(3.5,63,114),(3.75,63,104)]
CLAVE = (0,.75,1.5,2.5,3)
for k, (s, i, c) in enumerate(S.bars):
    t = k*4; b = c.bass(33); nxt = S.bars[(k+1) % len(S.bars)][2].bass(33); big = s in ("H2","K"); soft = s == "home" or s == "FE" and i > 0
    if soft:
        for o in (0,1,2,3) if not (s == "home" and i == 1 or s == "FE" and i == 3) else (0,1): S.add("piano", t+o+.5, .4, c.tone(1, 55), 66); S.add("piano", t+o+.5, .4, c.tone(2, 55), 62)
        if not (s == "FE" and i == 3): S.add("bass", t, 1.4, b, 74); S.add("bass", t+2, .9, b+7, 66)
        continue
    if s == "FE":                                                              # cha-cha-cha: the ending that isn't one
        for o in (0,.5,1):
            S.add("tpt", t+o, .3, c.tone(3, 62), 124); S.add("syn", t+o, .3, c.tone(2, 60), 116); S.add("bass", t+o, .3, b, 124); S.add("drums", t+o, .3, 38, 122); S.add("perc", t+o, .3, 56, 112)
            for x in (1,2): S.add("piano", t+o, .3, c.tone(x, 60), 116)
        S.add("drums", t+.001, 1, 57, 116); continue
    # montuno piano, in octaves
    if s != "V":
        for o, x in ((0,0),(.5,1),(.75,2),(1.25,1),(1.75,2),(2.25,1),(2.75,3),(3.25,2),(3.75,1)): n = c.tone(x, 58); S.add("piano", t+o, .22, n, 104); S.add("piano", t+o, .22, n+12, 100)
    else:
        for o in (0,.75,1.5,2,2.75,3.5): S.add("piano", t+o, .25, c.tone(1, 55), 92); S.add("piano", t+o, .25, c.tone(2, 55), 88)
    # tumbao: the fifth, then the next root ahead of the beat
    if i == 0 or s == "K": S.add("bass", t, .6, b, 118)
    S.add("bass", t+.75, .6, b+7 if b < 40 else b-5, 112); S.add("bass", t+1.5, 1.1, b, 118); S.add("bass", t+2.75, .6, b+7 if b < 40 else b-5, 112); S.add("bass", t+3.5, .5, nxt, 120)
    for o, n, v in CONGA: S.add("perc", t+o, .25, n, v)
    if s != "V": S.hits("perc", t+.001, 56, [(o, 104) for o in CLAVE], .2)
    else: S.hits("drums", t, 39, [(o, 100) for o in CLAVE], .2)                # palmas
    if big: S.hits("drums", t, 36, [(o, 122) for o in range(4)]); S.hits("drums", t+.001, 38, [(1,114),(3,114)] + ([(3.75,84)] if s == "K" else []))
    elif s in ("H1","M"): S.hits("drums", t, 36, [(0,116),(1.5,96),(2,112),(3.5,100)]); S.hits("drums", t+.001, 38, [(1,90),(3,94)])
    if i == 0 and s != "T": S.add("drums", t+.002, 1, 57, 114)
    if big or s == "M": S.hits("hats", t, 84, [(j*.25, 104 if j%4==2 else 60) for j in range(16)], .12)
    if big or s == "V":
        g = c.bass(40)
        for o in ((0,.25,.5,1,1.25,1.5,2,2.25,2.5,3,3.25,3.5) if big else (0,1.5,3)): S.add("chug", t+o, .22 if big else 1.2, g, 118 if o in (0,1,2,3) else 98)
e = S.sec("home")[1]; S.cut(e-.75, e); e = S.sec("V")[1]; S.cut(e-.5, e)
S.save(H + "/nery-source.mid", 98, ["tpt","syn","gtr","piano","bass","perc","drums","chug","chip","hats"])

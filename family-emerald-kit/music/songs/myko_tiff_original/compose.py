"""Original Gym 7 theme for Myko and Tiff: "Two Voices, One Stage" (F minor pentatonic, 120 bpm). Dan tranh zither (one of them) and a bending solo violin (the other).
Shape: a duet. Each sings a different tune over the same chords, the orchestra fights, they trade lines alone, and the peak is discovering that both tunes fit together."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
HK = "Fm Fm Bbm Eb Fm Db Bbm C5"
S = Song([("in","F5 F5"), ("X",HK), ("Y",HK), ("M","Fm Fm Db Eb Fm Fm Db C5"), ("Q","F5 Eb Db C5"), ("XY",HK), ("XY2","Gm Gm Cm F Gm Eb Cm D5"), ("O","F5 C5")])
X = "C5 .5|F5 .5|Eb5 .5|C5 .5|Bb4 .5|C5 .5|Ab4 1|F4 .5|Ab4 .5|Bb4 .5|C5 .5|Eb5 1.5|C5 .5|F5 .5|Ab5 .5|F5 .5|Eb5 .5|C5 .5|Eb5 .5|Bb4 1|Bb4 .5|C5 .5|Eb5 .5|F5 .5|Eb5 2|C5 .5|F5 .5|Eb5 .5|C5 .5|Bb4 .5|C5 .5|Ab4 1|F4 .5|Ab4 .5|Bb4 .5|C5 .5|Ab5 1.5|F5 .5|Ab5 .5|F5 .5|Eb5 .5|F5 .5|Bb5 .5|Ab5 .5|F5 1|C5 .5|G5 .5|F5 .5|Eb5 .5|C5 2"
Y = "F4 3|Ab4 .5|Bb4 .5|C5 4|Bb4 2|F4 1|Ab4 1|G4 3|Eb4 1|F4 2|C5 2|Ab4 3|Bb4 1|Db5 2|Bb4 2|C5 3|R 1"
S.put("tranh","X",118,X); S.put("fid","Y",118,Y,1); S.put("tranh","XY",118,X); S.put("fid","XY",122,Y,1); S.put("tranh","XY2",122,X,shift=2); S.put("fid","XY2",127,Y,1,shift=2)
S.put("tranh","in",112,"F4 .25|Ab4 .25|Bb4 .25|C5 .25|Eb5 .25|F5 .25|Ab5 .25|Bb5 .25|C6 2|Bb5 .25|Ab5 .25|F5 .25|Eb5 .25|C5 .5|Bb4 .5|C5 1|R 1")
S.put("tpt","M",116,"F4 .75|F4 .25|Ab4 .5|Bb4 .5|C5 1|Eb5 1|C5 1.5|Bb4 .5|Ab4 1|F4 1|F5 1.5|Eb5 .5|Db5 1|Ab4 1|Bb4 1|Eb5 1|G5 1|Eb5 1|F4 .75|F4 .25|Ab4 .5|Bb4 .5|C5 1|Eb5 1|F5 1.5|Eb5 .5|C5 1|Ab4 1|Ab5 1.5|F5 .5|Db5 2|C5 1|G4 1|C5 2")
S.put("tranh","Q",112,"C5 .5|F5 .5|Eb5 .5|C5 .5|R 2|Bb4 .5|Eb5 .5|C5 .5|Bb4 .5|R 2|Ab4 .5|C5 .5|R 1|Bb4 .5|Db5 .5|R 1|C5 .25|Eb5 .25|F5 .25|G5 .25|C6 1|R 2")
S.put("fid","Q",116,"R 2|C6 1.5|Ab5 .5|R 2|Bb5 1.5|G5 .5|R 1|F5 1|R 1|Ab5 1|R 2|G5 2"); S.put("tranh","O",96,"F5 .5|Eb5 .5|C5 .5|Bb4 .5|C5 2|Bb4 .5|Ab4 .5|F4 .5|Eb4 .5|C5 2")
out = []                                                                      # the violin slides into and leans on its long notes, as a dan bau would
for a, b, p, v in S.tr["fid"]:
    if b-a >= 2: out += [(a, a+.125, p-2, v-18), (a+.125, a+1.25, p, v), (a+1.25, a+1.375, p+2, v-16), (a+1.375, a+1.5, p, v-6), (a+1.5, a+1.625, p+2, v-18), (a+1.625, b, p, v-6)]
    else: out.append((a, b, p, v))
S.tr["fid"] = out
for k, (s, i, c) in enumerate(S.bars):
    t = k*4; b = c.bass(31); duo = s in ("XY","XY2"); war = s == "M" or duo
    S.hits("wood", t, 76, [(0,96),(1.5,72),(2,88)] if not war else [(0,100),(.75,80),(1.5,92),(2.5,84),(3,96)], .2) if s != "Q" else S.hits("wood", t, 76, [(0,84)], .2)
    if s in ("X","Y"):
        S.add("bass", t, 1.9, b, 98); S.add("bass", t+2, 1.9, b, 90); S.hits("taiko", t, 56, [(0,104),(1.5,72),(2.5,84)] if s == "X" else [(0,112),(1,76),(1.5,92),(2.5,104),(3.5,88)], .5)
        for x in (1,2): S.add("pad", t, 4, c.tone(x, 53), 72 if s == "X" else 84)
        if s == "Y":
            for j in range(8): S.add("cello", t+j*.5, .3, c.tone((0,2,1,2,3,2,1,2)[j], 46), 100 - (0 if j%4==0 else 18))
    if war:
        for j in range(16): 
            if j%4 != 1: S.add("cello", t+j*.25, .2, c.tone((0,0,1,0,2,0,1,0)[j//2], 41), 118 - (0 if j%4==0 else 20))
        for o, d, v in ((0,.7,120),(.75,.7,104),(1.5,.45,112),(2,.7,118),(2.75,.7,104),(3.5,.45,112)): S.add("bass", t+o, d, b, v)
        S.hits("taiko", t, 56, [(0,126),(.75,100),(1.5,112),(2,122),(2.75,100),(3,108),(3.5,114)], .5)
        S.hits("kit", t, 36, [(0,116),(2,112)] if s == "M" else [(o,116) for o in range(4)]); S.hits("kit", t+.001, 38, [(1,112),(3,114)])
        if i in (0,4): S.add("kit", t+.002, 1.5, 57, 116)
        for x in (1,2): S.add("pad", t, 4, c.tone(x, 55), 100)
    if duo: S.add("choir", t, 4, c.tone(1, 60), 108); S.add("tpt", t, 1.4, c.tone(3, 60), 96); S.add("tpt", t+2.5, 1.4, c.tone(2, 60), 88)
    if s == "Q": S.add("choir", t, 4, c.tone(1, 57), 76); S.add("bass", t, 3.8, b, 84)
S.save(H + "/mykotiff-source.mid", 120, ["tranh","fid","tpt","pad","choir","cello","bass","taiko","kit","wood"])

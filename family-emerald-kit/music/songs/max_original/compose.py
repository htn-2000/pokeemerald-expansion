"""Original Gym 5 theme for Max: "Before the Road Split" (F minor to A flat major, 72 bpm). Hook = a held note and a fourth that opens.
Shape: held back. The music swells and stops itself, twice, like someone deciding not to speak. The third time it goes through, into major. Heartbeat timpani, no drum kit build."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
S = Song([("in","Fm"), ("A","Fm Db Ab Eb Fm Db Bbm C"), ("S1","Bbm Db C"), ("B","Fm Db Ab Eb Fm Db Bbm C"), ("S2","Db Ebsus C"), ("S3","Bbm Db Eb C7"), ("K","Ab Eb Fm Db Ab Eb Db Eb"), ("O","Db Bbm C")])
M = "C5 1.5|F5 .5|Eb5 1|C5 1|Db5 1.5|C5 .5|Ab4 2|C5 1.5|Eb5 .5|Ab5 1|G5 1|G5 .5|F5 .5|Eb5 1|Bb4 2|C5 1.5|F5 .5|Eb5 1|C5 1|Db5 1.5|F5 .5|Ab5 2|F5 1|Db5 1|Bb4 1|Db5 1|E5 2|G4 1|C5 1"
MAJ = "C5 1.5|Ab5 .5|G5 1|Eb5 1|Eb5 1.5|F5 .5|G5 2|C5 1.5|Ab5 .5|G5 1|F5 1|F5 1.5|Eb5 .5|Db5 2|C5 1.5|Ab5 .5|G5 1|Eb5 1|G5 1.5|Ab5 .5|Bb5 2|C6 1|Ab5 1|F5 1|Ab5 1|G5 2|Bb4 2"
S.put("mel","A",108,M); S.put("cello","B",112,M,-1); S.put("mel","B",76,"R 2|C6 1|Ab5 1|R 2|Ab5 1|F5 1|R 2|C6 1|Eb5 1|R 2|G5 2|R 2|C6 1|Ab5 1|R 2|F5 2|R 2|Bb5 1|F5 1|R 1|G5 1|E5 1|C5 1")
S.put("vln","S1",92,"Bb4 2|Db5 2|F5 2|Ab5 2|G5 2|R 2"); S.put("cello","S1",88,"Db4 2|F4 2|Ab3 2|Db4 2|E4 2|R 2")
S.put("vln","S2",108,"Db5 2|F5 2|Ab5 2|Bb5 2|G5 2|R 2"); S.put("cello","S2",104,"F3 2|Ab3 2|Bb3 2|Eb4 2|E4 2|R 2")
S.put("vln","S3",118,"F5 2|Bb5 2|Ab5 2|Db6 2|Bb5 2|G5 1|Bb5 1|C6 2|Bb5 1|E5 1"); S.put("cello","S3",114,"Bb2 1|Db3 1|F3 2|Db3 1|F3 1|Ab3 2|Eb3 1|G3 1|Bb3 2|C3 1|E3 1|G3 1|Bb3 1")
S.put("vln","K",124,MAJ); S.put("mel","K",116,MAJ,1); S.put("cello","K",116,"C4 2|Eb4 2|Bb3 2|G3 2|Ab3 2|C4 2|F4 2|Ab3 2|C4 2|Eb4 2|G4 2|Eb4 2|F4 2|Db4 2|Eb4 2|G3 2")
S.put("mel","O",92,"F5 1.5|Eb5 .5|Db5 2|Db5 1.5|C5 .5|Bb4 2|C5 3|R 1")
lev = {"in":64,"A":70,"S1":78,"B":80,"S2":88,"S3":98,"K":112,"O":66}
for k, (s, i, c) in enumerate(S.bars):
    t = k*4; b = c.bass(32); v = lev[s]; sw = s in ("S1","S2","S3"); stop = s in ("S1","S2") and i == 2
    for j in range(8 if not stop else 4):                                      # the piano figure never changes shape
        S.add("acc", t+j*.5, .6, c.tone((0,2,1,3,2,4,1,3)[j] - (0 if c.name != "x" else 0), 50), v - (0 if j%4==0 else 12) + (4*i if sw else 0))
    if s != "in" and not (s == "A" and i < 4): S.add("bass", t, 3.8 if not stop else 1.9, b, v+6)
    if s in ("B","S1","S2","S3","K"): S.hits("timp", t, c.bass(38), [(0,v-4),(.5,v-22)] + ([(2,v-8),(2.5,v-24)] if s != "S1" and not stop else []), .4)
    if (sw or s in ("B","K")) :
        for x in (1,2): S.add("pad", t, 4 if not stop else 2, c.tone(x, 55), v-6 + (8*i if sw else 0))
    if s in ("S3","K") or s == "S2" and i < 2: S.add("choir", t, 4, c.tone(1, 60), v-4)
    if s == "K":
        S.hits("kit", t, 36, [(0,116),(2.5,96)]); S.hits("kit", t, 40, [(2,92)])
        if i in (0,4): S.add("kit", t+.001, 2, 57, 112)
        for j in range(16): S.add("chip", t+j*.25, .2, c.tone((0,1,2,3,4,3,2,1)[j%8], 64), 96 if j%4==0 else 66)
for s in ("S1","S2"): e = S.sec(s)[1]; S.cut(e-2, e)
S.save(H + "/max-source.mid", 72, ["mel","acc","cello","vln","pad","choir","bass","timp","kit","chip"])

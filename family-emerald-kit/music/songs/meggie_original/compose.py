"""Original Gym 8 theme for Meggie: "Rain on Glass" (E flat minor, 134 bpm). Hook = a figure that steps in threes across the beat.
Shape: a mixing desk. Nothing swells; parts are switched on and off. The bass is missing for the first half minute and simply appears, a grand piano takes the
floor alone, and at the end the kick is pulled out from under everything while the tune keeps dancing."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
HK = "Ebm B Gb Db Ebm B Abm Bb"
S = Song([("in","Ebm B"), ("A",HK), ("B","Ebm Ebm B B Abm Abm Bb Bb"), ("C",HK), ("P","Abm Db Gb Ebm Abm Bb Ebm Bb"), ("E",HK), ("E2",HK), ("X","Ebm B")])
C1 = "Bb4 .75|Eb5 .75|F5 .5|Gb5 .75|F5 .75|Db5 .5|"
HOOK = C1+"Eb5 .75|Gb5 .75|Bb4 .5|B4 2|Bb4 .75|Db5 .75|Gb5 .5|Ab5 .75|Gb5 .75|F5 .5|F5 .75|Eb5 .75|Db5 .5|Ab4 2|"+C1+"Eb5 .75|Gb5 .75|Bb5 .5|B5 2|Ab5 .75|Gb5 .75|Eb5 .5|B4 1|Eb5 1|D5 .75|F5 .75|Ab5 .5|Bb5 2"
S.put("piano","in",100,C1+"Eb5 .75|Gb5 .75|Bb4 .5|B4 2"); S.put("piano","A",108,HOOK); S.put("lead","C",112,HOOK); S.put("lead","E",118,HOOK); S.put("lead","E2",122,HOOK); S.harm("lead","chip","E",104); S.put("chip","E2",112,HOOK,1)
S.put("piano","X",92,C1+"Eb5 .75|Gb5 .75|Bb4 .5|B4 2"); S.put("piano","E2",104,HOOK,1)
TOP = "Eb5 1.5|Ab5 .5|B5 2|Ab5 1.5|F5 .5|Db5 2|Bb4 1.5|Db5 .5|Gb5 2|Bb5 1.5|Gb5 .5|Eb5 2|B5 1.5|Ab5 .5|Eb5 2|D5 1.5|F5 .5|Bb5 2|Bb5 1.5|Gb5 .5|Eb5 2|D5 1|F5 1|Ab5 1|Bb5 1"
S.put("piano","P",122,TOP)
for k, (s, i, c) in enumerate(S.bars):
    t = k*4; b = c.bass(31); full = s in ("E","E2"); nokick = s in ("in","P","X") or s == "E2" and i >= 4
    if not nokick: S.hits("drums", t, 36, [(o, 122) for o in range(4)])
    if s in ("A","B","C","E","E2"): S.hits("drums", t+.001, 39, [(1,104),(3,104)] if not (s == "A" and i < 4) else [])
    if s in ("A","B","C","E","E2","X"):                                        # glassy pluck, five notes over four beats of sixteenths, so it never lines up twice
        for j in range(16):
            q = (i*16+j) % 5
            if q in (0,2,3): S.add("pluck", t+j*.25, .25, c.tone((0,0,2,4,0)[q] + (1 if s in ("C","E2") else 0), 63), 100 if q == 0 else 78)
    if s in ("B","C","E","E2"):
        for o, n, v in ((.75,62,92),(1.5,64,76),(2.25,62,86),(2.75,64,70),(3.5,62,96),(3.75,64,72)): S.add("perc", t+o, .2, n, v)
    if s in ("A","B","C","E","E2"): S.hits("perc", t+.001, 42 if s in ("A","B") else 46, [(o+.5, 104) for o in range(4)], .2)
    if s in ("C","E","E2"):                                                    # rolling off-beat bass
        for j in range(16):
            if j%4: S.add("bass", t+j*.25, .22, b + (12 if j in (7,14) else 0), 120 if j%4==2 else 98)
    if s == "B":                                                               # a voice cut into pieces
        for o, d, x in ((0,.25,1),(.5,.25,2),(.75,.5,3),(1.75,.25,2),(2.25,.25,1),(2.5,.75,3),(3.5,.25,2)) if i%2 == 0 else ((0,.5,3),(.75,.25,2),(1.25,.25,2),(1.5,1,4),(3,.25,3),(3.25,.5,1)): S.add("choir", t+o, d, c.tone(x, 60), 112)
    elif s in ("C","E","E2","P"): S.add("choir", t, 4, c.tone(1, 58), 84 if s != "P" else 66)
    if s in ("P","E"):                                                         # the pianist's left hand: running sixteenths
        for j in range(16): S.add("pno", t+j*.25, .3, c.tone((0,1,2,3,4,3,2,1)[j%8], 46), (96 if j%4==0 else 76) - (0 if s == "P" else 6))
    if s == "P": S.add("bass", t, 3.6, b, 80)
    if full or s == "C":
        for j in range(16): S.add("arp", t+j*.25, .2, c.tone((0,3,1,4,2,5)[(i*16+j)%6], 66), 100 if j%4==0 else 70)
    if i == 0 and s in ("A","C","E","E2"): S.add("drums", t+.002, 1.5, 57, 108)
S.save(H + "/meggie-source.mid", 134, ["piano","pno","lead","chip","pluck","choir","bass","drums","perc","arp"])

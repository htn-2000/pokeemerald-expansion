"""Original Gym 4 theme for Natalyn: "Second Sight" (D minor to F major, 150 bpm). Hook = three steps and a leap of a sixth, sung by chopped voices and a wide synth.
Shape: the drop comes first, in half time. The rise back up has no drums at all, only pitch and air, and the second drop doubles its own speed halfway through."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
HK = "Bb C Dm Am Bb C F F"
S = Song([("in","Bb C Dm C"), ("D1",HK), ("V","Dm Am Bb F Gm Dm Eb C"), ("R","Bb Bb C C Dm Dm C C"), ("D2",HK), ("D3",HK), ("Q","Bb C Dm Am Bb C Dm C")])
C1 = "A4 .5|C5 .5|D5 .75|C5 .25|A4 .5|F5 1|E5 .5|"
HOOK = C1 + "E5 .75|D5 .25|C5 .5|G4 .5|C5 1.5|R .5|" + C1 + "E5 .75|D5 .25|C5 .5|A4 .5|E5 1.5|R .5|" + C1 + "E5 .75|F5 .25|G5 .5|E5 .5|C5 1.5|R .5|A5 1|G5 .5|F5 .5|C5 1|A4 .5|C5 .5|F5 2.5|R 1.5"
S.put("chop","in",100,C1 + "E5 .75|D5 .25|C5 .5|G4 .5|C5 1.5|R .5|" + C1 + "E5 1|G5 1|C5 1|R 1")
for s, v in (("D1",112),("D2",118),("D3",124)): S.put("lead",s,v,HOOK); S.put("chop",s,v-8,HOOK)
S.put("chip","D2",104,HOOK,1); S.put("chip","D3",112,HOOK,1)
S.put("glock","V",104,"D5 1|F5 .5|E5 .5|A4 2|C5 1|E5 .5|D5 .5|A4 2|D5 1|F5 .5|G5 .5|A5 1|F5 1|C5 1.5|A4 .5|C5 2|Bb4 1|D5 .5|C5 .5|G5 2|F5 1|E5 .5|D5 .5|A4 2|G4 1|Bb4 1|Eb5 1|G5 1|E5 1|G5 1|C5 2")
S.put("chop","R",96,"D5 4|F5 4|E5 4|G5 4|F5 4|A5 4|G5 2|C5 2|E5 2|G5 2")
S.put("chop","Q",84,HOOK[:HOOK.index("A5 1")] + "D5 2|F5 2|E5 2|R 2")
for k, (s, i, c) in enumerate(S.bars):
    t = k*4; b = c.bass(29); drop = s in ("D1","D2","D3")
    if s in ("in","Q","V"):
        for o, d in (((0,1.4),(1.5,1.4),(3,.9)) if s != "V" else ((0,.4),(.75,.4),(1.5,.4),(2.5,.4),(3.25,.4))):
            for x in (0,1,2)[:2 if s == "V" else 3]: S.add("piano", t+o, d, c.tone(x+1, 55), 88 if s != "V" else 76)
        if s != "in": S.add("bass", t, 3.6, b+12, 84)
    if drop:                                                                  # wide chords that swell in and out like breath
        pump = ((0,.7,112),(.75,.2,84),(1,.45,100),(1.5,.45,108),(2.5,.45,104),(3,.45,96),(3.5,.45,112)) if s != "D3" else [(j*.5+.25,.24,112) for j in range(8)]
        for o, d, v in pump:
            for x in (1,2): S.add("saw", t+o, d, c.tone(x, 58), v)
        if s != "D3": S.add("bass", t, 1.4, b, 124); S.add("bass", t+1.5, .9, b+12, 108); S.add("bass", t+2.5, 1.4, b, 118)
        else: [S.add("bass", t+j*.5+.25, .24, b+12*(j%4==3), 122) for j in range(8)]
        S.hits("drums", t, 36, [(0,124),(1.5,104),(2.75,96)] if s != "D3" else [(o,124) for o in range(4)])
        S.hits("drums", t+.001, 38, [(2,124)] if s != "D3" else [(1,118),(3,118)])
        if s == "D3": S.hits("drums", t+.002, 39, [(1,110),(3,110)])
        if i in (0,4): S.add("drums", t+.003, 2, 57, 116)
        for j in range(16): S.add("arp", t+j*.25, .2, c.tone((0,2,4,1,3,5,2,4)[j%8], 65), 104 if j%4==0 else 76)
        S.hits("hats", t, 84, [(j*.5, 96 if j%2 else 70) for j in range(8)] if s != "D3" else [(j*.25, 112 if j%4==2 else 60) for j in range(16)], .12)
    if s == "V":
        S.hits("drums", t, 36, [(0,104),(2.5,92)]); S.hits("drums", t, 39, [(2,96)]); S.hits("hats", t, 84, [(j*.5,64) for j in range(8)], .12)
        for j in range(8): S.add("arp", t+j*.5+.25, .2, c.tone((2,4,3,5)[j%4], 62), 84)
    if s == "R":                                                              # beatless: the arpeggio climbs and tightens, no kick, no snare
        n = 8 if i < 4 else 16
        for j in range(n): S.add("arp", t+j*4/n, .2, c.tone(i//2 + (0,1,2,3)[j%4], 60), 70+6*i)
        for x in (1,2): S.add("saw", t, 4, c.tone(x+i//3, 55), 50+9*i)
        S.add("piano", t, 3.8, c.tone(0, 55), 80)
e = S.sec("R")[1]; S.cut(e-1, e)
S.save(H + "/natalyn-source.mid", 150, ["lead","chop","saw","piano","glock","bass","drums","arp","chip","hats"])

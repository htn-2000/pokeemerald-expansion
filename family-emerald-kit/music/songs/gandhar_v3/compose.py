"""Original Gym 3 theme for Gandhar, version 3: "Open Throttle" (A minor, 130 bpm). Hook = a kick-start skip that climbs to the seventh.
Night ride into a Miami club: four on the floor, claps, cowbell, congas, off-beat house piano, with the motorbike guitars on top.
Shape: gears, not a build, and it never goes quiet. The bass revs for one bar, a one-beat clutch, and the next section is a step higher (A, B, C sharp).
In the middle the drop goes DOWN to the dance floor: the tune leaves and the groove itself is the payoff. Then a solo and the last hook in third gear."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
HK = "Am7 F Am7 D7 F G Am7 E"; H2 = "Bm7 G Bm7 E7 G A Bm7 F#"; H3 = "C#m7 A C#m7 F#7 A B C#m7 G#"
S = Song([("in","Am7 F"), ("H1",HK), ("V","F G Em7 Am7 F G A F#"), ("G2",H2), ("CL","Bm7 Bm7 Em7 F# Bm7 Bm7 Em7 F# Bm7 G A G#"), ("SO","C#m E F# A C#m E F# G#"), ("G3",H3), ("CO","A E D Am7 F G")])
C1 = "A4 .75|C5 .25|R .5|D5 .5|E5 1|G5 .5|E5 .5|"
HOOK = C1+"D5 .75|C5 .25|R .5|A4 .5|C5 .5|A4 1.5|"+C1+"D5 .75|E5 .25|R .5|D5 .5|F#5 2|F5 .75|E5 .25|R .5|C5 .5|A4 1|C5 .5|A4 .5|B4 .75|D5 .25|R .5|G5 .5|D5 2|"
E1 = C1+"B4 .75|D5 .25|R .5|B4 .5|G#4 2"; E2 = "A4 .75|C5 .25|R .5|D5 .5|A5 1|B5 .5|A5 .5|G#5 .75|A5 .25|R .5|B5 .5|E5 2"
VS = "C5 1.5|A4 .5|F4 1|A4 1|D5 1.5|B4 .5|G4 2|E5 1|D5 .5|B4 .5|G4 1|B4 1|C5 1.5|B4 .5|A4 2|C5 1.5|D5 .5|F5 1|E5 1|D5 1.5|E5 .5|G5 2|"
S.put("chip","in",112,"A4 .25|A4 .25|A4 .5|R 1|C5 .25|C5 .25|D5 .5|R 1|A4 .25|A4 .25|C5 .5|F5 .25|F5 .25|C5 .5|E5 .25|G#5 .25|B5 .5|R 1")
S.put("gtr","H1",112,HOOK+E1)
S.put("brass","V",112,VS+"E5 3|C#5 1|C#5 2|F#5 2")
CH = "B4 .75|D5 .25|R .5|E5 .5|R 2|"; RF = "F#5 .5|R .25|F#5 .25|R .5|E5 .5|D5 .5|E5 .5|R 1|"
S.put("chip","CL",112,CH*2+"B4 .75|D5 .25|R .5|G5 .5|R 2|A#4 .75|C#5 .25|R .5|F#5 .5|R 2",bar=4,bars=4)
S.put("brass","CL",120,RF+"G5 .5|R .25|G5 .25|R .5|F#5 .5|E5 .5|D5 .5|R 1|A5 .5|R .25|A5 .25|R .5|G5 .5|E5 .5|C#5 .5|R 1|R 4",bar=8,bars=4)
S.put("synth","G2",118,HOOK+E1,shift=2); S.harm("synth","gtr","G2",106); S.put("chip","G2",104,HOOK+E1,1,shift=2)
SOLO = """A4 .5|E4 .25|G4 .25|A4 .5|C5 .5|B4 .5|A4 .5|G4 .5|E4 .5|G4 .25|A4 .25|C5 .5|E5 1|D5 .5|C5 .5|G4 1|D5 .25|E5 .25|F#5 .25|A5 .25|F#5 .5|D5 .5|A4 .25|D5 .25|F#5 .5|A5 1|A5 .5|F5 .5|C5 .5|F5 .5|A5 1|G5 .5|F5 .5
E5 .25|A5 .25|E5 .25|C5 .25|E5 .25|A5 .25|E5 .25|C5 .25|E5 .25|A5 .25|E5 .25|C5 .25|A4 1|E5 .25|G5 .25|E5 .25|C5 .25|E5 .25|G5 .25|E5 .25|C5 .25|G5 1|E5 1|F#5 .25|A5 .25|F#5 .25|D5 .25|F#5 .25|A5 .25|F#5 .25|D5 .25|A5 1|F#5 1|G#5 .5|B5 .5|G#5 .5|E5 .5|B5 2"""
S.put("gtr","SO",124,SOLO,shift=4); S.put("synth","SO",100,SOLO,shift=4)
S.put("synth","G3",127,HOOK+E2,shift=4); S.harm("synth","gtr","G3",118); S.put("chip","G3",122,HOOK+E1,1,shift=4)
S.put("gtr","CO",96,"C#5 1.5|E5 .5|R .5|F#5 1|A5 .5|G#5 3|R 1|F#5 1.5|D5 .5|A4 2|C5 1.5|D5 .5|E5 2|C5 2|A4 2|B4 2|D5 2")
TRES = ((0,0),(.75,0),(1.5,12),(2,0),(2.75,0),(3.5,7))                      # the bass keeps the 3-3-2 of the dance floor
CONGA = [(0,63,92),(.5,61,64),(.75,61,60),(1,61,104),(1.5,63,70),(1.75,61,58),(2,63,84),(2.5,61,66),(3,61,104),(3.5,63,112),(3.75,63,96)]
BELL = [(0,104),(.5,74),(1,96),(1.5,104),(2.25,96),(2.75,84),(3,100),(3.5,78)]
for k, (s, i, c) in enumerate(S.bars):
    t = k*4; b = c.bass(33); fast = s in ("SO","G3"); rev = (s,i) in (("V",7),("CL",11),("SO",7)); coast = s == "CO"; club = s == "CL"
    if rev:                                                                  # the bass revs up chromatically into the next gear
        for j in range(12): S.add("bass", t+j*.25, .22, b-12+j if b-12 >= 28 else b+j, 96+2*j)
    elif fast:
        for j, x in enumerate((0,0,12,0,0,12,0,0,0,0,12,0,0,12,7,12)): S.add("bass", t+j*.25, .22, b+x, 122 if j%4==0 else 102)
    elif coast: S.add("bass", t, 1.4, b, 108-4*i); S.add("bass", t+1.5, .4, b+12, 92); S.add("bass", t+2.5, 1.2, b+7, 96)
    else:
        for o, x in TRES: S.add("bass", t+o, .6 if club else .4, b+x, 124 if o in (0,2) else 110)
    if not coast:
        S.hits("drums", t, 36, [(o,122) for o in range(4 if not rev else 3)])
        S.hits("drums", t+.001, 38 if fast or s in ("H1","G2") else 39, [(1,118),(3,118)])
    else: S.hits("drums", t, 36, [(0,116),(2.5,96)]); S.hits("drums", t, 39, [(2,112)])
    if i == 0: S.add("drums", t+.002, 1, 57, 112)
    if s != "in":
        for o, n, v in CONGA: S.add("perc", t+o, .25, n, v if club else int(v*.8))
        if club or s in ("G2","G3"): S.hits("perc", t+.001, 56, [(o, v if club else v-16) for o, v in BELL])
    S.hits("hats", t, 84, [(j*.25, 116 if j%4==2 else 56) for j in range(16)] if not coast else [(j*.5, 84 if j%2==0 else 52) for j in range(8)], .12)
    if not rev and (s in ("H1","G2","G3","CO") or club and i >= 4):           # off-beat house piano, two notes
        for o, d in ((.5,.4),(1.25,.2),(1.75,.4),(2.5,.4),(3.25,.4)) if i%2 == 0 else ((.5,.4),(1.5,.4),(2.25,.2),(2.75,.4),(3.5,.4)):
            for x in (1,2): S.add("stab", t+o, d, c.tone(x, 60), 116 if club else 100)
    if not coast and not rev and not club and s != "in" and s != "V":
        g = c.bass(40)
        for o in (0,.5,.75,1.5,2,2.5,2.75,3.5): S.add("chug", t+o, .22 if o not in (1.5,3.5) else .45, g, (124 if fast else 108) - (0 if o in (0,2) else 14))
    if s in ("V","SO","CO") or club and i >= 8 and not rev:
        for j in range(16):
            if fast or club or j in (2,5,7,10,13,15): S.add("chip", t+j*.25, .2, c.tone((0,1,2,3,1,2)[(i*16+j)%6], 64), (104 if not coast else 80) - (0 if j%4==0 else 26))
    if rev: S.cut(t+3, t+4)
S.save(H + "/gandhar3-source.mid", 130, ["gtr","brass","synth","chip","bass","drums","perc","stab","chug","hats"])

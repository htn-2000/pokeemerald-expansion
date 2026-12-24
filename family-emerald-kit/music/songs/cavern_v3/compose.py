"""Original theme for Seafloor Cavern, version 3: "Pressure Line" (F# minor, 118 bpm). Hook = two knocks and a leap of a seventh.
Shape: a dive. No breakdown, no roll, no silence. One layer joins every eight bars until three melodies play at once, a step higher;
then the floor drops away at once: one bell and the deep, and the dive begins again."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
HK = "F#m D A E F#m D Bm C#"; HU = "G#m E B F# G#m E C#m D#"
S = Song([("P1",HK), ("P2",HK), ("P3",HK), ("P4",HK), ("P5",HK), ("P6",HU), ("P8","F#m D F#m C#")])
C1 = "F#4 .75|F#4 .75|E5 .5|C#5 1.5|R .5|"
HOOK = C1+"B4 .75|A4 .75|F#4 .5|A4 2|"+C1+"B4 .75|A4 .75|G#4 .5|B4 2|"+C1+"B4 .75|A4 .75|F#4 .5|D5 2"
END1 = "|F#4 .75|F#4 .75|F#5 .5|D5 1.5|R .5|C#5 .75|B4 .75|G#4 .5|C#5 2"; END2 = "|F#4 .75|F#4 .75|B5 .5|A5 1.5|R .5|G#5 .75|F#5 .75|F5 .5|C#5 2"
LINE = "C#5 3|A4 1|D5 4|C#5 3|E5 1|B4 4|A4 3|C#5 1|F#5 4"; LE = "|D5 3|F#5 1|F5 2|G#5 2"
S.put("bell","P1",100,HOOK+END1); S.put("chip","P2",96,HOOK+END1); S.put("lead","P3",108,HOOK+END1); S.put("lead","P4",108,HOOK+END1); S.put("lead","P5",116,HOOK+END1)
S.put("chip","P5",112,HOOK+END1,1); S.put("lead","P6",127,HOOK+END2,shift=2); S.put("chip","P6",122,HOOK+END1,1,shift=2); S.harm("lead","harm","P6",114)
S.put("line","P4",104,LINE+LE); S.put("line","P5",112,LINE+LE); S.put("line","P6",122,LINE+LE,shift=2); pass
S.put("bell","P6",116,"C#6 2|F#5 2|D6 4|C#6 2|E5 2|B5 4|C#6 2|F#5 2|A5 4|D6 2|B5 2|G#5 4",shift=2)
S.put("bell","P8",92,C1+"B4 .75|A4 .75|F#4 .5|A4 2|"+C1+"B4 .75|A4 .75|G#4 .5|C#5 2")
G16 = (0,None,0,0,12,None,0,None,0,0,None,0,12,None,7,0); order = {"P1":1,"P2":2,"P3":3,"P4":4,"P5":5,"P6":6,"P8":1}
for k, (s, i, c) in enumerate(S.bars):
    t = k*4; b = c.bass(30); n = order[s]; thin = False
    if n >= 3 and not thin:
        for j, x in enumerate(G16):
            if x is not None: S.add("bass", t+j*.25, .22, b+x, (98+5*n) - (0 if j%4==0 else 18))
    elif n == 2: S.hits("bass", t, b, [(j*.5, 104 if j%2==0 else 84) for j in range(8)], .4)
    else: S.add("bass", t, 1.9, b, 96); S.add("bass", t+2.5, 1.2, b, 80)
    for j in range(16):
        q = (i*16+j) % 6; v = 70+6*n; S.add("arp", t+j*.25, .2, c.tone((0,1,2,3,2,1)[q], 61 if n < 6 else 66), v if q == 0 else int(v*.72))
    if n in (1,4,5,6): S.add("choir", t, 4, c.tone(1, 57), 64+8*n)
    if n >= 2 and not thin: S.hits("drums", t, 36, [(o, 104+3*n) for o in range(4)] + ([(3.75,98)] if n == 6 else []))
    if n >= 4: S.hits("drums", t+.001, 38, [(1,100+3*n),(3,100+3*n)])
    if n >= 3 and not thin: S.hits("hats", t, 84, [(j*.25, (84+5*n) if j%4==2 else 40+4*n) for j in range(16)], .12)
    if i == 0 and s in ("P4","P6"): S.add("drums", t, 1, 57, 112)
S.save(H + "/cavern3-source.mid", 118, ["lead","harm","line","bell","chip","choir","bass","arp","drums","hats"])

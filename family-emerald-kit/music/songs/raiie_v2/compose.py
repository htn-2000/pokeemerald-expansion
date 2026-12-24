"""Original Gym 6 theme for Raiie, version 2: "Where the Kites Go" (B minor to D and E major, fast three, 184 bpm). Hook = a climb of a whole octave, then a fall.
The same storybook tune, now as a sky battle: brass and strings carry it over galloping cellos and drums from the first seconds.
Shape: a flight through a storm. The flute's quiet page is short, the storm grows around it, the full orchestra bursts into major a step higher,
then a few weightless bars without bass or drums before the dive back into battle."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
HK = "Bm7 Bm7 G D Bm Em7 A A Bm7 Bm7 G F#m G A Bm Bm"
S = Song([("in","Bm Bm G F#"), ("A",HK), ("B","Em Em C C Am Am B B Em Em C D G Am B B"), ("Q","D D G D Bm Em7 A A"),
          ("ST","Bm Bm G G Em Em F# F# Bm Bm G A D C#dim F# F#"), ("T","E E A E C#m F#m7 B B E E A G#m A B E E"), ("T2","C D E E C D B B"), ("G","C D E E C D F# F#")], 3)
HOOK = "A4 1|D5 1|A5 1|F#5 2|E5 1|D5 1.5|E5 .5|D5 1|A4 3|B4 1|D5 1|F#5 1|E5 2|D5 1|C#5 1.5|D5 .5|E5 1|A4 2|R 1|A4 1|D5 1|A5 1|F#5 2|G5 1|B5 1.5|A5 .5|G5 1|F#5 2|A5 1|G5 1|F#5 1|E5 1|E5 1|F#5 1|C#5 1|D5 3|D5 2|R 1"
STORM = "F#4 1|B4 1|F#5 1|D5 2|C#5 1|B4 1.5|C#5 .5|B4 1|G4 3|G4 1|B4 1|E5 1|D5 2|B4 1|A#4 1.5|B4 .5|C#5 1|F#4 3|F#4 1|B4 1|F#5 1|D5 2|E5 1|G5 1.5|F#5 .5|D5 1|E5 1|C#5 1|A4 1|F#5 2|D5 1|E5 1|C#5 1|G4 1|A#4 1|C#5 1|E5 1|F#5 3"
RIDE = "B4 1.5|E5 .5|G5 1|F#5 1|E5 1|B4 1|C5 1.5|E5 .5|G5 1|E5 3|A4 1.5|C5 .5|E5 1|D5 1|C5 1|A4 1|B4 1|D#5 1|F#5 1|B5 3|B4 1.5|E5 .5|G5 1|B5 1|G5 1|E5 1|C6 1.5|B5 .5|G5 1|A5 1|F#5 1|D5 1|B5 1.5|A5 .5|G5 1|C6 1|A5 1|E5 1|F#5 1|D#5 1|F#5 1|B5 3"
CROWN = "G5 1|C6 1|G5 1|A5 1|F#5 1|A5 1|B5 3|G#5 1|E5 1|B4 1|G5 1|C6 1|E6 1|D6 1|A5 1|F#5 1|D#5 1|F#5 1|A5 1|B5 3"
S.put("vln","in",122,"F#5 1|F#5 .5|F#5 .5|F#5 1|B5 2|F#5 1|G5 1|G5 .5|G5 .5|G5 1|A#5 1|C#6 1|F#5 1"); S.put("tpt","in",118,"B4 1|B4 .5|B4 .5|B4 1|D5 2|B4 1|B4 1|B4 .5|B4 .5|B4 1|C#5 1|A#4 1|F#4 1")
S.put("vln","A",120,HOOK); S.put("horn","A",116,HOOK,-1); S.put("tpt","B",120,RIDE); S.harm("tpt","horn","B",108); S.tr["horn"] = [(a,b,p-12 if p > 69 else p,v) for a,b,p,v in S.tr["horn"]]
S.put("flute","Q",112,"A4 1|D5 1|A5 1|F#5 2|E5 1|D5 1.5|E5 .5|D5 1|A4 3|B4 1|D5 1|F#5 1|E5 2|D5 1|C#5 1.5|D5 .5|E5 1|A5 3")
S.put("vln","ST",122,STORM); S.put("horn","ST",116,STORM,-1)
S.put("vln","T",127,HOOK,shift=2); S.put("tpt","T",120,HOOK,shift=2); S.put("flute","T",110,HOOK,1,shift=2); S.put("horn","T",112,HOOK,-1,shift=2)
S.put("vln","T2",127,CROWN); S.harm("vln","tpt","T2",118); S.harm("tpt","horn","T2",108); S.tr["horn"] = [(a,b,p-12 if p > 69 else p,v) for a,b,p,v in S.tr["horn"]]
S.put("flute","G",112,"G5 3|A5 3|B5 3|G#5 3|G5 3|A5 3|A#5 3|F#5 3")
for k, (s, i, c) in enumerate(S.bars):
    t = k*3; b = c.bass(33); storm = s == "ST"; full = s in ("T","T2"); war = s in ("A","B","ST","T","T2"); last = i % 8 == 7
    if s in ("Q","G"):
        for j in range(6): S.add("harp", t+j*.5, .6, c.tone((0,1,2,3,2,1)[j] if s == "Q" else j, 54 if s == "Q" else 60), 100 - (0 if j == 0 else 14))
        for x in (1,2): S.add("pad", t, 3, c.tone(x, 55), 84)
        if s == "Q": S.add("bass", t, 2.8, b, 88); S.hits("timp", t, c.bass(38), [(0,70),(2,58)] if i >= 4 else [], .4)
    if war:                                                                  # galloping cellos: long, short-short, long
        for o, x, v in ((0,0,122),(.5,0,96),(.75,0,100),(1,1,114),(1.5,0,96),(1.75,0,100),(2,2,114),(2.5,1,104)): S.add("cello", t+o, .22 if o%1 else .4, c.tone(x, 43), v)
        for o, d, x, v in ((0,.9,0,122),(1,.45,0,100),(1.5,.45,12,108),(2,.9,7 if c.name != "C#dim" else 6,112)): S.add("bass", t+o, d, b+x, v)
        for x in (1,2): S.add("pad", t, 3, c.tone(x, 55), 108 if full else 92)
        S.hits("timp", t, c.bass(38), [(0,124),(1.5,96),(2,108)] if not last else [(0,124),(1,108),(1.5,112),(2,118),(2.5,124)], .4)
        S.hits("kit", t, 36, [(0,122),(1.5,104)]); S.hits("kit", t+.001, 38, [(1,96),(2,116)] + ([(2.5,104)] if last else [(2.75,72)]))
        if storm or full:
            for j in range(6): S.add("harp", t+j*.5, .4, c.tone((0,2,1,3,2,4)[j], 60), 100)
    if s == "in": S.add("bass", t, 2.8, b, 122); S.hits("timp", t, c.bass(38), [(0,126),(1,110),(1.5,110),(2,118)], .4); S.hits("kit", t, 38, [(0,118),(1,104),(1.5,104),(2,112)]); [S.add("pad", t, 3, c.tone(x, 55), 104) for x in (1,2)]
    if i in (0,8) and s in ("in","A","B","ST","T","T2"): S.add("kit", t+.002, 2, 57, 118)
e = S.sec("ST")[1]; S.cut(e-.5, e)
S.save(H + "/raiie2-source.mid", 184, ["flute","vln","tpt","horn","cello","harp","pad","bass","timp","kit"])

"""Team Aqua grunt battle theme: "Undertow" (D minor, 140 bpm). A sneering low-brass march with tritones, organ and a synth
chase; the middle quotes the open-fifth horn call of Wagner's Flying Dutchman (1843, public domain), the current Aqua theme.
Everything else is newly written. Shape: a stalker. It tiptoes with holes of silence (no roll), then the riff comes down at half speed, twice as
heavy, and the chase returns a half step higher."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
A = "Dm Dm Eb Dm Dm Gm Bb A7"; CC = "Dm Bb Gm A7 Dm Eb Gm A7"
S = Song([("in","Dm Dm Eb A7"), ("A",A), ("A2",A), ("B","Dm Dm F F Bb Gm A7 A7"), ("C",CC), ("D","Dm G#dim Dm A7"), ("S","Dm Dm Dm Dm Eb Eb Dm Dm"), ("C2","Ebm B Abm Bb7 Ebm E Abm Bb7"), ("out","Dm Eb Gm A7")])
RIFF = """D3 .75|D3 .25|F3 .5|E3 .5|Eb3 .5|D3 .5|G#2 1|A2 .75|A2 .25|D3 .5|F3 .5|G#3 1|A3 1
Bb3 .75|A3 .25|G3 .5|Eb3 .5|G3 1|Bb3 1|A3 .5|G#3 .5|A3 .5|F3 .5|D3 2
D3 .75|D3 .25|F3 .5|E3 .5|Eb3 .5|D3 .5|G#2 1|G3 .75|G3 .25|Bb3 .5|A3 .5|G#3 .5|G3 .5|D3 1
F3 .75|Bb3 .25|D4 .5|C4 .5|Bb3 .5|A3 .5|G3 .5|F3 .5|E3 .5|G3 .5|Bb3 .5|A3 .5|C#4 1|A3 1"""
S.put("low","A",120,RIFF); S.put("low","A2",120,RIFF); S.put("horn","A2",104,RIFF,1)
CHASE = """D5 .5|A4 .5|D5 .5|F5 .5|E5 .5|D5 .5|A4 1|Bb4 .75|D5 .75|F5 .5|E5 1|D5 1|G5 .5|F5 .5|D5 .5|Bb4 .5|G4 1|Bb4 1
A4 .75|C#5 .75|E5 .5|G5 1|E5 1|F5 .5|D5 .5|F5 .5|A5 .5|G#5 .5|A5 .5|D5 1|G5 .75|Bb5 .75|G5 .5|Eb5 1|G5 1
Bb5 1|A5 .5|G5 .5|F5 1|D5 1|C#5 1|E5 1|A5 2"""
S.put("horn","B",120,"""D4 1.5|D4 .5|D4 .5|A3 .5|D4 1|A4 3|R 1|F4 1.5|F4 .5|F4 .5|C4 .5|F4 1|C5 3|R 1
D5 1.5|C5 .5|Bb4 1|F4 1|G4 1.5|A4 .5|Bb4 1|D5 1|C#5 1.5|A4 .5|E4 2|A4 1|C#5 1|E5 2""")
S.put("lead","C",112,CHASE); S.put("chip","C",104,CHASE); S.put("lead","C2",122,CHASE,shift=1); S.put("chip","C2",116,CHASE,1,shift=1)
SLOW = "|".join(f"{x.split()[0]} {float(x.split()[1])*2}" for x in RIFF.replace(chr(10),"|").split("|")[:24])   # the riff, twice as slow
S.put("low","S",127,SLOW,bars=8); S.put("horn","S",118,SLOW,1,bars=8)
S.put("low","D",92,"D3 .5|R .5|F3 .5|R .5|G#3 .5|R .5|A3 .5|R .5|B2 .5|R .5|D3 .5|R .5|G#3 1|F3 1|D3 .5|R .5|F3 .5|R .5|G#3 .5|R .5|A3 .5|R .5|A2 .5|C#3 .5|E3 .5|G3 .5|Bb3 1|A3 1")
S.put("low","C2",108,shift=1,txt="""D3 .75|D3 .25|F3 .5|E3 .5|Eb3 .5|D3 .5|G#2 1|Bb2 1|D3 1|F3 2|G3 .75|G3 .25|Bb3 .5|A3 .5|G#3 .5|G3 .5|D3 1|A2 1|C#3 1|E3 1|G3 1
D3 .75|D3 .25|F3 .5|E3 .5|Eb3 .5|D3 .5|G#2 1|Eb3 1|G3 1|Bb3 2|G3 .75|G3 .25|Bb3 .5|A3 .5|G#3 .5|G3 .5|D3 1|A2 1|C#3 1|E3 1|A3 1""")
S.put("low","out",116,"D3 .75|D3 .25|F3 .5|E3 .5|Eb3 .5|D3 .5|G#2 1|Eb3 .75|Eb3 .25|G3 .5|F#3 .5|F3 .5|Eb3 .5|A2 1|G3 .75|G3 .25|Bb3 .5|A3 .5|G#3 .5|G3 .5|D3 1|A2 1|C#3 1|E3 1|G3 1")
for k, (s, i, c) in enumerate(S.bars):
    t = k*4; b = c.bass(33)
    if s in ("C","C2"):
        for j in range(16):
            if j % 4 != 1: S.add("bass", t+j*.25, .22, b + (12 if j%8==6 else 0), 118 if j%4==0 else 98)
    elif s == "S": S.add("bass", t, 1.4, b, 127); S.add("bass", t+1.5, .4, b, 104); S.add("bass", t+2.5, .9, b+6 if i%2 else b, 116)
    elif s == "in": S.add("bass", t, 3.8, b, 104)
    elif s == "D": S.add("bass", t, .5, b, 104); S.add("bass", t+2, .5, b+6, 96)
    else:
        for o, x, v in ((0,0,118),(.75,0,96),(1,12,104),(1.5,0,100),(2,0,114),(2.75,0,96),(3,6 if c.name == "Dm" else 7,106),(3.5,0,100)): S.add("bass", t+o, .3, b+x, v)
    if s in ("in","A2","B","S","C2","out"):                          # organ: chord on the bar, grinding semitone above on beat 4
        for x, v in ((1,100),(2,92)): S.add("organ", t, 3, c.tone(x, 55), v); S.add("organ", t+3, 1, c.tone(x, 55)+1 if s != "B" else c.tone(x, 55), v)
    if s == "B":                                                 # storm runs
        for j in range(16): S.add("chip", t+j*.25, .24, c.tone((0,1,2,3,4,3,2,1)[j%8], 69), 88)
        S.add("str", t, 4, c.tone(3, 62), 92)
    elif s in ("C","C2","A2"):
        for j in range(16): S.add("arp", t+j*.25, .2, c.tone((0,1,2,1,3,2)[(16*i+j)%6], 62), 100 if j%4==0 else 72)
        if s != "A2": S.add("str", t, 4, c.tone(2, 62), 88)
    elif s == "D":
        for j in range(8): S.add("arp", t+j*.5+.25, .15, c.tone((2,3)[j%2], 74), 96)
    if s in ("A","A2","out"):                                    # goose-step snare
        for o, v in ((0,116),(2,114)): S.add("drums", t+o, .25, 36, v)
        for o, v in ((1,112),(1.5,64),(1.75,76),(3,114),(3.25,68),(3.5,78),(3.75,88)): S.add("drums", t+o, .25, 38, v)
    elif s in ("B","C","C2"):
        for o in (0,1,2,3): S.add("drums", t+o, .25, 36, 118)
        for o in (1,3): S.add("drums", t+o+.001, .25, 38, 118)
        if s == "C2": S.add("drums", t+3.75, .25, 36, 96)
    elif s == "D": S.add("drums", t, .25, 36, 108); S.hits("drums", t, 38, [(3.5,60),(3.75,72)] if i < 3 else [])
    elif s == "S": S.add("drums", t, .3, 36, 127); S.add("drums", t+1.5, .3, 36, 108); S.add("drums", t+2, .4, 38, 127); S.add("drums", t+.001, 1, 57, 112); S.add("drums", t+3.5, .3, 43, 104)
    if i == 0: S.add("drums", t, 1, 57, 104)
    if s not in ("in","D"): S.hits("hats", t, 84, [(j*.25, 106 if j%4==2 else 60) for j in range(16)], .12)
    if False: S.hits("timp", t, c.bass(38), [(0,112),(2.5,84),(3,96),(3.5,100)], .4)
e = S.sec("D")[1]; S.cut(e-2, e)
S.save(H + "/aqua-source.mid", 140, ["low","horn","lead","chip","organ","str","bass","arp","drums","hats"])

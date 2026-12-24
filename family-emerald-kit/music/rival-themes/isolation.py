"""6. ISOLATION (Lilycove) - "52 Hertz". G# minor, 96 bpm. The low pedal is G#1, which really is 52 Hz (51.9). The rival sings only the first
half of the motif (G# A# D#) and leaves room for the answer (E D# A#). Nobody sings it, until the peak.
Shape: one long tide. No drum build and no drop: layers wash in for a minute and a half, then wash out in reverse until only he is left."""
import os; from rival_lib import *
BPM = 96
S = Rival([("in","G#5 G#5"), ("A","G#m G#m E/G# G#m C#m/G# G#m A/G# D#"), ("A2","G#m F#/A# B E G#m F#/A# C#m D#"), ("B","E B/D# C#m G#m E F# A D#"),
  ("C","G#m E B F# G#m E C#m D#"), ("C2","G#m E B F# E F# A D#"), ("ebb","E B/D# C#m G#m E G#m A/G# G#m"), ("fade","G#5 G#5 G#5")])
S.part("drums",0,116,0,2,prio=30); S.part("hats",127,46,10); S.part("bass",38,88); S.part("sub",87,58); S.part("pno",1,114,-10,2,prio=20); S.part("ping",9,58,34,1)
S.part("lead",39,80,8,1,vib=3,prio=22); S.part("str",48,60,-20,2,vib=1); S.part("whale",97,127,0,1); S.part("arp",80,30,-28)
def whale(sec, bar, p, v=112, beat=0): S.add("whale", S.at_(sec,bar,beat), 3.6 if p < 50 else 2.8, p, v)
whale("in",0,44,104); S.put("ping","in",92,"R 2|D#6 2|R 2|D#6 2"); S.put("pno","in",96,"R 4|R 2|G#4 .5|A#4 .5|D#5 1")
CALL = """G#4 .5|A#4 .5|D#5 3|R 4|G#4 .5|A#4 .5|E5 3|R 2|D#5 1|B4 1|G#4 .5|A#4 .5|C#5 1.5|E5 .5|C#5 1|D#5 2|B4 2|C#5 1|E5 1|C#5 1|A4 1|A#4 3|R 1"""
S.put("pno","A",114,CALL); S.put("ping","A",80,"R 4|G#5 .5|A#5 .5|D#6 1|R 2|R 4|R 4|R 4|R 4|R 4|R 2|D#6 2")   # only his own echo comes back
whale("A",1,51,92,1); whale("A",5,44,92,0)
A2 = """G#4 .5|A#4 .5|D#5 2|F#5 1|C#5 1.5|A#4 .5|F#4 1|A#4 1|B4 .5|C#5 .5|F#5 2|D#5 1|E5 1.5|D#5 .5|B4 1|G#4 1
G#4 .5|A#4 .5|D#5 2|G#5 1|F#5 1.5|C#5 .5|A#4 1|C#5 1|E5 1|C#5 1|G#4 1|C#5 1|D#5 2|A#4 1|G4 1"""
S.put("pno","A2",116,A2); S.put("lead","A2",88,A2)
MB = """G#4 1|B4 1|E5 1.5|F#5 .5|F#5 2|D#5 1|B4 1|C#5 1|E5 1|G#5 1.5|E5 .5|D#5 3|B4 1|G#4 1|B4 1|E5 1|G#5 1|F#5 1.5|C#5 .5|A#4 1|F#5 1|E5 1.5|C#5 .5|A4 1|C#5 1|D#5 3|R 1"""
S.put("lead","B",112,MB); S.put("pno","B",96,MB)
S.swell("str",S.at["A"],S.at["B"],34,62,2); S.swell("str",S.at["B"],S.at["C2"],62,96,2); S.swell("str",S.at["ebb"],S.at["fade"],80,26,2)
S.swell("lead",S.at["A2"],S.at["B"],52,78,2); S.swell("lead",S.at["B"],S.at["C2"],78,102,2); S.swell("lead",S.at["ebb"],S.at_("ebb",4),84,40)
S.swell("drums",S.at["A"],S.at["C"],78,116,4); S.swell("bass",S.at["A"],S.at["C"],60,96,4); S.swell("drums",S.at["ebb"],S.at_("ebb",6),100,60,2); S.swell("bass",S.at["ebb"],S.at_("ebb",4),84,56,2)
S.vol("arp","A",22); S.vol("arp","B",30); S.vol("arp","C",34); S.swell("arp",S.at["ebb"],S.at["fade"],30,12,2)
S.put("lead","ebb",104,"B4 1|G#4 1|E5 2|D#5 .5|C#5 .5|F#4 3|E5 2|C#5 2|B4 4|R 16"); S.put("pno","ebb",100,"R 4|R 4|R 4|R 2|G#4 .5|A#4 .5|D#5 1|D#5 2|B4 2|G#4 .5|A#4 .5|D#5 3|E5 2|C#5 2|B4 2|D#5 2")
whale("ebb",4,56,92,0); whale("ebb",6,44,100,0)
# the climax: he calls, and for once something answers (strings, an octave away)
C1 = """G#5 .5|A#5 .5|D#6 3|B5 1|G#5 1|E5 2|D#5 .5|F#5 .5|B5 2|D#6 1|C#6 1.5|A#5 .5|F#5 2|G#5 .5|A#5 .5|D#6 2|B5 1|G#5 1|B5 1|E6 2|E6 1|C#6 1|G#5 1|C#6 1|D#6 2|A#5 1|G5 1"""
AN = """R 2|D#4 1|B4 1|E5 .5|D#5 .5|B4 3|D#5 2|B4 2|A#4 4|R 2|D#5 1|B4 1|E5 .5|D#5 .5|B4 3|E5 2|C#5 2|A#4 4"""
C2 = """G#5 .5|A#5 .5|D#6 3|E6 .5|D#6 .5|B5 3|D#6 1|F#6 1|D#6 1|B5 1|C#6 1.5|A#5 .5|F#5 2|G#5 1|B5 1|E6 1.5|F#6 .5|G#6 2|F#6 1|C#6 1|E6 1.5|C#6 .5|A5 1|C#6 1|D#6 3|R 1"""
A3 = """R 2|D#5 1|F#5 1|E5 .5|D#5 .5|B4 3|F#5 2|D#5 2|A#4 1|C#5 1|F#5 2|E5 2|B4 2|C#5 2|A#4 2|C#5 2|A4 2|G4 3|R 1"""
for sec, l, a in (("C",C1,AN),("C2",C2,A3)): S.put("lead",sec,122,l); S.put("str",sec,118,a); S.put("pno",sec,112,l,-1)
pass
whale("C",0,56,104,1); whale("C",4,56,104,1); whale("C2",4,56,110,0)
S.put("pno","fade",88,"G#4 .5|A#4 .5|D#5 3|R 4|R 4"); S.put("ping","fade",80,"R 4|R 3|D#6 1|R 3|D#6 1"); whale("fade",1,44,100)
for t, sec, i, c in S.each("in","A","A2","B","C","C2","ebb","fade"):
    b = c.bass(32); big = sec in ("C","C2")
    if sec in ("in","ebb","fade"): S.add("sub", t, 4, 32 if c.b == 8 else b, 104)
    if sec == "in" : continue
    if sec == "A":
        S.add("sub", t, 4, 32 if c.b == 8 else b, 104); S.drum(t, "36:0*108 2.5*92" if i >= 4 else "36:0*104"); S.hat(t, step=.5, on=70, off=56) if i >= 4 else None
        S.pad("str", t, c, (0,1), 56, 80); S.gallop("bass", t, b, "0-------0---0---", 92) if i >= 4 else None
        for j in range(16): S.add("arp", t + j*.25, .2, c.tone((0,1,2)[(i*16+j) % 3], 68), 84 if (i*16+j) % 3 == 0 else 60)
    elif sec in ("A2","B"):
        S.drum(t, "36:0 .75*92 2.5|38:2" + ("|38:3.5*80 3.75*92" if i % 4 == 3 else "") + ("|57:0*100" if i == 0 else "")); S.hat(t, step=.25, on=58, off=84)
        S.gallop("bass", t, b, "0-0-0-0-0-0-0-0-" if sec == "A2" else "0-000-000-000-08", 108); S.pad("str", t, c, (0,1), 56, 92)
        for j in range(16): S.add("arp", t + j*.25, .2, c.tone((0,1,2)[(i*16+j) % 3], 68), 92 if (i*16+j) % 3 == 0 else 66)
    elif sec == "ebb":                                    # the tide goes out: snare, then bass, then kick, then strings
        S.pad("str", t, c, (0,1), 56, 84) if i < 7 else None; S.gallop("bass", t, b, "0-------0---0---", 92) if i < 4 else None
        if i < 2: S.drum(t, "36:0 2.5|38:2"); S.hat(t, step=.5, on=62, off=74)
        elif i < 6: S.drum(t, "36:0 2.5*92")
        for j in range(16 if i < 6 else 0): S.add("arp", t + j*.25, .2, c.tone((0,1,2)[(i*16+j) % 3], 68), 84 if (i*16+j) % 3 == 0 else 60)
    elif big:
        S.drum(t, "36:0 .75 1.5*100 2.5 3.25*96|38:1 3" .replace("38:1 3","38:2 ") .strip() + ("|57:0*108" if i % 4 == 0 else "") + ("|45:3|43:3.33|41:3.66" if i % 4 == 3 else "")); S.hat(t, step=.25, on=60, off=92)
        S.gallop("bass", t, b, "0-000-000-000-08", 116); S.add("sub", t, 3.9, 32 if c.b == 8 else b, 108)
        for j in range(16): S.add("arp", t + j*.25, .2, c.tone((0,1,2,3,4,3)[(i*16+j) % 6], 64), 96 if (i*16+j) % 3 == 0 else 70)
LOOP = S.at["A"]; S.lint(["lead","pno","str"]); S.write(H + "/mus_rival_isolation.mid", BPM, LOOP)

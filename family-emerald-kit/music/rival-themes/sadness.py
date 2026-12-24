"""3. SADNESS (Route 110) - "I'm Always Fine". D minor, 86 bpm. A heartbeat keeps marching (the strong one) while the motif
(D E A -- Bb A E) keeps breaking over it.
Shape: no drum build. Just when the big moment should arrive, everything drops away and he sings it alone, slowing down.
Then the same tune comes back with everyone at once."""
import os; from rival_lib import *
BPM = 86
S = Rival([("in","Dm Bbmaj7"), ("A","Dm Bb F C/E Gm Dm/F Bb A"), ("A2","Dm Bb F C/E Gm Dm/F Bb A"), ("B","Gm C F Bb Gm A7/C# Dm A"),
  ("C","Bb C Dm F/A Gm A7/C# Dm C/E"), ("C2","Bb C Dm F/A Gm A7/C# Bb A"), ("out","D Gm/D D A7")])
S.part("drums",0,112,0,2,prio=30); S.part("hats",127,44,10); S.part("bass",38,84); S.part("pno",1,116,-8,2,prio=25); S.part("arp",1,84,16,1)
S.part("str",48,66,14,1,vib=2,prio=15); S.part("cel",42,60,-20,1,vib=2); S.part("choir",52,54,0,1); S.part("lead",81,36,-14,vib=3); S.part("sub",87,46)
MA = """D5 .5|E5 .5|A5 3|Bb5 .5|A5 .5|E5 3|F5 1|E5 .5|C5 .5|A4 2|G4 1|C5 1|E5 2|D5 .5|E5 .5|Bb5 3|A5 1|F5 .5|D5 .5|F5 2"""
S.put("pno","A",116,MA + "|D5 1|F5 1|A5 1.5|F5 .5|E5 3|C#5 1"); S.put("pno","A2",112,MA + "|D5 1|F5 1|A5 1|C6 1|A5 2|E5 1|C#5 1")
S.put("str","A2",104,MA + "|D5 1|F5 1|A5 1|C6 1|A5 2|E5 1|C#5 1")
S.put("cel","A2",100,"D4 2|F4 1|E4 1|D4 2|Bb3 2|C4 2|F4 2|E4 2|C4 1|G3 1|Bb3 2|G4 1|F4 1|F4 2|A3 2|Bb3 2|D4 2|C#4 2|A3 1|G3 1")
MB = """G5 1.5|F5 .5|D5 1|Bb4 1|E5 1|G5 1|C6 1.5|Bb5 .5|A5 2|F5 1|C5 1|D5 1|F5 1|Bb5 2|Bb5 1.5|A5 .5|G5 1|D5 1|E5 1|G5 1|Bb5 1.5|A5 .5|A5 1.5|F5 .5|D5 2|E5 3|C#5 1"""
S.put("str","B",112,MB); S.harm("str","cel","B",100); S.put("pno","B",96,MB,-1); S.put("lead","B",88,MB)
C1 = """D5 .5|E5 .5|A5 1|D6 2|C6 1.5|Bb5 .5|G5 2|A5 1|D6 1|F6 1.5|E6 .5|C6 2|A5 1|F5 1|Bb5 1.5|A5 .5|G5 1|D6 1|E6 1.5|D6 .5|C#6 1|A5 1|D6 2|A5 1|F5 1|G5 1|C6 1|E5 2"""
C2 = """D5 .5|E5 .5|A5 1|D6 2|E6 1.5|D6 .5|C6 1|G5 1|F6 1.5|E6 .5|D6 1|A5 1|C6 2|A5 1|F5 1|D6 .5|E6 .5|G6 1.5|F6 .5|D6 1|E6 2|C#6 1|A5 1|D6 1.5|Bb5 .5|F5 2|E5 2|C#5 2"""
S.put("pno","C",100,C1); S.put("cel","C",80,"R 4|R 4|R 4|R 4|D4 4|C#4 4|D4 4|E4 4"); S.vol("choir","C",36); S.vol("cel","C",52); S.swell("cel",S.at_("C",7),S.at["C2"],52,80); S.vol("arp","C",66); S.vol("arp","C2",92)
for sec, t in (("C2",C2),):
    S.put("str",sec,122,t); S.put("lead",sec,108,t); S.harm("str","cel",sec,112); S.put("pno",sec,110,t,-1)
S.vol("str","C2",92); S.vol("str","out",50); S.vol("cel","C2",80); S.vol("cel","out",56); S.vol("lead","C2",46); S.vol("lead","out",36)
S.put("pno","out",100,"D5 .5|E5 .5|A5 3|Bb5 .5|A5 .5|D5 3|D5 .5|E5 .5|F#5 3|E5 3|C#5 1"); S.put("cel","out",84,"F#4 4|G4 4|F#4 4|E4 4"); S.put("pno","in",88,"D5 .5|E5 .5|R 3|D5 .5|E5 .5|A5 3")
AR = (0,1,2,3,4,3,2,1)
for t, sec, i, c in S.each("in","A","A2","B","C","C2","out"):
    big = sec == "C2"; b = c.bass(33)
    if sec == "C":                                       # alone: no pulse, no bass until the last bars
        for j, k in enumerate(AR): S.add("arp", t + j*.5, .5, c.tone(k, 50), 74 if j == 0 else 56)
        if i >= 4: S.add("choir", t, 4, c.tone(1, 62), 64 + 6*(i-4)); S.add("bass", t, 3.8, b, 66 + 6*(i-4))
        continue
    if not big:
        for j, k in enumerate(AR): S.add("arp", t + j*.5, .5, c.tone(k, 50), 92 if j == 0 else 70)
    else:
        for j in range(16): S.add("arp", t + j*.25, .25, c.tone((0,2,1,3,2,4,3,1)[j % 8], 57), 96 if j % 4 == 0 else 76)
    if sec in ("in","A","out"): S.drum(t, "36:0*100 .5*78 2*96 2.5*74"); S.add("bass", t, 3.8, b, 84)
    if sec in ("A2","B"):
        S.drum(t, "36:0 .5*84 2.5*96|38:2*100" + ("|38:3.5*70 3.75*84" if i % 4 == 3 else "")); S.hat(t, on=66, off=84); S.gallop("bass", t, b, "0---0-0-0---0-5-", 104)
        S.add("choir", t, 4, c.tone(1, 62), 78) if sec == "B" else None
    if big:
        S.drum(t, "36:0 .75*100 1.5 2.5*108 |38:1 3" .replace(" |","|") + ("|45:3.25|43:3.5|41:3.75" if i % 4 == 3 else "")); S.hat(t, step=.25, on=60, off=88)
        S.gallop("bass", t, b, "0-000-000-000-08", 112); S.add("sub", t, 3.8, b, 100); S.add("choir", t, 4, c.tone(1, 65), 104)
        if i in (0, 4): S.drum(t, "57:0*104")
S.drum(S.at["C2"], "61:0*127"); S.vol("choir","C2",68); S.vol("choir","out",54)
c0 = S.at["C"]; S.tempo += [(c0, 80), (c0 + 24, 76), (c0 + 28, 70), (c0 + 30, 62), (S.at["C2"], 88), (S.at["out"], 86)]
LOOP = S.at["A"]; S.lint(["pno","str","cel"])
S.write(H + "/mus_rival_sadness.mid", BPM, LOOP)

"""1. ADVENTURE (Route 103) - "First Step". D major, 152 bpm. The motif in its open, hopeful form: D E A -- B A E.
It always falls back at the end; only at the climax does it leap UP instead.
Shape: no drum build. The band stops dead, a horn alone calls the tune in a new key, and everyone jumps up after it.
The camp fire comes AFTER the peak, and the road picks up again from there."""
import os; from rival_lib import *
BPM = 152
S = Rival([("in","D5 D5 G/D A"), ("A","D G Bm A G D/F# Em A"), ("A2","D G Bm A G D/F# Em A"), ("B","Bm G D A Bm G Em A"),
  ("C","E A C#m B A E/G# F#m B"), ("C2","E A C#m B A E/G# A B"), ("low","Gmaj7 A/G F#m7 Bm Em F#m7 G Asus")])
S.part("drums",0,118,0,2,prio=30); S.part("hats",127,58,10); S.part("bass",38,98); S.part("lead",39,84,-8,vib=2,prio=20)
S.part("lead2",81,40,14,vib=3); S.part("str",48,58,18,1,vib=1); S.part("horn",60,74,-20,1,prio=10); S.part("arp",80,34,26); S.part("pad",48,34,-24,2); S.part("harp",46,70,20,1)
MA = """D5 .75|E5 .25|A5 3|B5 .75|A5 .25|E5 3|D5 .5|E5 .5|F#5 1|A5 .5|F#5 .5|E5 1|E5 1.5|C#5 .5|A4 2
D5 .75|E5 .25|B5 3|A5 .75|F#5 .25|D5 1|E5 1|F#5 1|"""
S.put("lead","A",112,MA+"G5 1|F#5 .5|E5 .5|D5 1|E5 1|E5 2|C#5 1|A4 1"); S.put("lead2","A",96,MA+"G5 1|F#5 .5|E5 .5|D5 1|E5 1|E5 2|C#5 1|A4 1")
E2 = "G5 1|A5 1|B5 1|G5 1|A5 2|E5 1|C#5 1"; S.put("lead","A2",118,MA+E2); S.put("lead2","A2",104,MA+E2); S.put("str","A2",112,MA+E2)
# horns answer inside the long notes, like someone calling from the next hill
S.put("horn","A2",104,"""R 1.5|A4 .5|D5 1|A4 1|R 1.5|D5 .5|E5 1|D5 1|F#4 2|D4 2|R 1|E4 .5|A4 .5|C#5 2
R 1.5|B4 .5|D5 1|B4 1|A4 2|F#4 2|B4 2|E4 2|C#5 2|A4 2""")
MB = """F#5 1.5|E5 .5|D5 1|B4 1|B4 .5|D5 .5|G5 2|F#5 1|F#5 1.5|E5 .5|D5 1|A4 1|C#5 .5|E5 .5|A5 2|G5 1
F#5 1|B5 1.5|A5 .5|F#5 1|G5 1|D5 1|B4 1|D5 1|E5 1|G5 1|B5 1.5|G5 .5|A5 3|R 1"""
S.prog("horn","B",56,64); S.put("horn","B",112,MB.replace("A5 3|R 1","A5 1.5|R .5|E4 .5|F#4 .5|B4 1")); S.put("str","B",92,MB.replace("A5 3|R 1","A5 1.5|R 2.5"),-1); S.prog("horn","low",60,70)
S.prog("lead","low",73,54,vib=4); S.put("lead","low",96,"""D5 1.5|E5 .5|A5 2|B5 1.5|A5 .5|E5 2|C#5 1|E5 1|F#5 2|D5 1|C#5 1|B4 2
R 1|B4 1|E5 1|G5 1|F#5 1|E5 1|C#5 2|D5 1.5|E5 .5|B5 2|A5 3|R 1""")
S.vol("lead","C",100)
CL = """D5 .75|E5 .25|A5 1.5|D6 1.5|B5 .75|A5 .25|E5 3|D6 1|C#6 .5|B5 .5|A5 1|F#5 1|E5 1|A5 1|C#6 1.5|A5 .5
D6 1|B5 .5|D6 .5|G5 2|A5 1|D6 1|F#5 1|A5 1|G5 1|B5 1|E5 1|G5 1|A5 2|C#6 1|A5 1"""
CH = """D5 .75|E5 .25|A5 1.5|D6 1.5|B5 .75|A5 .25|E6 3|D6 1|C#6 .5|B5 .5|A5 1|F#5 1|E5 1|A5 1|C#6 1.5|A5 .5
D6 1|B5 .5|D6 .5|G5 2|A5 1|D6 1.5|C#6 .5|A5 1|B5 1|D6 1|B5 1|D6 1|C#6 2|A5 1|E5 1"""
for sec, t in (("C",CL),("C2",CH)):
    S.put("lead",sec,122,t,shift=2); S.put("lead2",sec,110,t,shift=2); S.harm("lead","str",sec,112)
S.vol("str","C",84); S.vol("str","low",58)
S.put("horn","C",112,"E4 2|B4 2|C#5 2|E4 2|G#4 2|E4 2|B4 1|D#5 1|F#4 2|C#5 2|A4 2|B4 2|E4 2|A4 1|C#5 1|F#4 2|B4 2|D#4 2")
S.put("horn","C2",116,"B4 .75|C#5 .25|E5 3|E5 .75|C#5 .25|A4 3|C#5 2|G#4 2|B4 1|F#4 1|D#5 2|C#5 2|E5 2|B4 2|G#4 2|A4 1|C#5 1|E5 1|C#5 1|D#5 2|B4 2")
GB = "0-0-8-0-0-0-8-5-"; GC = "0-008-0-0-008-58"
for t, sec, i, c in S.each("in","A","A2","B","C","C2"):
    b = c.bass(33 if sec in ("C","C2") else 33); big = sec in ("C","C2")
    if sec == "in" and i < 2: S.add("bass", t, 3.8, b, 100)
    else: S.gallop("bass", t, b, GC if big or sec == "A2" else GB, 114)
    if sec == "in":
        S.hat(t); S.drum(t, "36:0 1 2 3" if i < 3 else "36:0 1 2|38:2.5 3 3.25 3.5 3.75")
        S.arp("arp", t, c, 69, (0,1,2,1,3,2,1,2), .25, 100)
    else:
        S.drum(t, "36:0 1.5 2 3.5*96|38:1 3" if not big else "36:0 .75*96 1.5 2 2.75*96|38:1 3 3.75*84")
        S.hat(t, step=.25 if big or sec == "A2" else .5, on=60); S.arp("arp", t, c, 69 if not big else 64, (0,2,1,3) if sec != "B" else (0,1,2,1), .25, 92)
        S.pad("pad", t, c, (0,1), 57, 88)
        if i == 0: S.drum(t, "57:0*104")
        if i % 8 == 7 and sec in ("A","A2"): S.drum(t, "45:3 3.25|43:3.5|41:3.75")
S.prog("pad","low",48,32)
for t, sec, i, c in S.each("low"):                       # camp fire: no drums, harp + strings
    S.pad("pad", t, c, (0,1), 55, 84); S.add("bass", t, 3.8, c.bass(33), 78) if i in (2,3,4) else None
    for j, k in enumerate((0,1,2,3,4,3,2,1)): S.add("harp", t + j*.5, .5, c.tone(k, 50), 96 if j == 0 else 78)
    if i >= 4: S.hat(t, step=1 if i < 6 else .5, on=48 + 6*(i-4), off=60)
    if i >= 5: S.gallop("bass", t, c.bass(33), "0---0---0---0---" if i < 7 else "0-0-0-0-0-0-0-0-", 84 + 6*(i-5))
    if i >= 6: S.drum(t, "36:0*92 2*96" if i == 6 else "36:0 1 2 3|45:3.5*96")
for tr in S.tr:                                          # the band stops; only the horn keeps going
    if tr != "horn": S.tr[tr] = [(x, min(y, S.at_("B",7,1.6)) if x < S.at_("B",7,1.6) else y, p, v) for x, y, p, v in S.tr[tr] if not S.at_("B",7,1.6) <= x < S.at["C"]]
S.drum(S.at_("C"), "61:0*120"); S.pump("pad","C",48); S.pump("pad","C2",48)
LOOP = S.at["A"]
S.lint(["lead","horn","str"])
S.write(H + "/mus_rival_adventure.mid", BPM, LOOP)

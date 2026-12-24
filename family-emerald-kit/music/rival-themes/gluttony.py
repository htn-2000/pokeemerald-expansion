"""2. GLUTTONY (Route 104) - "Seconds". G minor swing. The motif becomes a greedy strut (G A D -- Eb D A) and every phrase ends in
two bites. Each helping comes back a step higher, faster and with more on the plate, until it is too full to stand."""
import os; from rival_lib import *
BPM = 138
A = "Gm Gm Cm D7 Gm Eb7 D7 Gm"; A2 = "Am Am Dm E7 Am F7 E7 Am"; A3 = "Bm Bm Em F#7 Bm G7 F#7 Bm"
S = Rival([("in","Gm Gm D7 D7"), ("A",A), ("B","Cm Cm Gm Gm Ab Ab D7 E7"), ("A2",A2), ("eat","Dm E7 F7 E7 F7 F#7"), ("C",A3), ("C2",A3), ("full","Gm F#7/F# F7 E7 Eb7 D7 D7 D7")])
S.swing = [(0, S.end)]
S.part("drums",0,120,0,2,prio=30); S.part("hats",127,60,10); S.part("tuba",58,112,0,1,prio=10); S.part("lead",21,84,-12,vib=2,prio=20)
S.part("lead2",81,42,14,vib=2); S.part("brass",61,62,20,1,vib=1); S.part("pizz",45,92,-24,2); S.part("low",60,70,-20,1); S.part("gtr",30,86,24,1); S.part("chipb",87,54)
MA = """G4 .5|A4 .5|D5 1.5|R 1.5|Eb5 .5|D5 .5|A4 1.5|R 1.5|C5 .5|D5 .5|G5 1|F#5 .5|G5 .5|Eb5 1|D5 .5|C5 .5|A4 .5|F#4 .5|D4 1|R 1
G4 .5|A4 .5|D5 .5|G5 1|F#5 .5|G5 .5|R .5|Bb5 1|G5 .5|Eb5 .5|Db5 1|Eb5 1|D5 .5|F#5 .5|A5 1|C5 .5|A4 .5|F#4 1|G4 1.5|R 2.5"""
MC = """G4 .5|A4 .5|D5 1.5|R 1.5|Eb5 .5|D5 .5|A5 1.5|R 1.5|G5 .5|A5 .5|Bb5 1|A5 .5|G5 .5|Eb5 1|D5 .5|Eb5 .5|F#5 .5|A5 .5|C6 1|R 1
G5 .5|A5 .5|D6 1.5|C6 .5|Bb5 .5|G5 .5|Bb5 1|G5 .5|Eb5 .5|Db5 1|G5 1|F#5 .5|A5 .5|C6 1|Bb5 .5|A5 .5|F#5 1|G5 1.5|R 2.5"""
S.put("lead","A",114,MA); S.put("lead2","A",98,MA,-0)
S.put("lead","A2",118,MA,shift=2); S.put("lead2","A2",104,MA,shift=2); S.put("brass","A2",108,MA,-1,shift=2)
S.prog("lead","C",39,102,vib=2); S.put("lead","C",120,MA,shift=4); S.put("lead","C2",124,MC,shift=4)
for sec, t in (("C",MA),("C2",MC)): S.put("lead2",sec,112,t,shift=4); S.harm("lead","brass",sec,114)
S.prog("lead","full",21,60,vib=4); S.vol("brass","C",86); S.vol("brass","full",62); S.vol("lead2","C",48)
for sec in ("A","A2","C","C2"):                           # the bites: crunch + low brass, on the two holes in the tune
    for bar, bs in ((0,(3,3.5)),(1,(3,3.5)),(3,(3,)),(7,(2,2.5,3))):
        for b in bs:
            t = S.at_(sec, bar, b); S.add("drums", t, .24, 60, 124)
            if sec != "A": S.add("gtr", t, .22, S.bars[int(t//4)][2].bass(40), 112)
S.put("low","B",108,"""C4 .5|D4 .5|Eb4 1|D4 .5|C4 .5|G3 1|C4 .5|D4 .5|Eb4 .5|F4 .5|F#4 .5|G4 1.5|G3 .5|A3 .5|Bb3 1|A3 .5|G3 .5|D3 1|G3 .5|A3 .5|Bb3 .5|C4 .5|C#4 .5|D4 1.5
Ab3 .5|Bb3 .5|Eb4 1|C4 .5|Ab3 .5|Eb4 1|Ab4 .5|G4 .5|Eb4 .5|C4 .5|Ab3 1|R 1|A3 .5|C4 .5|D4 .5|F#4 .5|A4 1|C5 1|B3 .5|D4 .5|E4 .5|G#4 .5|B4 1|D5 1""")
S.put("lead","B",96,"R 2|G5 .5|F#5 .5|G5 1|R 4|R 2|D5 .5|C#5 .5|D5 1|R 4|R 2|Eb5 .5|D5 .5|Eb5 1|R 4|R 2|F#5 .5|F5 .5|F#5 1|R 2|G#5 .5|G5 .5|G#5 1")
S.put("lead","eat",116,"A4 .5|B4 .5|E5 1|R 2|B4 .5|C5 .5|F5 1|R 2|C5 .5|D5 .5|G5 1|D5 .5|Eb5 .5|A5 1|E5 .5|F5 .5|B5 1|F5 .5|G5 .5|B5 1|A5 .5|G5 .5|A5 .5|G5 .5|A5 .5|G5 .5|A5 .5|B5 .5|A#5 .5|B5 .5|A#5 .5|B5 .5|C#6 1|R 1")
S.put("lead","full",92,"R 4|R 4|G4 1|A4 1|C5 2|B4 1|G#4 1|E4 2|Eb4 1|G4 1|Bb4 1.5|G4 .5|F#4 2|D4 2|A4 .5|C5 .5|D5 1|A4 .5|C5 .5|D5 1|D5 .5|Eb5 .5|D5 .5|C5 .5|A4 .5|F#4 .5|D4 .5|R .5")
S.prog("low","full",60,84); S.put("low","full",112,"G3 1|A3 1|D4 2|Eb4 1|D4 1|A3 2|A3 4|G#3 4|G3 4|F#3 4|R 8",-0)
for t, sec, i, c in S.each("in","A","B","A2","eat","C","C2"):
    b = c.bass(31); hot = sec in ("C","C2")
    if sec == "in" and i == 3: S.drum(t, "38:0 .5 1 1.5 2|60:3 3.5"); S.add("tuba", t, 2, b, 118); continue
    if hot: 
        S.gallop("chipb", t, c.bass(33), "0-8-0-8-0-8-0-8-", 110)
    for o, n, v in ((0,b,122),(1.5,b,90),(2,c.bass(31) - 5 if c.bass(31) >= 36 else c.bass(31) + 7,116),(3.5,b,92)): S.add("tuba", t + o, .8 if o % 1 == 0 else .4, n, v)
    for o in (1, 3): S.pad("pizz", t + o, c, (1,2), 60 if sec != "B" else 55, 108, .4)
    if sec == "B": S.drum(t, "36:0 2|38:1*80 3*92"); S.hat(t, step=1, on=80)
    else:
        S.drum(t, "36:0 2 2.5|38:1 3" if not hot else "36:0 1 2 3|38:1 3 3.5*84"); S.hat(t, step=.5, on=96, off=72)
    if i == 0 and sec != "in": S.drum(t, "57:0*108")
    if hot or sec == "eat": S.add("gtr", t, 1.4, c.root + (36 if c.root >= 4 else 48), 100); S.add("gtr", t + 1.5, .9, c.root + (36 if c.root >= 4 else 48), 92) if sec != "eat" else None
    if sec == "eat":
        S.gallop("chipb", t, c.bass(33), "0-0-0-0-0-0-0-0-" if i < 5 else "0-0-0-0-0-------", 104)
        S.drum(t, ("60:2 3","60:2 2.5 3 3.5","60:1 2 2.5 3 3.5","60:0 1 1.5 2 2.5 3 3.5","60:0 .5 1 1.5 2 2.5 3 3.5","60:0 .5 1 1.5 2 2.5")[i], .8 + .04*i)   # no drum roll: he just eats faster
c0 = S.at["eat"]; S.tempo += [(S.at["A2"], 146), (c0 + 8, 152), (c0 + 14, 158), (c0 + 20, 164), (S.at["C"], 172), (S.at["C2"], 176)]
fl = S.at["full"]; S.tempo += [(fl, 100), (fl + 4, 88), (fl + 8, 80), (fl + 20, 92), (fl + 24, 112), (fl + 28, 128), (S.end - 1, 138)]
for t, sec, i, c in S.each("full"):
    S.add("tuba", t, 1.9, c.bass(31), 120); S.add("tuba", t + 2, 1.6, c.bass(31) + (7 if i < 5 else 0), 104)
    S.drum(t, "61:0*104" if i == 0 else "36:0*104 2*80"); 
    if i >= 6: S.drum(t, "36:1 3|60:3.5" if i == 6 else "38:0 1 2 2.5|60:3 3.5"); S.hat(t, step=1, on=90)
    if i >= 5: S.pad("pizz", t + 1, c, (1,2), 60, 100, .4); S.pad("pizz", t + 3, c, (1,2), 60, 104, .4) if i < 7 else None
S.drum(S.at["C"], "61:0*124"); S.drum(S.at_("eat",5,1.2), "63:0*76")
LOOP = S.at["A"]; S.lint(["lead","low"])
S.write(H + "/mus_rival_gluttony.mid", BPM, LOOP)

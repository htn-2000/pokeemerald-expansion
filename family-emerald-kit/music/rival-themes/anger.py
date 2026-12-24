"""5. ANGER (Route 119) - "Who Pours Into My Cup". E Phrygian, 178 bpm. CRACK. Silence. SNAP. Then the motif bent out of shape
(E F B -- C B F) over chugging guitars. In the low the cup is empty and the true tune shows.
Shape: no build at all. It starts at full force, cuts to near silence, and blows up again without warning, a bar early.
The last explosion is the true tune, shouted, and it ends in dead silence."""
import os; from rival_lib import *
BPM = 178
S = Rival([("in","E5 E5 E5 E5"), ("R","E5 F5 E5 C5 E5 F5 E5 B5"), ("A","Em F Em C Em F Am B"), ("A2","Em F Em C Em F Am B"), ("H","Am Am Em Em C D B B"),
  ("low","Em C Em"), ("burst","E5 F5"), ("low2","Am Am B5"), ("C","Em C G D Em C Am B"), ("C2","F#m D A E F#m D Bm C#"), ("tag","E5 E5")])
S.part("drums",0,120,0,2,prio=30); S.part("hats",127,60,10); S.part("bass",38,100); S.part("gtr",30,122,-26,1,prio=15); S.part("gtr2",30,106,30,1); S.part("chug",28,122,0,1,prio=12)
S.part("lead",29,56,0,vib=4,prio=22); S.part("lead2",81,44,12,vib=3); S.part("str",48,70,-10,1,vib=1); S.part("saw",39,84,10,1,vib=2)
def g(tr, t, d, p, v=112): S.add(tr, t, d, p, v)
def lowr(p): return 40 + (p - 4) % 12                        # guitar root in the E string octave
for bar, note, bo in ((0,38,1),(1,38,1),(2,36,0),(2,38,0)):  # CRACK ... SNAP ...
    S.drum(S.at_("in",bar), f"{note}:0*127")
S.drum(S.at_("in",0), "61:0*127"); S.drum(S.at_("in",3), "38:0 .5 1 1.5 2 2.25 2.5 2.75|45:3 3.25|43:3.5|41:3.75"); g("gtr",S.at_("in",0),.7,40,127); g("gtr",S.at_("in",1),.7,41,127); g("gtr",S.at_("in",2),2.6,40,120); g("gtr2",S.at_("in",2),2.6,46,110)
RIFF = {0: ((2,.5,1),(2.5,.5,0),(3,.75,7),(3.75,.25,8)), 1: ((2,.5,0),(2.5,.5,1),(3,1,0))}
def riff(t, i, c, accent=True):
    r = lowr(c.b)
    for j in (0,.5,.75,1,1.5,1.75): g("chug", t + j, .2, r, 124 if j % 1 == 0 else 104)
    for o, d, x in RIFF[i % 2]:
        for tr in ("gtr","gtr2"): g(tr, t + o, d * .92, (r if c.b == 4 else r) + (x if c.b == 4 or x != 1 else 2), 116)
MA = """E5 .5|F5 .5|B5 2.5|R .5|C6 .5|B5 .5|F5 2.5|R .5|E5 .5|F5 .5|G5 1|F5 .5|E5 .5|D5 1|E5 1|G5 1|C5 1|E5 1
E5 .5|F5 .5|B5 1.5|B5 .5|G5 1|C6 .5|B5 .5|A5 1|F5 1|A5 1|E5 1|A5 1|C6 1|A5 1|B5 2|F#5 1|D#5 1"""
for sec, v in (("A",116),("A2",122)): S.put("lead",sec,v,MA); S.put("lead2",sec,v - 14,MA)
S.put("saw","A2",112,MA,-1)
S.put("saw","H",118,"A5 3|G5 .5|A5 .5|C6 2|B5 1|A5 1|B5 3|G5 1|E5 4|G5 1.5|E5 .5|C5 1|E5 1|F#5 1.5|D5 .5|A5 2|B5 3|A5 1|F#5 1|D#5 1|B4 2"); S.harm("saw","str","H",104); S.put("lead2","H",96,"A5 3|G5 .5|A5 .5|C6 2|B5 1|A5 1|B5 3|G5 1|E5 4|G5 1.5|E5 .5|C5 1|E5 1|F#5 1.5|D5 .5|A5 2|B5 3|A5 1|F#5 1|D#5 1|B4 2")
S.prog("saw","low",1,112,vib=0); S.put("saw","low",92,"E4 1|F#4 1|B4 2|C5 1|B4 1|F#4 1|E4 1|E4 1|F#4 1|G4 2"); S.put("saw","low2",92,"E4 1|F#4 1|C5 2|B4 1|A4 1|E4 2|D#4 1|F#4 1|B4 2"); S.vol("str","low",40); S.put("str","low2",84,"C4 4|E4 4|D#4 4")
S.prog("saw","C",39,96,vib=2); S.put("bass","low2",70,"A1 4|A1 4|B1 4",1); S.drum(S.at_("low",1,2), "38:0*96"); S.drum(S.at_("low2",1,1), "38:0*104")
C1 = """E5 .5|F#5 .5|B5 1.5|E6 1.5|C6 .5|B5 .5|G5 2|E5 1|B5 1|D6 1|G5 1|B5 1|A5 1.5|F#5 .5|D5 1|F#5 1
E5 .5|F#5 .5|B5 1.5|E6 1.5|C6 .5|B5 .5|E6 2|C6 1|A5 1|C6 1|E6 1|C6 1|D#6 1.5|B5 .5|F#5 1|B5 1"""
C2 = """E5 .5|F#5 .5|B5 1.5|E6 1.5|C6 .5|B5 .5|E6 2|G5 1|B5 1|D6 1|G5 1|B5 1|A5 1.5|F#5 .5|D6 2
E6 .5|F#6 .5|G6 2|E6 1|C6 .5|B5 .5|E6 2|C6 1|A5 1|C6 1|E6 1|C6 1|D#6 2|B5 1|F#5 1"""
for sec, t, sh in (("C",C1,0),("C2",C2,2)):
    S.put("lead",sec,122,t,-1,shift=sh); S.put("lead2",sec,112,t,shift=sh); S.put("saw",sec,120,t,shift=sh); S.harm("saw","str",sec,112)
S.vol("lead","C",74); S.vol("str","C",80); S.vol("lead","tag",56); S.vol("str","burst",70); S.vol("str","low2",40)
for t, sec, i, c in S.each("in","R","A","A2","H","burst","C","C2"):
    b = c.bass(28); big = sec in ("C","C2")
    if sec == "in":
        if i >= 2: S.add("bass", t, 3 if i == 2 else 3.9, 40, 110)
        continue
    if sec in ("R","burst","A","A2"):
        riff(t, i, c); S.gallop("bass", t, b, "0-000-00----0---" if i % 2 else "0-000-00--------", 116)
        S.drum(t, "36:0 .5 .75 1.5 1.75 2 3|38:1 2.5*100 3" if sec in ("R","burst") else "36:0 .5 1.5 2 2.5|38:1 3"); S.hat(t, step=.5, on=104, off=84)
        if i == 0: S.drum(t, "57:0*112")
        if i % 8 == 7: S.drum(t, "45:3.25|43:3.5|41:3.75")
    elif sec == "H":
        r = lowr(c.b)
        for tr in ("gtr","gtr2"): g(tr, t, 2.8, r, 116); g(tr, t + 3, .9, r, 108)
        S.gallop("bass", t, b, "0-----0-0---0-0-", 112); S.drum(t, "36:0 1.5 3*104|38:2" + ("|57:0*108" if i % 2 == 0 else "") + ("|38:3 3.25 3.5 3.75" if i == 7 else "")); S.hat(t, step=1, on=108)
    elif big:
        r = lowr(c.b)
        for tr in ("gtr","gtr2"): g(tr, t, 1.4, r, 118); g(tr, t + 1.5, .45, r, 110); g(tr, t + 2, 1.4, r, 116); g(tr, t + 3.5, .45, r, 108)
        S.gallop("bass", t, b, "0-0-0-0-0-0-0-0-", 116); S.drum(t, "36:0 .5*100 1.5 2 2.5*100 3.5|38:1 3" + ("|57:0*112" if i % 4 == 0 else "") + ("|45:3.25|43:3.5|41:3.75" if i % 4 == 3 else "")); S.hat(t, step=.5, on=108, off=88)
S.drum(S.at["C"], "61:0*127"); S.drum(S.at_("low"), "61:0*110"); S.drum(S.at_("burst"), "61:0*127")
for k, n in ((0,38),(4,36)): S.drum(S.at_("tag") + k, f"{n}:0*127"); g("gtr", S.at_("tag") + k, .6, 40 if not k else 41, 127); g("gtr2", S.at_("tag") + k, .6, 40 if not k else 41, 127)
S.drum(S.at_("tag"), "61:0*127"); S.drum(S.at_("tag",1), "38:2 2.25 2.5 2.75 3 3.25 3.5 3.75")
LOOP = S.at["R"]; S.lint(["lead","saw","str"]); S.write(H + "/mus_rival_anger.mid", BPM, LOOP)

"""7. AMBITION (Victory Road) - "My Name on the Wall". C minor, 166 bpm. The whole motif at last, as an anthem. In the middle every
earlier fight comes back for two bars, in the order of his speech. It still ends one step above home: that note belongs to the Champion.
Shape: the longest climb of the seven. He mutters the same three notes over and over while each emotion's instrument walks in behind him,
then one bar of quiet, and the peak comes at the very end of the loop."""
import os; from rival_lib import *
from band import Q; Q.setdefault("m6", (0,3,7,9))
BPM = 166
S = Rival([("in","C5 C5 Ab G"), ("A","Cm Bb/D Eb Fm Ab Bb Fm G"), ("A2","Cm Bb/D Eb Fm Ab Bb Fm G"),
  ("adv","Eb Bb/D"), ("glu","Cm G7"), ("sad","Fm Abmaj7"), ("env","Cm G/B"), ("ang","C5 Db5"), ("iso","C5 C5"),
  ("stack","Cm Ab Fm G Cm Ab Bb G"), ("hush","G5"), ("C","Cm Bb/D Eb Fm Ab Bb Fm G"), ("C2","Dm C/E F Gm Bb C Gm A"), ("tag","Dm A7 Gm6 G7")])
S.part("drums",0,120,0,2,prio=30); S.part("hats",127,60,10); S.part("bass",38,100); S.part("lead",39,88,-6,1,vib=2,prio=22); S.part("lead2",81,44,14,vib=3)
S.part("horn",60,78,-22,1,prio=10); S.part("str",48,72,20,1,vib=1); S.part("choir",52,60,0,1); S.part("gtr",30,84,28,1); S.part("arp",80,34,-28)
def lowr(p): return 40 + (p - 4) % 12
M1 = """C5 .75|D5 .25|G5 3|Ab5 .75|G5 .25|D5 3|C5 .5|D5 .5|Eb5 1|G5 1|Bb5 1|Ab5 1.5|G5 .5|F5 1|C5 1
C5 .75|D5 .25|G5 1|Ab5 1|Eb5 1|Bb5 .75|Ab5 .25|F5 3|"""
E1 = "Ab5 1|G5 .5|F5 .5|Eb5 1|F5 1|D5 2|B4 1|G4 1"; E2 = "Ab5 1|C6 1|F5 1|Ab5 1|G5 2|D5 1|B4 1"
S.put("horn","in",112,"R 4|R 4|C4 .75|D4 .25|Eb4 3|D4 .75|F4 .25|G4 3")
S.put("horn","A",118,M1 + E1,-1); S.put("lead","A",112,M1 + E1)
S.put("lead","A2",120,M1 + E2); S.put("lead2","A2",106,M1 + E2); S.harm("lead","str","A2",112)
S.put("horn","A2",112,"R 1|G4 1|Eb4 1|C4 1|R 1|F4 1|D4 1|Bb3 1|G4 2|Eb4 2|C4 2|F4 2|R 1|Eb4 1|C4 1|Ab4 1|F4 2|D4 2|F4 2|C4 2|D4 2|G4 2")
# --- the six emotions, two bars each
S.put("lead","adv",118,"Eb5 .75|F5 .25|Bb5 3|C6 .75|Bb5 .25|F5 3"); S.put("horn","adv",112,"R 1|G4 .5|Bb4 .5|Eb4 2|R 1|F4 .5|Bb4 .5|D4 2")
S.prog("horn","glu",58,112); S.prog("lead","glu",21,84); S.put("lead","glu",116,"C5 .5|D5 .5|G5 1.5|R 1.5|Ab5 .5|G5 .5|D5 1.5|R 1.5"); S.put("horn","glu",116,"C2 1|R .5|C2 .5|G2 1|R 1|G2 1|R .5|G2 .5|D2 1|R 1")
S.prog("lead","sad",1,100,vib=0); S.put("lead","sad",112,"F5 .5|G5 .5|C6 3|Db6 .5|C6 .5|G5 3"); S.prog("horn","sad",60,64); S.put("str","sad",96,"Ab4 4|Eb5 4")
PT = "C5 .75|D5 .25|G5 1.5|G5 .5|Eb5 .5|D5 .5|Ab5 .75|G5 .25|D5 3"
S.prog("lead","env",9,84); S.put("lead","env",112,PT); S.put("lead2","env",104,PT)
S.prog("lead","ang",29,60,vib=4); S.put("lead","ang",120,"C5 .5|Db5 .5|G5 3|Ab5 .5|G5 .5|Db5 3")
S.prog("horn","iso",97,124); S.add("horn", S.at_("iso",0,2), 5.5, 48, 116); S.prog("lead","iso",1,92,vib=0); S.put("lead","iso",96,"C5 .5|D5 .5|G5 3|R 4")
# --- the climb: the same three notes, again and again
RP = "|".join("C5 .5|D5 .5|%s 1|C5 .5|D5 .5|%s 1" % x for x in (("G5","Eb5"),("G5","Eb5"),("Ab5","F5"),("G5","B4")))
R2 = "|".join("C5 .5|D5 .5|%s 1|C5 .5|D5 .5|%s 1" % x for x in (("G5","C6"),("Ab5","C6"),("Bb5","D6"),("B5","D6")))
S.swell("lead",S.at["stack"],S.at_("stack",3,3),84,118,2); S.put("lead","stack",104,RP + "|" + R2)
S.prog("lead","stack",39,64,bar=4,vib=2); S.swell("lead",S.at_("stack",4),S.at_("stack",7,3),64,98,1); S.put("lead2","stack",108,R2,bar=4,bars=4)
S.prog("horn","stack",58,108); S.prog("horn","hush",97,120); S.prog("lead","hush",1,84,vib=0); S.put("lead","hush",92,"C5 .5|D5 .5|G5 2.5|R .5"); S.add("horn", S.at["hush"], 3.5, 43, 110)
S.prog("horn","C",60,88); S.prog("lead","C",39,104,vib=2); S.swell("choir",S.at_("stack",4),S.at_("stack",7,3),44,78,1)
C1 = """C5 .75|D5 .25|G5 1.5|C6 1.5|Ab5 .75|G5 .25|D5 1.5|F5 .5|Bb5 1|Eb6 1.5|D6 .5|Bb5 1|G5 1|C6 1.5|Ab5 .5|F5 1|Ab5 1
C6 1|Eb6 1|C6 1|Ab5 1|D6 1.5|C6 .5|Bb5 1|F5 1|Ab5 1|C6 1|F5 1|C6 1|B5 2|D6 1|G5 1"""
C2 = """C5 .75|D5 .25|G5 1.5|C6 1.5|Ab5 .75|G5 .25|D6 3|Eb6 1.5|D6 .5|Bb5 1|G5 1|C6 1.5|Ab5 .5|F5 1|Ab5 1
C6 .75|D6 .25|Eb6 1.5|C6 .5|Ab5 1|D6 1|Bb5 1|F5 1|D6 1|F6 2|C6 1|Ab5 1|G5 1|B5 1|D6 1|R 1"""
for sec, t, sh in (("C",C1,0),("C2",C2,2)): S.put("lead",sec,124,t,shift=sh); S.put("lead2",sec,114,t,shift=sh); S.harm("lead","str",sec,116)
H1 = "C4 .75|D4 .25|G4 3|Bb4 .75|Ab4 .25|F4 3|Ab4 2|F4 2"
S.put("horn","C",118,"G4 2|Eb4 2|F4 2|D4 2|G4 2|Bb4 2|Ab4 2|C5 2|"+H1+"|D4 2|G4 2"); S.put("horn","C2",120,"C4 .75|D4 .25|G4 3|Ab4 .75|G4 .25|D4 3|G4 2|Bb4 2|Ab4 2|C5 2|"+H1+"|D4 1|G4 1|B4 1|R 1",shift=2)
S.vol("str","C",86); S.vol("choir","C",72); S.vol("str","tag",70); S.vol("choir","tag",66); S.vol("gtr","C",92); S.vol("lead","tag",88)
TG = "D5 1|E5 1|A5 2|Bb5 1|A5 1|E5 2|E5 4|D5 2|B4 1|G4 1"
S.put("lead","tag",116,TG); S.put("horn","tag",112,TG,-1); S.put("lead2","tag",100,TG)
def gt(t, spec, p, v=112):
    for o, d in spec: S.add("gtr", t + o, d, p, v)
CH = ((0,.4),(.5,.2),(.75,.2),(1,.4),(1.5,.2),(1.75,.2),(2,.45),(2.5,.45),(3,.9))
for t, sec, i, c in S.each(*S.at):
    b = c.bass(31); r = lowr(c.b); big = sec in ("C","C2")
    if sec == "in":
        if i < 2: S.drum(t, "61:0*127|38:0" if i == 0 else "38:0|36:0"); gt(t, ((0,1.2),), r, 124); S.add("bass", t, 1.4, b, 116)
        else: S.drum(t, "36:0 .5 1 1.5 2 2.5 3 3.5|38:1 3"); S.gallop("bass", t, b, "0-0-0-0-0-0-0-0-", 110); gt(t, ((0,3.8),), r)
    elif sec in ("A","A2","tag"):
        S.drum(t, ("36:0 .75*100 1.5 2.5|38:1 3" if sec != "A" else "36:0 1.5 2 3.5*96|38:1 3") + ("|57:0*108" if i == 0 else "") + ("|45:3.25|43:3.5|41:3.75" if i % 8 == 7 else "")); S.hat(t, step=.5 if sec == "A" else .25, on=60)
        S.gallop("bass", t, b, "0-000-000-008-0-", 114); S.arp("arp", t, c, 63, (0,1,2,3,2,1), .25, 90); S.add("choir", t, 4, c.tone(1, 60), 84)
        gt(t, ((0,.9),(1.5,.45),(2,1.8)) if sec == "A2" else ((0,3.8),), r, 104)
    elif sec == "adv": S.drum(t, "36:0 1.5 2 3.5|38:1 3" + ("|57:0*100" if i == 0 else "")); S.hat(t, step=.25, on=60); S.gallop("bass", t, b, "0-0-8-0-0-0-8-5-", 112); S.arp("arp", t, c, 69, (0,2,1,3), .25, 96)
    elif sec == "glu": S.drum(t, "36:0 2|38:1*96 3*96|60:3*124 3.5*124"); S.hat(t, step=1, on=96); S.add("str", t+1, .4, c.tone(1,60), 104); S.add("str", t+3, .4, c.tone(2,60), 104)
    elif sec == "sad":
        S.drum(t, "36:0*104 .5*80 2*100 2.5*76"); S.add("bass", t, 3.8, b, 88)
        for j, k in enumerate((0,1,2,3,4,3,2,1)): S.add("arp", t + j*.5, .45, c.tone(k, 57), 80)
    elif sec == "env": S.drum(t, "36:0 1 2 3|39:1 3"); S.hat(t, step=.5, on=52, off=112); S.gallop("bass", t, b, "--0---0---0---0-", 112); S.add("choir", t, 4, c.tone(1, 60), 84)
    elif sec == "ang": S.drum(t, "36:0 .5 .75 1.5 1.75 2 3|38:1 2.5 3" + ("|57:0*112" if i == 0 else "")); S.hat(t, on=108, off=88); gt(t, CH, r, 118); S.gallop("bass", t, b, "0-000-000-0-0---", 118)
    elif sec == "iso": S.drum(t, "61:0*100") if i == 0 else None
    elif sec == "stack":                                  # sadness' heartbeat, gluttony's tuba and bites, envy's claps, anger's guitar, adventure's gallop
        S.drum(t, "36:0 .5*84 2 2.5*84" if i < 2 else "36:0 1 2 3" + ("|39:1 3" if i < 5 else "|38:1 3"))
        if i >= 1: S.add("horn", t, .9, b, 112); S.add("horn", t + 2, .9, b - 5 if b >= 36 else b + 7, 104)
        if i >= 2: S.hat(t, step=.5, on=56, off=100)
        if i >= 3:
            for o in (1, 3): S.add("str", t + o, .4, c.tone(1, 60), 108)
            S.drum(t, "60:3 3.5") if i % 2 and i < 7 else None
        if i >= 4: gt(t, CH, r, 104 + 4*(i-4)); S.add("choir", t, 4, c.tone(1, 60), 108)
        S.gallop("bass", t, b, "0-------0-------" if i < 2 else "0-0-0-0-0-0-0-0-" if i < 5 else "0-000-000-000-08", 92 + 3*i)
        if i >= 5: S.arp("arp", t, c, 63, (0,1,2,3,2,1), .25, 96)
    elif big:
        S.drum(t, "36:0 .75 1.5 2 2.75|38:1 3 3.75*88" + ("|57:0*112" if i % 4 == 0 else "") + ("|45:3.25|43:3.5" if i % 4 == 3 and not (sec == "C2" and i == 7) else "")); S.hat(t, step=.25, on=64, off=108)
        S.gallop("bass", t, b, "0-008-000-008-00", 118); S.arp("arp", t, c, 63, (0,1,2,3,4,3,2,1), .25, 96); S.add("choir", t, 4, c.tone(2, 62), 108); gt(t, ((0,1.4),(1.5,.45),(2,1.4),(3.5,.45)), r, 114)
S.cut(S.at_("C2",7,3), S.at["tag"]); S.drum(S.at["C"], "61:0*127")
LOOP = S.at["A"]; S.lint(["lead","horn","str"]); S.write(H + "/mus_rival_ambition.mid", BPM, LOOP)

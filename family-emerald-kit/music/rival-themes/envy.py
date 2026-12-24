"""4. ENVY (Mauville) - "Must Be Nice". C# minor / E major, 124 bpm. There's a party next door: the motif as a bright E major dance hook.
The rival sings the same notes in the dark. The lights go out one by one, then he takes the party's tune for himself.
Shape: the one true dance build of the seven, and it is a tease: at the drop the record sags to a halt, and only then does it land."""
import os; from rival_lib import *
BPM = 124
S = Rival([("in","E B/D# C#m A"), ("A","C#m A F#m G# C#m E A G#"), ("party","E B/D# C#m7 A E B/D# A B"), ("A2","C#m A F#m G# C#m E A G#"),
  ("low","C#m A C#m A F#m F#m"), ("up","A B G# G#"), ("C","C#m A E B C#m A F#m G#"), ("C2","Dm Bb F C Dm Bb Gm A"), ("out","A B C#m7 B")])
S.part("drums",0,118,0,2,prio=30); S.part("hats",127,58,12); S.part("bass",38,96); S.part("lead",39,84,-10,vib=2,prio=20); S.part("lead2",81,40,16,vib=3)
S.part("low",42,74,-20,1,vib=2); S.part("bell",9,60,30,1); S.part("pad",48,46,0,2); S.part("arp",80,34,-26); S.part("brass",56,62,22,1)
PARTY = """E5 .75|F#5 .25|B5 1.5|B5 .5|G#5 .5|F#5 .5|C#6 .75|B5 .25|F#5 2|R 1|E5 .5|F#5 .5|G#5 1|B5 .5|G#5 .5|F#5 1|E5 1|C#5 1|E5 2
E5 .75|F#5 .25|B5 1.5|B5 .5|G#5 .5|F#5 .5|C#6 .75|B5 .25|F#5 2|R 1|C#6 1|B5 .5|A5 .5|G#5 1|E5 1|F#5 2|D#5 1|B4 1"""
MA = """C#4 .75|D#4 .25|G#4 3|A4 .75|G#4 .25|E4 1.5|C#4 .5|E4 1|F#4 .5|G#4 .5|A4 1|C#5 1|A4 1|G#4 1.5|F#4 .5|D#4 1|C4 1
C#4 .75|D#4 .25|G#4 1.5|B4 .5|C#5 1|B4 1|G#4 1|E4 1|F#4 .5|G#4 .5|E4 .5|F#4 .5|A4 1|C#5 1|E5 1|D#5 2|C5 1|G#4 1"""
PB = 0
S.put("bell","in",92,"E5 .75|F#5 .25|B5 3|C#6 .75|B5 .25|F#5 3|E5 .5|F#5 .5|G#5 1|B5 1|G#5 1|E5 2|R 2"); S.vol("bell","in",40)
S.put("lead","A",112,MA); S.put("low","A",92,MA,-1)
S.vol("bell","A",34)                                     # the party leaks through the wall in the gaps of his line
S.put("bell","A",88,"R 2|B5 .5|G#5 .5|F#5 1|R 3|C#6 .5|B5 .5|R 4|R 2|D#6 .5|C6 .5|G#5 1|R 2|B5 .5|G#5 .5|F#5 1|R 4|R 2|C#6 .5|B5 .5|A5 1|R 4")
S.vol("bell","party",72); S.put("brass","party",116,PARTY); S.put("bell","party",100,PARTY); S.put("lead2","party",92,PARTY)
S.vol("low","party",62); S.put("low","party",100,"G#3 4|F#3 4|E3 4|C#3 2|E3 2|G#3 3|A3 1|F#3 4|E3 2|C#3 2|D#3 4")
S.put("lead","A2",118,MA); S.put("low","A2",104,MA,-1); S.put("lead2","A2",100,MA,1); S.vol("bell","A2",34)
S.put("brass","A2",96,"R 2|E5 .5|D#5 .5|C#5 1|R 2|C#5 .5|E5 .5|A5 1|R 2|A5 .5|G#5 .5|F#5 1|R 4|R 2|E5 .5|D#5 .5|C#5 1|R 2|B4 .5|E5 .5|G#5 1|R 2|A5 .5|G#5 .5|E5 1|R 4"); S.vol("brass","A2",48)
S.prog("bell","low",10,64); S.put("bell","low",92,"E5 .75|F#5 .25|B5 3|C#6 .75|B5 .25|E5 3|E5 1|F#5 1|B5 2|C#6 1.5|A5 .5|E5 2|R 4|R 4")
S.vol("low","low",70); S.put("low","low",100,"R 4|R 4|R 2|C#4 .75|D#4 .25|G#3 1|A3 4|C#4 .75|D#4 .25|G#4 2|F#4 1|A3 1|G#3 1|F#3 2")
S.put("lead","up",108,"C#4 .5|D#4 .5|G#4 1|E4 .5|F#4 .5|B4 1|F#4 .5|G#4 .5|C#5 1|A4 .5|B4 .5|E5 1|G#4 .5|A4 .5|D#5 1|C5 .5|D#5 .5|G#5 1|G#5 .5|A5 .5|G#5 .5|A5 .5|G#5 .5|F#5 .5|R 1")
S.swell("lead",S.at_("up"),S.at_("C")-1,52,92); S.vol("lead","C",100)
C1 = """C#5 .75|D#5 .25|G#5 1.5|C#6 1.5|A5 .75|G#5 .25|E5 1.5|C#5 .5|E5 1|B5 1.5|G#5 .5|E5 1|G#5 1|F#5 1|B5 1|D#6 2
E6 1.5|D#6 .5|C#6 1|G#5 1|A5 1|C#6 1|E6 2|C#6 1|A5 1|F#5 1|A5 1|G#5 2|C6 1|D#6 1"""
C2 = """C#5 .75|D#5 .25|G#5 1.5|C#6 1.5|A5 .75|G#5 .25|E6 2|C#6 1|B5 1.5|G#5 .5|E5 1|G#5 1|F#5 1|B5 1|D#6 2
E6 1|F#6 1.5|E6 .5|C#6 1|A5 .5|C#6 .5|E6 2|C#6 1|A5 1|F#5 1|C#6 1|A5 1|C6 1.5|G#5 .5|D#5 1|R 1"""
for sec, t, sh in (("C",C1,0),("C2",C2,1)):
    S.put("lead",sec,122,t,shift=sh); S.put("lead2",sec,110,t,shift=sh); S.harm("lead","brass",sec,112)
S.vol("brass","C",72); S.vol("low","C",74)
S.put("low","C",112,"G#4 4|E4 4|G#4 2|B4 2|D#4 4|C#4 .75|D#4 .25|G#4 3|A4 .75|G#4 .25|E4 3|A3 2|C#4 2|D#4 2|C4 2"); S.put("low","C2",112,"G#4 4|E4 4|G#4 2|B4 2|D#4 4|C#4 .75|D#4 .25|G#4 3|A4 .75|G#4 .25|E4 3|A3 2|C#4 2|D#4 2|C4 2",shift=1)
S.prog("bell","out",9,46); S.put("bell","out",96,"E5 .75|F#5 .25|A5 3|C#6 .75|B5 .25|F#5 3|E5 .5|F#5 .5|G#5 1|B5 1|G#5 1|F#5 2|R 2"); S.put("low","out",96,"C#4 2|E4 2|D#4 2|B3 2|G#3 4|F#3 4"); S.vol("lead2","out",40)
for sec in ("A2","C","C2"): S.pump("pad",sec,56)
for sec in ("party",): S.pump("pad",sec,48)
for t, sec, i, c in S.each("in","A","party","A2","low","up","C","C2","out"):
    b = c.bass(33); big = sec in ("C","C2"); par = sec in ("in","party","out")
    if sec == "low":                                      # the lights go out: arp, kick, bass leave one bar at a time
        if i < 3: S.arp("arp", t, c, 64, (0,1,2,1), .5, 84 - 18*i)
        if i < 2: S.drum(t, "36:0*96 1*92 2*88 3*84"); S.gallop("bass", t, b, "--0---0---0---0-", 84)
        if i == 2: S.add("bass", t, 3, b, 72)
        if i == 5: S.drum(t, "63:3*40")
        S.pad("pad", t, c, (0,1), 56, 70 if i < 5 else 60); continue
    if sec == "up":
        S.drum(t, "36:0 1 2 3" if i < 3 else "36:0 .5 1 1.5 2 2.5"); S.roll(t, 4 if i < 3 else 3, 40 + 14*i, 54 + 16*i, 39 if i < 2 else 38, step=.5 if i < 2 else .25)
        for j in range(8 if i < 3 else 6): S.add("bass", t + j*.5, .4, b, 92 + 5*i)
        S.pad("pad", t, c, (0,1), 56, 90, 4 if i < 3 else 3); continue
    S.drum(t, "36:0 1 2 3" + ("|39:1 3" if par else "|38:1 3") + ("|57:0*104" if i == 0 and sec != "in" else "") + ("|45:3.25|43:3.5|41:3.75" if big and i % 4 == 3 and not (sec == "C2" and i == 7) else ""), .86 if sec in ("in","out") else 1)
    S.hat(t, step=.25 if big or sec == "party" else .5, on=52, off=108)
    S.gallop("bass", t, b, "--0---0---0---0-" if par else ("--0-0-0---0-8-0-" if sec == "A" else "0-008-000-008-00"), 108 if not big else 116)
    S.pad("pad", t, c, (0,1), 56, 88)
    if sec != "in": S.arp("arp", t, c, 64, (0,1,2,3,2,1) if big else (0,2,1,2), .25, 92)
S.vol("pad","A",40); S.vol("pad","low",40); S.vol("pad","up",48); S.vol("pad","out",38)
S.drum(S.at["C"], "61:0*124"); S.drum(S.at_("up",2,2.6), "63:0*72"); S.tempo += [(S.at_("up",3,2), 104), (S.at_("up",3,2.5), 78), (S.at_("up",3,3), 60), (S.at["C"], 124)]
LOOP = S.at["A"]; S.lint(["lead","low","brass"]); S.write(H + "/mus_rival_envy.mid", BPM, LOOP)

"""THE CHAMPION - "Yourself". C minor, 148 bpm. Original, except bars Q1-Q8: the opening theme of Rachmaninoff's 2nd concerto (1901, public
domain), the tune of the father's fights. Everything stands on one 8-bar ground bass that starts alone in the low brass and timpani.
Shape: an unfinished sentence. The tune the rival has hummed since Route 103 (1 2 5 - 6 5 2) has never reached home. Here the whole band stops
and he tries again and again, each try a few notes longer and with more of the orchestra behind it, the timpani answering each time;
the fourth try finally lands on the home note, and that note is the peak. The end says the finished tune once, in C major."""
from rival_lib import *
BPM = 148; GR = "Cm Ab Fm G Cm Eb/Bb Db G"
S = Rival([("in","C5 C5 Db G"), ("G",GR), ("A",GR), ("A2",GR), ("Q","Cm Cm Ab G Cm Ab Fm G7"),
  ("D","Cm Cm Ab Ab Fm Fm G G"), ("D2","Eb Bb Cm Ab Fm Cm/Eb Db G"),
  ("gap","C5"), ("t1","C5 C5"), ("t2","Cm Ab Ab"), ("t3","Cm Ab G G"), ("t4","Cm Ab G G7 G7 G7"),
  ("H","Cm Ab Eb Bb Fm Cm/Eb Db G"), ("H2","Cm Ab Eb/G Bb Fm G Ab Bb"), ("cad","C F C C"), ("out","C5 C5 Db G")])
S.part("drums",0,124,0,2,prio=30); S.part("timp",47,127,-8,1,prio=26); S.part("bass",38,76,0,1,prio=6); S.part("low",57,96,14,1,prio=16)
S.part("lead",61,92,-10,1,prio=24); S.part("str",48,78,22,1,prio=8); S.part("choir",52,76,0,1,prio=4); S.part("keys",30,74,-24,1,prio=2)
S.part("sub",87,70); S.part("chip",127,56,8)
T = {k: S.at[k] for k in S.at}
# ---- the ground and the theme
GB = "C3 3|Eb3 1|Ab2 3|C3 1|F3 3|Eb3 1|D3 2|G2 2|C3 3|G3 1|Bb3 3|G3 1|Ab3 2|F3 1|Db3 1|D3 1|B2 1|G2 2"
TH = "C5 1.5|D5 .5|G5 2|Ab5 3|G5 1|F5 1.5|Eb5 .5|C5 1|F5 1|D5 4|C5 1.5|D5 .5|G5 2|Bb5 3|G5 1|Ab5 1.5|F5 .5|Db5 1|F5 1|D5 4"
S.put("low","G",118,GB); S.put("low","A",104,GB); S.put("low","A2",116,GB); S.vol("low","A",80); S.vol("low","A2",92)
S.prog("lead","A",60,88); S.put("lead","A",116,TH,-1); S.put("choir","A",112,TH,-1); S.vol("choir","A",70)
S.prog("lead","A2",61,96); S.put("lead","A2",120,TH); S.vol("choir","A2",84)
# ---- the father's theme, tolled
RA = "C4 3|D4 1|C4 3|D4 1|C4 3|Bb3 1|Ab3 1|Bb3 1|G3 2|C4 1|D4 1|Eb4 1|D4 1|Eb4 3|D4 1|C4 2|Bb3 2|Bb3 1|Ab3 1|G3 2"
S.put("low","Q",120,RA); S.vol("low","Q",92); S.put("str","Q",116,RA); S.prog("str","Q",42,92); S.vol("choir","Q",60)
S.prog("lead","Q",14,64); S.put("lead","Q",100,"R 4|C5 .5|D5 .5|G5 3|R 4|R 4|R 4|C5 .5|D5 .5|Ab5 3|R 4|R 4")      # his own tune, far off, as a bell
S.prog("keys","Q",1,104)
# ---- the duel with himself: every call is answered upside down
D1 = """C5 .5|D5 .5|G5 1|R 2|Eb5 .5|D5 .5|G5 1|R 2|C5 .5|D5 .5|Ab5 1|R 2|Ab5 .5|G5 .5|Eb5 1|R 2|F5 .5|G5 .5|Ab5 1|R 2|Ab5 .5|G5 .5|C5 1|R 2|B4 .5|C5 .5|D5 1|R 2|F5 .5|D5 .5|B4 .5|D5 .5|G5 2"""
D1b = """R 2|G3 .5|F3 .5|C3 1|R 2|G3 .5|Ab3 .5|Eb3 1|R 2|G3 .5|F3 .5|C3 1|R 2|C3 .5|D3 .5|Eb3 1|R 2|Ab3 .5|G3 .5|F3 1|R 2|C3 .5|D3 .5|F3 1|R 2|G3 .5|F3 .5|D3 1|B2 .5|D3 .5|F3 .5|D3 .5|G2 2"""
S.prog("lead","D",61,96); S.put("lead","D",120,D1); S.put("low","D",122,D1b); S.vol("low","D",104)
AD = "Eb5 .75|F5 .25|Bb5 3|C6 .75|Bb5 .25|F5 3"                                              # the first fight's tune, still in major
S.prog("str","D2",41,104); S.put("str","D2",122,AD + "|G5 2|Eb5 2|C5 2|Eb5 2|F5 .75|G5 .25|C6 3|Bb5 .75|C6 .25|G5 3|Ab5 1|F5 1|Db5 1|F5 1|G5 1|D5 1|B4 2")
S.put("low","D2",122,"Eb3 4|D3 2|F3 2|C3 .75|D3 .25|G3 3|Ab3 .75|G3 .25|Eb3 3|F3 4|Eb3 4|Db3 2|F3 2|D3 2|G2 2")
S.put("lead","D2",118,"R 4|R 4|C5 .75|D5 .25|G5 3|Ab5 .75|G5 .25|Eb5 3|R 4|R 4|Ab5 1.5|F5 .5|Db5 2|D5 1|F5 1|G5 1.5|R .5")
# ---- the tries
S.prog("keys","t1",1,118); S.put("keys","t1",104,"C5 1|D5 1|G5 1.7|R .3|R 4")
S.prog("lead","t2",60,116); S.put("lead","t2",108,"C4 1|D4 1|G4 2|Ab4 2|G4 1.8|R .2|R 4"); S.prog("str","t2",42,70); S.put("str","t2",92,"Eb3 4|C3 3.8|R .2|R 4")
S.prog("lead","t3",61,88); S.put("lead","t3",116,"C5 1|D5 1|G5 2|Ab5 2|G5 2|D5 3.8|R .2|R 4"); S.prog("str","t3",48,92); S.put("str","t3",112,"Eb4 4|Eb4 4|B3 3.8|R .2|R 4"); S.put("choir","t3",112,"G4 4|Ab4 4|G4 3.8|R .2|R 4"); S.vol("choir","t3",76)
S.put("low","t3",112,"C3 4|Ab2 4|G2 3.8|R .2|R 4"); S.vol("low","t3",92)
S.vol("lead","t4",100); S.put("lead","t4",122,"C5 1|D5 1|G5 2|Ab5 2|G5 2|D5 8|D5 4|D5 4"); S.put("low","t4",120,"C3 4|Ab2 4|G2 4|B2 4|D3 4|F3 2|G3 2"); S.vol("low","t4",100)
S.vol("str","t4",96); S.put("str","t4",118,"Eb5 4|C5 4|B4 4|D5 4|F5 4|Ab5 2|B5 2"); S.vol("choir","t4",84); S.put("choir","t4",116,"G4 4|Ab4 4|G4 4|F4 4|Ab4 4|B4 4")
S.swell("lead",S.at_("t4",2),S.at_("t4",5,3),70,112,1); S.swell("choir",S.at_("t4",2),S.at_("t4",5,3),64,104,1)
# ---- home
L1 = "C5 4|C5 1.5|D5 .5|Eb5 2|G5 3|F5 1|D5 1|F5 1|Bb5 2|Ab5 3|G5 1|G5 2|Eb5 2|F5 1.5|Eb5 .5|Db5 2|D5 3|B4 1"
L2 = "C5 1|D5 1|G5 2|Ab5 3|G5 1|Bb5 2|G5 2|F5 3|D5 1|C5 1|F5 1|Ab5 2|G5 3|D5 1|C5 4|D5 4"
S.vol("lead","H",108); S.put("lead","H",124,L1); S.put("lead","H2",124,L2)
S.vol("low","H",104); S.put("low","H",122,"C3 1|D3 1|G3 2|Ab3 2|G3 1|Eb3 1|Eb3 2|Bb2 2|Bb2 2|D3 2|F3 1|G3 1|Ab3 2|G3 2|Eb3 2|Db3 2|Ab3 2|G3 1|F3 1|D3 1|G2 1")
S.put("low","H2",122,"C3 3|Bb2 1|Ab2 2|C3 2|G2 2|Bb2 2|Bb2 2|D3 2|F3 3|Eb3 1|D3 2|G2 2|Ab2 2|Eb3 2|Bb2 2|F3 2")
S.vol("str","H",96); S.put("str","H",118,"G5 2|C6 2|C6 4|Bb5 4|Bb5 2|D6 2|C6 4|C6 2|G5 2|Ab5 4|B5 2|G5 2"); S.put("str","H2",120,"Eb6 4|C6 4|Eb6 2|Bb5 2|D6 4|C6 4|B5 4|Ab5 2|C6 2|Bb5 2|F6 2")
S.vol("choir","H",96)
S.put("lead","cad",124,"C5 1|D5 1|G5 2|A5 2|G5 1|D5 1|C5 7.8|R .2"); S.put("low","cad",120,"C3 4|F3 2|G2 2|C3 7.5|R .5"); S.put("str","cad",118,"E5 4|F5 2|B5 2|C6 7.5|R .5"); S.put("choir","cad",116,"G4 4|A4 2|B4 2|C5 7.5|R .5")
S.swell("lead",S.at_("cad",2,1),S.at_("cad",3,3),108,44,.5); S.swell("str",S.at_("cad",2,1),S.at_("cad",3,3),96,40,.5); S.swell("choir",S.at_("cad",2,1),S.at_("cad",3,3),96,48,.5)
S.tempo = [(S.at_("t4",4),142),(S.at_("t4",5),134),(S.at["H"],138),(S.at_("cad",2),144),(S.at["out"],148)]
# ---- timpani: his own long-short-short stride, on the chord's root and fifth
def timp(t, c, i, v=118, full=True):
    b = c.bass(36); f = b + 7 if b + 7 <= 52 else b - 5; f = f if f >= 36 else b
    pat = ((0,b,1),(.75,b,.8),(1.5,b,.95),(2.5,f,.9),(3,b,1)) if i % 2 == 0 else ((0,b,1),(.75,b,.8),(1.5,b,.95),(2,f,.9),(2.5,b,.95),(3,f,.8),(3.25,f,.85),(3.5,b,.95),(3.75,b,1))
    if not full: pat = ((0,b,1),(.75,b,.8),(1.5,b,.95))
    for o, p, k in pat: S.add("timp", t + o, .7 if o < 3 else .24, p, round(v * k))
def ans(t, n, v):
    """what the timpani says back: n beats, always ending on a wall"""
    for o, p in ((0,36),(.75,36),(1.5,36),(2,43),(2.5,36),(3,43),(3.25,43),(3.5,36),(3.75,36))[:n]: S.add("timp", t + o, .24 if o > 2.9 else .5, p, v)
def lowr(p): return 40 + (p - 4) % 12
STR = (0,1,2,1,3,2,1,2)
for t, sec, i, c in S.each(*S.at):
    b = c.bass(31); r = lowr(c.b); g = lambda sp, v=112: [S.add("keys", t + o, d, r, v) for o, d in sp]
    sub = lambda sp, v=112: S.gallop("sub", t, c.bass(36), sp, v)
    if sec in ("in","out"):
        if sec == "in" and i == 0: S.drum(t, "44:0*127|37:0*127"); S.add("low", t, 3.6, 48, 124); S.add("lead", t, 3.4, 72, 122); S.add("choir", t, 6, 67, 118); S.add("bass", t, 3.5, 36, 118); S.add("keys", t, 3, 48, 120)
        if sec == "in" and i == 0: S.add("timp", t, 1.5, 36, 127); [S.add("timp", t + 2.5 + j*.25, .24, 36, 70 + 9*j) for j in range(6)]
        else: timp(t, c, i, 120)
        if sec == "out": S.drum(t, "37:0*112 2.5*84"); S.add("bass", t, 3.8, b, 96)
        elif i: S.drum(t, "37:0*116"); S.add("bass", t, 3.8, b, 100)
    elif sec == "G":
        timp(t, c, i, 116); S.drum(t, "37:0*120 2.5*96" + ("|44:0*104" if i == 0 else "")); S.add("bass", t, 3.8, b, 104); sub("0-------0---0---", 104)
        if i >= 4: S.arp("str", t, c, 55, STR, .5, 104); S.add("choir", t, 4, c.tone(2, 58), 70 + 8*(i-4))
    elif sec == "A":
        timp(t, c, i, 114); S.drum(t, "37:0*122 1.5*96 2.5*104|49:3*84" + ("|57:0*96" if i in (0,4) else "")); S.arp("str", t, c, 55, STR, .25 if i > 3 else .5, 104); S.gallop("bass", t, b, "0--0--0-0-0-0-0-", 104); sub("0--0--0-0-0-0-0-", 104)
    elif sec == "A2":
        timp(t, c, i, 116); S.drum(t, "36:0 .75*100 1.5 2.5|38:1 3" + ("|57:0*112" if i % 4 == 0 else "")); S.hat(t, step=.25, on=58, off=96, tr="chip")
        S.arp("str", t, c, 60, STR, .25, 108); S.add("choir", t, 4, c.tone(2, 62), 104); g(((0,.6),(.75,.6),(1.5,.8),(2.5,1.3))); S.gallop("bass", t, b, "0-00--0-0-0-0-00", 112); sub("0-00--0-0-0-0-00", 108)
    elif sec == "Q":
        p = c.bass(29); up = c.bass(48)
        for j in range(8): S.add("keys", t + j*.5, .5, (p, p+12, c.tone(1,48), c.tone(2,48), c.tone(3,48), c.tone(2,48), c.tone(1,48), p+12)[j], 116 if j == 0 else 92 + (j == 4)*10)
        S.drum(t, "37:0*124 2*100|49:2*76" + ("|44:0*112" if i == 0 else "") + ("|57:0*92" if i == 4 else "")); S.add("timp", t, 1.8, c.bass(36), 120); S.add("timp", t+2, .7, c.bass(36), 100); S.add("timp", t+2.75, .24, c.bass(36), 96)
        if i % 4 == 3: [S.add("timp", t + 3 + j*.25, .24, c.bass(36), 92 + 8*j) for j in range(4)]
        S.add("bass", t, 3.9, b, 108); S.add("choir", t, 4, c.tone(1, 60), 96); sub("0-------0---0---", 104)
    elif sec in ("D","D2"):
        k = 0 if sec == "D" else 1
        S.drum(t, ("36:0 1 2 3|38:1 3|38:.5*60 1.5*60 2.5*60 3.5*70" if k == 0 else "36:0 .75*100 2 2.75*100|38:1 3") + ("|57:0*112" if i % 4 == 0 else "")); S.hat(t, step=.25, on=62, off=100, tr="chip")
        S.gallop("bass", t, b, "0-00080-0-00080-" if k == 0 else "0-000-008-000-00", 114); sub("0-0-0-0-0-0-0-0-", 106)
        for o, p, v in ((0,0,120),(.5,0,96),(1.5,7,104),(2,0,116),(2.5,0,96),(3.5,7,104)): S.add("timp", t+o, .45, min(52, c.bass(36)+p), v)
        g(((0,.4),(.5,.2),(.75,.2),(1,.4),(2,.4),(2.5,.2),(2.75,.2),(3,.8)) if k == 0 else ((0,1.8),(2,1.8)), 114)
        if k == 0: S.arp("str", t, c, 60, (0,2,1,3), .25, 104)
        S.add("choir", t, 4, c.tone(2 if i % 2 else 1, 60), 92)
    elif sec == "gap": S.drum(t, "44:0*127|37:0*127"); S.add("timp", t, 1.5, 36, 127); S.add("bass", t, 1.4, 36, 120); S.add("keys", t, 1.6, 48, 120); S.add("lead", t, 1.4, 67, 118); S.add("low", t, 1.4, 48, 122); S.add("str", t, 1.4, 63, 110)
    elif sec == "t1":
        if i == 1: ans(t, 5, 112); S.drum(t, "37:0*112")
    elif sec == "t2":
        if i < 2: S.add("bass", t, 3.8, b, 84)
        else: ans(t, 9, 116); S.drum(t, "37:0*120 1.5*96 2.5*104"); g(((0,.6),(.75,.6),(1.5,.8)), 112)
    elif sec == "t3":
        if i < 3: S.add("bass", t, 3.8, b, 100); S.add("sub", t, 3.8, c.bass(36), 100); S.drum(t, "37:0*116"); S.add("timp", t, 1.4, c.bass(36), 112)
        else:
            for o in (0,.75,1.5,2.5): S.add("low", t+o, .5, 43, 122); S.add("lead", t+o, .5, 67, 116)
            ans(t, 9, 124); S.drum(t, "36:0 .75 1.5 2.5|57:0*108|38:3 3.25 3.5 3.75"); g(((0,.6),(.75,.6),(1.5,.8),(2.5,1.4)), 118); S.gallop("bass", t, b, "0--0--0---0-----", 116)
    elif sec == "t4":
        S.add("bass", t, 3.9, b if i < 3 else 31, 112); S.add("sub", t, 3.9, c.bass(36) if i < 3 else 43, 108); g(((0,3.8),), 112)
        if i < 2: S.drum(t, "37:0*124|57:0*108" if i == 0 else "37:0*120 2*100"); timp(t, c, 0, 118)
        elif i < 5:                                     # no snare build: only the timpani, faster and faster on the fifth
            st = (1,.5,.25)[i-2]; n = round(4/st); [S.add("timp", t + j*st, st*.95, 43, 88 + 12*(i-2) + (j % round(1/st) == 0)*10) for j in range(n)]; S.drum(t, "37:0*124" + (" 2*110" if i > 2 else ""))
        else: [S.add("timp", t + j*.25, .24, 43, 118) for j in range(12)]; S.drum(t, "37:0*127 1*120 2*127")
    elif sec in ("H","H2"):
        S.drum(t, ("44:0*120|61:0*127|57:0*116|38:2*127|37:2.75*100 3.5*112" if (sec, i) == ("H",0) else "36:0*127 1.5*110 2.75*100|38:2*127" + ("|57:0*112" if i % 2 == 0 else "") + ("|37:3 3.5" if i % 4 == 3 else "")))
        S.hat(t, step=.5, on=70, off=92, tr="chip"); timp(t, c, i, 122); g(((0,1.9),(2,1.9)), 116); S.gallop("bass", t, b, "0-----0-0-----00", 118); sub("0-----0-0-----00", 112)
        S.add("choir", t, 4, c.tone(2 if i % 2 == 0 else 1, 62), 118)
    elif sec == "cad":
        if i < 2: S.drum(t, "36:0*127 2*116|38:2*120" + ("|57:0*116" if i == 0 else "")); timp(t, c, 0, 120); g(((0,1.9),(2,1.9)) if i == 0 else ((0,1.9),), 114); S.add("bass", t, 1.9, b, 116); S.add("bass", t+2, 1.9, b if i == 0 else 31, 116); S.add("sub", t, 1.9, c.bass(36), 110); S.add("sub", t+2, 1.9, c.bass(36) if i == 0 else 43, 110)
        elif i == 2: S.drum(t, "44:0*127|57:0*116|37:0*127"); g(((0,3.8),), 118); S.add("bass", t, 7.6, 36, 116); S.add("sub", t, 7.6, 36, 110); [S.add("timp", t + j*.25, .24, 36, 122 - 5*j) for j in range(12)]
        if i == 1: S.add("keys", t+2, 1.9, 43, 114)
# instrument and level changes for the shared parts
S.prog("str","A",48,72); S.prog("str","A2",48,80); S.prog("str","D",48,84); S.prog("keys","D",30,78); S.prog("keys","t2",30,84); S.prog("keys","H",30,84); S.prog("lead","out",61,92); S.vol("bass","H",84)
S.prog("str","out",48,76); S.vol("choir","out",60); S.vol("choir","G",54); S.vol("str","G",66); S.vol("bass","t2",64); S.vol("bass","t3",80); S.vol("bass","D",80)
LOOP = S.at["G"]
S.lint(["lead","low","str","choir"]); S.write(H + "/mus_rival_champion.mid", BPM, LOOP)

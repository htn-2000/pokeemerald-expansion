"""HESTON AS THE RIVAL ON TATE'S AND KIP'S ROUTES - "Big Brother". C minor leaning on E flat major, 172 bpm. The Champion's tune with the weight
taken off: same notes, dotted and dancing, over a four-to-the-floor kick, chugging guitar and a Vietnamese zither.
Shape: a fake-out. He and the challenger trade the tune like insults, closer and closer. The big moment is set up and he pulls the rug:
a tiny chip voice plays the tune, off by a note, and shrugs. Then the real drop lands, and the two voices that were
teasing each other play it together, in harmony. The tune still stops one step above home: the last note belongs to the Champion fight."""
from rival_lib import *
BPM = 172; GR = "Cm Ab Fm Bb Cm Eb Fm G"
S = Rival([("in","C5 C5 C5 G"), ("A",GR), ("A2",GR), ("riff","C5 C5 Eb5 F5 C5 C5 Ab5 Bb5"), ("B","Ab Bb Gm Cm Ab Bb C G"), ("B2","Ab Bb Gm Cm"),
  ("C","Fm Fm Cm Cm Ab Ab Bb Bb"), ("up","Ab Ab Bb Bb"), ("fake","G5 G5"),
  ("D","Ab Bb Cm Eb Fm Gm Ab Bb"), ("D2","Ab Bb Cm Eb Fm Eb/G Ab G"), ("out","Cm Cm Ab G")])
S.part("drums",0,122,0,2,prio=30); S.part("hats",127,58,10); S.part("bass",38,70,0,1,prio=10); S.part("sub",87,30); S.part("lead",39,94,-8,1,vib=2,prio=24)
S.part("brass",61,84,16,1,prio=20); S.part("zither",107,110,-22,1,prio=14); S.part("gtr",30,72,26,1,prio=6); S.part("str",48,70,-28,1,prio=4); S.part("chip",80,40,20,1,vib=2)
T1 = """C5 .75|D5 .75|G5 1.5|F5 .5|G5 .5|Ab5 1.5|G5 .5|Eb5 .5|G5 1.5|F5 .75|Eb5 .75|C5 .5|F5 .75|G5 .75|F5 .5|D5 2.5|Bb4 .5|C5 .5|D5 .5
C5 .75|D5 .75|G5 1.5|F5 .5|G5 .5|Bb5 1.5|Ab5 .5|G5 .5|Eb5 1.5|Ab5 .75|G5 .75|F5 .5|C5 .75|F5 .75|Ab5 .5|G5 1|F5 1|D5 2"""
S.put("lead","A",114,T1); S.put("brass","A2",120,T1); S.put("lead","A2",104,T1); S.put("chip","A2",112,T1)
# the zither's little strut
Z = "C5 .5|G5 .25|C5 .25|Eb5 .5|D5 .25|C5 .25|G4 .5|C5 .25|D5 .25|Eb5 .5|D5 .5"; Z2 = "C5 .5|G5 .25|C5 .25|Eb5 .5|F5 .25|G5 .25|Bb5 .5|G5 .25|F5 .25|D5 1"
S.put("zither","in",118,Z+"|"+Z2+"|"+Z+"|R 1|D5 .5|G5 .5|D5 .5|B4 .5|G4 1"); S.put("zither","out",112,Z+"|"+Z2+"|"+Z.replace("G4 .5","Ab4 .5")+"|G4 .5|B4 .5|D5 .5|G5 .5|D5 1|R 1")
S.put("zither","riff",120,Z+"|"+Z2+"|"+"Eb5 .5|Bb5 .25|Eb5 .25|G5 .5|F5 .25|Eb5 .25|Bb4 .5|Eb5 .25|F5 .25|G5 .5|F5 .5"+"|"+"F5 .5|C6 .25|F5 .25|Ab5 .5|G5 .25|F5 .25|C5 .5|F5 .25|G5 .25|Ab5 1|"+Z+"|"+Z2+"|Ab5 .5|Eb5 .25|C5 .25|Ab4 .5|C5 .5|Eb5 .5|Ab5 .5|G5 1|F5 .5|D5 .25|Bb4 .25|F5 .5|G5 .5|Bb5 1|R 1")
S.put("zither","A",96,"R 4|R 2|C6 .25|G5 .25|Eb5 .5|C5 1|R 4|R 2|F5 .25|D5 .25|Bb4 .5|D5 1|R 4|R 2|Bb5 .25|G5 .25|Eb5 .5|Bb4 1|R 4|R 2|B4 .25|D5 .25|G5 .5|D5 1")
# banter: Heston in brass, the challenger on the zither and chip, then half as long
S.prog("brass","B",61,82)
S.put("brass","B",122,"C5 .75|D5 .75|Eb5 .5|G5 2|R 4|D5 .75|F5 .75|G5 .5|Bb5 2|R 4|Eb5 .75|F5 .75|G5 .5|Ab5 2|R 4|G5 .75|F5 .75|E5 .5|G5 2|R 4")
CH = "R 4|G5 .25|F5 .25|G5 .5|F5 .5|D5 .5|Bb4 .5|D5 .5|F5 1|R 4|G5 .25|F5 .25|G5 .5|Eb5 .5|C5 .5|G5 .5|Eb5 .5|C5 1|R 4|Bb5 .25|Ab5 .25|Bb5 .5|F5 .5|D5 .5|Bb5 .5|F5 .5|D5 1|R 4|B4 .5|D5 .5|F5 .5|D5 .5|G5 1|R 1"
S.put("zither","B",122,CH); S.put("chip","B",104,CH)
S.put("brass","B2",122,"C5 .5|Eb5 .5|Ab5 1|R 2|D5 .5|F5 .5|Bb5 1|R 2|D5 .5|G5 .5|R 1|Bb5 .5|G5 .5|R 1|Eb5 .5|R .5|C5 .5|R .5|G5 .5|R 1.5")
C2 = "R 2|C6 .25|Bb5 .25|C6 .5|Ab5 1|R 2|D6 .25|C6 .25|D6 .5|Bb5 1|R 1|Bb5 .25|A5 .25|Bb5 .5|R 1|D6 .25|C6 .25|D6 .5|R .5|Eb5 .5|R .5|G5 .5|R .5|C6 .5|G5 .5|C6 .5".replace("A5 .25|Bb5 .5|R 1|D6","Ab5 .25|Bb5 .5|R 1|D6")
S.put("zither","B2",122,C2); S.put("chip","B2",104,C2)
# a cocky stroll: half-time claps, the zither shows off
S.put("zither","C",120,"""C5 .75|F5 .25|G5 .5|Ab5 1.5|G5 .5|F5 .5|C6 1|Ab5 .5|G5 .5|F5 1|R 1|C5 .75|Eb5 .25|F5 .5|G5 1.5|F5 .5|Eb5 .5|Bb5 1|G5 .5|F5 .5|Eb5 1|R 1
C5 .75|Eb5 .25|F5 .5|G5 1.5|Ab5 .5|C6 .5|Eb6 1|C6 .5|Bb5 .5|Ab5 1|G5 .5|F5 .5|D5 .75|F5 .25|G5 .5|Bb5 1.5|C6 .5|D6 .5|F6 1|D6 .5|C6 .5|Bb5 1|R 1""")
S.put("brass","C",96,"R 4|R 3|C5 .5|D5 .5|Eb5 2|R 2|R 3|C5 .5|D5 .5|Eb5 2|R 2|R 4|D5 2|R 2|F5 1|R 3"); S.vol("brass","C",60)
# the set-up
S.vol("brass","up",62); S.vol("str","up",54); S.vol("str","D",70); S.put("lead","up",112,"C5 .5|D5 .5|Eb5 1|C5 .5|D5 .5|Eb5 1|C5 .5|D5 .5|G5 1|C5 .5|D5 .5|G5 1|D5 .5|F5 .5|Bb5 1|D5 .5|F5 .5|Bb5 1|F5 .5|Bb5 .5|D6 1|F5 .5|Bb5 .5|D6 1")
S.put("brass","up",110,"Eb5 4|C5 4|D5 4|F5 4"); S.put("str","up",112,"Ab4 4|C5 4|D5 4|F5 4"); S.swell("lead",S.at["up"],S.at_("up",3,3),56,86,1); S.vol("lead","fake",94)
S.put("chip","fake",120,"R 1|C6 .25|R .25|D6 .25|R .25|G6 .5|R .5|F#6 .25|R .25|F6 .25|R .25|R 1|D6 .25|R .25|C6 .25|R .25|R 1.5|R .5"); S.vol("chip","fake",64); S.vol("chip","D",44)
S.vol("zither","B",127); S.vol("chip","B",66); S.vol("zither","C",104)
# the real one, both voices together
D1 = "C5 .75|D5 .75|G5 1.5|F5 .5|Eb5 .5|Ab5 .75|G5 .75|F5 1.5|D5 1|Eb5 .75|F5 .75|G5 1|C6 1.5|Bb5 2|G5 1|Eb5 1|Ab5 .75|G5 .75|F5 .5|C6 2|Bb5 .75|C6 .75|D6 .5|Bb5 2|C6 1.5|Bb5 .5|Ab5 1|Eb5 1|F5 1|G5 1|D5 2"
D2 = "C5 .75|D5 .75|G5 1.5|F5 .5|Eb5 .5|Ab5 .75|G5 .75|F5 1.5|D5 1|Eb5 .75|F5 .75|G5 1|C6 1.5|Bb5 1.5|C6 .5|Eb6 2|Ab5 .75|G5 .75|F5 .5|C6 1|D6 1|Eb6 1.5|D6 .5|Bb5 1|G5 1|C6 1|Bb5 1|Ab5 1|G5 1|F5 1|G5 1|D5 2"
for s, t in (("D",D1),("D2",D2)): S.put("lead",s,124,t); S.put("chip",s,116,t); S.harm("lead","brass",s,118)
S.vol("brass","D",94); S.vol("lead","D",102); S.vol("zither","D",92); S.vol("chip","out",30)
def lowr(p): return 40 + (p - 4) % 12
for t, sec, i, c in S.each(*S.at):
    b = c.bass(31); r = lowr(c.b); g = lambda sp, v=112: [S.add("gtr", t + o, d, r, v) for o, d in sp]
    house = lambda sn="38:1 3", ex="": S.drum(t, "36:0 1 2 3|" + sn + ex + ("|57:0*108" if i % 8 == 0 else "") + ("|45:3.25|43:3.5|41:3.75" if i % 8 == 7 else ""))
    roll = lambda v=112: (S.gallop("bass", t, b, "--00-000-080-008".replace("--","0-",1), v), S.gallop("sub", t, c.bass(36), "0---0---0---0---", 100))
    if sec == "in":
        if i < 2: S.drum(t, "39:1 3" if i else "36:0|57:0*96|39:3")
        elif i == 2: S.drum(t, "36:0 1 2 3|39:1 3"); S.hat(t); g(((0,.4),(.75,.4),(1.5,.4)))
        else: S.drum(t, "36:0|38:0|45:3|43:3.25|41:3.5|41:3.75"); g(((0,.6),))
    elif sec == "A": house("39:1 3"); S.hat(t); roll(); S.arp("str", t, c, 60, (0,2,1,3), .5, 92); g(((0,.4),(.75,.4),(1.5,.4)), 104) if i % 2 == 0 else None
    elif sec == "A2":
        house("38:1 3", "|36:2.75*90"); S.hat(t, step=.25, on=56, off=104); roll(116); g(((0,.6),(.75,.6),(1.5,.4),(2,.2),(2.5,.4),(3,.9)), 112); S.arp("str", t, c, 60, (0,1,2,3,2,1), .25, 100)
    elif sec == "riff":
        S.drum(t, "36:0 .75 1.5 2.5|38:1 3" + ("|57:0*112" if i % 4 == 0 else "") + ("|60:3.5" if i % 2 else "")); S.hat(t, step=.25, on=60, off=100); g(((0,.4),(.5,.2),(.75,.4),(1.5,.4),(2,.2),(2.25,.2),(2.5,.4),(3,.9)), 120); S.gallop("bass", t, b, "0-00--0-000-0-8-", 118); S.add("sub", t, 1.9, c.bass(36), 100); S.add("sub", t+2, 1.9, c.bass(36), 100)
        S.add("brass", t, .5, c.tone(1, 60), 112); S.add("brass", t + 1.5, .7, c.tone(1, 60), 112)
    elif sec in ("B","B2"):
        him = i % 2 == 0
        if sec == "B": house("38:1 3" if him else "39:1 3 3.5*88"); S.hat(t, step=.5 if not him else .25, on=60); roll(112); g(((0,1.4),(1.5,.4),(2,1.6)) if him else ((0,.2),(2,.2)), 108)
        else: S.drum(t, "36:0 1 2 3|38:1|39:3" + ("|57:0*100" if i == 0 else "") + ("|38:2 2.5|45:3 3.25|43:3.5 3.75" if i == 3 else "")); S.hat(t, step=.25, on=60); roll(114); g(((0,.4),(.5,.4),(1,.6)), 112)
        S.add("str", t, 3.8, c.tone(2, 58), 84)
    elif sec == "C":
        S.drum(t, "36:0 2.5*104|39:2" + ("|62:.75*90 1.5*80 3.25*90" if i % 2 else "|62:.75*90 3.5*84") + ("|57:0*84" if i == 0 else "")); S.hat(t, step=.5, on=44, off=80); S.gallop("bass", t, b, "0----0--8-0---8-", 108); S.add("sub", t, 1.8, c.bass(36), 90); S.add("str", t, 3.9, c.tone(2, 58), 78)
        if i >= 4: S.drum(t, "36:1*90 2*90 3*90")
    elif sec == "up": S.drum(t, "36:0 1 2 3|39:1 3" + ("|57:0*104" if i == 0 else "") + ("|63:0*104" if i == 2 else "")); S.hat(t, step=.5 if i < 2 else .25, on=60, off=104); S.gallop("bass", t, b, "0-0-0-0-0-0-0-0-" if i < 2 else "0000000000000000", 108); g(((0,3.8),), 96 + 6*i)
    elif sec == "fake":
        if i == 0: S.drum(t, "36:0*112")
        else: S.drum(t, "39:1.5*110|36:3 3.5|38:3 3.25 3.5 3.75"); [S.add("brass", t + o, .4, p, 124) for o, p in ((3,67),(3.5,71))]; g(((3,.4),(3.5,.4)), 120)
    elif sec in ("D","D2"):
        S.drum(t, "36:0 1 2 2.75*96 3|38:1 3" + ("|57:0*114" if i % 4 == 0 else "") + ("|45:3.25|43:3.5|41:3.75" if i % 8 == 7 else "")); S.hat(t, step=.25, on=62, off=112); roll(118); g(((0,.6),(.75,.6),(1.5,1.3),(3,.9)), 116)
        S.arp("zither", t, c, 67, (0,2,1,3,2,1), .25, 104); S.add("str", t, 3.9, c.tone(3 if i % 2 else 2, 62), 100)
    elif sec == "out": S.drum(t, "36:0 1 2 3|39:1 3" if i < 3 else "36:0 1|39:1|45:2|43:2.5|41:3|38:3 3.5"); S.hat(t); S.gallop("bass", t, b, "0---0---0-0-0---", 104); S.add("sub", t, 3.8, c.bass(36), 92)
S.drum(S.at["D"], "60:0")
LOOP = S.at["A"]; S.lint(["lead","brass","zither","str"]); S.write(H + "/mus_rival_spar.mid", BPM, LOOP)

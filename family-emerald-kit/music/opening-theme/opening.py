"""THE OPENING - "Coming Home". C minor, 1:3x, plays once and does not loop. Original, except four short quotations of public-domain tunes
that already belong to the family in this game: Rachmaninoff Concerto 2 (Quoc), Handel's Passacaglia (Shana), Dvorak's New World (Tate)
and Holst's Mars (Kip).
The trick: his tune (1 2 5 - 6 5 2, the one hummed since Route 103) is set over the same eight chords as his parents' tunes, so
in the last chorus all three play at once. Theirs reach home. His stops one step above it.
Shape: introductions that get shorter. He gets six bars alone, each parent four, each brother two, then one beat of nothing and the title.
Cut to the picture: the bike ride starts at "family", the legendaries at "brothers", the logo at "title"."""
import os, sys; H2 = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H2 + '/../rival-themes', H2 + '/../songs/boss_parents']
from rival_lib import *
import parents_lib as PL
BPM = 84; RIDE = 109.1; RUN = 150.4; GO = 156
CIRC = "Cm Fm Bb Eb Ab Ddim G Cm"
S = Rival([("drive","Cm Ab Bb Cm Fm Gsus"), ("family","Cm Bb Ab G Cm Bb Ab G"), ("brothers","Cm Fm C5 C5 Ab Bb Cm Fm G G"),
  ("title",CIRC.replace("G Cm","G G")), ("sky","Ab Bb Gm Cm Ab Bb G G"), ("all",CIRC), ("ask","Cm Ab G5 G5 G5")])
S.part("drums",0,122,0,2,prio=30); S.part("lead",61,96,-8,1,vib=2,prio=26); S.part("vln",40,96,20,1,vib=2,prio=20); S.part("cel",42,100,-18,1,vib=2,prio=18)
S.part("pno",1,118,-4,2,prio=22); S.part("zith",107,127,24,1,prio=16); S.part("bass",38,78,0,1,prio=10); S.part("gtr",30,74,28,1,prio=6)
S.part("sub",87,44); S.part("hats",127,52,10)
half = {'family'}                       # two chords a bar, as in the parents' tunes
HC = PL.MIN
def tune(tr, t, ns, v, o=0, gate=.97):
    for x, d, p in ns: S.add(tr, t + x, d * gate, p + 12 * o, v(x) if callable(v) else v)
# ---- 1. the drive home: piano asks, the zither answers from further away
S.put("pno","drive",112,"C5 1|D5 1|G5 2|Ab5 2|G5 1|Eb5 1|D5 4|C5 1|D5 1|G5 1.5|Bb5 .5|C6 2|Ab5 1|G5 1|D5 4")
S.put("zith","drive",120,"R 4|R 4|R 1|F5 .5|G5 .5|Bb5 .5|G5 .5|F5 1|R 4|R 4|R 1|G5 .5|C6 .5|D6 .5|C6 .5|G5 1")
# ---- 2. the family: his father's tune on the cello, then his mother's over it (they fit)
t = S.at["family"]; Qn = [(x/2, d/2, p) for x, d, p in PL.QUOC]
tune("cel", t, Qn, 116); tune("vln", t + 16, PL.SHANA, 112); tune("cel", t + 16, Qn, 98)
S.put("pno","family",100,"R 4|R 2|C5 .5|D5 .5|G5 1|R 4|R 4|R 4|R 4|R 4|R 4") 
# ---- 3. the brothers burst in: Tate two bars, Kip two bars, then everybody's last two notes
S.prog("lead","brothers",61,80); S.prog("cel","brothers",57,94); S.prog("vln","brothers",41,86); S.vol("vln","brothers",96,4); S.vol("drums","brothers",106)
KIP = "C4 .33|C4 .33|C4 .34|C4 1|G4 2|Gb4 3|C4 .5|C4 .5"; TATE = "C5 1|C5 1|D5 1|Eb5 1|D5 1|D5 .5|C5 .5|C5 2"
S.put("lead","brothers",120,TATE+"|R 8|Eb5 1|Eb5 1|F5 1|G5 1|F5 1|F5 .5|D5 .5|D5 2|R 8|D5 .5|G5 .5|D5 .5|G5 .5|D5 .5|G5 .5|D5 .5|G5 .5|B4 .5|D5 .5|F5 .5|Ab5 .5|G5 1|R 1")
S.put("cel","brothers",120,"R 8|"+KIP+"|Ab3 .33|Ab3 .33|Ab3 .34|Ab3 1|Eb4 2|Bb3 .33|Bb3 .33|Bb3 .34|Bb3 1|F4 2|C4 1|D4 .33|C4 .67|D4 1|C4 1|C4 1|C4 1|F4 1|Eb4 1|G3 2|B3 2|D4 1|F4 1|G3 1|R 1".replace("D4 .33|C4 .67","D4 1").replace("C4 1|D4 1|D4 1|C4 1","C4 1|D4 1|C4 1|D4 1"))
S.put("vln","brothers",112,"R 8|"+KIP.replace("4 ","5 ")+"|C6 1|C6 1|Bb5 1|Bb5 1|Bb5 1|Bb5 .5|F5 .5|D6 2|Eb5 .5|F5 .5|G5 .5|Ab5 .5|G5 2|G5 .75|Ab5 .25|F5 .75|G5 .25|Ab5 .75|G5 .25|F5 1|G5 1|Ab5 1|B5 1|D6 1|F6 1|D6 1|B5 1|R 1")
# ---- 4. the title: his tune at full speed
TH = "C5 .75|D5 .75|G5 2.5|Ab5 2.5|G5 1.5|D5 3|Eb5 .5|F5 .5|G5 1.5|F5 .5|Eb5 1|Bb5 1|C6 2.5|Bb5 .5|Ab5 .5|G5 .5|F5 1.5|G5 .5|Ab5 2|"
END1 = "G5 1.5|F5 .5|D5 1|B4 1|D5 4"; END2 = "G5 1.5|F5 .5|D5 1|B4 1|D5 4"
S.vol("drums","title",124); S.prog("lead","title",61,104); S.put("lead","title",124,TH+END1); S.prog("pno","title",39,96,vib=2); S.put("pno","title",122,TH+END1)
S.prog("vln","title",41,96); S.prog("cel","title",57,92); S.prog("zith","title",52,80)
S.put("cel","title",116,"C4 2|G3 2|F3 2|C4 2|Bb3 2|F3 2|Eb3 2|G3 2|Ab3 2|Eb4 2|D4 2|F4 2|G3 2|B3 2|G3 1|A3 1|B3 1|D4 1".replace("A3","Ab3"))
# ---- 5. above it all: a second tune, wider, half-time drums
SK = "Eb5 1|C5 .5|Eb5 .5|Ab5 2|F5 1|D5 .5|F5 .5|Bb5 2|Bb5 1.5|A5 .5|G5 1|D5 1|Eb5 1.5|F5 .5|G5 2|C6 1.5|Bb5 .5|Ab5 1|Eb5 1|D6 1.5|C6 .5|Bb5 1|F5 1|".replace("A5 .5|G5","Ab5 .5|G5")
S.prog("vln","sky",41,104); S.put("vln","sky",120,SK+"C5 .5|D5 .5|G5 1|C5 .5|D5 .5|Ab5 1|C5 .5|D5 .5|B5 1|D5 .5|G5 .5|D6 1"); S.put("pno","sky",112,SK+"C5 .5|D5 .5|G5 1|C5 .5|D5 .5|Ab5 1|C5 .5|D5 .5|B5 1|D5 .5|G5 .5|D6 1")
S.prog("lead","sky",60,84); S.put("lead","sky",104,"R 2|C5 .5|D5 .5|Eb5 1|R 2|D5 .5|Eb5 .5|F5 1|R 2|D5 .5|Eb5 .5|D5 1|R 2|G4 .5|C5 .5|Eb5 1|R 2|C5 .5|D5 .5|Eb5 1|R 2|D5 .5|F5 .5|Bb4 1|D5 4|F5 4")
S.put("cel","sky",108,"Ab3 4|Bb3 4|G3 4|C4 4|Ab3 4|Bb3 4|G3 4|G3 2|B3 2")
# ---- 6. everyone: his tune, his father's under it, his mother's over it
S.prog("lead","all",61,112); S.put("lead","all",126,TH+END2); S.put("pno","all",124,TH+END2); S.vol("pno","all",108)
sh = [(x*2, d*2, p) for x, d, p in PL.SHANA]; sh = [(x, d, {2:75, 6:77, 28:79}.get(x, p)) for x, d, p in sh]   # three notes step aside for his tune
S.vol("vln","all",108); tune("vln", S.at["all"], sh, 116); S.vol("cel","all",112); tune("cel", S.at["all"], [(x, 3 if x == 8 else d, 65 if x == 22 else p) for x, d, p in PL.QUOC if x != 10], 124)
# ---- 7. the question
S.prog("pno","ask",1,112,vib=0); S.put("pno","ask",96,"C5 1|D5 1|G5 2|Ab5 2|G5 1|Eb5 1|D5 7.5|R .5|R 4")
S.prog("zith","family",107,96); S.prog("zith","ask",107,84); S.put("zith","ask",72,"R 4|R 4|R 4|R 4|R 4")
S.tempo = [(S.at["family"],RIDE),(S.at["brothers"],RUN),(S.at["title"],GO),(S.at["ask"],84),(S.at_("ask",1,2),76),(S.at_("ask",2),66)]
def lowr(p): return 40 + (p - 4) % 12
for t, sec, i, c in S.each(*S.at):
    b = c.bass(31); g = lambda sp, v=112: [S.add("gtr", t + o, d, lowr(c.b), v) for o, d in sp]
    if sec in ("drive","ask"):
        if sec == "ask" and i >= 2:
            if i == 2: S.add("pno", t + .01, 7, 43, 70)
            continue
        for j, k in enumerate((0,2,3,4) if i % 2 == 0 else (0,2,4,3)): S.add("pno", t + j + .01, 1, c.bass(41) if j == 0 else c.tone(k, 48), 74 if j == 0 else 54)
        if sec == "drive":
            S.add("sub", t, 3.9, c.bass(36), 60 + 6*i)
            if i >= 2: S.add("cel", t, 3.9, c.tone(1, 48), 52 + 7*i)
            if i == 5: S.drum(t, "63:0*70")
    elif sec == "family":
        two = [Chord(n) for n in HC[(i % 4)*2:(i % 4)*2+2]]; late = i >= 4
        for h, c2 in enumerate(two):
            x = t + 2*h; lo = c2.bass(33); S.add("bass", x, 1.4 if not late else .7, lo, 92 + 10*late); late and [S.add("bass", x + o, .45, lo, 88) for o in (1,1.5)]
            S.add("sub", x, 1.8, c2.bass(36), 88)
            for j in range(4 if not late else 8): st = .5 if not late else .25; S.add("zith" if late else "pno", x + j*st, st, c2.tone((0,2,1,3,2,4,3,1)[j], 60), 84 if j == 0 else 64)
            if late: S.add("pno", x, 1.8, c2.tone(1, 55), 84); S.add("pno", x, 1.8, c2.tone(2, 55), 78)
        S.drum(t, "36:0*88 2*76" if not late else "36:0*104 1.5*84 2*100|38:1*70 3*80" + ("|38:3.5*76 3.75*92" if i == 7 else "")); S.hat(t, on=44 + 14*late, off=70 + 16*late)
        if i in (0, 4): S.drum(t, "57:0*%d" % (66 + 18*(i > 0)))
    elif sec == "brothers":
        if i < 2:                         # Tate: fast and light, no guitar
            S.drum(t, "36:0 .75 2 2.75|38:1 3" + ("|57:0*112" if i == 0 else "")); S.hat(t, step=.25, on=56, off=96); S.gallop("bass", t, b, "0-00-000-0-00-80", 108); S.gallop("sub", t, c.bass(36), "0---0---0---0---", 96); S.arp("pno", t, c, 60, (0,1,2,3), .5, 92)
        elif i < 6:                       # Kip: everyone hammers his one note; then the same hammer under his brother's tune
            hit = ((0,.3),(1/3,.3),(2/3,.3),(1,.9),(2,.9)) if i != 3 else ((0,.9),(1,.9),(2,.9),(3,.4),(3.5,.4))
            for o, d in hit: S.add("bass", t+o, d, b, 116); S.add("gtr", t+o, d, lowr(c.b), 110); S.add("sub", t+o, d, c.bass(36), 104); S.drum(t+o, "36:0*114"); S.add("pno", t+o, d, c.tone(0, 60), 100)
            S.drum(t, "38:1 3" + ("|57:0*108" if i in (2,4) else "") + ("|49:1*96 2*96" if i < 4 else "")); i > 3 and S.hat(t, step=.25, on=56, off=96)
        elif i < 8: S.drum(t, "36:0 1 2 3|38:1 3" + ("|57:0*100" if i == 6 else "|38:3.5*96")); S.hat(t, step=.25, on=56, off=96); S.gallop("bass", t, b, "0-0-0-0-0-0-0-0-", 112); S.gallop("sub", t, c.bass(36), "0-0-0-0-0-0-0-0-", 100); S.arp("pno", t, c, 60, (0,1,2,3), .5, 88)
        elif i == 8: S.drum(t, "36:0 1 2 3|38:0 1 2 3|63:0*110"); S.add("bass", t, 3.9, 31, 112); S.add("sub", t, 3.9, 43, 104); g(((0,3.9),), 104); S.arp("pno", t, c, 60, (0,1,2,3), .25, 92)
        else:
            S.drum(t, "36:0 .5 1 1.5 2|38:0 .5 1 1.5 2|57:2*112"); hs = ((0,.45),(.5,.45),(1,.45),(1.5,.45),(2,.9)); g(hs, 116); S.add("sub", t, 2.9, 43, 108)
            for o, d in hs: S.add("bass", t+o, d, b, 118)
    elif sec in ("title","all"):
        al = sec == "all"
        S.drum(t, ("36:0 .75*104 2 2.5*104|38:1 3" if not al else "36:0 1 2 3|38:1 3|36:.75*96 2.5*100 2.75*90") + ("|57:0*120" if i % (4 if not al else 2) == 0 else "") + ("|44:0*110|61:0*127" if i == 0 else "") + ("|45:3|43:3.25|43:3.5|41:3.75" if i == 7 and not al else ""))
        S.hat(t, step=.25, on=62, off=108); S.gallop("bass", t, b, "0-00-000-0-00-88", 118); S.gallop("sub", t, c.bass(36), "0--0--0-0-0--0--", 108); g(((0,.6),(.75,.6),(1.5,1),(2.75,.9)), 118)
        S.add("zith", t, 3.95, c.tone(2 if i % 2 == 0 else 1, 62), 108)
        if not al: S.arp("vln", t, c, 67, (0,1,2,3,2,1,2,1), .25, 108)
    elif sec == "sky":
        push = i >= 6
        S.drum(t, "36:0 2.5*108|38:2" + ("|57:0*108|61:0*104" if i in (0,4) else "") if not push else ("36:0 1 2 3|38:1 3|57:0*100" if i == 6 else "36:0 .5 1 1.5 2 2.5 3 3.5|38:2 2.5 3 3.25 3.5 3.75|63:0*110"))
        S.hat(t, step=.25 if push else .5, on=58, off=96); S.gallop("bass", t, b, "0-----0-0---0-8-" if not push else "0-0-0-0-0-0-0-0-", 112); S.add("sub", t, 3.8, c.bass(36), 104); g(((0,3.8),), 104); S.add("zith", t, 3.95, c.tone(2, 62), 100)
LOOP = S.at_("ask",4)                    # for the preview only: it "loops" a silent bar
S.cut(S.at_("brothers",9,3), S.at["title"])
if __name__ == '__main__' or 1:
    S.lint(["lead","vln","cel","pno"]); S.write(H2 + '/mus_opening_theme.mid', BPM, LOOP)
    print({k: round(S.secs(BPM, v), 2) for k, v in S.at.items()}, round(S.secs(BPM, S.end), 1))

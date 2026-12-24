"""Tomas (Team Magma's admin, Quoc's old business partner): Rachmaninoff, Piano Concerto No. 3 Op. 30, finale (1909, public domain in the US).
Theme from ../rach3 (Wikipedia score excerpt); everything around it is Claude's. Character: dogged, reliable, laughs "Hehehe".
Shape: starts at full power, no introduction. Then only the engine room: pulse, a low piano muttering the theme, his three-note laugh. What
builds is the BASS, which climbs one semitone every bar for eight bars and drags the theme's first two bars up with it. The peak is the
theme on guitar and strings with the drums at double time; it stops like a machine switched off, leaving the pulse running."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/.."]
from boss_lib import *
s0 = open(H + "/../rach3/compose.py").read(); g = {}
exec(s0[s0.index("THEME = ["):s0.index("def phrase")], g); ROWS = g["THEME"] + g["CONT"]; TURN = g.get("TURN") or s0.split('TURN = "')[1].split('"')[0]
CH = ["Dm","A7","Dm","Dm","Dm","Bdim","Gm","A7","A7","A7"]           # one per half bar, five bars
S = Song(4, dict(drums=(0,120,0,2), violins=(41,108,12,1), glead=(29,58,-4,1), horn=(60,96,-18,1), bass=(38,92,0,1), piano=(1,112,10,3), guitar=(30,90,4,1), celli=(42,96,-14,1), pbass=(1,112,-8,1), hats=(127,84,14,1)))   # most important first: when notes run out, the engine drops the later parts
def theme(t, rows, chs, sh=0, k=1.0, full=False):
    for i, (n1, c1, n2, c2) in enumerate(rows):
        x = t + 2*i; c = C(chs[i])
        for n, o, d, cc in ((n1, 0, 1.5, c1), (n2, 1.5, .5, c2)):
            p = m(n) + sh; S.add("violins", x+o, d*.94, p + (12 if full and p < 77 else 0), 118*k); S.add("piano", x+o, d*.8, p, 116*k)
            for q in cc.split()[1:]: S.add("piano", x+o, d*.8, m(q) + sh, 92*k)
            if full: S.add("glead", x+o, d*.94, p, 116*k); S.add("celli", x+o, d*.94, p - 12, 106*k)
            else: S.add("horn", x+o, d*.94, p - 12, 100*k)
        r = c.bass(28) + 0; r = r + sh if r + sh < 41 else r + sh - 12
        for o, d, q in ((0,.45,0),(.5,.45,0),(1,.2,0),(1.25,.2,0),(1.5,.45,12)) if full else ((0,.45,0),(.5,.45,12),(1,.45,0),(1.5,.45,7)): S.add("bass", x+o, d, r+q, (116 if o == 0 else 98)*k)
        full or S.add("pbass", x, .9, r + 12, 104*k); S.add("guitar", x, 1.4, r + 12, 100*k); S.add("guitar", x+1.5, .45, r + 12, 92*k)
def beat(t, n, k=1.0, dbl=False, hatv=96):
    for i in range(n):
        S.hits(t+4*i, ("k 0 .5 1 1.5 2 2.5 3 3.5|s .5 1.5 2.5 3.5" if dbl else "k 0 1.5 2|s 1 3") + ("|t 3.25|T 3.75" if i % 4 == 3 else ""), k)
        S.hats(t+4*i, .5, 8, hatv, hatv*.55) if not dbl else S.hats(t+4*i, .25, 16, 100, 50, 2)
def pulse(t, n, k, lo=38, tr="celli"):
    for j in range(n*8): S.add(tr, t+j*.5, .4, lo + (7 if j % 2 else 0), (92 if j % 8 == 0 else 74)*k)
HEH = lambda t, p, v: [S.add("horn", t + o, .22, p - i, v) for i, o in enumerate((0, .5, 1))]
t = S.sec("full power", 12)
theme(t, ROWS, CH, 0, .88); theme(t+20, ROWS, CH, 0, .9); theme(t+40, ROWS[:4], ["Dm","A7","Dm","Dm"], 5, .93); beat(t, 12, .92)
for x in (0, 20, 40): S.hits(t+x, "c 0|x 0")
t = S.sec("chase", 4)
S.line("violins", t, TURN, 118, end=16); S.line("piano", t, TURN, 112); S.line("horn", t, TURN, 100, -1)
for i, r in enumerate((31,31,36,36,33,33,33,33)):
    for o in (0,.5,1,1.5): S.add("bass", t+2*i+o, .45, r + (12 if o == 1.5 else 0), 104)
    S.add("guitar", t+2*i, 1.8, r + 12, 100); S.add("pbass", t+2*i, 1.8, r + 12, 104)
beat(t, 3); S.hits(t+12, "k 0|x 0|c 0")
t = S.sec("engine room", 14)
pulse(t, 14, .9); 
for i in range(14):
    S.hits(t+4*i, "k 0|k 2.5" if i < 8 else "k 0 1.5 2.5|s 3", .74 if i < 8 else .86); S.hats(t+4*i, .5, 8, 80, 42)
    if i >= 4:
        for o in (0, 1.5, 3): S.add("bass", t+4*i+o, .9 if o < 3 else .8, 26 + 12 if o == 3 else 38 - 12 + 12, 82)
for i in range(4):                                                    # the theme muttered in the left hand, trailing off
    n1, _, n2, _ = ROWS[i]; x = t + 8 + 2*i + (4 if i > 1 else 0); S.add("pbass", x, 1.4, m(n1) - 24, 96); S.add("pbass", x+1.5, .45, m(n2) - 24, 86)
for i in range(4, 10):
    n1, _, n2, _ = ROWS[i]; x = t + 28 + 2*(i-4) + (4 if i > 5 else 0) + (4 if i > 7 else 0); S.add("pbass", x, 1.4, m(n1) - 24, 100); S.add("pbass", x+1.5, .45, m(n2) - 24, 90)
for b, p, v in ((3, 65, 84), (5, 62, 80), (8, 65, 90), (10, 69, 94), (13, 62, 96)): HEH(t+4*b+1, p, v)
t = S.sec("climb", 8)
for i in range(8):
    x = t + 4*i; k = .84 + .024*i; r = 38 + i
    for h, (n1, c1, n2, c2) in enumerate(ROWS[:2]):
        for n, o, d, cc in ((n1, 0, 1.5, c1), (n2, 1.5, .5, c2)):
            S.add("violins", x+2*h+o, d*.94, m(n) - 12 + i, 112*k); S.add("piano", x+2*h+o, d*.8, m(n) - 12 + i, 112*k)
            if i >= 4: S.add("horn", x+2*h+o, d*.94, m(n) - 24 + i, 108*k)
            for q in cc.split()[1:]: S.add("piano", x+2*h+o, d*.8, m(q) - 12 + i, 84*k)
    for j in range(8): S.add("bass", x+j*.5, .42, r - 12 + (12 if r - 12 < 28 else 0), (112 if j % 4 == 0 else 92)*k); S.add("celli", x+j*.5, .4, r + (7 if j % 2 else 0), 90*k)
    if i >= 3: S.add("guitar", x, 3.8, r if r >= 40 else r + 12, 92*k)
    S.hits(x, "k 0 1 2 3|o 1 3" if i < 7 else "k 0 1|x 0 1", k); S.hats(x, .5, 8, 90, 50)
t = S.sec("double time", 12)
theme(t, ROWS, CH, 0, 1.05, True); theme(t+20, ROWS, CH, 0, 1.07, True); theme(t+40, ROWS[:4], ["Dm","A7","Dm","Dm"], 5, 1.08, True); beat(t, 12, 1.03, True)
for x in (0, 20, 40): S.hits(t+x, "c 0|x 0|b 0")
t = S.sec("last run", 4)
S.line("violins", t, TURN, 124, end=16); S.line("glead", t, TURN, 116); S.line("piano", t, TURN, 116); S.line("celli", t, TURN, 108, -1)
for i, r in enumerate((31,31,36,36,33,33,33)):
    for o in (0,.5,1,1.5): S.add("bass", t+2*i+o, .45, r + (12 if o == 1.5 else 0), 112)
    S.add("guitar", t+2*i, 1.8, r + 12, 104)
beat(t, 3, 1.03, True); S.hits(t+12, "k 0|x 0|c 0")
t = S.sec("still running", 4); pulse(t, 4, .85); HEH(t+5, 65, 88); HEH(t+9, 69, 92)
for i in range(4): S.hits(t+4*i, "k 0 2.5", .76); S.hats(t+4*i, .5, 8, 78, 42)
S.hits(t+12, "r 0", .8)
S.save(H, "boss_tomas", "Tomas: Rachmaninoff Concerto No. 3 finale, boss remix", 168)

"""Tate as the rival (2.0, Kip's route): the lighter version of ../boss_tate. Dvorak, "From the New World", finale (1893, public domain).
The tunes are Dvorak's; the dance beat, the saxophone tune, the hops and the major-key version are Claude's.
Character: cool, city-loving, high-flying, showing off for his brother. Shape: touch-and-go. A quick runway, the theme as a night
drive, then Dvorak's sunny tune. The engine cuts out for a lazy saxophone. He comes in to land and bounces three times, each hop a step
higher and hanging longer, and takes off again: the theme, now in major. He waves goodbye with the wings."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/.."]
from light_lib import *
S = Song(4, dict(drums=(0,114,0,2), trumpet=(56,110,-10,1), lead=(39,92,8,1), sax=(66,112,-4,1), bass=(38,78,0,1), piano=(1,104,14,2), violins=(41,96,-20,1), guitar=(30,74,22,1), chip=(80,104,26,1), hats=(127,70,10,1)))
TH = ["E5 1|E5 1|F#5 1|G5 1", "F#5 1|F#5 .5|E5 .5|E5 2", "E5 1|E5 1|D5 1|B4 .5|D5 .5", "E5 1|E5 2|E5 1", "E5 1|E5 1|F#5 1|G5 1", "F#5 1|F#5 .5|E5 .5|E5 2", "E5 1|G5 .25|E5 .25|G5 .5|B5 1|B4 1", "E5 2.5|R 1.5"]
THC = ["Em","Am","G","Em","Em","Am","B7","Em"]
F1 = ["G4 1.5|B4 .5|A4 1.5|G4 .5", "A4 1.5|C5 .5|B4 1.5|A4 .5", "|".join(["B4 .5"]*8), "B4 1|A4 1|G4 2"]; F1C = ["G","D7","Em","D","G"]
F2 = ["G5 1.5|F#5 .5|G5 1.5|B4 .5", "A4 1|C5 1|B4 1|A4 1"]*2
def tune(tr, t, b, v, o=0, sh=0): S.line(tr, t, "|".join(b), v, o, sh)
def four(t, chs, k, **q): gallop(S, t, chs, k, q.pop("gtr", True)); beat(S, t, len(chs), k, **q)
t = S.sec("runway", 4)                                                # Dvorak's semitone take-off, on tiptoe, then a run
for x, d in ((0,1.5),(2,1.5),(4,1),(5.5,1),(7,.5),(8,.75),(9,.75),(10,.5),(10.75,.5),(11.5,.25)):
    S.add("bass", t+x, .4, 35, 104); S.add("bass", t+x+d, .22, 36, 100); S.add("piano", t+x, .4, 59, 100 + x); S.add("piano", t+x+d, .22, 60, 96 + x); S.add("chip", t+x, .4, 71, 90); S.add("chip", t+x+d, .22, 72, 90)
for i in range(3): S.hits(t+4*i, "k 0 1 2 3" if i else "k 0 2", .85); S.hits(t+4*i, "o 1 3", .8)
for j, p in enumerate((59,60,62,63,65,66,68,69,71,72,74,75,77,78,81,83)): S.add("piano", t+12+j*.25, .23, p, 92 + 2*j); j > 7 and S.add("violins", t+12+j*.25, .23, p, 88 + 2*j)
S.hits(t+12, "k 0 1 2 3|s 2 3 3.25 3.5 3.75")
t = S.sec("theme", 16)
four(t, THC, .93, back="o 1 3"); tune("trumpet", t, TH, 116); stabs(S, "piano", t, THC, 92)
q = t + 32; four(q, THC, 1); tune("trumpet", q, TH, 120); tune("lead", q, TH, 104); stabs(S, "piano", q, THC, 100); tune("violins", q, TH, 84, 0)
for r, k in ((t, 84), (q, 100)):                                      # a cheeky answer in every gap
    for b, a in ((1, "R 2.5|B5 .5|E6 .5|D6 .5"), (3, "R 1|B5 .25|D6 .25|E6 .5|G6 .5|E6 .5|D6 .5|B5 .5"), (7, "R 2.5|D6 .5|C6 .5|B5 .5")): S.line("chip", r+4*b, a, k+16)
t = S.sec("sunny", 12)
FC = ["G","D7","Em","D"]; four(t, FC*2 + ["G","D7","G","D7"], 1)
tune("lead", t, F1*2 + F2, 118); tune("trumpet", t, F1*2 + F2, 108); tune("chip", t, F1*2 + F2, 100, 1); tune("violins", t+32, F2, 104); stabs(S, "piano", t, FC*2 + ["G","D7","G","D7"], 104)
S.line("sax", t+8, "R 4|R 2|D4 .5|E4 .5|G4 .5|A4 .5", 104)
# the engine cuts out: a saxophone over fingersnaps
t = S.sec("engine off", 12)
SX = ["R .5|G4 .5|B4 .5|D5 1|E5 1.5", "D5 .75|B4 .75|G4 .5|A4 2", "R .5|A4 .5|C5 .5|E5 1|G5 1.5", "F#5 .75|E5 .75|D5 .5|B4 2",
      "R .5|G4 .5|B4 .5|D5 1|E5 1.5", "G5 .75|E5 .75|D5 .5|E5 1|D5 .5|B4 .5", "C5 1|B4 .5|A4 1|E5 1|D5 .5", "D5 1.5|C5 .5|B4 .5|A4 1.5"]
SC = ["G","Em","Am","Bm","G","Em","Am","D7"]
tune("sax", t, SX, (106, 116))
for i, n in enumerate(SC):
    c = C(n); u = c.up(57, 4); lo = c.bass(31)
    for o, d, q in ((0,1.2,0),(1.5,.4,12),(2.5,.9,0),(3.5,.4,12)): S.add("bass", t+4*i+o, d, lo+q, 92)
    for o in (0, 1.5, 3): S.add("piano", t+4*i+o, .9, u[1], 78); S.add("piano", t+4*i+o, .9, u[3], 82)
    S.hits(t+4*i, "o 1 3" if i < 4 else "o 1 3|k 0 2.5", .8); i > 1 and S.hats(t+4*i, .5, 8, 50, 88)
# three hops: his wheels touch (hit), he hangs (no drums), a step higher and longer every time
h = t + 32
for i, (x, hang, r) in enumerate(((0,1.5,"A"),(3,2.5,"B"),(7.5,4,"C#"))):
    c = C(r); S.hits(h+x, "k 0 .5|s .5|x 0", .9 + .06*i)
    for o in (0, .5): S.add("bass", h+x+o, .3, c.bass(31), 116); S.add("guitar", h+x+o, .35, c.bass(40), 112); [S.add("piano", h+x+o, .35, p, 112) for p in c.up(60, 2)]
    n = int(hang*4); u = c.up(64 + 2*i, 8)
    for j in range(n): S.add("violins", h+x+1+j*.25, .23, u[(0,1,2,1,2,3,2,3,4,3,4,5,4,5,6,7)[j]], 92 + 2*j)
    S.add("trumpet", h+x, .3, u[2]-12, 116); S.add("trumpet", h+x+.5, .5 + hang*.8, u[2], (108)); S.add("chip", h+x+1+hang*.6, hang*.35, u[4], 90)
S.hats(h+8.5, .5, 7, 60, 96)
S.hits(h+12.5, "k 0 .5 1.5 2.5|s 1 2 2.5 3 3.25"); [S.add(tr, h+12.5+o, .4, p, 118) for o in (0, 1.5, 2.5) for tr, p in (("trumpet",68),("bass",40),("guitar",40),("piano",64),("piano",71))]
# in the air: his theme in A major
MJ = {4:9, 6:11, 7:1, 11:4, 2:6, 9:2, 0:5}                             # E minor's steps onto A major's
def up(b):                                                            # E F# G  ->  A B C#: up a fourth, with a major third and sixth
    out = []
    for x in "|".join(b).split("|"):
        n, d = x.split()
        if n != "R":
            p = m(n) + 5
            if p % 12 == 0: p += 1
            n = p
        out.append((n, float(d)))
    return out
AIR = up(TH); AC = ["A","D","A7","E","A","D","E","A"]; AC2 = ["A","D","A7","E","F#m","D","E","A"]
def play(tr, t, ns, v, o=0):
    x = 0
    for n, d in ns:
        if n != "R": S.add(tr, t+x, d*.95, n + 12*o, v)
        x += d
t = S.sec("in the air", 24, 170)
for r, ch in enumerate((AC, AC2)):
    q = t + 32*r; four(q, ch, 1.05, kick="0 1 2 2.75 3"); play("trumpet", q, AIR, 126, 0 if r else -1); play("lead", q, AIR, 114, 0 if r else -1); stabs(S, "piano", q, ch, 110)
    for i, n in enumerate(ch):
        u = C(n).up(69 if not r else 64, 4)
        for j, z in enumerate((3,2,1,0,1,2)*2): S.add("violins", q+4*i+j/3, .3, u[z], 104 if j % 3 == 0 else 86)
    if r: play("sax", q, AIR, 108, -1)
q = t + 64; FS = [C(n) for n in FC]; four(q, ["A","E7","F#m","E"]*2, 1.06, kick="0 1 2 2.75 3")
tune("lead", q, F1*2, 122, 0, 2); tune("trumpet", q, F1*2, 122, 0, 2); tune("chip", q, F1*2, 104, 1, 2); tune("violins", q, F1*2, 112, 1, 2); stabs(S, "piano", q, ["A","E7","F#m","E"]*2, 112)
t = S.sec("wing wave", 4, 168)
S.line("chip", t, "E5 .75|A5 .75|B5 .5|C#6 .5|R 1.5|E5 .75|A5 .75|B5 .5|G5 .5|R 1.5", 112); S.line("sax", t+8, "R 1|E4 .5|G4 .5|B4 .5|D5 .5|E5 1|D#5 2|R 2", 108)
for i, n in enumerate(("A","A","Em","B7")): S.hits(t+4*i, "k 0 1 2 3|o 1 3" if i < 3 else "k 0 1|o 1|t 2 2.25|T 2.5 2.75|s 3 3.5", .86); S.hats(t+4*i, .5, 8, 56, 96); gallop(S, t+4*i, [n], .86, False); stabs(S, "piano", t+4*i, [n], 86)
S.save(H, "rival_tate", "Tate as the rival: New World, light", 168, S.at["theme"], "custom_brothers")

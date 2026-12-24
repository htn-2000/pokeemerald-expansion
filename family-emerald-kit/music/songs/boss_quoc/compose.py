"""Quoc (Team Magma's boss, the player's father): Rachmaninoff, Piano Concerto No. 2 Op. 18, first movement (1901, public domain),
as a boss fight. Theme from ../rach2 (1901 violin part); bells, harmony, drums, guitars and the march are Claude's.
Character: the head of the house puts his foot down. The concerto's opening bells are his footsteps.
Shape: bells -> theme -> the soft spot (solo horn, he is proud and won't say so) -> what builds is the bells themselves, tolling closer and
closer together under the climbing melody -> peak: the theme high over a hammered piano march -> bells slow down again and he walks off."""
import os, sys, re
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/.."]
from boss_lib import *
src = open(H + "/../rach2/compose.py").read(); g = {}
exec(src[src.index("A = \"\"\""):src.index("INTRO = [")], g)
A, B, ACH, BCH = g["A"], g["B"], [b.split() for b in g["A_CH"].split("|")], [b.split() for b in g["B_CH"].split("|")]
bars = lambda t: [x.strip() for x in t.replace("\n", " ").split("|")]
def mel(t, a, n): return "|".join("|".join(f"{p} {d}" for p, d in zip(b.split()[::2], b.split()[1::2])) for b in bars(t)[a:a+n]).replace("r ", "R ")
S = Song(4, dict(drums=(0,120,0,2), violins=(41,114,8,1), horn=(60,100,-18,1), lead=(39,92,6,1), bass=(38,92,0,1), piano=(1,112,12,3), guitar=(30,86,0,1), celli=(42,92,-12,1), pbass=(1,116,-6,1), hats=(127,84,-14,1)))   # most important first: when notes run out, the engine drops the later parts
BELL = ["F3 Ab3 C4 F4", "F3 Ab3 Db4 F4", "Ab3 C4 F4 Ab4", "Ab3 B3 D4 F4", "Ab3 C4 F4 Ab4", "Ab3 Db4 F4 Ab4", "Ab3 B3 D4 F4", "G3 B3 D4 F4"]
def toll(t, ch, v, big=False, low="F1", d=1.9):
    for x in ch.split()[-3:]: S.add("piano", t, d, m(x) + (12 if big else 0), v)
    S.add("pbass", t, d, m(low) + 12, v)
    if v > 84: S.add("bass", t, min(d, 1.4), m(low) + 12, v)
    S.hits(t, "b 0", v / 122)
def groove(t, ch, i, k, fill=False, march=False):
    """one bar: ch = two chords (half bar each)"""
    for h, c in enumerate(ch):
        c = C(c); lo = c.bass(28); x = t + 2*h
        if march:                                                    # hammered piano: long, short-short, like boots
            u = c.up(60, 3)
            for o, d, v in ((0,.5,1), (.5,.25,.8), (.75,.25,.85), (1,.5,.95), (1.5,.5,.85)):
                for p in u[:2]: S.add("piano", x+o, d*.8, p, 108*k*v)
        else:
            u = c.up(48, 6); pat = [u[j] for j in (0,1,2,3,4,3,2,1)]
            for j, p in enumerate(pat): S.add("piano", x + j*.25, .42, p, (92 if j % 4 == 0 else 74)*k)
            S.add("pbass", x, 1.9, lo + 12, 98*k)
        for o, d in ((0,.7), (.75,.2), (1,.45), (1.5,.45)): S.add("bass", x+o, d, lo, (116 if o == 0 else 96)*k)
        S.add("guitar", x, 1.85 if not march else .9, c.bass(40), 104*k)
        if march: S.add("guitar", x+1, .9, c.bass(40), 98*k)
    if march: S.hits(t, "k 0 .75 1.5 2 2.75|s 1 3|T 3.5|t 3.75", k)
    else: S.hits(t, "k 0 1.75 2.5|s 1 3", k)
    if fill: S.hits(t, "t 3.25 3.5|T 3.75", k)
    S.hats(t, .5 if not march else .25, 8 if not march else 16, 96*k, 52*k)
t = S.sec("bells", 5)
for i, (b, v) in enumerate(zip((0,2,5,7), (78,92,106,122))): toll(t + 4*i, BELL[b], v, i > 1, "F1" if i < 3 else "G1", 3.6)
for i in range(4): S.add("bass", t + 4*i + 2, 1.8, 29 if i < 3 else 31, 66 + 12*i)
for j, x in enumerate("G2 B2 D3 F3 G3 B3 D4 F4 G4 B4 D5 F5 G5 F5 D5 B4".split()): S.add("piano", t+16+j*.25, .4, m(x), 84 + 2*j)
S.hits(t + 16, "r 0|T 3 3.25|t 3.5 3.75")
t = S.sec("theme", 17)
S.line("violins", t, mel(A,0,17), 112); S.line("celli", t, mel(A,0,17), 104, -1); S.line("lead", t + 32, mel(A,8,9), 92)
for i in range(17): groove(t + 4*i, ACH[i], i, .86 if i < 8 else 1, i in (7, 16)); 
S.hits(t, "c 0"); S.hits(t + 32, "c 0")
t = S.sec("soft", 8)                                                # E flat major: the same tune, turned kind
HN = "Eb4 3|F4 1|Eb4 3|F4 1|Eb4 3|D4 1|C4 1|D4 1|Bb3 2|Eb4 1|F4 1|G4 1|F4 1|G4 3|F4 1|Eb4 2|D4 1|C4 1|D4 4"
S.line("horn", t, HN, 104, end=32)
for i, c in enumerate("Eb Eb Cm Gm Ab Eb Fm Bb7".split()):
    c = C(c); u = c.up(55, 5)
    for j, q in enumerate((0,1,2,3,4,3,2,1)): S.add("piano", t+4*i+j*.5, .9, u[q], 66 if j else 78)
    S.add("pbass", t+4*i, 3.8, c.bass(36), 80); S.add("celli", t+4*i, 3.9, c.up(46, 1)[0], 64)
t = S.sec("closer", 8)
S.line("violins", t, mel(B,0,8), (84,118)); S.line("celli", t, mel(B,0,8), (76,110), -1)
gaps = [0, 6, 11, 15, 18, 20.5, 22.5, 24, 25.5, 27, 28, 29, 30, 30.5, 31, 31.5]
for i, x in enumerate(gaps):
    c = C(BCH[int(x // 4)][int(x % 4 >= 2)]); d = min(3, (gaps + [32])[i+1] - x); v = 82 + 40*x/32
    for p in c.up(57 if x < 16 else 62, 3): S.add("piano", t+x, d*.95, p, v)
    S.add("pbass", t+x, d*.95, c.bass(29), v); S.add("bass", t+x, d*.9, c.bass(29), v)
    S.hits(t+x, "b 0" if x < 24 else "k 0|x 0", v/122)
    if x >= 20: S.add("guitar", t+x, d*.9, c.bass(40), v - 14)
t = S.sec("broad", 4)
S.line("violins", t, mel(B,8,4), 122); S.line("celli", t, mel(B,8,4), 112, -1); S.line("lead", t, mel(B,8,4), 104)
for i in range(4): groove(t+4*i, BCH[8+i], i, 1.0, i == 3)
S.hits(t, "c 0")
t = S.sec("march", 8)
S.line("violins", t, mel(A,0,8), 126, 1); S.line("lead", t, mel(A,0,8), 116, 1); S.line("horn", t, mel(A,0,8), 120)
for i in range(8): groove(t+4*i, ACH[i], i, 1.07, i in (3, 7), True)
S.hits(t, "c 0"); S.hits(t+16, "c 0")
t = S.sec("away", 5)
S.line("violins", t, mel(B,18,4), (108,74)); S.line("celli", t, mel(B,18,4), (100,70), -1)
for x, v in ((0,112), (3,100), (7,90), (12,76)):                      # gaps widen again: 3, 4, 5 beats
    c = C(BCH[18 + int(x // 4)][int(x % 4 >= 2)]); lo = c.bass(28)
    for p in c.up(58, 3): S.add("piano", t+x, 2.9, p, v)
    S.add("pbass", t+x, 2.9, lo + 12, v); S.add("bass", t+x, 1.4, lo + 12, v); S.hits(t+x, "b 0", v/122)
for j, x in enumerate("C2 G2 C3 Eb3".split()): S.add("pbass", t+16+j, 1, m(x), 66)
S.save(H, "boss_quoc", "Quoc: Rachmaninoff Concerto No. 2, boss remix", 138)

"""Tracey (Team Aqua's admin, Shana's loud, eccentric friend): Rimsky-Korsakov, Scheherazade Op. 35, first movement (1888, public domain).
Sea theme and violin solo from ../scheherazade (Wikipedia score excerpts); the dance riff made from the solo, drums and synths are Claude's.
Character: a storyteller who keeps stopping her own story. Shape: no long build at all. Three times the band stops dead and the violin takes a
free, unhurried solo; each time what answers it is bigger: the sea theme, a wild dance, then the sea theme crashing in on the wrong key
(B flat, as far from E as possible) and lurching home with the violin dancing on top. The violin gets the last word, alone."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/.."]
from boss_lib import *
BPM = 176
S = Song(6, dict(drums=(0,118,0,2), solo=(40,124,-6,1), horn=(60,108,8,1), lead=(39,98,0,1), bass=(38,92,0,1), celli=(42,104,-14,1), violins=(41,100,14,1), guitar=(30,84,-4,1), harp=(46,92,18,3), hats=(127,84,-12,1)))   # most important first: when notes run out, the engine drops the later parts
SEA = "E3 3|B2 3|D3 4|C3 .667|B2 .667|C3 .666|C3 5|G2 1|A#2 3|F#2 3"
SC = ["Em","Em","C","F#7","B7","B7"]
def sea(t, sh, k, big=False):
    for tr, o, v in (("horn", 1 if big else 0, 118), ("celli", 0, 112)) + ((("lead", 1, 112),) if big else ()): S.line(tr, t, SEA, v*k, o, sh)
    for b, c in enumerate(SC):
        c = C(c); x = t + 6*b; r = (c.r + sh) % 12; lo = 28 + (r - 28) % 12
        u = [p + sh for p in c.up(52, 4)]
        for j, q in enumerate((0,1,2,3,2,1)*2): S.add("violins", x+j*.5, .46, u[q] + (12 if big else 0), (92 if j % 6 == 0 else 74)*k)
        for o, d, q in ((0,.9,0),(1,.45,0),(1.5,.45,12),(2,.9,0),(3,.9,0),(4,.45,0),(4.5,.45,12),(5,.9,0)): S.add("bass", x+o, d, lo+q, (116 if o in (0,3) else 94)*k)
        S.add("guitar", x, 2.8, lo+12, 100*k); S.add("guitar", x+3, 2.8, lo+12, 96*k)
        S.hits(x, ("k 0 1 2 3 4 5|s 1.5 4.5|x 0 3" if big else "k 0 2 3|s 1.5 4.5") + ("|t 5|T 5.5" if b % 3 == 2 else ""), k); S.hats(x, .5, 12, 98*k, 54*k, 3)
    S.hits(t, "c 0|b 0", k)
SOLO = "E6 1.5|D6 .167|E6 .167|D6 .166|C6 .167|D6 .167|C6 .166|B5 .167|C6 .167|B5 .166|A5 .167|C6 .167|E6 .166|G6 .167|F#6 .167|E6 .166|E6 2"
END = [("E6 2","B5 2"), ("E6 2","D#6 .5|E6 .5|F#6 1"), ("E6 2","B5 .333|D#6 .333|F#6 .334|A5 .333|D#6 .333|B5 .334")]
def cadenza(name, which, slow, sh=0, bars=2):
    """the band stops; slow = tempo while she plays"""
    t = S.sec(name, bars, slow); w = END[which]
    S.line("solo", t, SOLO.replace(w[0], w[1]) if bars == 1 else SOLO, 112, 0, sh, end=6)
    if bars == 2: S.line("solo", t+6, SOLO.replace(*w), 118, -1, sh, end=6)
    for b in range(bars):
        for j, p in enumerate("A3 E4 A4 C5 E5".split() if b == 0 else "A3 F#4 C5 E5".split()): S.add("harp", t+6*b+j*.2, 2.4, m(p) + sh, 84); S.add("harp", t+6*b+3+j*.12, 2.4, m(p) + sh, 72)
        S.add("bass", t+6*b, 2.6, 33 + sh, 60)
    return t
def dance(t, k, big, sh=0):
    R1 = "D5 E5 D5|C5 D5 C5|B4 C5 B4|A4 C5 E5|G5 F#5 E5"; R2 = "A4 B4 A4|G4 A4 G4|F#4 G4 F#4|E4 G4 B4|D5 C5 B4"; R3 = "D#5 E5 D#5|C5 D#5 C5|B4 C5 B4|A4 C5 D#5|F#5 E5 D#5"
    for b, (r, last, c) in enumerate(((R1,"E5","Am"), (R2,"B4","Em"), (R1,"E5","Am"), (R3,"B4","B7"))):
        x = t + 6*b; ns = [m(n) + sh for g in r.split("|") for n in g.split()]
        for j, p in enumerate(ns): S.add("solo", x+j/3, .3, p, (120 if j % 3 == 0 else 98)*k); big and S.add("lead", x+j/3, .3, p, (112 if j % 3 == 0 else 92)*k); big and S.add("violins", x+j/3, .3, p + 12, (110 if j % 3 == 0 else 88)*k)
        S.add("solo", x+5, .9, m(last) + sh, 118*k); big and S.add("violins", x+5, .9, m(last) + 12 + sh, 108*k)
        ch = C(c); lo = 28 + (ch.r + sh - 28) % 12; u = [p + sh for p in ch.up(57, 3)]
        for o in range(6):
            S.add("bass", x+o, .45, lo + (12 if o % 2 else 0), (114 if o % 2 == 0 else 92)*k)
            for p in u[:2]: S.add("harp", x+o+.5, .4, p, 92*k)
        if big: S.add("guitar", x, 2.8, lo+12, 98*k); S.add("guitar", x+3, 2.8, lo+12, 94*k)
        S.hits(x, "k 0 2 4|s 1 3 5" + ("|o 1 3 5" if big else "") + ("|t 5.33|T 5.67" if b == 3 else ""), k); S.hats(x, .5, 12, 60*k, 100*k, 2)
    S.hits(t, "c 0", k)
t = S.sec("sea", 6); sea(t, 0, .96)
cadenza("she interrupts", 1, 120)
t = S.sec("sea, higher", 6, BPM); sea(t, 3, 1.0)
cadenza("again", 2, 132)
t = S.sec("dance", 8, BPM); dance(t, .96, False); dance(t+24, 1.03, True)
cadenza("once more", 2, 112, 0, 1)
t = S.sec("wrong key", 5, BPM); sea(t, 6, .98, True)
for p in S.P: S.P[p] = [n for n in S.P[p] if n[0] < t + 30]
t = S.sec("home", 6); sea(t, 0, 1.08, True)
for b, r in enumerate(("E5 F#5 E5|D5 E5 D5|B4 D5 B4|G4 B4 D5|E5 G5 F#5|E5 D5 B4", "E5 F#5 E5|D5 E5 D5|B4 D5 B4|G4 B4 E5|G5 F#5 E5|B5 G5 E5", "E5 F5 E5|D5 E5 D5|C5 D5 C5|G4 C5 E5|G5 F5 E5|C5 E5 G5",
                       "E5 F#5 E5|C#5 E5 C#5|A#4 C#5 A#4|F#4 A#4 C#5|E5 C#5 A#4|C#5 E5 F#5", "D#5 E5 D#5|C5 D#5 C5|B4 C5 B4|A4 B4 D#5|F#5 E5 D#5|F#5 A5 F#5", "D#5 E5 D#5|C5 D#5 C5|B4 C5 B4|A4 B4 D#5|F#5 D#5 F#5|A5 F#5 A5")):
    for j, n in enumerate(n for g in r.split("|") for n in g.split()): S.add("solo", t+6*b+j/3, .31, m(n), 124 if j % 3 == 0 else 104)
S.sec("last word", 2, 104); t = S.at["last word"]
S.line("solo", t, SOLO, (112, 92), end=6); S.line("solo", t+6, "B5 .5|E6 .5|G6 .5|F#6 .5|E6 1|B5 1|E6 2", (88, 72), end=6)
for x, ch in ((0, "A3 E4 A4 C5"), (6, "E3 B3 E4 G4")):
    for j, p in enumerate(ch.split()): S.add("harp", t+x+j*.2, 3, m(p), 78)
S.hits(t, "b 0"); S.hits(t+10, "T 0 .5|t 1 1.5", .8)
S.save(H, "boss_tracey", "Tracey: Scheherazade, boss remix", BPM)

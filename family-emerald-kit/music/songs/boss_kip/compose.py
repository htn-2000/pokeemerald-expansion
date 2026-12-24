"""Kip (Elite Four #4, Steel; Heston's brother): Holst, The Planets: Mars, the Bringer of War (1914-16, published 1921, public domain in the US), as a boss fight.
Every note of tune and harmony comes from the score transcription in ../mars; anvil, drums, guitars, synth bass and the cuts are Claude's.
Character: rough and tumble, blunt, hard-headed. Shape: he won't budge. Holst's 5/4 hammering is the hook, and it never changes, speeds up
or grows. He gets knocked flat exactly where the big arrival should come: one hit, silence, an anvil ringing. He crawls. Then the peak is
nobody playing a tune at all, the whole band hammering his one note together, before the war theme charges back. Ends on Holst's uneven blows."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/.."]
from boss_lib import *
import mido, midi_tool as mt
T, *_ = mt.load_notes(mido.MidiFile(H + "/../mars/mars-lotro.mid"))
def src(trs, bar, n, mode="top", off=0, lo=0, hi=127):
    """one line out of the score: the top (or lowest) note at each moment; off = beats into the bar where the phrase starts; folded into lo..hi"""
    a = (bar-1)*5 + off; g = {}
    for k in trs:
        for s, e, p, *_ in T[k]:
            if a - .05 <= s < a + 5*n - .05: g.setdefault(round((s-a)*4)/4, []).append((p, e-s))
    out = []; ks = sorted(g)
    for i, x in enumerate(ks):
        p, d = (max if mode == "top" else min)(g[x]); d = max(round(d*4)/4, .25); d = min(d, (ks[i+1] if i+1 < len(ks) else 5*n) - x)
        while p > hi: p -= 12
        while p < lo: p += 12
        out.append((x, d, p))
    return out
S = Song(5, dict(drums=(0,120,0,2), trumpet=(56,112,10,1), guitar=(30,92,-4,1), horn=(60,108,-14,1), trombone=(57,98,14,1), bass=(38,92,0,1), chug=(28,96,4,1), strings=(48,104,16,1), low=(43,96,-10,1), hats=(127,84,-12,1)))
OST = ((0,.3),(1/3,.3),(2/3,.3),(1,.8),(2,.8),(3,.45),(3.5,.45),(4,.8))
def hammer(t, n, root, k, drums=2, anvil=True, who=("bass", "chug", "low")):
    for i in range(n):
        x = t + 5*i; r = root[i] if isinstance(root, list) else root
        for o, d in OST:
            v = (118 if o in (0,1,2,4) else 98)*k
            if "bass" in who: S.add("bass", x+o, d, r - 12 if r - 12 >= 28 else r, v)
            if "chug" in who: S.add("chug", x+o, d, r, v)
            if "low" in who and drums < 2: S.add("low", x+o, d*.7, r, v*.9)
        if drums == 1: S.hits(x, "k 0 2|T .33 .67 1 3 3.5 4", k*.85)
        if drums == 2: S.hits(x, "k 0 1 3 3.5|s 2 4|T .33 .67", k); S.hats(x, .5, 10, 100*k, 56*k)
        if drums == 3: S.hits(x, "k 0 .33 .67 1 2 3 3.5 4|s 1 2 4|x 0", k); S.hats(x, .5, 10, 110*k, 66*k)
        if anvil: S.hits(x, "a 1 2 4" if drums != 1 else "a 1 4", .74*k if drums > 1 else .62*k)
MOT = lambda b, n: src([8], b, n)
def war(t, b, n, v, top=False):
    """the G-D-D flat war motif"""
    m0 = MOT(b, n); fold = lambda lo, hi: [(x, d, [q for q in range(p % 12, 128, 12) if lo <= q <= hi][-1 if p > 66 else 0]) for x, d, p in m0]
    S.notes("horn", t, fold(53, 70), v); S.notes("trombone", t, fold(48, 66), v*.95); S.notes("guitar", t, fold(43, 58), v)
    if top: S.notes("trumpet", t, fold(62, 80), v); S.notes("strings", t, fold(67, 84), v*.95)
t = S.sec("hammer", 2); hammer(t, 2, 43, .84, 1)
t = S.sec("war motif", 14)
hammer(t, 4, 43, .88, 1); hammer(t+20, 10, 43, .96, 2); war(t, 3, 14, 108); S.notes("trumpet", t+35, [(x, d, p if p < 81 else p-12) for x, d, p in MOT(10, 7)], 108); S.hits(t+20, "c 0"); S.hits(t+45, "c 0", .9)
def score(t, b, n, v, hi=(1,4), mid=(8,), lows=(2,5), k=1.0, strings=True):
    S.notes("trumpet", t, src(hi, b, n, "top", 0, 58, 83), v)
    S.notes("horn", t, src(mid, b, n, "top", 0, 50, 69), v*.92); S.notes("trombone", t, src(lows, b, n, "low", 0, 48, 67), v*.95)
    if strings: S.notes("strings", t, src(hi, b, n, "top", 0, 65, 88), v*.92)
t = S.sec("calls", 8)                                                 # brass shouting over the hammer
hammer(t, 8, 43, .92, 2); score(t, 32, 8, 102); S.hits(t, "c 0"); S.hits(t+20, "c 0")
for i in range(8): S.add("guitar", t+5*i, 4.6, (43, 47, 43, 47, 51, 51, 51, 51)[i], 88)
t = S.sec("push", 7)                                                  # the creeping theme, on C
hammer(t, 7, 48, .92, 2); S.hits(t, "c 0")
S.notes("horn", t, src([8,4], 43, 7, "top", 0, 50, 70), 110); S.notes("trumpet", t+10, src([4], 45, 5, "top", 0, 58, 83), 112); S.notes("trombone", t+10, src([2], 45, 5, "low", 0, 47, 67), 106); [S.add("guitar", t+5*i, 4.6, 48, 86) for i in range(7)]; S.notes("strings", t+10, src([4], 45, 5, "top", 0, 65, 88), 100)
t = S.sec("higher", 12)
ro = [min((p for s, e, p, *_ in T[10] if (53+i)*5 - .05 <= s < (54+i)*5 - .05), default=60) for i in range(12)]; ro = [40 + (p - 40) % 12 for p in ro]
hammer(t, 12, ro, .96, 2); score(t, 54, 12, 107, (1,)); [S.add("guitar", t+5*i, 4.6, r, 92) for i, r in enumerate(ro)]; S.hits(t, "c 0"); S.hits(t+30, "c 0"); S.hits(t+45, "c 0")
t = S.sec("down", 2)                                                  # knocked flat
for tr, p in (("trumpet",70),("horn",60),("trombone",58),("guitar",48),("bass",36),("strings",82),("low",48)): S.add(tr, t, .4, p, 124)
S.hits(t, "k 0|c 0|x 0"); S.hits(t+4, "a 0", .7); S.hits(t+7, "a 0", .5)
t = S.sec("crawl", 12)                                                # Holst's slow middle, low strings only
m1 = src([8], 97, 4, "top", 1.75, 45, 72); m2 = src([8], 105, 8, "top", 1.75, 45, 74)
S.notes("low", t, m1, 88); S.notes("strings", t+20, [(x, d, p) for x, d, p in m2], lambda x: 78 + x*.7); S.notes("horn", t+40, [(x-20, d, p - 12 if p > 64 else p) for x, d, p in m2 if x >= 20], 84)
S.notes("low", t+20, [(5*i, 4.8, 44) for i in range(8)], 80)
for i in range(12):
    S.add("bass", t+5*i, 4.5, 31 if i < 4 else 32, 66 + 2*i); S.hits(t+5*i, "k 0 1", .5 + .02*i)
    if i % 2: S.hits(t+5*i, "a 4", .34 + .02*i)
for i in range(8, 12):                                                # his rhythm comes back, in one hand
    for o, d in OST: S.add("chug", t+5*i+o, d, 44, 62 + 9*(i-8))
t = S.sec("up", 4)                                                    # no tune: everyone on his one note
for i in range(4):
    x = t + 5*i; k = 1.06
    for o, d in OST:
        v = (125 if o in (0,1,2,4) else 110)
        for tr, p in (("trumpet",79),("horn",67),("trombone",55),("guitar",43),("strings",79),("low",43),("bass",31),("chug",55)): S.add(tr, x+o, d*.97, p, v)
        S.hits(x+o, "k 0|a 0" if o in (1,2,4) else "k 0|T 0", 1.0)
    S.hits(x, "x 0|s 2 4|c 0" if i % 2 == 0 else "x 0|s 2 4", k)
t = S.sec("charge", 9)
hammer(t, 9, 43, 1.08, 3); war(t, 8, 9, 124, True); S.hits(t, "c 0|b 0"); S.hits(t+20, "c 0|b 0"); S.hits(t+30, "c 0")
t = S.sec("last blows", 5)                                            # Holst's own uneven ending
bl = [(x, d) for x, d, p in src([1,4], 196, 5) if x >= 1.5]
for x, d in bl:
    x -= 1.5
    for tr, p in (("trumpet",79),("horn",68),("trombone",60),("guitar",49),("strings",84),("bass",37),("low",49)): S.add(tr, t+x, min(d, 1.4)*.9, p, 124)
    S.hits(t+x, "k 0|a 0|x 0" if d > .3 else "k 0|s 0", 1.0)
S.hits(t+23, "a 0 1", .6)
S.save(H, "boss_kip", "Kip: Holst Mars, boss remix", 172, 0, "custom_brothers")

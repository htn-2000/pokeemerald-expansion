"""Shana (Team Aqua's boss, the player's mother): Handel, Passacaglia in G minor HWV 432 (1720, public domain), as a boss fight.
Handel's notes come from ../passacaglia; the major-key verse, drums, synths and harmony doublings are Claude's.
Character: quiet, worried, then proud and a little sad. Shape: the same four bars of harmony all the way through, as Handel wrote it. The
tempo never moves; each verse simply cuts the notes finer (dotted, eighths, leaps, then sixteenths), like water rising. After the storm the
theme arrives in G major, full of pride, then sinks back to minor halfway through. Ends on the solo violin it began with."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/.."]
from boss_lib import *
import mido, midi_tool as mt
T, *_ = mt.load_notes(mido.MidiFile(H + "/../passacaglia/passacaglia-source.mid"))
def src(tr, b, n=1): return [(s - (b-1)*4, e - s, p) for s, e, p, *_ in T[tr] if (b-1)*4 - 1e-6 <= s < (b-1+n)*4 - 1e-6]
S = Song(4, dict(drums=(0,116,0,2), solo=(40,112,-6,1), violins=(41,104,12,1), lead=(39,98,4,1), bass=(38,90,0,1), celli=(42,96,-14,1), piano=(1,104,8,2), organ=(19,62,16,2), arp=(80,76,24,1), hats=(127,84,-12,1)))   # most important first: when notes run out, the engine drops the later parts
GRID = ["Gm","Cm","F","Bb","Eb","Adim","D7","Gm"]                    # one chord per half bar, four bars round
MAJ = ["G","C","F#dim","Bm","Em","Am","D7","G"]
def ground(t, bars, k, style, ch=GRID, gm=False):
    for i in range(bars):
        for h in (0, 1):
            c = C(ch[(i*2+h) % 8]); x = t + 4*i + 2*h; lo = c.bass(28)
            if style == "hush": S.add("bass", x, 1.8, lo, 70*k)
            elif style == "pulse":
                for o, d in ((0,.45),(.5,.45),(1,.45),(1.5,.45)): S.add("bass", x+o, d, lo, (104 if o == 0 else 84)*k)
            else:
                for o, d, q in ((0,.45,0),(.5,.2,0),(.75,.2,0),(1,.45,12),(1.5,.45,0)): S.add("bass", x+o, d, lo+q, (116 if o == 0 else 96)*k)
def arps(t, bars, v, ch=GRID, lo=67):
    for i in range(bars*2):
        u = C(ch[i % 8]).up(lo, 4)
        for j, q in enumerate((0,1,2,3,2,1,2,3)): S.add("arp", t + 2*i + j*.25, .22, u[q], (v if j % 4 == 0 else v*.7))
def chords(t, bars, v, ch=GRID, d=1.9, lo=57, tr="piano"):
    for i in range(bars*2):
        for p in C(ch[i % 8]).up(lo, 2): S.add(tr, t+2*i, d, p, v)
# 1 the theme, alone
t = S.sec("alone", 8)
S.notes("solo", t, src(1,1,8), lambda x: 92 + x*.5); chords(t, 8, 70); ground(t, 4, .8, "hush"); ground(t+16, 4, 1, "hush")
S.notes("celli", t+16, src(4,5,4), 72)
for i in range(4, 8): S.hits(t+4*i, "k 0 2", .62)
# 2 long notes, the bass starts running
t = S.sec("undertow", 8)
S.notes("solo", t, src(1,9,8), 108); S.notes("celli", t, src(4,9,8), 98); S.notes("violins", t+16, src(2,13,4), 84); S.notes("bass", t, [(x, d, 28 + (p - 28) % 12) for x, d, p in src(4,9,8)], 98); chords(t, 8, 72)
for i in range(8): S.hits(t+4*i, "k 0 2|s 1 3" if i >= 4 else "k 0 2.5|s 2", .82 if i < 4 else .9); S.hats(t+4*i, .5, 8, 84, 46)
# 3 eighths
t = S.sec("rising", 8)
S.notes("violins", t, src(1,17,8), 110); S.notes("lead", t+16, src(1,21,4), 88); S.notes("celli", t, src(4,17,8), 104); ground(t, 8, 1, "drive"); arps(t+16, 4, 84)
for i in range(8): S.hits(t+4*i, "k 0 .75 2 2.5|s 1 3" + ("|t 3.5|T 3.75" if i in (3,7) else "")); S.hats(t+4*i, .5, 8, 100, 58)
S.hits(t, "c 0")
for i in range(16):
    for p in C(GRID[i % 8]).up(60, 2): S.add("piano", t+2*i+.5, .4, p, 86); S.add("piano", t+2*i+1.5, .4, p, 80)
# 4 leaps, everybody on the beat
t = S.sec("leaps", 8)
S.notes("violins", t, src(1,25,8), 118); S.notes("solo", t+16, [(x, d, p - 12) for x, d, p in src(1,29,4)], 110); S.notes("lead", t, [(x, d, p - 12) for x, d, p in src(1,25,8)], 96)
ground(t, 8, 1.03, "drive"); arps(t, 8, 92); chords(t, 8, 66, tr="organ"); S.notes("celli", t, src(4,17,8), 104)
for i in range(8): S.hits(t+4*i, "k 0 1 2 3|s 1 3|x 0" + ("|t 3.25 3.5|T 3.75" if i in (3,7) else "")); S.hats(t+4*i, .25, 16, 96, 44, 4)
S.hits(t, "c 0")
# 5 the eye of the storm: Handel's slow three-beat bars, no drums
t = S.sec("eye", 6)
S.notes("solo", t, src(1,53,6), 96); S.notes("celli", t, [(x, d, p) for x, d, p in src(4,41,6)], 80)
S.notes("piano", t, src(4,53,6), 72)
S.hits(t + 20, "r 0", .8)
# 6 sixteenths
t = S.sec("storm", 8)
S.notes("solo", t, src(1,73,8), 118); S.notes("violins", t, src(2,73,8), 112); S.notes("celli", t, src(4,73,8), 104); ground(t, 8, 1.05, "drive"); chords(t, 8, 52, tr="organ")
for i in range(8):
    S.hits(t+4*i, "k 0 .5 1.5 2 2.5 3.5|s 1 3" + ("|c 0" if i % 4 == 0 else "")); S.hats(t+4*i, .25, 16, 100, 56, 4)
    c = [C(GRID[(2*i+h) % 8]) for h in (0,1)]
    for h in (0,1):
        for j, q in enumerate((2,1,0,1)): S.add("arp", t+4*i+2*h+j*.5, .4, c[h].up(62,3)[q], 84)
# 7 the wave stands up: the tune in long notes over Handel's surging bass
t = S.sec("wave", 8)
S.notes("violins", t, src(1,81,8), lambda x: 108 + x*.5); S.notes("lead", t, src(1,81,8), lambda x: 92 + x*.7); S.notes("celli", t, src(4,81,8), 116)
S.notes("piano", t+16, [(x, d, p + 12) for x, d, p in src(4,85,4)], 98); ground(t, 8, 1.03, "pulse")
for i in range(8): S.hits(t+4*i, "k 0 2|T .5 1 2.5 3|t 1.5 3.5", .82 + .03*i)
# 8 proud: the theme in G major, then back to minor
t = S.sec("proud", 8)
MJ = {10: 11, 3: 4, 8: 9, 5: 6}                                      # B flat->B, E flat->E, A flat->A, F->F sharp
th = src(1,1,4); mj = [(x, d, p - p % 12 + MJ.get(p % 12, p % 12)) for x, d, p in th]
for r, (n, ch, k) in enumerate(((mj, MAJ, 1.05), (th, GRID, .96))):
    q = t + 16*r
    S.notes("violins", q, [(x, d, p + 12 if p < 72 or r == 0 else p) for x, d, p in n] if r == 0 else n, 124*k); S.notes("lead", q, n, 116*k)
    S.notes("celli", q, [(x, d, p - 12) for x, d, p in n], 108*k); chords(q, 4, 96*k, ch, tr="organ"); chords(q, 4, 104*k, ch, .9, 62); ground(q, 4, k, "drive", ch); arps(q, 4, 96*k, ch)
    for i in range(4): S.hits(q+4*i, "k 0 .75 2 2.75|s 1 3|x 1 3" + ("|c 0" if i == 0 else "")); S.hats(q+4*i, .5, 8, 104, 60)
t = S.sec("ebb", 4)
S.notes("solo", t, src(1,93,4), lambda x: 104 - x*1.2); chords(t, 4, 70); ground(t, 2, .8, "hush"); S.hits(t, "b 0", .8)
S.save(H, "boss_shana", "Shana: Handel Passacaglia, boss remix", 112)

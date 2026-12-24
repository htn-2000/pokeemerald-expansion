"""The talk after the battle: Quoc and Shana make up. The apology from boss_parents as a gentle loop with no drums (both tunes public domain).
She sings alone, he answers, then both, and the last time they are in C major."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/../boss_parents"]
from parents_lib import *
S = Song(4, dict(solo=(40,112,-10,1), celli=(42,108,12,1), harp=(46,96,16,2), piano=(1,100,0,2), bass=(43,84,0,1), violins=(41,84,8,1)))
def bed(t, chs, k, roll):
    for i, n in enumerate(chs):
        c = C(n); u = c.up(55, 4); S.add("bass", t+2*i, 1.9, c.bass(36), 74*k)
        if roll:
            for j, q in enumerate((0,1,2,3)): S.add("harp", t+2*i+j*.5, .9, u[q], (82 if j == 0 else 66)*k)
        else:
            for p in u[:2]: S.add("piano", t+2*i, 1.9, p, 74*k)
low = lambda ns: [(x, d, p - 12) for x, d, p in ns]
q = slow(QUOC, .5)
t = S.sec("she", 4); S.notes("solo", t, low(SHANA), 96); bed(t, MIN, .9, False)
t = S.sec("he", 4); S.notes("celli", t, q, 108); bed(t, MIN, .95, True)
t = S.sec("both", 4); S.notes("solo", t, SHANA, 98); S.notes("celli", t, q, 108); bed(t, MIN, 1, True)
t = S.sec("home", 5); S.notes("solo", t, maj(SHANA), 104); S.notes("celli", t, maj(q), 114); bed(t, MAJ, 1.05, True)
for i, n in enumerate(MAJ): S.add("violins", t+2*i, 1.95, C(n).up(60, 1)[0], 70)
for j, p in enumerate((60, 64, 67, 72)): S.add("harp", t+16+j*.5, 2, p, 70 - 4*j)
S.add("bass", t+16, 3, 36, 66)
S.save(H, "parents_makeup", "Quoc and Shana make up", 84, group="custom_brothers")

"""Shared by boss_parents (the battle) and parents_makeup (the talk afterwards): both themes, cut so they fit each other.
Quoc: Rachmaninoff, Piano Concerto No. 2, first movement (1901). Shana: Handel, Passacaglia HWV 432 (1720). Both public domain.
Why they fit: Quoc's second melody at double speed and Handel's four bars walk down the same harmony, Cm Fm Bb Eb Ab Ddim G Cm.
One note gives way: his B flat becomes B natural in the seventh chord, which is the note that leads them home."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE + "/.."]
from boss_lib import *
import mido, midi_tool as mt
T, *_ = mt.load_notes(mido.MidiFile(HERE + "/../passacaglia/passacaglia-source.mid"))
def src(tr, b, n=1, sh=0): return [(s - (b-1)*4, e - s, p + sh) for s, e, p, *_ in T[tr] if (b-1)*4 - 1e-6 <= s < (b-1+n)*4 - 1e-6]
_s = open(HERE + "/../rach2/compose.py").read(); _g = {}
exec(_s[_s.index("A = \"\"\""):_s.index("INTRO = [")], _g)
A, ACH = _g["A"], [b.split() for b in _g["A_CH"].split("|")]
bars = lambda t: [x.strip() for x in t.replace("\n", " ").split("|")]
def mel(t, a, n): return "|".join("|".join(f"{p} {d}" for p, d in zip(b.split()[::2], b.split()[1::2])) for b in bars(t)[a:a+n]).replace("r ", "R ")
_q = "R 1|C4 1|D4 1|Eb4 1|F4 3|Eb4 1|D4 2|Eb4 1|F4 1|G4 4|G4 2|F4 1|G4 1|Ab4 1|F4 1|G4 1|Ab4 1|B4 1|Ab4 1|B4 2|C5 4"
QUOC = [(x, y - x, p) for x, y, p, _ in seq(_q, 0, 100)[0]]          # 8 bars, one chord a bar
SHANA = src(1, 1, 4, 5)                                               # 4 bars in C minor, one chord every half bar
UP = {10: 11, 3: 4, 8: 9}
maj = lambda ns: [(x, d, p - p % 12 + UP.get(p % 12, p % 12)) for x, d, p in ns]
slow = lambda ns, k=2: [(x*k, d*k, p) for x, d, p in ns]
MIN = ["Cm","Fm","Bb","Eb","Ab","Ddim","G7","Cm"]
MAJ = ["C","F","Bdim","Em","Am","Dm","G7","C"]

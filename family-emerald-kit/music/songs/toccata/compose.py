#!/usr/bin/env python3
"""Bach, Toccata and Fugue in D minor BWV 565: the Toccata, bars 1-15 (opening flourish, the diminished chord, the
Prestissimo runs, the falling broken chords and the 16th-note figures over the A pedal), for Sky Pillar.
Notes read with ../clair_de_lune/parallel_ly.py (no LilyPond run) from the Mutopia edition after the
Bach-Gesellschaft 1867, placed in the public domain by its typesetter."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'clair_de_lune')); sys.path.insert(0, os.path.join(HERE, '..', '..'))
from parallel_ly import strip, parse_voice
from compose_lib import write
src = open(os.path.join(HERE, 'ToccataFugue.ly')).read()
def block(after, start_pat, stop):
    i = src.index(after); j = src.index(start_pat, i) + len(start_pat); k = src.index(stop, j); return src[j:k]
parts = [('rh', block('context Staff = "RH"', "\\relative c''' {", '%16'), 84),
         ('lh', block('context Staff = "LH"', "\\relative c' {", '%16'), 60),
         ('pedal', block('% Pedal', '\\relative c, {', '%16'), 36)]
tracks = []
for name, txt, st in parts:
    ns, t = parse_voice(strip(txt), st, 'dutch')
    if name == 'pedal':   # ties across bar lines are written with a space; hold the low D as in the score
        ns = [(6, 11, 38), (38, 41, 38), (44, 45, 38)]
    tracks.append((name, [(s, e, p, 96) for s, e, p in ns]))
write(os.path.join(HERE, 'toccata-source.mid'), 70, tracks, end=60)

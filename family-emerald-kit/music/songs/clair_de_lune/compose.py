#!/usr/bin/env python3
"""Debussy, Clair de lune (Suite bergamasque, 1905; public domain), bars 1-26, for Mossdeep City.
Notes read with parallel_ly.py (no LilyPond run) from the Mutopia edition by Keith OHara after Fromont 1905,
placed in the public domain by the typesetter. Voices kept as written; very low octave doublings folded up."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..'))
from parallel_ly import parallel_blocks, parse_voice
from compose_lib import write
src = open(os.path.join(HERE, 'debussy_Ste_Bergamesq_Clair.ly')).read()
STARTS = [{'rhUpRed': 60, 'rhDownGreen': 60, 'lhUpBlue': 60, 'lhDownGrey': 60},
          {'rhUpRed': 72, 'rhDownGreen': 48, 'lhUpBlue': 60, 'lhDownGrey': 36}]
voices = {n: [] for n in STARTS[0]}
off = 0.0
for bi, (names, ch) in enumerate(parallel_blocks(src)):
    if bi > 1: break
    nb = len(ch[names[0]])
    for n in names:
        ns, t = parse_voice(' '.join(ch[n]), STARTS[bi][n])
        for s, e, p in ns:
            while p < 31: p += 12
            voices[n].append((s + off, e + off, p, 80))
    off += nb * 4.5
# The score doubles the tune in octaves from bar 15 (<f bf f'>): drop the upper octave so the melody line on top
# is the tune itself, not a shrill high copy (Heston 2026-12-02).
from collections import defaultdict
by_start = defaultdict(list)
for n in voices['rhUpRed']: by_start[n[0]].append(n)
keep = []
for st, ns in by_start.items():
    ps = [n[2] for n in ns]
    for n in ns:
        if n[2] - 12 in ps and n[2] == max(ps): continue
        keep.append(n)
voices['rhUpRed'] = sorted(keep)
write(os.path.join(HERE, 'clair-source.mid'), 50, [(n, voices[n]) for n in STARTS[0]], end=off)
print('beats', off)

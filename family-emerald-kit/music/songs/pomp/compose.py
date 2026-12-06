#!/usr/bin/env python3
"""Elgar, Pomp and Circumstance March No. 1, Op. 39 (1901; public domain): the trio tune ("Land of Hope and Glory")
for Ever Grande City. Melody and chord symbols from pomp-pdmx.abc (a CC0 MuseScore score from the PDMX dataset),
bars 41-64; the last 4-bar cadence, the voicing, march bass and the soft-then-grand form are Claude's."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import m, write
HERE = os.path.dirname(os.path.abspath(__file__))
abc = open(os.path.join(HERE, 'pomp-pdmx.abc')).read()
body = '\n'.join(l for l in abc.splitlines() if not re.match(r'^(%|[A-Z]:)', l))
bars = [b for b in body.split('|') if b.strip()]
SEMI = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}
def parse_bar(b):
    ch = re.findall(r'"([^"]*)"', b); b = re.sub(r'"[^"]*"', '', b)
    notes, t = [], 0.0
    for acc, l, o, d in re.findall(r"([_^=]*)([A-Ga-gz])([,']*)(\d*)", b):
        dur = (int(d) if d else 1) / 4.0
        if l != 'z':
            p = 60 + SEMI[l.lower()] + (12 if l.islower() else 0) + 12 * o.count("'") - 12 * o.count(',') + acc.count('^') - acc.count('_')
            notes.append((t, dur, p))
        t += dur
    return (ch[0] if ch else None), notes
tune = [parse_bar(b) for b in bars[40:64]]
tune += [('C', [(0, 2, m('C5'))]), ('D7', [(0, .5, m('B4')), (.5, .5, m('C5')), (1, 1, m('D5'))]),
         ('G', [(0, 2, m('G4'))]), ('G', [(0, 1.5, m('G4'))])]
CH = {'G': ('G', 'G3 B3 D4'), 'D7': ('D', 'F#3 C4 D4'), 'D': ('D', 'F#3 A3 D4'), 'Em': ('E', 'G3 B3 E4'),
      'Em7': ('E', 'G3 B3 D4'), 'C': ('C', 'G3 C4 E4'), 'A7': ('A', 'G3 C#4 E4'), 'Bm': ('B', 'F#3 B3 D4'),
      'Am7': ('A', 'G3 C4 E4'), 'G7': ('G', 'F3 B3 D4')}
mel, strings, brass, bass, timp, organ = [], [], [], [], [], []
for rep in range(2):
    for i, (c, ns) in enumerate(tune):
        t0 = rep * 56 + i * 2
        for s, d, p in ns:
            (mel if rep == 0 else brass).append((t0 + s, t0 + s + d, p - (12 if rep == 0 else 0), 84 if rep == 0 else 104))
            if rep == 1: mel.append((t0 + s, t0 + s + d, p, 96))
        root, chord = CH[c or 'G']
        r = m(root + '2'); r = r + 12 if r < m('C2') else r
        bass.append((t0, t0 + .9, r, 88)); bass.append((t0 + 1, t0 + 1.9, r + 7 if root not in ('A', 'B') else r - 5, 76))
        for n in chord.split():
            (strings if rep == 0 else organ).append((t0, t0 + 1.95, m(n), 62 if rep == 0 else 80))
        if rep == 1 and i % 2 == 0: timp.append((t0, t0 + .6, r if r < m('A2') else r - 12, 96))
    timp += [(rep * 56 + 54 + k * .25, rep * 56 + 54.25 + k * .25, m('D2'), 60 + 6 * k) for k in range(8)] if rep == 0 else []
write(os.path.join(HERE, 'pomp-source.mid'), 72,
      [('melody', mel), ('brass', brass), ('strings', strings), ('organ', organ), ('bass', bass), ('timp', timp)], end=112)
print('bars', len(tune))

#!/usr/bin/env python3
"""Grieg, Peer Gynt Suite No. 1, Op. 46: I. Morning Mood (1875/1888, public domain), for Fortree City.
Melody written out by Claude from the public-domain tune (flute and oboe trading the dawn phrase in E major,
again in G-sharp minor, then the strings in E). Harmony, drone and form simplified by Claude. 1 beat = 1 eighth."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import m, seq, write
HERE = os.path.dirname(os.path.abspath(__file__))
MAJ = "B5 1|G#5 1|F#5 1|E5 1|F#5 1|G#5 1|B5 1|G#5 1|F#5 1|E5 1|F#5 .5|G#5 .5|F#5 .5|G#5 .5|B5 1|G#5 1|B5 1|C#6 1|G#5 1|C#6 1|B5 1|G#5 1|F#5 1|E5 2|R 1"
MIN = "D#6 1|B5 1|A#5 1|G#5 1|A#5 1|B5 1|D#6 1|B5 1|A#5 1|G#5 1|A#5 .5|B5 .5|A#5 .5|B5 .5|D#6 1|B5 1|D#6 1|E6 1|B5 1|E6 1|D#6 1|B5 1|A#5 1|G#5 2|R 1"
def down(s, k): return '|'.join((t if t.startswith('R') else (lambda n, d: f"{n[:-1]}{int(n[-1]) - k} {d}")(*t.split())) for t in s.split('|'))
flute, oboe, strings, pad, bass, harp = [], [], [], [], [], []
flute += seq(MAJ, 0, 92)[0]
oboe += seq(down(MAJ, 1), 24, 88)[0]
flute += seq(MIN, 48, 94)[0]
oboe += seq(down(MIN, 1), 72, 90)[0]
strings += seq(down(MAJ, 1), 96, 104)[0]
strings += seq("B4 6|E4 6", 120, 96)[0]
E = ['E3', 'B3', 'G#4']; CSM = ['C#3', 'G#3', 'E4']; GSM = ['G#3', 'D#4', 'B4']; EE = ['E3', 'G#3', 'B3']
CH = [E, E, E, E, E, E, E, E, GSM, GSM, GSM, GSM, GSM, GSM, GSM, GSM, E, E, E, E, E, E]
CH[2] = CH[6] = CH[18] = None   # bar 3 of each phrase: E then C#m
for bar in range(22):
    t = bar * 6
    chord = CH[bar]
    if chord is None:
        parts = [(t, 3, E), (t + 3, 3, CSM)]
    else:
        parts = [(t, 6, chord)]
    for s, d, ch in parts:
        for n in ch: pad.append((s, s + d - .1, m(n), 58 if bar < 16 else 74))
        for k in range(int(d)): harp.append((s + k, s + k + .9, m(ch[k % 3]) + 12, 60))
    root = 'G#1' if CH[bar] is GSM else 'E2'
    bass.append((t, t + 5.8, m(root), 76 if bar < 16 else 92))
# Claude's extension: the dawn phrase moves to B major (cellos, low strings), the flute answers it in B up high,
# then flute and strings together in E and a short held E-major close before the loop
def tr(notes, k): return [(a, b, p + k, v) for a, b, p, v, *_ in notes]
strings += tr(seq(down(MAJ, 1), 132, 100)[0], -5)            # B major, strings
flute += tr(seq(MAJ, 156, 90)[0], -5)                         # B major, flute answers
flute += seq(MAJ, 180, 100)[0]; strings += seq(down(MAJ, 1), 180, 96)[0]   # tutti in E
flute += seq("B5 3|G#5 3|E5 6", 204, 88)[0]
B = ['B2', 'F#3', 'D#4']; GSB = ['G#2', 'D#3', 'B3']
EXT = [B, B, (B, GSB), B, B, B, (B, GSB), B, E, E, (E, CSM), E, E, E]
for i, chord in enumerate(EXT):
    t = 132 + i * 6
    parts = [(t, 3, chord[0]), (t + 3, 3, chord[1])] if isinstance(chord, tuple) else [(t, 6, chord)]
    for s0, d, ch in parts:
        for n in ch: pad.append((s0, s0 + d - .1, m(n), 66 if i < 8 else 76))
        for k in range(int(d)): harp.append((s0 + k, s0 + k + .9, m(ch[k % 3]) + 12, 60))
    root = 'B1' if chord is B or (isinstance(chord, tuple) and chord[0] is B) else 'E2'
    bass.append((t, t + 5.8, m(root), 84 if i < 8 else 92))
END = 216
write(os.path.join(HERE, 'morning-source.mid'), 132,
      [('flute', flute), ('oboe', oboe), ('strings', strings), ('pad', pad), ('harp', harp), ('bass', bass)], end=END)
print('end', END)

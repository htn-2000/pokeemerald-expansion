#!/usr/bin/env python3
"""Rimsky-Korsakov, Scheherazade Op. 35 (1888, public domain), I. "The Sea and Sinbad's Ship".
The Sultan/sea theme and Scheherazade's violin theme are from the PD score as quoted on Wikipedia (CC BY-SA music
examples); the rolling 6/4 cello waves, harmony, the second statement and the loop are Claude's battle arrangement
for the admin Tracey. 1 beat = 1 quarter, 6 beats per bar."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import m, seq, write
HERE = os.path.dirname(os.path.abspath(__file__))
theme, waves, horn, bass, timp, solo, harp = [], [], [], [], [], [], []
def wave(t0, chord, bars, vel=76):
    """rising-and-falling eighth-note arpeggio over one 6/4 bar, like the cellos' sea swell"""
    r, th, fi = chord
    up = [m(r + '2'), m(fi + '2'), m(r + '3'), m(th + '3'), m(fi + '3'), m(r + '4')]
    pat = up + up[::-1]
    for b in range(bars):
        for k in range(12):
            waves.append((t0 + b * 6 + k * .5, t0 + b * 6 + k * .5 + .5, pat[k], vel + (8 if k == 0 else 0)))
        bass.append((t0 + b * 6, t0 + b * 6 + 6, m(r + '1') + (12 if m(r + '1') < 33 else 0), 90))
# Sultan / sea theme, Wikipedia's "I. Largo e maestoso" incipit, stretched into 6/4 bars
SEA = "E3 3|B2 3|D3 4|C3 .667|B2 .667|C3 .666|C3 5|G2 1|A#2 3|F#2 3|R 6"
t = 0
# A: theme in the brass over E-minor/C/F# waves (6 bars)
th1, _ = seq(SEA, 0, 110); theme += th1
for b, c in enumerate([('E','G','B'), ('E','G','B'), ('C','E','G'), ('F#','A#','C#'), ('F#','A#','C#'), ('B','D#','F#')]):
    wave(b * 6, c, 1)
    timp.append((b * 6, b * 6 + .5, m('E2') if b < 3 else m('F#2'), 100))
# B: the same theme a third higher (G), more strings (6 bars)
th2, _ = seq(SEA.replace('E3', 'G3').replace('B2', 'D3').replace('D3 4', 'F3 4').replace('C3', 'Eb3').replace('G2', 'Bb2').replace('A#2', 'C#3').replace('F#2', 'A2'), 36, 112)
theme += th2
for b, c in enumerate([('G','B','D'), ('G','B','D'), ('Eb','G','Bb'), ('A','C#','E'), ('A','C#','E'), ('B','D#','F#')]):
    wave(36 + b * 6, c, 1, 82)
    timp.append((36 + b * 6, 36 + b * 6 + .5, m('G2') if b < 3 else m('A2'), 104))
horn += [(36, 42, m('B3'), 74), (42, 48, m('D4'), 74), (48, 54, m('G3'), 74), (54, 66, m('C#4'), 78)]
# C: Scheherazade's solo violin over harp chords (2 bars), then the swell rebuilds on B7 to loop (2 bars)
SOLO = "E6 1.5|D6 .167|E6 .167|D6 .166|C6 .167|D6 .167|C6 .166|B5 .167|C6 .167|B5 .166|A5 .167|C6 .167|E6 .166|G6 .167|F#6 .167|E6 .166|E6 3"
so, t2 = seq(SOLO, 72, 92); solo += so
so2, t3 = seq(SOLO.replace('E6 3', 'B5 3'), 78, 92); solo += [(s, e, n - 12 + 0, v) for s, e, n, v in so2]
for b, ch in enumerate([['A3', 'E4', 'A4', 'C5', 'E5'], ['A3', 'E4', 'F#4', 'C5', 'E5']]):
    t = 72 + b * 6
    harp.extend((t + k * .25, t + k * .25 + 1.5, m(n), 70) for k, n in enumerate(ch))
    harp.extend((t + 3 + k * .25, t + 3 + k * .25 + 1.5, m(n), 62) for k, n in enumerate(ch))
    bass.append((t, t + 6, m('A1') + 12, 70))
wave(84, ('B', 'D#', 'F#'), 2, 84)
horn += [(84, 96, m('A3'), 84), (84, 96, m('D#4'), 80)]
timp.extend((90 + k * .25, 90.25 + k * .25, m('B2'), 64 + 2 * k) for k in range(24))
END = 96
write(os.path.join(HERE, 'scheherazade-source.mid'), 150,
      [('theme', theme), ('waves', waves), ('horn', horn), ('solo', solo), ('harp', harp), ('bass', bass), ('timp', timp)], end=END)
print('end', END)

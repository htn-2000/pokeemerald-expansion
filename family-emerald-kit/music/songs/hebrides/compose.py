#!/usr/bin/env python3
"""Mendelssohn, The Hebrides (Fingal's Cave) Overture Op. 26 (1830/1833, public domain), opening bars 1-13.
Melody read by Claude from the opening theme (checked by eye against a piano reduction of the PD score);
the harmony, harp, pad, bass and loop ending are Claude's arrangement for the Team Aqua encounter jingle."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import m, seq, write
HERE = os.path.dirname(os.path.abspath(__file__))
MEL = """R .5|F#4 .5|D4 .5|C#4 .25|D4 .25|B3 1|F#4 1|
R .5|F#4 .5|D4 .5|C#4 .25|D4 .25|B3 1|F#4 1|
R .5|A4 .5|F#4 .5|E4 .25|F#4 .25|D4 1|A3 1|
R .5|A4 .5|F#4 .5|E4 .25|F#4 .25|D4 1|A3 1|
R .5|C#5 .5|A4 .5|G#4 .25|A4 .25|F#4 1|C#4 1|
R .5|C#5 .5|A4 .5|G#4 .25|A4 .25|F#4 1|C#4 1|
R .5|F#4 .5|B3 .5|D#4 .5|F#4 .5|B4 .25|A4 .25|G4 .25|A4 .25|F#4 .25|G4 .25|
E4 .5|B3 .5|E4 1.25|F#4 .25|E4 .25|F#4 .25|G4 .25|F#4 .25|G4 .25|E4 .25|
D4 .25|C#4 .25|B3 .25|C#4 .25|D4 .25|B3 .25|E4 .25|B3 .25|D4 .25|E4 .25|F#4 .25|B4 .25|D5 .25|B4 .25|F#4 .25|E4 .25|
D4 .25|C#4 .25|B3 .25|C#4 .25|D4 .25|B3 .25|E4 .25|B3 .25|D4 .25|E4 .25|F#4 .25|B4 .25|D5 .25|B4 .25|F#4 .25|E4 .25|
D4 .25|A3 .25|F#4 .25|A3 .25|D4 .25|A3 .25|E4 .25|A3 .25|F#4 .25|A4 .25|F#4 .25|E4 .25|D4 .25|A4 .25|F#4 .25|E4 .25|
D4 .25|A3 .25|F#4 .25|A3 .25|D4 .25|A3 .25|E4 .25|A3 .25|F#4 .25|A4 .25|F#4 .25|E4 .25|D4 .25|E4 .25|D4 .25|E4 .25|
F#4 .5|R .5|A#3 .5|C#4 .5|E4 .5|F#4 .5|A#4 .5|C#5 .5"""
mel, END = seq(MEL, 0, 92)
# one chord per bar (root, chord tones)
BARS = ['Bm','Bm','D','D','F#m','F#m','B','Em','Bm','Em','D','D','F#']
CH = {'Bm':['B','D','F#'],'D':['D','F#','A'],'F#m':['F#','A','C#'],'B':['B','D#','F#'],'Em':['E','G','B'],'F#':['F#','A#','C#']}
pad, harp, bass, cello = [], [], [], []
for b, c in enumerate(BARS):
    t = b * 4; r, th, fi = CH[c]
    root = m(r + '2'); root += 12 if root < 40 else 0
    bass += [(t + k, t + k + .9, root, 84 if k % 2 == 0 else 70) for k in range(4)]   # restless pulse for an encounter
    pad.append((t, t + 4, m(th + '4') if m(th + '4') < 70 else m(th + '3'), 62))
    arp = [root + 12, m(fi + '3'), m(th + '4') if m(th + '4') < 68 else m(th + '3'), m(fi + '3')]
    harp += [(t + k * .5, t + k * .5 + .75, arp[k % 4], 66 - (0 if k % 4 == 0 else 8)) for k in range(8)]
cello = [(s, e, n - 12, v - 6) for s, e, n, v in mel]      # violas/cellos sound it an octave down in the orchestra
write(os.path.join(HERE, 'hebrides-source.mid'), 84,
      [('melody', mel), ('cello', cello), ('pad', pad), ('harp', harp), ('bass', bass)], end=END)
print('end beat', END)

#!/usr/bin/env python3
"""Holst, The Planets, VII. Neptune, the Mystic (1914-16, published 1921; public domain in the US).
No open score was reachable from the cloud, so this is written by Claude in Neptune's style rather than read
from the score: 5/4, the shimmering E minor / G-sharp minor chord pair that Neptune is built on, a rocking
flute line, harp ripples, and the wordless chorus alternating two chords and fading away at the end."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import m, seq, write
HERE = os.path.dirname(os.path.abspath(__file__))
EM = ['E3', 'G3', 'B3']; GSM = ['G#3', 'B3', 'D#4']
flute, harp, strings, low, choir = [], [], [], [], []
BAR = 5
def harp_bar(t, ch, up, vel):
    ns = [m(n) + up for n in ch] + [m(ch[0]) + up + 12, m(ch[1]) + up + 12]
    for k in range(10):   # eighth-note ripple up and down
        n = (ns + ns[-2:0:-1])[k % 8]
        harp.append((t + k * .5, t + k * .5 + .45, n, vel))
# section 1 (bars 1-8): harp ripples alternating the two chords, strings hold them, low E pedal
for b in range(8):
    t = b * BAR; ch = EM if b % 2 == 0 else GSM
    harp_bar(t, ch, 12, 54 + 2 * b)
    for n in ch: strings.append((t, t + BAR - .1, m(n) + 12, 50 + 2 * b))
    low.append((t, t + BAR - .1, m('E2'), 60))
# flute (bars 3-8): rocking line over the chords
flute += seq("""B5 1.5|G5 .5|E5 1|G5 1|B5 1
D#6 1.5|B5 .5|G#5 1|B5 1|D#6 1
E6 2|D#6 1|B5 2
G5 2.5|G#5 2.5
B5 1.5|C6 .5|B5 1|G5 1|E5 1
G#5 1|B5 1|D#5 3""", 2 * BAR, 78)[0]
# section 2 (bars 9-16): strings rise slowly, harp higher and softer, flute answers low
for b in range(8):
    t = 40 + b * BAR; ch = EM if b % 2 == 0 else GSM
    harp_bar(t, ch, 24, 46)
    low.append((t, t + BAR - .1, m('E2') if b < 6 else m('C#2'), 56))
strings += seq("""E4+B4 5|G#4+D#5 5|G4+E5 5|G#4+D#5 5|A4+E5 5|B4+F#5 5|C5+G5 5|B4+F#5 5""", 40, 62)[0]
flute += seq("""R 10|B4 2|G4 1|E4 2|D#5 2|B4 1|G#4 2|R 10|E5 2.5|D#5 2.5|C5 2.5|B4 2.5""", 40, 70)[0]
# section 3 (bars 17-26): wordless chorus alternates the two chords, everything thins and fades
CA = ['E4', 'G4']; CB = ['G#4', 'D#5']
for b in range(10):
    t = 80 + b * BAR; v = 76 - b * 5
    for n in (CA if b % 2 == 0 else CB): choir.append((t, t + BAR - .2, m(n), v))
    if b < 8: harp_bar(t, EM if b % 2 == 0 else GSM, 24, 40 - b * 2)
    low.append((t, t + BAR - .1, m('E2'), max(30, 54 - b * 3)))
END = 130
write(os.path.join(HERE, 'neptune-source.mid'), 60,
      [('flute', flute), ('harp', harp), ('strings', strings), ('low', low), ('choir', choir)], end=END)
print('end', END)

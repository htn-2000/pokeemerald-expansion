#!/usr/bin/env python3
"""Rachmaninoff, Piano Concerto No. 3 in D minor Op. 30 (1909, public domain in the US), finale (Alla breve).
The opening chord theme of the finale (6 half-bars) is from the PD score as quoted on Wikipedia (CC BY-SA music
example); the orchestral pulse, the continuation, the G-minor sequence and the turnaround are Claude's arrangement
for the admin Tomas's battle. 1 beat = 1 quarter."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import m, seq, write
HERE = os.path.dirname(os.path.abspath(__file__))
mel, chords, horn, bass, timp, pulse = [], [], [], [], [], []
# theme: (melody top note, chord under it) per half-bar = (dotted quarter, eighth)
THEME = [('F5','D5 A4 F4','E5','E5 A4 G4'), ('D5','D5 A4 F4','C#5','C#5 A4 G4'), ('D5','D5 A4 G4','E5','E5 A4 G4'),
         ('D5','D5 A4 F4','E5','E5 D5 A4'), ('F5','F5 D5 A4','E5','E5 D5 A4'), ('F5','F5 D5 B4','D5','D5 B4 A4')]
CONT  = [('G5','G5 D5 Bb4','F5','F5 D5 Bb4'), ('E5','E5 C#5 A4','D5','D5 A4 F4'), ('C#5','C#5 G4 E4','D5','D5 A4 F4'),
         ('E5','E5 C#5 G4','A4','A4 E4 C#4')]
ROOTS = ['D','A','D','D','D','B','G','A','A','A']        # bass per half-bar (theme + continuation)
def phrase(t0, rows, roots, tr=0, vel=104):
    for i, (n1, c1, n2, c2) in enumerate(rows):
        t = t0 + i * 2
        mel.append((t, t + 1.5, m(n1) + tr, vel)); mel.append((t + 1.5, t + 2, m(n2) + tr, vel - 10))
        for n in c1.split()[1:]: chords.append((t, t + 1.4, m(n) + tr, vel - 14))
        for n in c2.split()[1:]: chords.append((t + 1.5, t + 1.95, m(n) + tr, vel - 20))
        r = m(roots[i] + '2') + tr
        bass.append((t, t + .5, r, 96)); bass.append((t + .5, t + 1, r + 12, 80)); bass.append((t + 1, t + 2, r + 7, 84))
        pulse.extend((t + k * .5, t + k * .5 + .4, r + 12 + (7 if k % 2 else 0), 70) for k in range(4))
        if i % 2 == 0: timp.append((t, t + .5, m('D2') + (tr % 12 if tr < 6 else tr - 12), 100))
# intro: 4 bars of driving repeated D-minor eighths (strings + timpani), brass stabs
for b in range(4):
    t = b * 4
    pulse.extend((t + k * .5, t + k * .5 + .4, m('D3') if k % 2 == 0 else m('A3'), 78 + 3 * b) for k in range(8))
    bass.extend((t + k, t + k + .5, m('D2'), 90) for k in range(4))
    timp.extend((t + k, t + k + .4, m('D2') if k != 3 else m('A2'), 92) for k in range(4))
    if b % 2 == 1: chords += [(t + 3, t + 3.9, m(n), 96) for n in ('D4', 'F4', 'A4')]
horn += [(12, 16, m('A3'), 84), (12, 16, m('E4'), 80)]
t = 16
phrase(t, THEME + CONT, ROOTS); t += 20
phrase(t, THEME[:4], ['G','D','G','G'], tr=5, vel=108); t += 8               # sequence up a fourth (G minor)
# turnaround: chromatic climb to the dominant, horns hold A
TURN = "Bb5 1|A5 1|G5 1|F5 1|E5 1|F5 1|G5 1|A5 1|C#5 2|E5 2|A5 4"
tn, t2 = seq(TURN, t, 110); mel += tn
for k, r in enumerate(['G2','G2','C2','C2','A1','A1','A1','A1']):
    bass.append((t + k * 2, t + k * 2 + 1, m(r), 96)); bass.append((t + k * 2 + 1, t + k * 2 + 2, m(r) + 12, 84))
horn += [(t, t + 4, m('D4'), 88), (t + 4, t + 8, m('E4'), 90), (t + 8, t + 16, m('E4'), 96), (t + 8, t + 16, m('C#4'), 90)]
timp.extend((t + 12 + k * .25, t + 12.25 + k * .25, m('A2'), 70 + 3 * k) for k in range(16))
END = t2
write(os.path.join(HERE, 'rach3-source.mid'), 168,
      [('melody', mel), ('chords', chords), ('horn', horn), ('pulse', pulse), ('bass', bass), ('timp', timp)], end=END)
print('end', END)

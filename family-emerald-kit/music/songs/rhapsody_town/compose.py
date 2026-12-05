#!/usr/bin/env python3
"""Gershwin, Rhapsody in Blue (1924, public domain in the US since 2020): relaxed town version.
Same Commons PD MIDI excerpts as songs/rhapsody (George Gershwin, PD) plus RiB_Violin_Thema (bars 321-326, the
love theme). Joined at a slower swing; stride/walking bass, comping, turnarounds, brushes by Claude."""
import os, sys
import mido
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import m, seq, write
from midi_tool import load_notes
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'rhapsody')
def src(name): return load_notes(mido.MidiFile(os.path.join(SRC, 'File_RiB_%s.mid' % name)))[0]
piano, trumpet, sax, strings, comp, bass = [], [], [], [], [], []
def put(dst, notes, off, tr=0, vel=None, lo=None, hi=None, scale=1.0):
    for s, e, p, v, *_ in notes:
        if (lo is not None and s < lo) or (hi is not None and s >= hi): continue
        dst.append((s * scale + off, e * scale + off, p + tr, vel or v))
def stride(t0, chords, vel=72):
    for i, (r, ch) in enumerate(chords):
        t = t0 + i * 2
        bass.append((t, t + .9, m(r), 90)); bass.append((t + 1, t + 1.9, m(r) + 7, 74))
        for n in ch: comp.append((t + 1, t + 1.5, m(n), vel))
# intro (once): clarinet trill and run on piano, soft
for s, e, p, v, *_ in src('Triller')[1]:
    s2 = (s - 1) * 0.5 if s < 4 else 1.5 + (s - 4) * 1.15
    piano.append((s2, s2 + (0.12 if p != m('Bb5') else 3.5), p, 86))
bass += [(4, 6, m('Bb1'), 90), (7, 8, m('C2'), 84)]
strings += [(4, 8, m(n), 70) for n in ('D4', 'F4', 'Ab4')]
# A: ritornello (8..40)
A0 = 8; R = src('Thema4')
put(piano, R[1], A0 - 1, vel=92)
put(strings, R[3], A0 - 1, vel=70)
put(comp, R[2], A0 - 1, vel=72)
for s, e, p, v, *_ in R[4]:
    (bass if p < m('C3') else strings).append((s + A0 - 1, e + A0 - 1, p, 76))
bass += [(A0 + 28, A0 + 29, m('G2'), 86), (A0 + 29, A0 + 30, m('Ab2'), 80), (A0 + 30, A0 + 31, m('A2'), 82), (A0 + 31, A0 + 32, m('D2'), 88)]
comp += [(A0 + 30, A0 + 32, m(n), 74) for n in ('C4', 'F#4')]
# B: trumpet tune (40..56), muted trumpet feel
B0 = A0 + 32; Q = src('Trumpet_Trombone2')
put(trumpet, Q[1], B0 - 1, vel=90); put(trumpet, Q[3], B0 - 1, tr=12, vel=86)
stride(B0, [('G2', ['F3', 'B3']), ('G2', ['F3', 'B3']), ('G2', ['F3', 'B3']), ('A2', ['G3', 'C#4']),
            ('D2', ['C4', 'F#4']), ('D2', ['C4', 'F#4']), ('D2', ['C4', 'F#4']), ('G2', ['F3', 'B3'])])
# C: sax soli (56..68) + turnaround to the love theme key (68..72): C#7
C0 = B0 + 16; S = src('Saxes')
put(sax, S[1], C0 - 1, vel=88)
for s, e, p, v, *_ in S[4]:
    if p >= m('D5'): comp.append((s + C0 - 1, s + C0 - 1 + .5, p - 12, 68))
for i, r in enumerate(['G2', 'D2', 'G2', 'D2', 'G#2', 'D2', 'G#2', 'D2', 'D2', 'A2', 'D2', 'F#2']):
    bass.append((C0 + i, C0 + i + .8, m(r), 86))
T1 = C0 + 12
sax += seq("E5 .5|D5 .5|C#5 .5|B4 .5|G#4 1|F4 1", T1, 84)[0]
bass += [(T1 + k, T1 + k + .8, m(r), 86) for k, r in enumerate(['C#2', 'G#2', 'C#2', 'B1'])]
comp += [(T1 + k, T1 + k + .5, m(n), 66) for k in (1, 3) for n in ('F3', 'B3')]
# D: love theme (72..100), strings + piano
D0 = T1 + 4; V = src('Violin_Thema')
put(piano, V[1], D0 - 1, tr=-12, vel=90)
put(strings, V[2], D0 - 1, tr=-12, vel=74)
for ti in (5,):
    for s, e, p, v, *_ in V[ti]:
        if p < m('C3'): bass.append((s + D0 - 1, e + D0 - 1, p, 80))
for ti in (9, 12):
    put(comp, V[ti], D0 - 1, vel=64)
# turnaround back to the ritornello (F, with C bass): G7 -> C7
T2 = D0 + 28
piano += seq("F#4 .5|G4 .5|A4 .5|B4 .5|C5 .5|Bb4 .5|G4 .5|E4 .5", T2, 84)[0]
bass += [(T2 + k, T2 + k + .8, m(r), 86) for k, r in enumerate(['G2', 'D2', 'C2', 'C#2'])]
comp += [(T2 + 1, T2 + 1.5, m(n), 66) for n in ('F3', 'B3')] + [(T2 + 3, T2 + 3.5, m(n), 66) for n in ('E3', 'Bb3')]
# second chorus (Claude's extension): ritornello again with the sax on the tune, then the trumpet tune on piano,
# then the same G7 -> C7 turnaround back to the loop point (beat 8)
def again(lo, hi, off, swap=None):
    for name, lst in (('piano', piano), ('trumpet', trumpet), ('sax', sax), ('strings', strings), ('comp', comp), ('bass', bass)):
        dst = swap.get(name, lst) if swap else lst
        dst += [(s + off, e + off, p, v) for s, e, p, v in [n[:4] for n in lst] if lo <= s < hi]
A2 = T2 + 4
again(A0, B0, A2 - A0, {'piano': sax})
B2 = A2 + 32
again(B0, C0, B2 - B0, {'trumpet': piano})
again(T2, T2 + 4, B2 + 16 - T2)
END = B2 + 20
write(os.path.join(HERE, 'rhapsody-town-source.mid'), 104,
      [('piano', piano), ('trumpet', trumpet), ('sax', sax), ('strings', strings), ('comp', comp), ('bass', bass)], end=END)
print('end', END)

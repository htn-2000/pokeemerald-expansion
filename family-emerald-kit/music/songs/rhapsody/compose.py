#!/usr/bin/env python3
"""Gershwin, Rhapsody in Blue (1924, public domain in the US since 2020), battle medley for Elite Four TATE.
Notes from Wikimedia Commons public-domain MIDI excerpts (George Gershwin, PD): RiB_Triller (opening trill + run),
RiB_Thema4 (bars 49-54 ritornello), RiB_Trumpet_Trombone2 (bars 132-135), RiB_Saxes (bars 201-203).
Joined at one tempo; stride bass, comping harmonies, the turnarounds and drums are Claude's arrangement."""
import os, sys
import mido
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import m, seq, write
from midi_tool import load_notes
HERE = os.path.dirname(os.path.abspath(__file__))
def src(name):
    return load_notes(mido.MidiFile(os.path.join(HERE, 'File_RiB_%s.mid' % name)))[0]
lead, counter, comp, bass = [], [], [], []
def put(dst, notes, off, tr=0, vel=None, lo=None, hi=None):
    for s, e, p, v, *_ in notes:
        if lo is not None and s < lo: continue
        if hi is not None and s >= hi: continue
        dst.append((s + off, e + off, p + tr, vel or v))
def stride(t0, chords, vel=84):
    """chords: list of (root 'G2', [chord notes]) per 2 beats: root on 1, chord on 2 (oom-pah)."""
    for i, (r, ch) in enumerate(chords):
        t = t0 + i * 2
        bass.append((t, t + .9, m(r), 96)); bass.append((t + 1, t + 1.9, m(r) + 7, 80))
        for n in ch: comp.append((t + 1, t + 1.6, m(n), vel))
# --- intro (8 beats): the clarinet trill and run up to Bb, then the band hits
T = src('Triller')
for s, e, p, v, *_ in T[1]:
    s2 = (s - 1) * (0.5 if s < 4 else 0.9) + (0 if s < 4 else -1.5 + 1.5)  # trill squeezed to 1.5 beats
    s2 = (s - 1) * 0.5 if s < 4 else 1.5 + (s - 4) * 1.15
    e2 = s2 + (0.12 if p != m('Bb5') else 3.5)
    lead.append((s2, e2, p, 100))
bass += [(4, 5, m('Bb1'), 110), (6.5, 7, m('C2'), 96), (7, 8, m('C2'), 104)]
comp += [(4, 6, m(n), 96) for n in ('D4', 'F4', 'Ab4')] + [(6.5, 8, m(n), 100) for n in ('E4', 'Bb4')]
counter += seq("R 4|F3 .5|G3 .5|Ab3 .5|A3 .5|Bb3 .5|B3 .5|C4 1", 0, 90)[0]
# --- A: ritornello bars 49-54 (source beat 1 -> 8), 28 beats + turnaround to 32
A0 = 8
R = src('Thema4')
put(lead, R[1], A0 - 1, hi=21); put(lead, R[1], A0 - 1, lo=21)
put(counter, R[3], A0 - 1)
put(comp, R[2], A0 - 1)
for s, e, p, v, *_ in R[4]:
    (bass if p < m('C3') else comp).append((s + A0 - 1, e + A0 - 1, p, v))
bass += [(A0 + 28, A0 + 29, m('G2'), 96), (A0 + 29, A0 + 30, m('Ab2'), 90), (A0 + 30, A0 + 31, m('A2'), 92), (A0 + 31, A0 + 32, m('D2'), 100)]
comp += [(A0 + 30, A0 + 32, m(n), 90) for n in ('C4', 'F#4')]
# --- B: trumpet then trombone (bars 132-135), 16 beats, G7 / A7 / D7 stride
B0 = A0 + 32
Q = src('Trumpet_Trombone2')
put(lead, Q[1], B0 - 1, tr=12); put(lead, Q[3], B0 - 1)
put(counter, Q[1], B0 - 1 + 8, tr=-5)           # trumpet answers under the trombone, a 4th down
stride(B0, [('G2', ['F3', 'B3']), ('G2', ['F3', 'B3']), ('G2', ['F3', 'B3']), ('A2', ['G3', 'C#4']),
            ('D2', ['C4', 'F#4']), ('D2', ['C4', 'F#4']), ('D2', ['C4', 'F#4']), ('G2', ['F3', 'B3'])])
# --- C: sax soli (bars 201-203) with the band's chords, 12 beats + C7 turnaround (4)
C0 = B0 + 16
S = src('Saxes')
put(lead, S[1], C0 - 1, tr=12); put(counter, S[2], C0 - 1)
for s, e, p, v, *_ in S[4]:
    if p >= m('D5'): comp.append((s + C0 - 1, s + C0 - 1 + .5, p - 12, 80))
for i, r in enumerate(['G2', 'D2', 'G2', 'D2', 'G#2', 'D2', 'G#2', 'D2', 'D2', 'A2', 'D2', 'F#2']):
    bass.append((C0 + i, C0 + i + .8, m(r), 94))
END = C0 + 16
lead += seq("C5 .5|Bb4 .5|G4 .5|E4 .5|F4 1|E4 .5|C4 .5", C0 + 12, 104)[0]
bass += [(C0 + 12, C0 + 13, m('C2'), 100), (C0 + 13, C0 + 14, m('G2'), 86), (C0 + 14, C0 + 15, m('C2'), 96), (C0 + 15, C0 + 16, m('C#2'), 90)]
comp += [(C0 + 12 + k, C0 + 12.6 + k, m(n), 84) for k in (1, 3) for n in ('E3', 'Bb3')]
write(os.path.join(HERE, 'rhapsody-source.mid'), 132,
      [('lead', lead), ('counter', counter), ('comp', comp), ('bass', bass)], end=END)
print('end', END)

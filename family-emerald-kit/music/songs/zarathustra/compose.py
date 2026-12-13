#!/usr/bin/env python3
"""Richard Strauss, Also sprach Zarathustra, Op. 30 (1896; public domain in the US): the 'Sunrise' introduction.
Written out by Claude from the public-domain work (no open score reachable): low C organ pedal, the trumpet
C-G-C call three times, the major/minor chord answers, the timpani C-G hammering, and the final climb to C major."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import m, seq, write
HERE = os.path.dirname(os.path.abspath(__file__))
trumpet, brass, organ, timp, strings = [], [], [], [], []
def call(t0, vel):
    trumpet.extend(seq(f"C4 2 {vel}|G4 2 {vel}|C5 3 {vel+8}", t0)[0])
def chord(t, d, notes, vel, dst=None):
    for n in notes: (dst if dst is not None else brass).append((t, t + d, m(n), vel))
def hammer(t0, vel, n=9):
    for k in range(n):
        timp.append((t0 + k * .5, t0 + k * .5 + .45, m('C3') if k % 2 == 0 else m('G2'), vel))
organ.append((0, 47, m('C2'), 70))
# 1: C major -> C minor
call(4, 92); chord(11, .5, ['E4', 'G4', 'C5'], 110); chord(11.5, 3.5, ['Eb4', 'G4', 'C5'], 100)
chord(11, 4, ['C3', 'G3', 'Eb4'], 70, strings)
hammer(15, 112)
# 2: C minor -> C major
call(24, 100); chord(31, .5, ['Eb4', 'G4', 'C5'], 112); chord(31.5, 3.5, ['E4', 'G4', 'C5'], 104)
chord(31, 4, ['C3', 'G3', 'E4'], 74, strings)
hammer(35, 116)
# 3: the climb to the full C major sunrise
call(40, 108)
chord(47, .5, ['E4', 'G4', 'C5'], 116); chord(47.5, 2.5, ['F4', 'A4', 'C5'], 112)
chord(47, 3, ['C3', 'A3', 'F4'], 80, strings)
trumpet.extend(seq("E5 .5 112|F5 .5 116|G5 2.5 124", 50)[0])
chord(50, 3, ['C3', 'G3', 'E4'], 86, strings)
chord(53, 1.5, ['A3', 'E4', 'A4'], 118); organ.append((53, 54.5, m('A1'), 96))
chord(54.5, 1.5, ['G3', 'D4', 'B4'], 120); organ.append((54.5, 56, m('G1'), 98))
chord(56, 7.5, ['G4', 'C5', 'E5'], 124); trumpet.append((56, 63.5, m('C5'), 120))
for n in ('C2', 'G2', 'E3'): organ.append((56, 63.5, m(n), 110))
for k in range(26): timp.append((56 + k * .25, 56 + k * .25 + .24, m('C3'), 70 + k * 2))
timp.append((62.5, 63.5, m('C3'), 127))
# Claude's extension for Victory Road (64..112): the light settles; a distant horn echoes the call over slow
# organ and string chords (C, A minor, F, G), soft timpani C-G heartbeats, then the low C rumble back to the loop
horn = []
PROG = [('C2', ['C3', 'G3', 'E4']), ('A1', ['A2', 'E3', 'C4']), ('F1', ['F2', 'C3', 'A3']), ('G1', ['G2', 'D3', 'B3']),
        ('C2', ['C3', 'G3', 'E4']), ('F1', ['F2', 'C3', 'A3']), ('G1', ['G2', 'D3', 'B3'])]
for k, (root, ch) in enumerate(PROG):
    t = 64 + k * 6
    organ.append((t, t + 5.9, m(root), 72)); organ.append((t, t + 5.9, m(ch[0]), 64))
    for n in ch[1:]: strings.append((t, t + 5.9, m(n) + 12, 66))
    timp.append((t, t + .9, m('C3') if root in ('C2', 'A1', 'F1') else m('G2'), 64))
    timp.append((t + 3, t + 3.9, m('G2'), 54))
horn += seq("C4 2|G4 2|C5 2", 64, 72)[0] + seq("F4 2|C5 2|F5 2", 76, 74)[0] + seq("G4 2|D5 2|G5 2", 82, 78)[0]
horn += seq("C4 2|G4 2|C5 4", 94, 70)[0]
brass += [(100, 105.9, m(n), 70) for n in ('E4', 'G4', 'C5')]
organ.append((106, 112, m('C2'), 62))
for k in range(12): timp.append((106 + k * .5, 106 + k * .5 + .45, m('C3'), 40 + k * 3))
END = 112
write(os.path.join(HERE, 'zarathustra-source.mid'), 60,
      [('trumpet', trumpet), ('brass', brass), ('organ', organ), ('timpani', timp), ('strings', strings), ('horn', horn)], end=END)
print('end', END)

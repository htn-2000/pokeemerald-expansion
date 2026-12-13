#!/usr/bin/env python3
"""Wagner, Der fliegende Hollaender, Overture (1841/43, public domain): the storm opening and the Dutchman's horn call.
Read by Claude from Edwin Lemare's organ transcription (Schott, PD scan on Wikimedia Commons / Internet Archive
31761108757972), bars 1-8; the storm section and the loop back are Claude's battle arrangement built on those ideas.
Written with one 6/4 bar of the score = 3 beats here (dotted half = 1.5 beats)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import m, seq, write
HERE = os.path.dirname(os.path.abspath(__file__))
B = 3.0
trem, horn, brass, bass, timp, low = [], [], [], [], [], []
def tremolo(t0, bars, hi, lo, vel=84):
    for k in range(int(bars * 12)):
        trem.append((t0 + k * .25, t0 + k * .25 + .25, m(hi if k % 2 == 0 else lo), vel))
# --- A: open fifths storm + the horn call (score bars 1-8), D minor then F
tremolo(0, 4, 'D6', 'A5'); tremolo(4 * B, 4, 'F6', 'C6')
CALL_D = "R 2.5|A3 .5|D4 1.5|D4 1|A3 .5|D4 1|D4 .5|A4 1.5|A4 2.5"
CALL_F = "C4 .5|F4 1.5|F4 1|C4 .5|F4 1|F4 .5|C5 1.5|C5 3"
h1, t = seq(CALL_D, 0, 104); h2, t = seq(CALL_F, t, 108); horn += h1 + h2
brass += [(0, 2.5, m('D4'), 80), (0, 2.5, m('A4'), 80), (4 * B, 4 * B + 2.5, m('F4'), 84), (4 * B, 4 * B + 2.5, m('C5'), 84)]
for b in range(8):
    r = 'D2' if b < 4 else 'F2'
    bass.append((b * B, b * B + 1.4, m(r), 92)); bass.append((b * B + 1.5, b * B + 2.9, m(r) + 7, 80))
    timp.append((b * B, b * B + .5, m('D2') if b < 4 else m('A2'), 96))
# --- B: the storm (bars 9-20): chromatic bass descent, rushing violin scales, brass shouting the call's fifths
t0 = 8 * B
DESC = ['D2','C#2','C2','B1','Bb1','A1','A1','A1','D2','C#2','C2','A1']
SCALES = [['D6','C6','A5','G5','F5','E5','D5','C#5','D5','E5','F5','A5'],
          ['A5','G5','F5','E5','D5','C#5','A4','C#5','E5','G5','A5','C#6']]
for b in range(12):
    t = t0 + b * B
    sc = SCALES[b % 2]
    trem.extend((t + k * .25, t + k * .25 + .25, m(sc[k]), 88) for k in range(12))
    bass.append((t, t + 2.9, m(DESC[b]), 96))
    low.append((t, t + 1.4, m(DESC[b]) + 12, 70)); low.append((t + 1.5, t + 2.9, m(DESC[b]) + 12, 64))
    timp.append((t, t + .4, m('A2') if b % 4 == 3 else m('D2'), 100 if b % 2 == 0 else 84))
    if b % 4 == 3: timp.extend((t + 1.5 + k * .25, t + 1.75 + k * .25, m('A2'), 70 + 6 * k) for k in range(6))
for b in (0, 2, 4, 8, 10):                         # brass shouts D-A / A-E fifths on the strong bars
    t = t0 + b * B; hi = ['D4','A4'] if b % 4 == 0 else ['A3','E4']
    brass += [(t, t + 1.4, m(hi[0]), 96), (t, t + 1.4, m(hi[1]), 96), (t + 1.5, t + 2.8, m(hi[0]), 88), (t + 1.5, t + 2.8, m(hi[1]), 88)]
hs, _ = seq("R 2.5|A3 .5|D4 1.5|D4 1|A3 .5|D4 1|D4 .5|A4 1.5|A4 3", t0 + 6 * B - 3, 100)   # call answers mid-storm
horn += hs
# --- C: fortissimo call in the low brass, ending on A major to loop (bars 21-28)
t0 = 20 * B
tremolo(t0, 4, 'D6', 'A5', 96); tremolo(t0 + 4 * B, 2, 'F6', 'C6', 96); tremolo(t0 + 6 * B, 2, 'E6', 'A5', 100)
hc, _ = seq("A3 .5|D4 1.5|D4 1|A3 .5|D4 1|D4 .5|A4 1.5|A4 1.5|F4 1.5|C4 .5|F4 1.5|F4 1|C4 .5|F4 1|F4 .5|C5 1.5|E4 3|C#4 3", t0 - .5, 112)
horn += hc
low += [(s, e, n - 12, 92) for s, e, n, v in hc]
for b in range(8):
    t = t0 + b * B; r = ['D2','D2','D2','D2','F2','F2','A1','A1'][b]
    bass.append((t, t + 1.4, m(r), 100)); bass.append((t + 1.5, t + 2.9, m(r) + 7, 90))
    timp.append((t, t + .4, m('D2') if r != 'A1' else m('A2'), 104))
timp.extend((t0 + 7 * B + k * .25, t0 + 7 * B + k * .25 + .25, m('A2'), 70 + 3 * k) for k in range(12))
END = 28 * B
write(os.path.join(HERE, 'dutchman-source.mid'), 189,
      [('tremolo', trem), ('horn', horn), ('brass', brass), ('low', low), ('bass', bass), ('timp', timp)], end=END)
print('end', END)

#!/usr/bin/env python3
"""Saint-Saens, Danse macabre Op. 40 (1874, public domain), battle arrangement for Elite Four G. SANDY.
Melody: danse-macabre-pdmx.abc, a CC0 MuseScore lead sheet from the PDMX dataset (64 bars: the midnight tritones,
the dance theme, the descending second theme). Waltz accompaniment, bass, xylophone doubling and timpani are
Claude's arrangement. 3/4, 1 beat = 1 quarter."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import m, write
HERE = os.path.dirname(os.path.abspath(__file__))
abc = open(os.path.join(HERE, 'danse-macabre-pdmx.abc')).read()
body = '\n'.join(l for l in abc.splitlines() if not re.match(r'^(%|[A-Z]:)', l))
body = re.sub(r'"[^"]*"', '', body)
bars = [b for b in re.split(r'\|', body) if b.strip()]
SEMI = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}
mel = []
t = 0.0
for bar in bars:
    for acc, letter, octs, dur in re.findall(r"([_^=]*)([A-Ga-gz])([,']*)(\d*)", bar):
        d = (int(dur) if dur else 1) / 4.0          # L:1/16 -> quarter beats
        if letter != 'z':
            p = 60 + SEMI[letter.lower()] + (12 if letter.islower() else 0)
            p += 12 * octs.count("'") - 12 * octs.count(',') + acc.count('^') - acc.count('_')
            mel.append((t, t + d, p, 100))
        t += d
NB = len(bars); assert abs(t - NB * 3) < 1e-6, (t, NB)
# chords per bar (1-based bar number -> (bass root, chord tones)); waltz oom-pah-pah
Gm = ('G2', 'G3 Bb3 D4'); D7 = ('D2', 'F#3 C4 D4'); D = ('D2', 'F#3 A3 D4'); Ab = ('Ab2', 'Ab3 C4 Eb4')
Eb7 = ('Eb2', 'G3 Db4 Eb4'); Eb = ('Eb2', 'G3 Bb3 Eb4'); DmF = ('F2', 'F3 A3 D4'); CE = ('E2', 'E3 G3 C4')
CmEb = ('Eb2', 'Eb3 G3 C4'); GmD = ('D2', 'G3 Bb3 D4'); A7 = ('A1', 'G3 C#4 E4'); TRI = ('D2', None)
CH = {}
for b in range(1, 9): CH[b] = TRI
for base in (9, 17):
    CH.update({base: Gm, base + 1: Gm, base + 2: D7, base + 3: Gm, base + 4: Ab, base + 5: Ab, base + 6: Eb7, base + 7: Ab})
CH[25] = Gm
for base in (26, 34):
    CH.update({base: Gm, base + 1: DmF, base + 2: CE, base + 3: CmEb, base + 4: GmD, base + 5: D7})
CH.update({32: A7, 33: D, 40: D7})
for base in (41, 49):
    CH.update({base: D7, base + 1: D, base + 2: D, base + 3: D7, base + 4: Gm, base + 5: Eb, base + 6: Eb, base + 7: Eb7})
for b in range(57, 61): CH[b] = TRI
CH.update({61: Gm, 62: Gm, 63: D7, 64: Gm})
comp, bass, timp, xylo = [], [], [], []
for b in range(1, NB + 1):
    t0 = (b - 1) * 3; r, ch = CH[b]
    if ch is None:                      # midnight / tritone bars: low D pedal and a timpani stroke
        bass.append((t0, t0 + 2.8, m(r), 84))
        if b % 2 == 1: timp.append((t0, t0 + 1, m('D2'), 96))
        continue
    bass.append((t0, t0 + .9, m(r), 100))
    for k in (1, 2):
        for n in ch.split(): comp.append((t0 + k, t0 + k + .5, m(n), 80 if k == 1 else 70))
    if b % 4 == 1: timp.append((t0, t0 + .6, m(r) if m(r) >= m('F2') else m(r) + 12, 100))
# xylophone (the rattling bones) doubles the dance theme an octave up, only in the theme sections
for s, e, p, v in mel:
    bar = int(s // 3) + 1
    if 9 <= bar <= 24 or 41 <= bar <= 56 or bar >= 61:
        xylo.append((s, min(e, s + .5), p + 12, 92))
END = 60 * 3                                    # stop after the second set of tritones (bar 60), loop to bar 9
write(os.path.join(HERE, 'danse-source.mid'), 176,
      [('violin', mel), ('xylo', xylo), ('comp', comp), ('bass', bass), ('timp', timp)], end=END)
print('bars', NB, 'end', END)

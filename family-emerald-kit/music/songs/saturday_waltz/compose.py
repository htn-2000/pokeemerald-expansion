#!/usr/bin/env python3
"""Saturday Night Waltz (Bob Larkan & His Music Makers, OKeh 45229, 1928) as an old-time string-band town theme.
Melody: read from melody-tta.abc (transcription by Andrew Kuntz, Traditional Tune Archive). One bar (bar 5)
is a beat too long in the transcription and is evened out here. Played AABB like a fiddle tune.
Chords, guitar boom-chuck, bass, second-pass accordion harmony and chip doubling: Claude's own writing."""
import os, mido
HERE = os.path.dirname(os.path.abspath(__file__))
SEMI = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def m(n):  # 'C#5' -> midi
    return 12 * (int(n[-1]) + 1) + SEMI[n[0]] + n[1:-1].count('#') - n[1:-1].count('b')
# (note or None for rest, beats); ('g', [notes]) = grace notes before the next note
A = """C#5 1.5|D5 .5|C#5 .5|B4 .5|A4 2|G#4 1|g G#4 A4 G#4|F#4 5|- .5|F#4 .5|G#4 1|A4 .25|G#4 .25|A4 .5|G#4 1|
F#4 1|F#4 .25|G#4 .25|F#4 .5|E4 1|E4 5|- 1|C#5 1.5|C#5 .25|D5 .25|C#5 .5|B4 .5|A4 2|G#4 1|g F#4 G#4|F#4 5.5|E4 3.5|
g E4|C#5 2|B4 .25|C#5 .25|B4 .5|A4 5|- 1"""
B = """C#6 2|F#5 1|B5 2|A5 1|A5 6|g G#5 A5|G#5 2|G#5 .25|A5 .25|F#5 3.5|E5 5|E5 1|C#6 2|F#5 1|B5 2|A5 1|A5 6|
G#5 1.5|F#5 .5|G#5 .5|A5 .5|g A5|B5 3|A5 5|- 1"""
def parse(s):
    out = []; grace = []
    for tok in s.replace('\n', '').split('|'):
        p = tok.split()
        if p[0] == 'g': grace = [m(x) for x in p[1:]]; continue
        out.append((None if p[0] == '-' else m(p[0]), float(p[1]), grace)); grace = []
    return out
CH = {'A':'A C# E','D':'D F# A','E':'E G# B','E7':'E G# B D','B7':'B D# F# A','F#m':'F# A C#'}
HA = 'A A D D E B7 E E7 A A D D A E7 A A'.split()
HB = 'F#m D A D E7 B7 E E7 F#m D A F#m E7 E7 A A'.split()
PC = lambda n: (SEMI[n[0]] + n[1:].count('#')) % 12
INTRO = 6.0; BAR = 3.0
mel, harm, chip, gtr, bass = [], [], [], [], []

def put_part(notes, chords, t0, second, chipdouble):
    t = t0
    for n, d, grace in notes:
        if n is not None:
            g = 0.0
            for k, gn in enumerate(grace):           # quick ornament taken from the start of the note
                mel.append((t + k * 0.125, t + (k + 1) * 0.125, gn, 84)); g = (k + 1) * 0.125
            mel.append((t + g, t + d, n, 100 if d >= 1 else 92))
            if chipdouble: chip.append((t, t + d, n + 12, 70))
            if second and d >= 0.5:
                bar = int((t - t0) // BAR); tones = [PC(x) for x in CH[chords[bar]].split()]
                h = next(n - k for k in range(3, 10) if (n - k) % 12 in tones)
                harm.append((t, t + d, h, 78))
        t += d
    assert abs(t - t0 - len(chords) * BAR) < 1e-6, (t - t0, len(chords) * BAR)
    for b, c in enumerate(chords):
        tb = t0 + b * BAR; tones = CH[c].split()
        root = m(tones[0] + '2');  root = root + 12 if root < 40 else root
        low = root if b % 2 == 0 else (m(tones[2] + '2') + (12 if m(tones[2] + '2') < 40 else 0))
        bass.append((tb, tb + 1.0, low, 90))
        ch = sorted((m(x + '3') if m(x + '3') >= 55 else m(x + '4')) for x in tones[1:3])
        for beat in (1, 2):
            for n in ch: gtr.append((tb + beat, tb + beat + 0.55, n, 74 if beat == 1 else 66))

# intro: two bars of A-chord vamp
for b in range(2):
    tb = b * BAR; bass.append((tb, tb + 1, m('A2') if b == 0 else m('E2') + 12, 90))
    for beat in (1, 2):
        for n in (m('C#4'), m('E4')): gtr.append((tb + beat, tb + beat + 0.55, n, 70))
pA, pB = parse(A), parse(B)
t = INTRO
order = [(pA, HA, False, False), (pA, HA, True, False), (pB, HB, False, False), (pB, HB, True, True)]
for i, (p, h, sec, cd) in enumerate(order):
    put_part(p, h, t, sec, cd); t += len(h) * BAR
END = t
# pickup E before every A pass: in the intro, between the two A passes, and at the end (leads into the loop)
for pk in (INTRO - 1, INTRO + 16 * BAR - 1, END - 1):
    mel.append((pk, pk + 1, m('E4'), 92))

mid = mido.MidiFile(type=1, ticks_per_beat=480)
c = mido.MidiTrack(); mid.tracks.append(c)
c.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(108)))
c.append(mido.MetaMessage('time_signature', numerator=3, denominator=4))
for ch, (name, ns) in enumerate([('fiddle', mel), ('accordion', harm), ('guitar', gtr), ('bass', bass), ('chip', chip)]):
    tr = mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('track_name', name=name))
    ev = []
    for s, e, n, v in ns:
        ev += [(round(s * 480), 1, mido.Message('note_on', channel=ch, note=n, velocity=v)),
               (round(e * 480), 0, mido.Message('note_off', channel=ch, note=n, velocity=0))]
    ev.sort(key=lambda x: (x[0], x[1])); last = 0
    for tt, _, mm in ev: tr.append(mm.copy(time=tt - last)); last = tt
mid.save(os.path.join(HERE, 'saturday-source.mid'))
print('end beat', END)

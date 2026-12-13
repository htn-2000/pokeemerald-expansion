#!/usr/bin/env python3
"""Chopin, Nocturne No. 20 in C-sharp minor (B. 49, Lento con gran espressione) for the GBA.
Melody: melody-pdmx.abc, a lead-sheet reduction of a CC0 MuseScore score from the PDMX dataset (CC BY 4.0,
doi 10.5281/zenodo.15571083), via github.com/GiowGiow/nes-genetic-arranger. Runs of one repeated 16th note
(how the reduction flattened Chopin's trills/turns) are turned back into trills with the upper neighbour.
Left-hand broken chords, harmony, string pad and bass: Claude's own writing (one chord per half bar)."""
import os, mido
from abc_melody import parse
HERE = os.path.dirname(os.path.abspath(__file__))
U = 0.25                         # one abc unit = a 16th = 0.25 quarter
INTRO = 4                        # one bar of left hand alone before the melody
CH = {'C#m':'C# E G#','F#m':'F# A C#','G#7':'G# B# D# F#','G#':'G# B# D#','A':'A C# E','A7':'A C# E G',
      'D':'D F# A','E':'E G# B','E7':'E G# B D','B7':'B D# F# A','C#7':'C# E# G# B','C#':'C# E# G#'}
HARM = """C#m C#m|C#m C#m|F#m F#m|F#m F#m|G#7 G#7|C#m F#m|G#7 G#7|G# G#|C#m C#m|C#m C#m|F#m G#7|A7 A7|D D|G#7 G#7|
G#7 G#7|C#m C#m|A E7|A E|A A|E7 A|C#7 C#7|F#m F#m|E E|G#7 C#m|G#7 G#7|G#7 G#7|G#7 G#7|G#7 G#7|G#7 G#7|G#7 G#7|
G#7 G#7|G#7 G#7|C#m C#m|C#m C#m|F#m G#7|A7 A7|G#7 G#7|C#m F#m|G#7 G#7|C#m G#7|G#7 G#7|C#m F#m|C#m C#m|C#m C#m|
A A|F#m G#7|C#m C#m|C# C#|C# C#|C# C#|C# C#"""
PC = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def pc(n): return (PC[n[0]] + n[1:].count('#') - n[1:].count('b')) % 12
UPPER = {1:3, 3:4, 4:6, 6:8, 8:9, 9:11, 11:13, 0:1, 2:4, 5:6, 7:8, 10:11}   # C#-minor upper neighbours

notes, nbars = parse(os.path.join(HERE, 'melody-pdmx.abc'))
# rebuild trills from runs of >= 6 identical 16ths
mel = []; i = 0
while i < len(notes):
    j = i
    while j + 1 < len(notes) and notes[j+1][2] == notes[i][2] and notes[j+1][1] == 1 and notes[j+1][0] == notes[j][0] + 1: j += 1
    run = j - i + 1
    if run >= 6 and notes[i][1] == 1:
        base = notes[i][2]; up = base - base % 12 + UPPER[base % 12]
        for k in range(run): mel.append((notes[i+k][0], 1, base if k % 2 == 0 else up))
        i = j + 1
    else:
        mel.append(notes[i][:3]); i += 1

def octave_near(name, low):
    n = low - low % 12 + pc(name)
    return n if n >= low else n + 12
lh, pad, bass = [], [], []
halves = [c for bar in HARM.replace('\n', ' ').split('|') for c in bar.split()]
halves = halves[:1] * 2 + halves          # intro bar repeats the first chord
for h, c in enumerate(halves):
    t = h * 2.0
    tones = CH[c].split()
    r = octave_near(tones[0], 37)          # root around C#2-C#3
    fifth = octave_near(tones[2], r + 1)
    third = octave_near(tones[1], r + 12)
    top = octave_near(tones[3], r + 12) if len(tones) > 3 else r + 12
    for k, n in enumerate([r, fifth, top, third]):
        lh.append((t + k * 0.5, t + k * 0.5 + 1.0, n, 70 if k else 82))     # notes ring like the sustain pedal
    pad.append((t, t + 2, third + 12, 60))
    bass.append((t, t + 2, r - 12 if r - 12 >= 28 else r, 80))
mel = [(INTRO + s * U, INTRO + (s + d) * U, n, 96) for s, d, n in mel]
end = INTRO + nbars * 4

mid = mido.MidiFile(type=1, ticks_per_beat=480)
c = mido.MidiTrack(); mid.tracks.append(c)
c.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(69)))
c.append(mido.MetaMessage('time_signature', numerator=4, denominator=4))
for ch, (name, ns) in enumerate([('melody', mel), ('left hand', lh), ('pad', pad), ('bass', bass)]):
    tr = mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('track_name', name=name))
    ev = []
    for s, e, n, v in ns:
        if s >= end: continue
        ev += [(round(s*480), 1, mido.Message('note_on', channel=ch, note=n, velocity=v)),
               (round(min(e, end)*480), 0, mido.Message('note_off', channel=ch, note=n, velocity=0))]
    ev.sort(key=lambda x: (x[0], x[1])); last = 0
    for tt, _, m in ev: tr.append(m.copy(time=tt - last)); last = tt
mid.save(os.path.join(HERE, 'nocturne20-source.mid'))
print('bars', nbars, 'halves', len(halves), 'expected', (nbars + 1) * 2, 'end beat', end)

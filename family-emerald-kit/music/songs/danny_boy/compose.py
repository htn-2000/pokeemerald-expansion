#!/usr/bin/env python3
"""The Londonderry Air ("Danny Boy"), traditional Irish, first printed in George Petrie's collection (1855).
Melody: the traditional tune, written out by Claude (checked against two trad ABC transcriptions on abcnotation.com);
the sung rests are filled in for an instrumental line. Instrumental only (no lyrics).
Two passes: low strings, then violins with a horn harmony. Harp, pad and bass by Claude. Written in C, the plan
transposes it up to E-flat."""
import os, mido
HERE = os.path.dirname(os.path.abspath(__file__))
SEMI = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def m(n): return 12 * (int(n[-1]) + 1) + SEMI[n[0]] + n[1:-1].count('#')
TUNE = """E4 1.5|D4 .5|E4 .5|A4 .5|G4 .5|E4 .5|D4 .5|C4 .5|A3 1.5|C4 .5|E4 .5|F4 .5|G4 1.5|A4 .5|G4 .5|E4 .5|C4 .5|E4 .5|
D4 2.5|B3 .5|C4 .5|D4 .5|E4 1.5|D4 .5|E4 .5|A4 .5|G4 .5|E4 .5|D4 .5|C4 .5|A3 1.5|B3 .5|C4 .5|D4 .5|
E4 1.5|F4 .5|E4 .5|D4 .5|C4 .5|D4 .5|C4 2.5|G4 .5|A4 .5|B4 .5|C5 1.5|B4 .5|B4 .5|A4 .5|G4 .5|A4 .5|
G4 .5|E4 .5|C4 1.5|G4 .5|A4 .5|B4 .5|C5 1.5|B4 .5|B4 .5|A4 .5|G4 .5|E4 .5|D4 2.5|G4 .5|G4 .5|G4 .5|
E5 1.5|D5 .5|D5 .5|C5 .5|A4 .5|C5 .5|G4 .5|E4 .5|C4 1.5|B3 .5|C4 .5|D4 .5|E4 .5|A4 .5|G4 .5|E4 .5|D4 .5|C4 .5|A3 .5|B3 .5|
C4 2.5|B3 .5|C4 .5|D4 .5"""
TUNE = [(m(t.split()[0]), float(t.split()[1])) for t in TUNE.replace('\n', '').split('|')]
HARM = "C C|F G7|C Am|D7 G7|C C7|F G7|C G7|C G7|C F|C G7|C F|D7 G7|C F|Am G7|C G7|C G7"
HALVES = [c for bar in HARM.split('|') for c in bar.split()]
CH = {'C':'C E G','F':'F A C','G7':'G B D F','Am':'A C E','D7':'D F# A C','C7':'C E G A#'}
PC = lambda n: (SEMI[n[0]] + n[1:].count('#')) % 12
INTRO = 8.0; PASS = 64.0
mel, horn, harp, pad, bass = [], [], [], [], []
def accomp(halves, t0, vel):
    for h, c in enumerate(halves):
        t = t0 + h * 2; tones = CH[c].split()
        r = m(tones[0] + '2'); r += 12 if r < 41 else 0
        fifth = m(tones[2] + '3') if m(tones[2] + '3') - r <= 12 else m(tones[2] + '2')
        third = m(tones[1] + '3'); third += 12 if third <= fifth else 0
        for k, n in enumerate([r + 12 if r + 12 < 55 else r, fifth, third, fifth]):
            harp.append((t + k * 0.5, t + k * 0.5 + 1.0, n, vel - (0 if k == 0 else 10)))
        pad.append((t, t + 2, third + 12, 60)); bass.append((t, t + 2, r, 82))
# intro: two bars of harp on C and G7
accomp(['C', 'C', 'G7', 'G7'], 0, 70)
for p in range(2):
    t0 = INTRO + p * PASS; t = t0 - (1.5 if p == 0 else 0)
    first = [(m('B3'), .5), (m('C4'), .5), (m('D4'), .5)]
    for n, d in (first if p == 0 else []) + TUNE:
        if p == 0:
            mel.append((t, t + d, n - 12, 90))                         # low strings, an octave down
        else:
            mel.append((t, t + d, n, 100))
            if d >= 1:
                tones = [PC(x) for x in CH[HALVES[int(max(0, t - t0) // 2)]].split()]
                horn.append((t, t + d, next(n - k for k in range(3, 10) if (n - k) % 12 in tones), 78))
        t += d
    accomp(HALVES, t0, 72 if p == 0 else 80)
END = INTRO + 2 * PASS
mid = mido.MidiFile(type=1, ticks_per_beat=480)
c = mido.MidiTrack(); mid.tracks.append(c)
c.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(66)))
for i, (name, ns) in enumerate([('melody', mel), ('horn', horn), ('harp', harp), ('pad', pad), ('bass', bass)]):
    tr = mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('track_name', name=name))
    ev = []
    for s, e, n, v in ns:
        if s >= END: continue
        ev += [(round(s * 480), 1, mido.Message('note_on', channel=i, note=n, velocity=v)),
               (round(min(e, END) * 480), 0, mido.Message('note_off', channel=i, note=n, velocity=0))]
    ev.sort(key=lambda x: (x[0], x[1])); last = 0
    for tt, _, mm in ev: tr.append(mm.copy(time=tt - last)); last = tt
mid.save(os.path.join(HERE, 'dannyboy-source.mid'))
print('tune beats', sum(d for _, d in TUNE), 'halves', len(HALVES), 'end', END)

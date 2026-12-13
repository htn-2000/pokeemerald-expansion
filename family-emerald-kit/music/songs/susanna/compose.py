#!/usr/bin/env python3
"""Oh! Susanna (Stephen Foster, 1848, public domain) as a cozy front-porch town theme.
Melody: Foster's public-domain tune, written out by Claude in G major (no modern arrangement used).
Form: verse twice, chorus twice, then verse and chorus once more. Chords, guitar off-beats, bass, harmony and chip parts by Claude."""
import os, mido
HERE = os.path.dirname(os.path.abspath(__file__))
SEMI = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def m(n): return 12 * (int(n[-1]) + 1) + SEMI[n[0]] + n[1:-1].count('#')
# beats (quarter = 1). Each part starts with the bar after the pickup; the pickup "G A" sits at the end of the previous part.
VERSE = "B4 .5|D5 .5|D5 .75|E5 .25|D5 .5|B4 .5|G4 .75|A4 .25|B4 .5|B4 .5|A4 .5|G4 .5|A4 1|G4 .5|A4 .5|" \
        "B4 .5|D5 .5|D5 .75|E5 .25|D5 .5|B4 .5|G4 .75|A4 .25|B4 .5|B4 .5|A4 .5|A4 .5|G4 1|G4 .5|A4 .5"
CHORUS = "C5 1|C5 1|E5 1|E5 1|D5 .5|D5 .5|B4 .5|G4 .5|A4 1|G4 .5|A4 .5|" \
         "B4 .5|D5 .5|D5 .75|E5 .25|D5 .5|B4 .5|G4 .75|A4 .25|B4 .5|B4 .5|A4 .5|A4 .5|G4 1|G4 .5|A4 .5"
def parse(s): return [(m(t.split()[0]), float(t.split()[1])) for t in s.split('|')]
CH = {'G':'G B D','C':'C E G','D':'D F# A','D7':'D F# A C'}
HV = 'G G G D G G D7 G'.split()          # one chord per 2/4 bar
HC = 'C C G D G G D7 G'.split()
PC = lambda n: (SEMI[n[0]] + n[1:].count('#')) % 12
BAR = 2.0; INTRO = 4.0
mel, harm, gtr, bass, chip, hat = [], [], [], [], [], []

def put(notes, chords, t0, lead_vel, harmony, chipdouble):
    t = t0
    for n, d in notes:
        mel.append((t, t + d * 0.92, n, lead_vel))
        if harmony and d >= 0.5:
            tones = [PC(x) for x in CH[chords[int((t - t0) // BAR)]].split()]
            harm.append((t, t + d * 0.92, next(n - k for k in range(3, 10) if (n - k) % 12 in tones), 76))
        if chipdouble: chip.append((t, t + d * 0.8, n + 12, 64))
        t += d
    assert abs(t - t0 - len(chords) * BAR) < 1e-6, (t - t0)

def accomp(chords, t0):
    for b, c in enumerate(chords):
        tb = t0 + b * BAR; tones = CH[c].split()
        root = m(tones[0] + '2'); root += 12 if root < 40 else 0
        fifth = m(tones[2] + '2'); fifth += 12 if fifth < 40 else 0
        bass.extend([(tb, tb + 0.8, root, 92), (tb + 1, tb + 1.8, fifth, 84)])
        ch = sorted((m(x + '3') if m(x + '3') >= 55 else m(x + '4')) for x in tones[:3])
        for off in (0.5, 1.5):
            for n in ch: gtr.append((tb + off, tb + off + 0.35, n, 70))
        for off in (0, 0.5, 1, 1.5): hat.append((tb + off, tb + off + 0.1, 42, 60 if off % 1 else 74))

# intro: two bars of G vamp, with the pickup in the second bar
accomp(['G', 'D7'], 0)
order = [(parse(VERSE), HV, 96, False, False), (parse(VERSE), HV, 100, True, False),
         (parse(CHORUS), HC, 104, True, True), (parse(CHORUS), HC, 108, True, True),
         (parse(VERSE), HV, 90, False, True), (parse(CHORUS), HC, 106, True, False)]
t = INTRO
for notes, chords, vel, h, c in order:
    put(notes, chords, t, vel, h, c); accomp(chords, t); t += len(chords) * BAR
END = t
mel += [(INTRO - 1, INTRO - 0.55, m('G4'), 92), (INTRO - 0.5, INTRO - 0.05, m('A4'), 92)]   # first pickup
mid = mido.MidiFile(type=1, ticks_per_beat=480)
c = mido.MidiTrack(); mid.tracks.append(c)
c.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(104)))
c.append(mido.MetaMessage('time_signature', numerator=2, denominator=4))
for i, (name, ns) in enumerate([('melody', mel), ('harmony', harm), ('guitar', gtr), ('bass', bass), ('chip', chip), ('hat', hat)]):
    ch = 9 if name == 'hat' else i
    tr = mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('track_name', name=name))
    ev = []
    for s, e, n, v in ns:
        ev += [(round(s * 480), 1, mido.Message('note_on', channel=ch, note=n, velocity=v)),
               (round(e * 480), 0, mido.Message('note_off', channel=ch, note=n, velocity=0))]
    ev.sort(key=lambda x: (x[0], x[1])); last = 0
    for tt, _, mm in ev: tr.append(mm.copy(time=tt - last)); last = tt
mid.save(os.path.join(HERE, 'susanna-source.mid'))
print('end beat', END)

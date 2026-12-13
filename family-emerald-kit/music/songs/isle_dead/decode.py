#!/usr/bin/env python3
"""Rebuild a full-orchestra MIDI of Isle of the Dead bars 1-80 from notes-m1-80.txt.
notes-m1-80.txt was extracted (notes only) from Alexander Wallner's CC0 MuseScore edition on IMSLP (#1046500),
which is based on the 1909 Gutheil first edition. Format: one line per staff, tokens 'start.dur.pitch' in base 36;
start is the gap from the previous note's start, units of 1/24 quarter; pitch is concert MIDI pitch."""
import os, mido
HERE = os.path.dirname(os.path.abspath(__file__))
U = 20  # ticks per unit at 480 per quarter
mid = mido.MidiFile(type=1, ticks_per_beat=480)
c = mido.MidiTrack(); mid.tracks.append(c)
c.append(mido.MetaMessage('time_signature', numerator=5, denominator=8))
c.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(55)))
for line in open(os.path.join(HERE, 'notes-m1-80.txt')):
    name, *toks = line.split()
    t = 0; ev = []
    for tok in toks:
        s, d, p = (int(x, 36) for x in tok.split('.'))
        t += s
        ev += [(t * U, 1, mido.Message('note_on', note=p, velocity=80)), ((t + d) * U, 0, mido.Message('note_off', note=p, velocity=0))]
    tr = mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('track_name', name=name))
    ev.sort(key=lambda x: (x[0], x[1])); last = 0
    for tt, _, m in ev: tr.append(m.copy(time=tt - last)); last = tt
mid.save(os.path.join(HERE, 'isle-source.mid'))

#!/usr/bin/env python3
"""Debussy, La cathedrale engloutie (Preludes Book 1 No. 10, 1910, public domain in the US).
Notes from two public-domain MIDI excerpts on Wikimedia Commons by Hyacinth: the opening parallel fourths (bars 1-2)
and the chordal 'cathedral' theme (bars 28-33). Claude joined them into a quiet loop for the Aqua Hideout: fourths,
a murmuring E section built on the same chords, the theme played softly (as if heard under water), fourths again."""
import os, sys, mido
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import m, write
HERE = os.path.dirname(os.path.abspath(__file__))
def notes(fn):
    mf = mido.MidiFile(os.path.join(HERE, fn)); tpb = mf.ticks_per_beat; t = 0; on = {}; out = []
    for msg in mido.merge_tracks(mf.tracks):
        t += msg.time
        if msg.type == 'note_on' and msg.velocity > 0: on[msg.note] = t
        elif msg.type in ('note_on', 'note_off') and msg.note in on:
            s = on.pop(msg.note); out.append((s / tpb, t / tpb, msg.note))
    return out
F = notes('commons-Debussy___The_Sunken_Cathedral_opening_parallel_fourths.mid')     # 18 beats
T = notes('commons-Debussy_cathedrale_engloutie.mid')                                 # 18 beats (3/2)
chords, top, pedal, bell = [], [], [], []
def place(src, t0, vel, dur_scale=1.0, hold=None):
    for s, e, n in src:
        s2, e2 = t0 + s * dur_scale, t0 + (e if hold is None else s + hold) * dur_scale
        if n < 48: pedal.append((s2, max(e2, s2 + 3), n + (12 if n < 36 else 0), vel))
        else: chords.append((s2, max(e2, s2 + 1.5), n, vel))
t = 0
place(F, t, 56); t += 18                                  # bars 1-2 (+ repeat with the deeper pedal)
# murmuring section: the opening fourths shifted to rest on E, over a low E pedal, softer (Claude)
place([(s, e, n + 2) for s, e, n in F if n >= 48], t, 48)
pedal.append((t, t + 18, m('E2'), 60)); t += 18
place(T, t, 66); t += 18                                  # the cathedral theme, softly
place(F, t, 52); t += 18                                  # back to the fourths, loop
END = t
for s, e, n, v in chords:                                 # top voice as its own line, for clarity
    pass
write(os.path.join(HERE, 'cathedral-source.mid'), 54, [('chords', chords), ('pedal', pedal)], end=END)
print('end', END)

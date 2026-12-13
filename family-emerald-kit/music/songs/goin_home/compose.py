#!/usr/bin/env python3
"""Dvorak, Symphony No. 9 "From the New World", II. Largo, bars 5-18: the muted-string chorale and the English horn
"Goin' Home" theme, for Littleroot Town. Notes read by Claude from the Mutopia edition by Keith OHara
(after Simrock 1894; CC BY-SA 3.0): woods.notesL.ily (English horn, sounding a fifth below written) and
strings.notesL.ily (violins, viola, cello, bass). Voicing kept; the 32-bar form trimmed to these 14 bars."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import seq, write
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = 8   # bars 5-6 = beats 0-8, the English horn enters at bar 7 = beat 8
EH = """F4 .75|Ab4 .25|Ab4 1|F4 .75|Eb4 .25|Db4 1
Eb4 .75|F4 .25|Ab4 .75|F4 .25|Eb4 2
F4 .75|Ab4 .25|Ab4 1|F4 .75|Eb4 .25|Db4 1
Eb4 .5|F4 .5|Eb4 .75|Db4 .25|Db4 2
Bb4 .75|Db5 .25|Db5 1|C5 .5|Ab4 .5|Bb4 1
Bb4 .5|Db5 .5|C5 .5|Ab4 .5|Bb4 2
Bb4 .75|Db5 .25|Db5 1|C5 .5|Ab4 .5|Bb4 1
Bb4 .5|Db5 .5|C5 .5|Ab4 .5|Bb4 2
F4 .75|Ab4 .25|Ab4 1|F4 .5|Eb4 .5|Db4 1
Eb4 .75|F4 .25|Ab4 .75|F4 .25|Eb4 2
F4 .75|Ab4 .25|Ab4 1|Db5 .75|Eb5 .25|F5 1
Eb5 .75|Db5 .25|Eb5 .5|Bb4 .5|Db5 2"""
VLN1 = """F4 1.5|F4 .5|F4 2.5|Eb4 .5|F4 3|F4 2|Db4 2|C4 4|Db4 4|Db4 1|Ab3 3|Db4 4|Db4 4|Db4 4|Db4 4
Db4 2.5|Ab3 .5|F4 .5|Db4 .5|C4 4|F4 1|Eb4 1|Db4 1|Ab4 1|Db4 1.5|Bb3 .5|Ab3 2"""
VLN2 = """Db4 1.5|Db4 .5|Db4 2.5|C4 .5|Db4 3|Db4 2|Ab3 2|Ab3 4|Ab3 2|A3 2|Bb3 1|C4 1|Db4 2|Bb3 2|Ab3 1|Bb3 1
Bb3 1|Ab3 1|Bb3 2|Bb3 2|Ab3 1|Bb3 1|Bb3 1|Ab3 1|Bb3 2|Ab3 4|Ab3 4|Ab3 2|Db4 2|Db4 1.5|Bb3 .5|Ab3 2"""
VIOLA = """Ab3 1.5|Ab3 .5|Ab3 2.5|Ab3 .5|Ab3 3|Ab3 2|F3 2|Gb3 4|F3 4|Gb3 2|F3 2|Db3 4|Db3 4|Db3 4|Db3 4
F3 4|Gb3 1|Eb3 .75|F3 .25|Gb3 2|F3 1|Eb3 1|F3 2|F3 4"""
CELLO = """Db3 1.5|Db3 .5|Db3 2.5|Ab2 .5|Db3 3|Ab2 4|Ab2 4|Ab2 2|Db3 2|Gb2 1|Ab2 1|Db2 2|Gb2 4|Gb2 4|Gb2 4|Gb2 4
Db2 4|Db2 4|Db3 1|C3 1|Bb2 1|Ab2 1|Ab2 4"""
BASS = """Db2 1.5|Db2 .5|Db2 2.5|Ab1 .5|Db1 3|Db1 1|R 3|R 28
Ab1 8|Db2 1|C2 1|Bb1 1|Ab1 1|Ab1 2|Db2 2"""
eh, _ = seq(EH, T0, 92)
tracks = [('english_horn', eh)]
for name, s in (('violin1', VLN1), ('violin2', VLN2), ('viola', VIOLA), ('cello', CELLO), ('bass', BASS)):
    notes, end = seq(s, 0, 70); tracks.append((name, notes)); print(name, end)
# second verse (Claude's extension): the strings play bars 7-18 again with the first violins taking the
# English horn's tune (the English horn rests), so the loop runs bars 5-18 then 7-18
OFF = 48
d = dict(tracks)
d['violin1'] = d['violin1'] + [(s + OFF, e + OFF, p, 74) for s, e, p, *_ in eh]
for name in ('violin2', 'viola', 'cello', 'bass'):
    d[name] = d[name] + [(s + OFF, e + OFF, p, v) for s, e, p, v, *_ in d[name] if s >= T0]
tracks = [(n, d[n]) for n, _ in tracks]
write(os.path.join(HERE, 'goin-home-source.mid'), 58, tracks, end=56 + OFF)

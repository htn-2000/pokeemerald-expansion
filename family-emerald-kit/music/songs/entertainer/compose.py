#!/usr/bin/env python3
"""Scott Joplin, The Entertainer (1902, public domain), for Mauville City: intro, A, B, A, C (trio), interlude, D, looping from A.
Notes from entertainer.abc, a two-voice piano transcription in the PDMX MuseScore set (via baobach/abc_search on
GitHub; no per-file license stated, composition public domain). Bar order and endings chosen by Claude."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..'))
from abc2 import voices, bars, notes
from compose_lib import write
V = voices(os.path.join(HERE, 'entertainer.abc'))
A = list(range(5, 20))
ORDER = (list(range(1, 5)) + A + [21] + list(range(22, 37)) + [38]      # intro, A, B
         + A + [40] + list(range(41, 56)) + [57] + list(range(58, 62))       # A, C strain (trio, in F), interlude
         + list(range(62, 77)) + [38])                                      # D strain, pickup back to A
tracks = []
for v in ('1', '2'):
    B = bars(V[v]); out = []; open_ = {}
    for i, bn in enumerate(ORDER):
        key, b = B[bn - 1]; ns, t = notes(b, key)
        for s, d, p, tie in ns:
            s0 = i * 4 + s
            if p in open_ and abs(open_[p][1] - s0) < 1e-6:
                open_[p][1] = s0 + d
            else:
                if p in open_: out.append(open_.pop(p))
                open_[p] = [s0, s0 + d, p]
            if not tie: out.append(open_.pop(p))
    out += open_.values()
    tracks.append(('rh' if v == '1' else 'lh', [(s, e, p, 88) for s, e, p in out]))
write(os.path.join(HERE, 'entertainer-source.mid'), 144, tracks, end=len(ORDER) * 4)
print('bars', len(ORDER))

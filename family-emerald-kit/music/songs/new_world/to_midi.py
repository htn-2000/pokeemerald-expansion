#!/usr/bin/env python3
"""BruTE ABC (Dvorak 9/IV) -> nw-source.mid in real beats: 1 beat = 0.82375 file quarters (bar = 3.295), quantized to 1/8 beat."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..'))
from brute_parts import parse
from compose_lib import write
K = 0.82375
q = lambda x: round(x / K * 8) / 8
tracks = []
for name, ns, _ in parse(os.path.join(HERE, 'lotro94.abc')):
    if name == 'cowbell': continue
    out = []
    for s, e, p, v in ns:
        a, b = q(s), q(e)
        if b <= a: b = a + 0.125
        out.append((a, b, p, v))
    tracks.append((name, out))
write(os.path.join(HERE, 'nw-source.mid'), 152, tracks)

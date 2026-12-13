#!/usr/bin/env python3
"""Rachmaninoff, Piano Concerto No. 2 in C minor, Op. 18, II. Adagio sostenuto, bars 1-24 (1901, public domain).
Notes from the Alda example transcription by David Lu (alda-lang/alda examples/, Eclipse Public License 2.0),
read by alda_read.py; transposing parts (clarinet in A, horn in F) already sound at concert pitch. 1 beat = quarter."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import write
from alda_read import read
HERE = os.path.dirname(os.path.abspath(__file__))
ns = read(open(os.path.join(HERE, 'rach2-mvt2.alda')).read())
def get(*keys, vel=80): return [(s, e, p, vel) for k in keys for s, e, p in ns.get(k, [])]
tracks = [('piano_arp', get('solo.V2', vel=84)), ('piano_bass', get('solo.V1', vel=80)),
          ('flute', get('flute', 'flute.V1', vel=92)), ('clarinet', get('clarinet.V1', vel=96)),
          ('violins', get('violin.V1', 'violin.V2', vel=70)), ('viola', [n for n in get('viola', 'clarinet', 'bassoon', 'flute.V2', vel=62) if n[0] < 16 or n[0] >= 76]),
          ('cello', get('cello', 'contrabass', vel=74)), ('horn', get('french-horn', 'french-horn.V1', 'french-horn.V2', vel=66))]
write(os.path.join(HERE, 'rach2-adagio-source.mid'), 52, tracks, end=86)
print('end 86')

#!/usr/bin/env python3
"""Brahms, Hungarian Dance No. 5 in G minor, WoO 1 (1869, public domain), for the Pokemon League halls and
Elite Four rooms. Melody and chord symbols: PDMX lead sheet (MuseScore, Public Domain Mark; PDMX CC BY 4.0),
hungarian5-pdmx.abc. Form A B A B A; csardas oom-pah accompaniment, orchestration and rubato by Claude.
1 beat = 1 quarter (2/4 bars)."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import m, write
HERE = os.path.dirname(os.path.abspath(__file__))
SEMI = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def parse(path):
    body = [l for l in open(path) if re.match(r'^[^%A-Z]|^"|^[A-G_^=z]', l) and not re.match(r'^[A-Z]:', l)]
    bars = []
    for line in body:
        for bar in line.strip().split('|'):
            bar = bar.strip()
            if not bar: continue
            chord = (re.findall(r'"([^"]+)"', bar) or [None])[0]
            notes, t, carry = [], 0.0, {}
            for acc, l, octs, d in re.findall(r'(_|\^|=)?([A-Ga-gz])([,\']*)(\d*)', re.sub(r'"[^"]*"', '', bar)):
                dur = (int(d) if d else 1) / 4.0   # L:1/16 -> quarters
                if l != 'z':
                    o = 5 if l.islower() else 4; o += octs.count("'") - octs.count(',')
                    L = l.upper()
                    if acc: carry[(L, o)] = {'_': -1, '^': 1, '=': 0}[acc]
                    notes.append((t, dur, 12 * (o + 1) + SEMI[L] + carry.get((L, o), 0)))
                t += dur
            bars.append((chord, notes))
    return bars
bars = parse(os.path.join(HERE, 'hungarian5-pdmx.abc'))
assert len(bars) == 48, len(bars)
A, B = bars[:16], bars[16:32]
ROOT = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def chord_notes(sym):
    mm = re.match(r'([A-G])([b#]?)(m?)(7?)', sym)
    r = ROOT[mm.group(1)] + {'b': -1, '#': 1, '': 0}[mm.group(2)]
    third = 3 if mm.group(3) else 4
    tones = [r, r + third, r + 7] + ([r + 10] if mm.group(4) else [])
    return r, tones
lead, lead2, comp, bass, timp = [], [], [], [], []
form = [(A, 'violin'), (B, 'violin'), (A, 'both'), (B, 'flute'), (A, 'both')]
t0 = 0.0; last = None
for sec, (bs, who) in enumerate(form):
    for k, (sym, notes) in enumerate(bs):
        sym = sym or last; last = sym
        for s, d, p in notes:
            ev = (t0 + s, t0 + s + d * .95, p, 100)
            if who in ('violin', 'both'): lead.append(ev)
            if who == 'flute': lead2.append((ev[0], ev[1], p + 12, 96))
            if who == 'both': lead2.append((ev[0], ev[1], p + 12, 80))
        r, tones = chord_notes(sym)
        # oom-pah: bass root on 1, fifth on 2; chord stabs on the off-beats
        bass.append((t0, t0 + .45, 36 + (r % 12) + (12 if r % 12 < 5 else 0) - 12 + 12, 104))
        bass.append((t0 + 1, t0 + 1.45, 36 + ((r + 7) % 12) + (0 if (r + 7) % 12 >= 5 else 12), 92))
        for off in (.5, 1.5):
            for n in tones[1:3]: comp.append((t0 + off, t0 + off + .3, 60 + (n % 12) - (12 if n % 12 > 7 else 0), 78))
        if k in (7, 15): timp.append((t0, t0 + .9, 43 if r % 12 in (2, 7) else 36 + (r % 12), 96))
        t0 += 2
END = t0
write(os.path.join(HERE, 'hungarian5-source.mid'), 120,
      [('violin', lead), ('flute', lead2), ('comp', comp), ('bass', bass), ('timpani', timp)], end=END)
print('end', END)

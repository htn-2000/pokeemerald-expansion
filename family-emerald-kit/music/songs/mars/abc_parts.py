#!/usr/bin/env python3
"""Parse the multi-part LOTRO ABC transcription of Holst's Mars into one MIDI (one track per part).
Units: L:1/8 with 40 units per 5/4 bar, so 1 unit = 1/8 beat. Standard ABC accidental carry within a bar."""
import re, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from compose_lib import write
SEMI = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}
NOTE = re.compile(r"([_^=]*)([A-Ga-g])([,']*)(\d*)(/?\d*)")
def dur(num, frac):
    d = int(num) if num else 1
    if frac:
        den = frac[1:]; d = d / (int(den) if den else 2)
    return d / 8.0
def parse(text):
    parts = []
    for chunk in re.split(r'\n(?=X:)', text):
        name = re.search(r'%%part-name (.*)', chunk)
        if not name: continue
        body = '\n'.join(l for l in chunk.splitlines() if not re.match(r'^(%|[A-Za-z]:)', l))
        body = re.sub(r'\+[^+]*\+', '', body)
        notes, t, acc, open_tie = [], 0.0, {}, {}
        i = 0
        tokens = re.findall(r"\[[^\]]*\]\d*/?\d*|[_^=]*[A-Ga-g][,']*\d*/?\d*|z\d*/?\d*|\||-", body)
        for tok in tokens:
            if tok == '|': acc = {}; continue
            if tok == '-': continue
            if tok[0] == 'z':
                mm = re.match(r'z(\d*)(/?\d*)', tok); t += dur(mm.group(1), mm.group(2)); continue
            inner = tok[1:tok.index(']')] if tok[0] == '[' else tok
            dmax = 0
            for a, l, o, n, f in NOTE.findall(inner):
                key = (l, o)
                if a: acc[key] = a.count('^') - a.count('_')
                p = 60 + SEMI[l.lower()] + (12 if l.islower() else 0) + 12 * o.count("'") - 12 * o.count(',') + acc.get(key, 0)
                d = dur(n, f); dmax = max(dmax, d)
                notes.append((t, t + d, p, 96))
            t += dmax
        parts.append((name.group(1).strip().replace('Basic ', '').replace(' ', '_').lower(), notes, t))
    return parts
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    parts = parse(open(os.path.join(here, 'p1.abc')).read() + '\n' + open(os.path.join(here, 'p2.abc')).read())
    for n, ns, t in parts: print(n, len(ns), 'beats', t, 'bars', t / 5)
    write(os.path.join(here, 'mars-lotro.mid'), 132, [(('x' if n == 'drum' else '') + n, ns) for n, ns, t in parts])

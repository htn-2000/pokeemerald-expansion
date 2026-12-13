#!/usr/bin/env python3
"""Parse the BruTE (LOTRO) ABC transcription of Dvorak 9/IV into note lists per part.
L:1/4, durations as fractions of a quarter; every note carries its own accidental; no bar lines."""
import re, os
from fractions import Fraction
SEMI = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}
NOTE = re.compile(r"([_^=]*)([A-Ga-g])([,']*)(\d*)(?:/(\d+))?")
def d(num, den): return Fraction(int(num) if num else 1, int(den) if den else 1)
def parse(path):
    parts = []
    for chunk in re.split(r'\n(?=X:)', open(path).read()):
        tm = re.search(r'\[(\w+)\]', chunk.split('\n')[1] if chunk.startswith('X:') else '')
        if not chunk.startswith('X:'): continue
        name = tm.group(1) if tm else 'part'
        body = '\n'.join(l for l in chunk.splitlines() if not re.match(r'^(%|[A-Za-z]:)', l))
        body = re.sub(r'\+[^+]*\+', '', body)
        t = Fraction(0); notes = []
        for tok in re.findall(r"\[[^\]]*\]|[_^=]*[A-Ga-g][,']*\d*(?:/\d+)?|z\d*(?:/\d+)?|-", body):
            if tok == '-': continue
            if tok[0] == 'z':
                mm = re.match(r'z(\d*)(?:/(\d+))?', tok); t += d(mm.group(1), mm.group(2)); continue
            inner = tok[1:-1] if tok[0] == '[' else tok
            dmax = Fraction(0)
            for a, l, o, n, den in NOTE.findall(inner):
                p = 60 + SEMI[l.lower()] + (12 if l.islower() else 0) + 12 * o.count("'") - 12 * o.count(',') + a.count('^') - a.count('_')
                dd = d(n, den); dmax = max(dmax, dd); notes.append((float(t), float(t + dd), p, 96))
            t += dmax
        parts.append((name, notes, float(t)))
    return parts
if __name__ == '__main__':
    for n, ns, t in parse(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lotro94.abc')): print(n, len(ns), round(t, 2))

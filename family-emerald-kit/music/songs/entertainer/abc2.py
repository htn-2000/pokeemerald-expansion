#!/usr/bin/env python3
"""Minimal two-voice ABC reader for entertainer.abc: returns per-voice bar lists of (start, dur, pitch) in beats.
L:1/8, key C (and F in the trio), accidentals carry within a bar, ties merged, chords [..]."""
import re
SEMI = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}
KEYS = {'C': {}, 'F': {'b': -1}}
def voices(path):
    txt = open(path).read()
    parts = re.split(r'^V:(\d)\s*$', txt, flags=re.M)
    out = {}
    for i in range(1, len(parts), 2):
        v = parts[i]; body = parts[i + 1]
        body = '\n'.join(l for l in body.splitlines() if not re.match(r'^(%|[A-Za-z]:)', l))
        body = re.sub(r'%\d+', ' ', body)
        out.setdefault(v, '')
        out[v] += body
    return out
def bars(body):
    body = re.sub(r'![^!]*!', ' ', body)
    raw = re.split(r'\|\]|\|\||\|:|:\||\|', body)
    res = []; key = 'C'
    for b in raw:
        mk = re.search(r'\[K:(\w)\]', b)
        if mk: key = mk.group(1); b = b.replace(mk.group(0), ' ')
        b = re.sub(r'^\s*[12]\s', ' ', b)
        b = b.replace('S', ' ').replace('O', ' ').replace(':', ' ')
        if not re.search(r'[A-Ga-gz]', b): continue
        res.append((key, b))
    return res
def notes(bar, key):
    acc = {}; t = 0.0; out = []
    for tok in re.findall(r"\[[^\]]*\]\d*/?\d*-?|[_^=]*[A-Ga-g][,']*\d*/?\d*-?|z\d*/?\d*|\(3", bar):
        if tok == '(3': continue
        tie = tok.endswith('-'); tok = tok.rstrip('-')
        if tok[0] == 'z':
            mm = re.match(r'z(\d*)(/?)(\d*)', tok); d = int(mm.group(1) or 1) / (int(mm.group(3) or 2) if mm.group(2) else 1)
            t += d / 2; continue
        if tok[0] == '[':
            inner, rest = tok[1:tok.index(']')], tok[tok.index(']') + 1:]
            parts = re.findall(r"([_^=]*)([A-Ga-g])([,']*)", inner)
        else:
            mm = re.match(r"([_^=]*)([A-Ga-g])([,']*)(.*)", tok); parts = [mm.groups()[:3]]; rest = mm.group(4)
        mm = re.match(r'(\d*)(/?)(\d*)', rest); d = int(mm.group(1) or 1) / (int(mm.group(3) or 2) if mm.group(2) else 1)
        for a, l, o in parts:
            k = (l, o)
            if a: acc[k] = a.count('^') - a.count('_')
            alt = acc.get(k, KEYS[key].get(l.lower(), 0))
            p = 60 + SEMI[l.lower()] + (12 if l.islower() else 0) + 12 * o.count("'") - 12 * o.count(',') + alt
            out.append([t, d / 2, p, tie])
        t += d / 2
    return out, t
if __name__ == '__main__':
    import sys
    V = voices(sys.argv[1])
    for v, body in V.items():
        for i, (k, b) in enumerate(bars(body)):
            ns, t = notes(b, k)
            print(v, i + 1, k, t, b.strip()[:60])

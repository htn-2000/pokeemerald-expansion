#!/usr/bin/env python3
"""Tiny reader for the subset of Alda used in rach2-mvt2.alda: parts (a/b: groups), V1:/V2: voices, %marker/@marker,
o/</> octaves, + - _ accidentals, key-sig/transpose, chords with '/', ties '~', dots, rests. Returns notes in beats."""
import re
LET = {'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
VARS = {'solo', 'soloTutti', 'soli', 'accomp', 'tutti'}
def dur_beats(s):
    total = 0.0
    for part in s.split('~'):
        if not part: continue
        mm = re.match(r'(\d+)(\.*)$', part)
        if not mm: continue
        b = 4.0 / int(mm.group(1)); d = b
        for _ in mm.group(2): b /= 2; d += b
        total += d
    return total
def read(text):
    text = re.sub(r'#[^\n]*', '', text)
    text = '\n'.join(l for l in text.split('\n') if not re.match(r'\s*\w+\s*=', l))
    m = re.search(r'\(key-sig! "([^"]*)"\)', text); gks = m.group(1).split() if m else []
    text = re.sub(r'\(tempo![^)]*\)|\(key-sig! [^)]*\)', '', text)
    toks = re.findall(r'\(key-sig "[^"]*"\)|\(transpose -?\d+\)|\([^)]*\)|"[^"]*"|[\w/]+:|%\w+|@\w+|[^\s|]+', text)
    notes = {}; markers = {}; parts = {}
    cur = None; voices = None; vstate = None
    def new_state(): return {'t': 0.0, 'o': 4, 'd': 1.0, 'ks': list(gks), 'tr': 0, 'last': None}
    def close_group():
        nonlocal voices
        if voices:
            mx = max(v['t'] for v in voices.values())
            for p in cur: parts[p]['t'] = mx
        voices = None
    st = None
    i = 0
    while i < len(toks):
        tk = toks[i]; i += 1
        if tk.endswith(':') and not re.match(r'V\d+:', tk):
            close_group()
            names = tuple(tk[:-1].split('/'))
            if i < len(toks) and toks[i].startswith('"'): alias = toks[i][1:-1]; i += 1; parts[alias] = None
            else: alias = None
            cur = names if alias is None else (alias,)
            for n in cur:
                if n not in parts or parts[n] is None: parts[n] = new_state()
            st = parts[cur[0]]; continue
        if re.match(r'V\d+:', tk):
            if voices is None:
                voices = {}; base = dict(parts[cur[0]]); base['ks'] = list(base['ks'])
                voices['_base'] = base
            if tk not in voices:
                v = dict(voices['_base']); v['ks'] = list(v['ks']); voices[tk] = v
            st = voices[tk]; continue
        if tk.startswith('%'): markers[tk[1:]] = st['t']; continue
        if tk.startswith('@'):
            t = markers[tk[1:]]; st['t'] = t
            if voices is None:
                for n in cur: parts[n]['t'] = t
            else:
                for v in voices.values(): v['t'] = t
            continue
        if tk.startswith('(key-sig'):
            st['ks'] = re.search(r'"([^"]*)"', tk).group(1).split(); continue
        if tk.startswith('(transpose'):
            st['tr'] = int(re.search(r'-?\d+', tk).group(0)); continue
        if tk.startswith('(') or tk in VARS: continue
        # a token may be: o4 / < / > / note-or-chord, possibly glued: "<b2/>g2", ">e", "o3"
        if re.match(r'o\d$', tk): st['o'] = int(tk[1:]); continue
        events = tk.split('/')
        chord = []
        for ev in events:
            j = 0
            while j < len(ev) and ev[j] in '<>':
                st['o'] += 1 if ev[j] == '>' else -1; j += 1
            ev = ev[j:]
            if not ev: continue
            if re.match(r'o\d', ev): st['o'] = int(ev[1]); ev = ev[2:]
            if ev.startswith('~'):     # tie continuing the previous note across a barline
                d = dur_beats(ev[1:]); last = st['last']
                if last is not None:
                    lst, k = last; s, e, p = lst[k]; lst[k] = (s, e + d, p)
                st['t'] += d; continue
            mm = re.match(r'([a-gr])([+\-_]*)([\d.~]*)(.*)$', ev)
            if not mm: continue
            l, acc, ds, rest = mm.groups()
            d = dur_beats(ds) if ds else st['d']
            if ds and not ds.startswith('~'):
                first = ds.split('~')[0]; st['d'] = dur_beats(first) if first else st['d']
            chord.append((l, acc, d, st['o']))
            j = 0
            while j < len(rest) and rest[j] in '<>':
                st['o'] += 1 if rest[j] == '>' else -1; j += 1
        if not chord: continue
        t0 = st['t']; adv = min(c[2] for c in chord)
        for l, acc, d, o in chord:
            if l == 'r': continue
            p = 12 * (o + 1) + LET[l]
            if acc: p += acc.count('+') - acc.count('-')
            else: p += (1 if l + '+' in st['ks'] else 0) - (1 if l + '-' in st['ks'] else 0)
            p += st['tr']
            key = cur[0] + ('' if voices is None else '.' + [k for k, v in voices.items() if v is st][0].rstrip(':'))
            lst = notes.setdefault(key, []); lst.append((t0, t0 + d, p)); st['last'] = (lst, len(lst) - 1)
            for extra in cur[1:]: notes.setdefault(extra, []).append((t0, t0 + d, p))
        st['t'] = t0 + adv
    close_group()
    return notes
if __name__ == '__main__':
    import sys
    N = 'C C# D D# E F F# G G# A A# B'.split()
    ns = read(open(sys.argv[1]).read())
    for k, v in ns.items():
        v.sort(); print(k, len(v), 'end', max(e for s, e, p in v))
        print('  ', ' '.join('%s%d@%.2f' % (N[p % 12], p // 12 - 1, s) for s, e, p in v[:18]))

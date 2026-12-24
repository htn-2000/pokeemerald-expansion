"""band.py - small song builder on top of compose_lib: a form made of sections and chords, melodies checked bar by bar."""
import re
from compose_lib import seq, m, write, SEMI
Q = {"":(0,4,7), "m":(0,3,7), "5":(0,7), "7":(0,4,7,10), "m7":(0,3,7,10), "maj7":(0,4,7,11), "sus":(0,5,7), "sus2":(0,2,7),
     "add9":(0,2,4,7), "m9":(0,2,3,7), "dim":(0,3,6), "6":(0,4,7,9)}
class Chord:
    def __init__(s, name):
        s.name = name; top, _, bass = name.partition("/")
        r, q = re.fullmatch(r"([A-G][#b]?)(.*)", top).groups()
        s.root = m(r + "4") % 12; s.pcs = sorted((s.root + x) % 12 for x in Q[q]); s.b = m(bass + "4") % 12 if bass else s.root
    def bass(s, lo): return lo + (s.b - lo) % 12
    def tone(s, k, lo):
        """k-th chord tone counting up from pitch lo"""
        up = [p for p in range(lo, lo + 12) if p % 12 in s.pcs]; return up[k % len(up)] + 12 * (k // len(up))
class Song:
    def __init__(s, form, beats=4):
        s.B = beats; s.bars = [(sec, i, Chord(c)) for sec, cs in form for i, c in enumerate(cs.split())]
        s.at, s.n = {}, {}
        for k, (sec, i, c) in enumerate(s.bars): s.at.setdefault(sec, k * beats); s.n[sec] = s.n.get(sec, 0) + 1
        s.end = len(s.bars) * beats; s.tr = {}
    def add(s, tr, t, d, p, v): s.tr.setdefault(tr, []).append((t, t + d, p, v))
    def put(s, tr, sec, vel, txt, oct=0, bar=0, bars=None, shift=0):
        ns, end = seq(txt, 0.0, vel); want = (bars or s.n[sec] - bar) * s.B
        assert abs(end - want) < 1e-6, f"{tr}/{sec}: {end} beats, wanted {want}"
        t0 = s.at[sec] + bar * s.B; s.tr.setdefault(tr, []).extend((a + t0, b + t0, p + 12 * oct + shift, v) for a, b, p, v in ns)
    def harm(s, src, dst, sec, vel, gap=3):
        """second voice for a melody: the nearest chord tone at least `gap` semitones below each note"""
        lo, hi = s.at[sec], s.at[sec] + s.n[sec] * s.B
        for a, b, p, v in list(s.tr[src]):
            if lo <= a < hi:
                c = s.bars[int(a // s.B)][2]; q = next(x for x in range(p - gap, p - 14, -1) if x % 12 in c.pcs); s.tr.setdefault(dst, []).append((a, b, q, vel))
    def cut(s, t0, t1):
        """silence everything between two beats (the breath before a drop)"""
        for k in s.tr: s.tr[k] = [(a, min(b, t0) if a < t0 else b, p, v) for a, b, p, v in s.tr[k] if not (t0 <= a < t1)]
    def sec(s, name): return s.at[name], s.at[name] + s.n[name] * s.B
    def hits(s, tr, t, p, spec, d=.25):
        """spec: [(offset, velocity)...]"""
        for o, v in spec: s.add(tr, t + o, d, p, v)
    def save(s, path, bpm, order):
        for tr in s.tr: assert tr in order, tr
        write(path, bpm, [(n, sorted(s.tr[n])) for n in order], s.end)
        print(f"{path}: {len(s.bars)} bars, {s.end*60/bpm:.0f} s", s.at)

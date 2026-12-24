"""boss_lib.py: tiny song builder shared by the four Team Magma / Team Aqua boss remixes (songs/boss_*)."""
import os, sys, json
_H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_H + "/.."]
from compose_lib import seq, m, write
Q = {"": (0,4,7), "m": (0,3,7), "5": (0,7,12), "7": (0,4,10), "dim": (0,3,6), "m7": (0,3,10), "sus": (0,5,7), "maj7": (0,4,11)}
class C:
    def __init__(s, n):
        n, _, b = n.partition("/"); k = 2 if len(n) > 1 and n[1] in "#b" else 1
        s.r = m(n[:k] + "4") % 12; s.pcs = [(s.r + x) % 12 for x in Q[n[k:]]]; s.b = m(b + "4") % 12 if b else s.r
    def bass(s, lo): return lo + (s.b - lo) % 12
    def up(s, lo, n):
        """n chord notes going up from pitch lo"""
        out, p = [], lo
        while len(out) < n:
            if p % 12 in s.pcs: out.append(p)
            p += 1
        return out
class Song:
    """time in beats; parts dict name -> (program, volume, pan, max_poly)"""
    def __init__(s, bpb, parts): s.B, s.parts, s.P, s.at, s.n, s.t, s.tempo = bpb, parts, {k: [] for k in parts}, {}, {}, 0, []
    def sec(s, name, bars, bpm=None):
        s.at[name] = s.t; s.n[name] = bars
        if bpm: s.tempo.append([s.t, bpm])
        s.t += bars * s.B; return s.at[name]
    def add(s, tr, t, d, p, v):
        s.P[tr].append((t, t + d, p, int(max(1, min(127, v)))))
    def line(s, tr, t, txt, v, o=0, sh=0, gate=.97, end=None):
        """txt 'C4 1|D4 .5'; v is a number or (from, to)"""
        ns, L = seq(txt, 0, 100); a, b = v if isinstance(v, tuple) else (v, v)
        for x, y, p, _ in ns: s.add(tr, t + x, (y - x) * gate, p + 12*o + sh, a + (b - a) * x / max(L, .01))
        if end is not None: assert abs(L - end) < .02, (tr, t, L, end)
        return L
    def notes(s, tr, t, ns, v, o=0, gate=.97):
        for x, d, p in ns: s.add(tr, t + x, d * gate, p + 12*o, v(x) if callable(v) else v)
    def hits(s, t, spec, v=1.0):
        """spec: 'k 0 1.5|s 1 3' with k kick, s snare, c crash, T/t toms, b boom, x crunch, r riser, o clap, a anvil (custom_brothers only)"""
        K = dict(k=(36,118), s=(38,114), c=(57,104), T=(43,108), t=(45,104), b=(61,122), x=(60,100), r=(63,96), o=(39,92), a=(62,104))
        for part in spec.split("|"):
            n, *ts = part.split()
            for x in ts: s.add("drums", t + float(x), .25 if n not in "bcr" else 2, K[n][0], K[n][1] * v)
    def hats(s, t, step, n, a=100, b=56, every=2, note=84):
        for j in range(n): s.add("hats", t + j*step, step*.5, note, a if j % every == 0 else b)
    def save(s, folder, name, title, bpm, loop=0, group="custom_boss"):
        for t in s.P: s.P[t] = sorted((a, min(b, s.t), p, v) for a, b, p, v in s.P[t] if a < s.t)
        write(f"{folder}/{name}-source.mid", bpm, [(n, s.P[n]) for n in s.P], s.t); nm = list(s.P)
        json.dump(dict(title=title, source=f"{name}-source.mid", tempo_bpm=bpm, beats_per_bar=s.B, start_beat=0, end_beat=s.t, loop_start_beat=loop, voicegroup=group,
            tempo_map=s.tempo, tracks=[dict(name=n, **{"from": [i+1]}, program=s.parts[n][0], volume=s.parts[n][1], pan=s.parts[n][2], max_poly=s.parts[n][3]) for i, n in enumerate(nm)]), open(f"{folder}/plan.json", "w"), indent=1)
        sec, last, cur, out = 0, 0, bpm, {}; ev = sorted(s.tempo) + [[s.t, bpm]]; starts = sorted((v, k) for k, v in s.at.items())
        def clock(b):
            t, x, c = 0, 0, bpm
            for e, q in ev:
                if e >= b: break
                t += (e - x) * 60 / c; x, c = e, q
            return t + (b - x) * 60 / c
        print(name, f"{clock(s.t):.0f} s", {k: f"{int(clock(v)//60)}:{clock(v)%60:04.1f}" for v, k in starts})

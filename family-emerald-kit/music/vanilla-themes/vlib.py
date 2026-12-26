"""vlib.py: helpers for the vanilla-replacement themes. Song = band.Song + a parts table (name -> program, volume, pan, max notes), saved as a
source MIDI, a plan and a finished song. Voicegroup custom_brothers (orchestra + kit + guitars). Kit keys: 36 kick, 38 snare, 40 soft snare,
39 clap, 42/46 hats, 43/45 toms, 54/65 tambourine, 57 crash, 61 boom, 62 anvil, 64 darbuka tap. 127 = noise-chip hats."""
import os, sys, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/.."]
from band import Song as _S, Chord
import midi_tool
CHIP = midi_tool.CHIP
class Song(_S):
    def __init__(s, form, parts, beats=4): super().__init__(form, beats); s.parts = parts
    def each(s, *secs):
        for k, (sec, i, c) in enumerate(s.bars):
            if not secs or sec in secs: yield k * s.B, sec, i, c
    def line(s, tr, t, ns, v):
        for o, d, p in ns: s.add(tr, t + o, d, p, v)
    def drum(s, tr, t, spec, k=1.0):
        """'36:0 2*90|38:1 3' -> key:beats, *velocity"""
        for part in spec.split("|"):
            key, bs = part.split(":")
            for b in bs.split():
                o, _, v = b.partition("*"); s.add(tr, t + float(o), .25, int(key), min(127, int(int(v or 100) * k)))
    def hat(s, t, n, step, on=86, off=52, every=2): [s.add("hats", t + j*step, .1, 84, on if j % every == 0 else off) for j in range(n)]
    def arp(s, tr, t, c, lo, pat, step, v, accent=12, d=None): [s.add(tr, t + j*step, d or step, c.tone(k, lo), v + (accent if j == 0 else 0)) for j, k in enumerate(pat) if k is not None]
    def oom(s, t, c, v=80, lb=38, lc=55, tr="acc", o1=0, d=.4):
        b=c.bass(lb); f=b+7 if (b+7)%12 in c.pcs else b
        s.add("bass",t,.8,b,v+16); s.add("bass",t+2,.8,f if f<lb+12 else f-12,v+10)
        for o in (1,3):
            for k in (1,2): s.add(tr,t+o+o1,d,c.tone(k,lc),v)
    def hit(s, tr, t, p, spec, d=.3):
        for o, v in spec: s.add(tr, t+o, d, p, v)
    def chord(s, tr, t, c, os, lo, v, ks=(1,2), d=.35):
        for o in os:
            for k in ks: s.add(tr, t+o, d, c.tone(k, lo), v)
    def finish(s, name, title, bpm, loop_bar=0, loop=True, vg='custom_brothers'):
        for tr in s.parts: s.tr.setdefault(tr, [])
        os.makedirs(H + "/build", exist_ok=True); s.save(f"{H}/build/{name}-source.mid", bpm, list(s.parts)); order = list(s.parts)
        json.dump(dict(title=title, loop=loop, voicegroup=vg, source=f"{name}-source.mid", tempo_bpm=bpm, beats_per_bar=s.B, start_beat=0, end_beat=s.end, loop_start_beat=loop_bar*s.B,
            tracks=[dict(name=n, **{"from":[i+1]}, program=p, volume=v, pan=x, max_poly=q) for i, (n, (p, v, x, q)) in enumerate(s.parts.items()) if s.tr[n]]), open(f"{H}/build/{name}.json", "w"), indent=1)
        midi_tool.arrange(f"{H}/build/{name}.json", f"{H}/mus_{name}.mid"); s.check(name, order)
    def check(s, name, order):
        """notes at once, and long melody notes a half step from a chord note"""
        ev = []
        for n, (p, v, x, q) in s.parts.items():
            if p not in CHIP: ev += [(a, 1) for a, b, *_ in s.tr[n]] + [(b, -1) for a, b, *_ in s.tr[n]]
        cur = peak = over = 0; last = 0
        for t, d in sorted(ev, key=lambda e: (round(e[0], 3), e[1])):
            if cur > 8: over += t - last
            cur += d; last = t; peak = max(peak, cur)
        print(f"   {name}: at most {peak} sampled notes, over 8 for {over:.1f} of {s.end} beats")
        N = "C C# D Eb E F F# G G# A Bb B".split()
        for n in s.parts:
            if n in ("kit","hats","bass","tick"): continue
            for a, b, p, v in s.tr[n]:
                sec, i, c = s.bars[min(int(a // s.B), len(s.bars) - 1)]
                if b - a >= 1.4 and p % 12 not in c.pcs and min((q - p) % 12 for q in c.pcs) == 1 or b - a >= 1 and p % 12 not in c.pcs and min((p - q) % 12 for q in c.pcs) == 1: print(f"   ? {n} {sec} bar {i+1} beat {a % s.B + 1:g}: {N[p%12]} for {b-a:g} over {c.name}")

"""Team Magma grunt battle remix: Rachmaninoff, Prelude in G minor Op. 23 No. 5 (1901, public domain) cut together with
original synth sections by Claude, 126 bpm. Order: prelude opening / synth 1 / prelude second statement / the slow middle
melody over synths / synth 2. Prelude notes come from rach-prelude23-05.mid, the file the current Magma theme uses."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
import mido, midi_tool
SRC, *_ = midi_tool.load_notes(mido.MidiFile(H + "/rach-prelude23-05.mid"))
RH, LH = SRC[1], SRC[2]
T = {k: [] for k in ("lead","mel","body","piano","pad","bass","arp","drums","timp","hats")}
def groups(ns, a, b):
    g = {}
    for s, e, p, v, *_ in ns:
        if a - 1e-6 <= s < b - 1e-6: g.setdefault(round((s - a) * 96), []).append((s - a, e - a, p, v))
    return [sorted(x, key=lambda n: n[2]) for _, x in sorted(g.items())]
def beat_drums(t0, beats, mode, fill=True):
    """mode: march (backs the prelude), four (club), half (half-time)"""
    b = 0
    while b < beats:
        k = int(b)
        if mode == "four" or mode == "march": T["drums"].append((t0+b, t0+b+.25, 36, 118 if k%2==0 else 108))
        if mode in ("four","march") and k % 2 == 1: T["drums"].append((t0+b+.001, t0+b+.25, 38, 116))
        if mode == "four" and k % 4 == 3: T["drums"].append((t0+b+.75, t0+b+1, 36, 92))
        if mode == "half":
            if k % 4 == 0: T["drums"] += [(t0+b, t0+b+.25, 36, 120), (t0+b+.75, t0+b+1, 36, 96)]
            if k % 4 == 2: T["drums"].append((t0+b, t0+b+.25, 38, 122))
        for j in range(4): T["hats"].append((t0+b+j*.25, t0+b+j*.25+.12, 84, (110 if j==2 else 60) if mode != "half" else (90 if j==0 else 50)))
        b += 1
    if fill:
        T["drums"][:] = [n for n in T["drums"] if not (t0+beats-1 <= n[0] < t0+beats)]
        for j, n in enumerate((38,38,45,43)): T["drums"].append((t0+beats-1+j*.25, t0+beats-.75+j*.25, n, 100+7*j))
def crash(t): T["drums"].append((t, t+1, 57, 104))
def prelude(t0, a, b, synth):
    for g in groups(LH, a, b):
        s = t0 + g[0][0]; T["bass"].append((s, s+.4, max(28, g[0][2]), 112)); 
        if g[0][2] < 48 and len(g) <= 3: T["timp"].append((s, s+.4, max(38, g[0][2]), 84))
    for g in groups(sorted(RH + LH), a, b):          # chords: top note + the two inner notes nearest under it
        s, d = t0 + g[0][0], .22; top = g[-1][2]
        T["mel"].append((s, s+max(d, min(.9, g[-1][1]-g[-1][0])), top, 112))
        up = [n for n in g if 50 <= n[2] < top][-2:]
        for n in up: T["piano"].append((s, s+d, n[2], 104))
        if synth: T["body"].append((s, s+d, top, 104))
        if synth and top + 12 <= 96: T["lead"].append((s, s+d, top + (12 if top < 67 else 0), 92))
E1 = "Gm Gm Eb Eb Cm Cm D D Gm Bb Eb F Cm Gm D D"; E2 = "Gm Eb Bb F Gm Eb Cm D Gm F Eb Bb Cm Gm Eb D"
L1 = """G4 .5|G4 .25|G4 .25|G4 .5|D4 .25|F4 .25|G4 1|Bb4 .5|A4 .5|G4 .5|G4 .25|G4 .25|G4 .5|Bb4 .25|D5 .25|C5 1|Bb4 .5|A4 .5
G4 .5|G4 .25|G4 .25|G4 .5|Bb4 .25|D5 .25|Eb5 1.5|D5 .5|Bb4 1|G4 1|Bb4 1|D5 1
C5 .5|C5 .25|C5 .25|C5 .5|Eb5 .25|F5 .25|G5 1|F5 .5|Eb5 .5|C5 1.5|D5 .5|Eb5 1|C5 1
D5 .5|D5 .25|D5 .25|D5 .5|F#5 .25|A5 .25|F#5 1|Eb5 .5|D5 .5|C5 1|A4 1|F#4 1|A4 1
Bb5 1.5|A5 .5|G5 1|D5 1|F5 1.5|D5 .5|Bb4 2|G5 1.5|F5 .5|Eb5 1|Bb4 1|A4 1|C5 1|F5 1.5|A5 .5|G5 1.5|Eb5 .5|C5 2|Bb4 1|D5 1|G5 2
F#5 1.5|G5 .5|A5 1|F#5 1|D5 3|R 1"""
L2 = """G4 1|A4 1|Bb4 2|G4 1|Bb4 1|Eb5 2|D5 1.5|C5 .5|Bb4 2|A4 1|C5 1|F4 2|G4 1|A4 1|Bb4 1|D5 1|Eb5 2|D5 1|Bb4 1|C5 1.5|D5 .5|Eb5 1|G5 1|F#5 2|D5 2
G5 .5|G5 .25|G5 .25|G5 .5|D5 .25|F5 .25|G5 1|Bb5 1|A5 1.5|G5 .5|F5 1|C5 1|G5 .5|G5 .25|G5 .25|G5 .5|Eb5 .25|F5 .25|G5 1|Bb5 1|F5 1.5|D5 .5|Bb4 2
C5 .5|C5 .25|C5 .25|C5 .5|D5 .25|Eb5 .25|G5 1|Eb5 1|D5 1.5|Bb4 .5|G4 2|G5 .5|F5 .5|Eb5 .5|D5 .5|Eb5 1|G5 1|F#5 2|D5 1|R 1"""
def electro(t0, chords, lead, half=0):
    cs = [Chord(c) for c in chords.split()]; ns, end = seq(lead, t0, 116); assert end - t0 == 4*len(cs), end - t0
    T["lead"] += ns; T["body"] += [(a, b, p, 108) for a, b, p, v in ns]
    for i, c in enumerate(cs):
        t = t0 + 4*i; b = c.bass(31)
        if i < half:
            T["bass"] += [(t, t+1.4, b, 118), (t+1.5, t+1.9, b, 96), (t+2.5, t+3.4, b+12, 108), (t+3.5, t+3.9, b+7, 96)]
        else:
            for j in range(16):
                if j % 4: T["bass"].append((t+j*.25, t+j*.25+.22, b + (12 if j % 4 == 2 else 0), 116 if j%4==2 else 98))
        for j in range(16): T["arp"].append((t+j*.25, t+j*.25+.2, c.tone((0,2,1,3,2,4)[(16*i+j)%6], 62), 100 if j%4==0 else 72))
        T["pad"] += [(t, t+4, c.tone(1, 54), 92), (t, t+4, c.tone(2, 54), 84)]
        if i % 4 == 0:                                            # the prelude's chord knock, as a stab
            for o in (.5,.75,1): T["piano"].append((t+o, t+o+.2, c.tone(2, 60), 100))
t = 0
crash(t); prelude(t, 0, 34, False); beat_drums(t+18, 16, "march"); t += 34
crash(t); electro(t, E1, L1); beat_drums(t, 32, "four"); beat_drums(t+32, 32, "four"); crash(t+32); t += 64
crash(t); prelude(t, 34, 92, True); beat_drums(t, 24, "march"); beat_drums(t+24, 34, "march"); t += 58
for g in groups(RH, 136, 160):                                   # slow middle melody, at half speed over the club pulse
    s = t + 2*g[0][0]
    if g[-1][2] >= 64: T["mel"].append((s, s + 2*max(.5, g[-1][1]-g[-1][0]), g[-1][2], 108)); T["body"].append((s, s + 2*max(.5, g[-1][1]-g[-1][0]), g[-1][2]-12, 80))
for g in groups(LH, 136, 160):
    s = t + 2*g[0][0]; T["arp"].append((s, s+.3, g[0][2]+12 if g[0][2] < 60 else g[0][2], 92))
    if g[0][2] < 46: T["bass"].append((s, s+3.6, g[0][2], 100))
    if g[0][2] >= 55: T["pad"].append((s, s+1.2, g[0][2], 70))
beat_drums(t+16, 16, "half", False); beat_drums(t+32, 16, "march"); t += 48
crash(t); electro(t, E2, L2, 8); beat_drums(t, 32, "half"); beat_drums(t+32, 32, "four"); crash(t+32); t += 64
write(H + "/magma-source.mid", 126, [(k, sorted(v)) for k, v in T.items()], t); print("beats", t, "secs", t*60/126)

"""Dark electronic remix of Rachmaninoff's Isle of the Dead, Op. 29 (1909, public domain) for the Magma Hideout maps.
Kept from the score (../isle_dead, Alexander Wallner's CC0 edition): the 5/8 rowing figure, the A pedal, the horn call, the oboe
sighs, the trumpet calls and the chromatic climb. Added: bass, drums, chip echoes, organ, and the medieval Dies irae chant that the
piece quotes, hinted at on low organ early and stated in full at the peak.
Shape: one long accumulation. Layers join one at a time and nothing drops out before the peak; no drum roll, no silence.
Afterwards the layers leave in the opposite order until only the rowing is left. Time unit here: eighth notes, 5 to a bar."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/../..", H + "/.."]
import mido, midi_tool as mt
from compose_lib import write, m
T, *_ = mt.load_notes(mido.MidiFile(H + "/../isle_dead/isle-source.mid"))
def bar(tr, b, pick="top"):
    """bar b of a source part as (offset, length, pitch) in eighths"""
    ns = [n for n in T[tr] if (b-1)*2.5 - 1e-6 <= n[0] < b*2.5 - 1e-6]
    return [((n[0] - (b-1)*2.5)*2, (n[1]-n[0])*2, n[2]) for n in mt.pick_notes(ns, pick, 1)]
HP, FL, OB, CL, HN1, HN2, HN3, TP, TIMP, VN1, VN2, VC, CB = 18, 1, 3, 5, 9, 10, 11, 12, 16, 19, 20, 22, 24
#        section, source bars (None = newly written bars)
FORM = [("row", range(5, 9)), ("wake", range(13, 21)), ("chant", [None]*8), ("call", range(21, 29)), ("sigh", range(37, 45)),
        ("rise", range(45, 53)), ("climb", range(53, 57)), ("peak", [None]*8), ("wave", range(57, 61)), ("sink", [None]*11)]
bars = [(s, i, b) for s, bs in FORM for i, b in enumerate(bs)]; at = {}
for k, (s, i, b) in enumerate(bars): at.setdefault(s, k)
P = {n: [] for n in ("row", "horn", "violins", "lead", "organ", "reese", "drums", "timp", "arp", "hats")}
def add(tr, k, o, d, p, v): P[tr].append(((k*5 + o)/2, (k*5 + o + d)/2, p, int(max(1, min(127, v)))))
FIG = {"Am": "A2 C3 B2 E3 A3", "F": "F2 A2 G2 C3 F3", "Em": "E2 G2 F#2 B2 E3", "Dm": "D3 F3 E3 A3 D4", "G": "G2 B2 A2 D3 G3", "E": "E2 G#2 F2 B2 E3"}
ROOT = {"Am": 33, "F": 29, "Em": 28, "Dm": 38, "G": 31, "E": 28}
def fig(c): return [(j, 1, m(x)) for j, x in enumerate(FIG[c].split())]
lvl = {"row": 62, "wake": 70, "chant": 78, "call": 86, "sigh": 92, "rise": 100, "climb": 112, "peak": 122, "wave": 104, "sink": 80}
order = [s for s, _ in FORM]; n_of = {s: len(b) for s, b in FORM}
def level(s, i):
    nx = order[order.index(s)+1] if s != "sink" else "row"; return lvl[s] + (lvl[nx] - lvl[s]) * i / n_of[s]
CHANT = [("C", 5, 0, 2), ("B", 4, 2, 3), ("C", 5, 5, 2), ("A", 4, 7, 3), ("B", 4, 10, 2), ("G", 4, 12, 3), ("A", 4, 15, 5)]
def chant(tr, k, v, o=0, shift=0): [add(tr, k, t, d*.97, m(f"{n}{x}") + 12*o + shift, v) for n, x, t, d in CHANT]
PEAKCH = ["Am", "F", "Em", "Am", "Dm", "F", "G", "E"]
for k, (s, i, b) in enumerate(bars):
    L = level(s, i); acc = lambda j: (1.12 if j in (0, 2) else .9)
    # rowing: the score's own figures wherever it has them
    if s == "row": r = bar(VC, b)
    elif s == "wake": r = bar(VC, b) if b < 17 else bar(VN2, b)
    elif s == "chant": r = fig("Am") if i % 4 < 3 else [(0,1,m("A2")),(1,1,m("C3")),(2,1,m("A#2")),(3,1,m("D3")),(4,1,m("A3"))]
    elif s == "call": r = bar(VN2, b) if b < 25 else fig("Dm")
    elif s in ("sigh", "climb"): r = bar(VN1, b) or fig("Dm")
    elif s == "rise": r = bar(VC, b, "bottom") if b < 49 else bar(VN1, b)
    elif s == "peak": r = fig(PEAKCH[i])
    elif s == "wave": r = [(j, 1, p) for j, p in enumerate((m("B3"), m("D4"), m("F4"), m("G#4"), m("F4")))]
    else: r = fig(("Am", "F", "Am", "Dm", "Am", "Am", "F", "Am", "Am", "Am", "Am")[i])
    r = [(o, min(d, 1.05), p) for o, d, p in r if d < 2.1] or fig("Am")
    for o, d, p in r: add("row", k, o, d*.92, p, L*acc(o) + (6 if s == "sink" else 0))
    # low end: the A pedal under almost everything, as in the score
    low = {"call": 33 if i < 4 else 38, "sigh": 38 if i < 4 else 34 if i < 6 else 33, "peak": ROOT[PEAKCH[i]] if s == "peak" else 33}.get(s, 33)
    if s == "climb": low = (33, 33, 33, 28)[i]
    if s == "wake" and i >= 2: add("reese", k, 0, 4.8, low, 40 + 4*i)
    elif s == "chant": [add("reese", k, o, d, low, L*q*.82) for o, d, q in ((0, 1.7, 1), (2, 2.6, .9))]
    elif s in ("call", "sigh"): [add("reese", k, o, d, low + x, L*q + 10) for o, d, x, q in ((0, 1.4, 0, 1), (2, .9, 0, 1), (3.5, .45, 0, .8), (4, .9, 0 if i % 2 == 0 else -5 if low == 33 else 7-12, .9))]
    elif s in ("rise", "climb", "peak"): [add("reese", k, o, d, low + x, L*q + 10) for o, d, x, q in ((0, .9, 0, 1), (1, .45, 0, .75), (1.5, .45, 12, .8), (2, .9, 0, 1), (3, .45, 0, .75), (3.5, .45, 0, .85), (4, .9, 12 if i % 2 else 0, .9))]
    elif s == "wave": add("reese", k, 0, 4.9, 29, 112 - 8*i)
    elif s == "sink" and i < 5: add("reese", k, 0, 4.8 - .5*i, 33, 84 - 9*i)
    if s in ("row", "sink"):
        if s == "row" or i >= 5: add("timp", k, 0, 2, 45, 66 if s == "row" else 60); add("timp", k, 2, 3, 40, 58 if s == "row" else 52)
    if s in ("wake",): add("timp", k, 0, 2, 45, L*.9); add("timp", k, 2, 3, 40, L*.75)
    if s in ("peak", "climb") : add("timp", k, 0, 2, low + 12 if low >= 26 else low + 24, L*.9)
    if s == "wave": add("timp", k, 0, 5, 41, 100 - 10*i)
    # beat: arrives as a heartbeat and only ever gains notes until the peak
    D = {"chant": [(36, 0, 1)], "call": [(36, 0, 1), (38, 2, .82)], "sigh": [(36, 0, 1), (38, 2, .88), (36, 3.5, .8)],
         "rise": [(36, 0, 1), (38, 2, .95), (36, 3.5, .85), (45, 4, .72), (43, 4.5, .74)], "climb": [(36, 0, 1), (38, 2, .95), (36, 3, .85), (36, 4, .85)],
         "peak": [(36, 0, 1), (36, 1.5, .8), (38, 2, 1), (36, 3.5, .9), (45, 4, .8), (43, 4.5, .85)], "wave": [(36, 0, .9)]}.get(s, [])
    if s == "chant" and i >= 4: D = D + [(36, 2, .6)]
    if s == "sink" and i < 6: D = [(36, 0, 1 - .1*i)]
    for n, o, q in D: add("drums", k, o, .5, n, (L + 8)*q)
    if (s in ("call", "rise", "peak", "wave") and i == 0) or (s == "peak" and i == 4): add("drums", k, .02, 2, 57, 78 if s == "call" else 104)
    H8 = {"sigh": (0, 1, 2, 3, 4), "rise": [j/2 for j in range(10)], "climb": [j/2 for j in range(10)], "peak": [j/2 for j in range(10)]}.get(s, ())
    for o in H8: add("hats", k, o, .22, 84, (74 if o in (0, 2) else 46 if o % 1 == 0 else 34) * L/100)
    # chip echo of the rowing, half an eighth late and an octave up, slowly fading in
    if s not in ("row", "wake", "wave") and not (s == "sink" and i > 6):
        g = {"chant": .34 + .03*i, "call": .6, "sigh": .7, "rise": .8, "climb": .9, "peak": .95, "sink": .7 - .09*i}[s]
        for o, d, p in r:
            q = p + (12 if p < 62 else 0)
            if s in ("rise", "climb", "peak"): add("arp", k, o, .45, q, L*g)
            add("arp", k, o + .5, .45, q + (12 if s == "peak" and q < 66 else 0), L*g*.72)
def line(tr, sec, src, b0, n, v, o=0, pick="top"):
    for j in range(n):
        for a, d, p in bar(src, b0 + j, pick): add(tr, at[sec] + bars[at[sec]][1] + j, a, d*.98, p + 12*o, v + 2*j)
# horn: the slow E-F, G-A swell, then the call; later the trumpets' part underneath the lead
for j, (a, b2) in enumerate(((52, 53), (52, 53), (55, 57), (55, 57))): add("horn", at["wake"]+j, 0, 3, a, 84+3*j); add("horn", at["wake"]+j, 3, 1.95, b2, 78+3*j)
add("horn", at["wake"]+4, 0, 9.8, 57, 88); add("horn", at["wake"]+6, 0, 9.8, 52, 80)
line("horn", "call", HN1, 21, 8, 106); add("horn", at["sigh"], 0, 9.8, 50, 84)
for j, p in ((2, 57), (3, 58), (4, 58), (6, 57)): add("horn", at["sigh"]+j, 0, 4.9 if j < 4 else 9.8, p, 84)
# violins: oboe sighs, then the rising line
line("violins", "sigh", OB, 38, 3, 100); 
for j, p, d in ((4, 70, 9.8), (6, 69, 5), (7, 67, 5)): add("violins", at["sigh"]+j, 0, d, p, 96)
for j in range(4):
    for a, d, p in bar(OB, 49 + j): add("violins", at["rise"]+4+j, a, d*.98, p, 104 + 2*j)
line("violins", "climb", FL, 53, 4, 112)
def calls(tr, v):
    for j in range(2, 8):
        for a, d, p in bar(TP, 45 + j): add(tr, at["rise"]+j, a, d*.98, p, v + 2*j)
calls("lead", 92)
line("lead", "climb", CL, 53, 3, 100)
for a, p in enumerate((67, 68, 69, 70)): add("lead", at["climb"]+3, 1+a, .95, p, 112 + 3*a)
# the chant: a hint on low organ, then in full on lead, violins, organ and horn
chant("organ", at["chant"], 112, -1); chant("organ", at["chant"]+4, 122, -1); chant("horn", at["chant"]+4, 78, -1)
for r in (0, 4):
    chant("lead", at["peak"]+r, 124, 0); chant("violins", at["peak"]+r, 120, 1 if r else 0)
    chant("horn", at["peak"]+r, 112, -1)
for i, c in enumerate(PEAKCH):
    for p in {"Am": (57, 64), "F": (57, 60), "Em": (55, 59), "Dm": (57, 62), "G": (59, 62), "E": (59, 64)}[c]: add("organ", at["peak"]+i, 0, 4.9, p, 68)
# second half of the peak rides the harmony down through D minor and G to E, where the last chant note falls from A to G sharp
def fall(tr):
    t0 = (at["peak"]+7)*2.5; P[tr] = [(s, e, p, v) if s < t0 - 1e-6 or s >= t0+2.5 else (s, s+1.0, p, v) for s, e, p, v in P[tr]]; q = [n for n in P[tr] if t0-1e-6 <= n[0] < t0+2.5]
    for n in q: P[tr].append((n[1], t0+2.45, n[2]-1, n[3]))
for tr in ("lead", "violins", "horn"): fall(tr)
# the wave breaks: high F-E-F from the score over B diminished, then everything lets go
w = at["wave"]
for tr, o, v in (("violins", 0, 116), ("lead", -12, 104)):
    for a, d, p, q in ((0, 6.9, 89, 1), (7, 2, 88, .92), (9, 3, 89, .9), (12, 8, 86, .8)): add(tr, w, a, d*.98, p + o - (12 if tr == "violins" else 0), v*q)
for p in (59, 65): add("organ", w, 0, 14.9, p, 66)
add("organ", w+3, 0, 4.9, 56, 72); add("horn", w, 0, 9.8, 56, 100); add("horn", w+2, 0, 9.8, 53, 84)
s0 = at["sink"]
for j, p, d, v in ((0, 64, 9.8, 82), (2, 60, 5, 76), (3, 62, 5, 72), (4, 60, 5, 66), (5, 59, 4.9, 60)): add("violins", s0+j, 0, d, p, v)
chant("horn", s0+6, 72, -1); add("organ", s0, 0, 19.8, 45, 60)
END = len(bars)*2.5
for t in P: P[t] = sorted((s, min(e, END), p, v) for s, e, p, v in P[t] if s < END)
write(H + "/isle-remix-source.mid", 92, [(n, P[n]) for n in P], END)
import json
MIX = dict(row=(48,104,-8,1), horn=(60,92,-16,1), violins=(41,106,12,1), lead=(39,104,4,1), organ=(19,88,16,2), reese=(38,84,0,1), drums=(0,120,0,2), timp=(47,104,0,1), arp=(80,84,22,1), hats=(127,90,-10,1))
json.dump(dict(title="Isle of the Dead, electronic remix (Magma Hideout)", source="isle-remix-source.mid", tempo_bpm=92, beats_per_bar=5, start_beat=0, end_beat=END, loop_start_beat=0, voicegroup="custom_remix",
     tracks=[dict(name=n, **{"from": [i+1]}, program=MIX[n][0], volume=MIX[n][1], pan=MIX[n][2], max_poly=MIX[n][3]) for i, n in enumerate(P)]), open(H + "/plan.json", "w"), indent=1)
print(len(bars), "bars", END*60/92, "s", {s: round(k*2.5*60/92, 1) for s, k in at.items()})

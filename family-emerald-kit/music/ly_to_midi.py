#!/usr/bin/env python3
"""ly_to_midi.py - turn simple LilyPond voices into a MIDI WITHOUT running LilyPond.

LilyPond files can contain Scheme code, so a downloaded .ly is untrusted and shouldn't be compiled blindly.
This reads only the notes. Handles: \\relative, English or German note names (deutsch: h = B, b = B-flat),
durations with dots, ties, rests (r, R), \\tuplet n/m, simple <chords>. Ignores dynamics, slurs, articulations.

  python3 ly_to_midi.py out.mid --tempo 50 --time 3/4 --german voice1.ily voice2.ily ...
Each file's first \\relative block is one MIDI track.
"""
import re, sys, argparse
from fractions import Fraction as F
import mido

ap = argparse.ArgumentParser()
ap.add_argument("out"); ap.add_argument("files", nargs="+")
ap.add_argument("--tempo", type=float, default=60); ap.add_argument("--time", default="4/4")
ap.add_argument("--german", action="store_true")
a = ap.parse_args()

LET = "cdefgab"; SEMI = [0, 2, 4, 5, 7, 9, 11]
NOTE_RE = re.compile(r"^([a-h])((?:is|es|s)*)([',]*)([!?]?)$")

def name_to(letter, acc):
    if a.german and letter == "h": return 6, 0
    if a.german and letter == "b": return 6, -1 - acc.count("es")
    li = LET.index(letter)
    alt = acc.count("is") - acc.count("es")
    if acc.startswith("s"): alt = -1 - acc[1:].count("es")       # es = E-flat, as = A-flat
    return li, alt

def unfold(src):
    """mark \\repeat volta/unfold N { ... } blocks; parse() copies the notes N times (alternatives not supported)."""
    out = ""
    while True:
        m = re.search(r"\\repeat\s+(?:volta|unfold|segno)\s+(\d+)\s*\{", src)
        if not m: return out + src
        depth = 1; i = m.end()
        while depth:
            depth += {"{": 1, "}": -1}.get(src[i], 0); i += 1
        out += src[:m.start()] + f" REPSTART{m.group(1)} " + unfold(src[m.end():i - 1]) + " REPEND "
        src = src[i:]

def tokens(src):
    src = re.sub(r"%[^\n]*", "", src)
    src = unfold(src)
    src = re.sub(r'"[^"]*"', " ", src)
    m = re.search(r"\\relative\s+([a-h][',]*)\s*\{", src)
    start, body = m.group(1), src[m.end():]
    depth = 1; i = 0
    while depth and i < len(body):
        depth += {"{": 1, "}": -1}.get(body[i], 0); i += 1
    body = body[:i - 1]
    body = re.sub(r"\\tuplet\s+(\d+)/(\d+)(?:\s+\d+)?\s*\{", r" TUP\1/\2 ", body)
    body = re.sub(r"\\[A-Za-z]+(?:\s*=\s*#?'?\([^)]*\))?", " ", body)       # commands, dynamics
    body = re.sub(r"\\[<>!]", " ", body)                                       # \< \> \!
    body = re.sub(r"-+[>^.\-_!+]|[_^]\S", " ", body)                          # articulations
    body = re.sub(r"[()\[\]|]", " ", body)
    body = re.sub(r">(?=\d)", " >", re.sub(r">(?!\d)", " > ", body.replace("<", " < "))).replace("~", " ~ ").replace("}", " } ")
    return start, body.split()

def parse(path):
    start, toks = tokens(open(path, encoding="utf-8").read())
    m = NOTE_RE.match(start); li, _ = name_to(m.group(1), "")
    ref = (li, 3 + m.group(3).count("'") - m.group(3).count(","))   # c' = middle C (MIDI 60)
    t = F(0); dur = F(1, 4); notes = []; scale = F(1); tie = False; chord = None; cref = None
    def pitch(tok):
        nonlocal ref
        mm = NOTE_RE.match(tok)
        letter, acc, octs = mm.group(1), mm.group(2), mm.group(3)
        li, alt = name_to(letter, acc)
        best = None
        for o in range(ref[1] - 1, ref[1] + 2):
            d = (o * 7 + li) - (ref[1] * 7 + ref[0])
            if abs(d) <= 3 and (best is None or abs(d) < abs(best[1])): best = (o, d)
        o = best[0] + octs.count("'") - octs.count(",")
        ref = (li, o)
        return 12 * (o + 1) + SEMI[li] + alt
    stack = []
    for tok in toks:
        if tok.startswith("REPSTART"):
            stack.append((int(tok[8:]), len(notes), t)); continue
        if tok == "REPEND":
            n, i0, t0 = stack.pop(); seg = [x[:] for x in notes[i0:]]; span = t - t0
            for k in range(1, n):
                notes += [[a + span * k, b + span * k, q] for a, b, q in seg]
            t += span * (n - 1); continue
        if tok.startswith("TUP"):
            n, d = tok[3:].split("/"); scale = F(int(d), int(n)); continue
        if tok == "}": scale = F(1); continue
        if tok == "~": tie = True; continue
        if tok == "<": chord = []; cref = None; continue
        mm = re.match(r"^>(\d+)?(\.*)$", tok)
        if mm and chord is not None:
            if mm.group(1): dur = F(1, int(mm.group(1))) * (2 - F(1, 2 ** len(mm.group(2))))
            for p in chord: notes.append([t, t + dur * scale, p])
            ref = cref; t += dur * scale; chord = None; continue
        mm = re.match(r"^([a-hrR][a-z]*[',]*[!?]?)(\d+)?(\.*)(\*\d+)?$", tok)
        if not mm: continue
        body, dn, dots = mm.group(1), mm.group(2), mm.group(3)
        if dn: dur = F(1, int(dn)) * (2 - F(1, 2 ** len(dots)))
        d = dur * scale * (int(mm.group(4)[1:]) if mm.group(4) else 1)
        if body[0] in "rR":
            t += d; tie = False; continue
        if not NOTE_RE.match(body): continue
        p = pitch(body)
        if chord is not None:
            chord.append(p)
            if cref is None: cref = ref
            continue
        if tie and notes and notes[-1][2] == p and notes[-1][1] == t:
            notes[-1][1] = t + d
        else:
            notes.append([t, t + d, p])
        tie = False; t += d
    return notes

num, den = map(int, a.time.split("/"))
mid = mido.MidiFile(type=1, ticks_per_beat=480)
c = mido.MidiTrack(); mid.tracks.append(c)
c.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(a.tempo)))
c.append(mido.MetaMessage("time_signature", numerator=num, denominator=den))
for ch, f in enumerate(a.files):
    notes = parse(f)
    tr = mido.MidiTrack(); mid.tracks.append(tr)
    tr.append(mido.MetaMessage("track_name", name=f))
    ev = []
    for s, e, p in notes:
        ev.append((int(s * 4 * 480), 1, mido.Message("note_on", channel=ch, note=p, velocity=80)))
        ev.append((int(e * 4 * 480), 0, mido.Message("note_off", channel=ch, note=p, velocity=0)))
    ev.sort(key=lambda x: (x[0], x[1])); last = 0
    for tt, _, m in ev: tr.append(m.copy(time=tt - last)); last = tt
    print(f"{f}: {len(notes)} notes, {float(notes[-1][1]) * 4 if notes else 0:.1f} beats")
mid.save(a.out)

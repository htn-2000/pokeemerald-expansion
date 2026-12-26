#!/usr/bin/env python3
"""midi_tool.py - look at a MIDI and arrange it for the GBA (pokeemerald-expansion + custom_gm voicegroup).

  python3 midi_tool.py inspect song.mid            # what's in the file: tracks, instruments, ranges, polyphony
  python3 midi_tool.py arrange plan.json out.mid   # build a game-ready MIDI from a plan (see README.md)

GBA limits this respects:
  * at most 10 music tracks (Emerald's BGM player has 10)
  * Emerald mixes only 5 sampled ("directsound") notes at once, plus 4 chip channels
    (square 1, square 2, wave, noise) that each play 1 note. Plans cap notes per track (max_poly).
  * Program 0 = drum kit (GM drum notes). Piano is program 1.
Needs: pip install mido
"""
import json, sys, os, collections
import mido

GM = ["piano","bright piano","e.grand","honky-tonk","e.piano 1","e.piano 2","harpsichord","clavinet","celesta","glockenspiel",
"music box","vibraphone","marimba","xylophone","tubular bells","dulcimer","drawbar organ","perc organ","rock organ","church organ",
"reed organ","accordion","harmonica","tango accordion","nylon guitar","steel guitar","jazz guitar","clean guitar","muted guitar",
"overdrive guitar","distortion guitar","guitar harmonics","acoustic bass","fingered bass","picked bass","fretless bass","slap bass 1",
"slap bass 2","synth bass 1","synth bass 2","violin","viola","cello","contrabass","tremolo strings","pizzicato","harp","timpani",
"strings","slow strings","synth strings 1","synth strings 2","choir aahs","voice oohs","synth voice","orchestra hit","trumpet",
"trombone","tuba","muted trumpet","french horn","brass section","synth brass 1","synth brass 2","soprano sax","alto sax","tenor sax",
"baritone sax","oboe","english horn","bassoon","clarinet","piccolo","flute","recorder","pan flute","blown bottle","shakuhachi",
"whistle","ocarina","square lead","saw lead","calliope","chiff","charang","voice lead","fifths","bass+lead","new age pad","warm pad",
"polysynth","choir pad","bowed pad","metallic pad","halo pad","sweep pad"] + [f"fx/ethnic/perc {i}" for i in range(96,128)]
CHIP = {6:"wave",7:"square1",80:"square1",81:"square2",82:"wave",83:"wave",84:"wave",86:"square2",87:"wave",88:"wave",89:"wave",
        90:"wave",92:"wave",93:"wave"} | {i:"noise" for i in range(119,128)}
# GM drum notes the Emerald 'rs' drum kit lacks -> closest note it has
DRUM_FIX = {35:36,37:38,44:42,49:57,51:53,52:57,56:54,58:57,61:62,63:64,65:64,66:64,67:62,68:64,69:54,70:54,
            71:53,72:53,73:42,74:42,75:62,76:62,77:64,78:62,79:64,80:53,81:53}
OUT_TPB = 96


def load_notes(mid):
    """Return {track_index: [(start_beat, end_beat, pitch, vel, channel, program)]}, tempos, timesigs, length."""
    tpb = mid.ticks_per_beat
    tracks, tempos, sigs = {}, [], []
    length = 0
    for ti, tr in enumerate(mid.tracks):
        t = 0; prog = collections.defaultdict(int); open_ = {}; out = []
        for m in tr:
            t += m.time
            b = t / tpb
            if m.type == "set_tempo": tempos.append((b, mido.tempo2bpm(m.tempo)))
            elif m.type == "time_signature": sigs.append((b, m.numerator, m.denominator))
            elif m.type == "program_change": prog[m.channel] = m.program
            elif m.type == "note_on" and m.velocity:
                open_.setdefault((m.channel, m.note), []).append((b, m.velocity, prog[m.channel]))
            elif m.type in ("note_off", "note_on"):
                st = open_.get((m.channel, m.note))
                if st:
                    s, v, p = st.pop(0)
                    out.append((s, b, m.note, v, m.channel, p))
        length = max(length, t / tpb)
        if out:
            tracks[ti] = sorted(out)
    return tracks, tempos, sigs, length


def max_poly(notes):
    ev = sorted([(s, 1) for s, e, *_ in notes] + [(e, -1) for s, e, *_ in notes], key=lambda x: (x[0], x[1]))
    cur = best = 0
    for _, d in ev:
        cur += d; best = max(best, cur)
    return best


def inspect(path):
    mid = mido.MidiFile(path)
    tracks, tempos, sigs, length = load_notes(mid)
    print(f"file: {path}\nformat {mid.type}, {mid.ticks_per_beat} ticks/beat, {length:.1f} beats, {mid.length:.0f} s at file tempo")
    print("tempos:", [(round(b, 2), round(bpm, 1)) for b, bpm in tempos[:8]], "..." if len(tempos) > 8 else "")
    print("time sigs:", sigs[:8])
    for ti, ns in tracks.items():
        chans = sorted({n[4] for n in ns}); progs = sorted({n[5] for n in ns})
        lo = min(n[2] for n in ns); hi = max(n[2] for n in ns)
        name = next((m.name for m in mid.tracks[ti] if m.type == "track_name"), "")
        kind = "DRUMS (ch10)" if chans == [9] else ", ".join(GM[p] for p in progs)
        print(f"  track {ti:2} '{name}': {len(ns)} notes, ch {[c+1 for c in chans]}, {kind}, range {lo}-{hi}, "
              f"max poly {max_poly(ns)}, first note beat {ns[0][0]:.2f}")


def pick_notes(notes, mode, k):
    """Group notes that start together; keep the top/bottom k (or drop the top one: 'below_top')."""
    groups = collections.defaultdict(list)
    for n in notes: groups[round(n[0] * 24)].append(n)
    out = []
    for g in groups.values():
        g.sort(key=lambda n: n[2])
        if mode == "top": out += g[-k:]
        elif mode == "bottom": out += g[:k]
        elif mode == "below_top": out += g[:-1][-k:] if len(g) > 1 else []
        else: out += g
    return sorted(out)


def limit_poly(notes, k):
    """Cut notes short so no more than k sound at once (newest note wins)."""
    res = []
    active = []
    for n in sorted(notes):
        s = n[0]
        active = [a for a in active if a[1] > s]
        while len(active) >= k:
            old = min(active, key=lambda a: a[0])
            active.remove(old)
            i = res.index(old); res[i] = (old[0], s) + old[2:]
        res.append(n); active.append(n)
    return [n for n in res if n[1] - n[0] >= 1 / 24]


def drum_pattern(spec, start, end, bpb):
    """Generated drum part. spec: {pattern: rock|battle|halftime|march, crash_every: bars, fill_every: bars, hats: true}"""
    pat = spec.get("pattern", "battle")
    hats = spec.get("hats", True)
    crash_every = spec.get("crash_every", 8); fill_every = spec.get("fill_every", 8)
    skip = set(spec.get("skip_bars", []))
    notes = []
    bar = 0; b = start
    while b < end - 1e-6:
        if bar not in skip:
            last_of_phrase = fill_every and (bar + 1) % fill_every == 0
            for beat in range(bpb):
                t = b + beat
                if pat == "battle":       # kick on 1 and the "and" of 2, snare 2 & 4, driving 8th hats
                    if beat % 2 == 0: notes.append((t, 36, 112))
                    if beat == 1: notes.append((t + 0.5, 36, 96))
                    if beat % 2 == 1: notes.append((t, 38, 110))
                elif pat == "rock":
                    if beat % 2 == 0: notes.append((t, 36, 110))
                    else: notes.append((t, 38, 108))
                elif pat == "halftime":
                    if beat == 0: notes.append((t, 36, 112))
                    if beat == 2: notes.append((t, 38, 112))
                elif pat == "march":
                    notes.append((t, 38 if beat % 2 else 36, 100))
                    notes.append((t + 0.5, 40, 70))
                if hats: notes += [(t, 42, 70), (t + 0.5, 42, 55)]   # set "hats": false and add a "hats" part to use the noise chip
            if last_of_phrase:           # snare/tom fill over the last beat
                notes = [n for n in notes if n[0] < b + bpb - 1]
                for i, nn in enumerate([38, 38, 45, 43]):
                    notes.append((b + bpb - 1 + i * 0.25, nn, 100 + i * 5))
            if crash_every and bar % crash_every == 0:
                notes.append((b, 57, 100))
        bar += 1; b += bpb
    return [(t, t + 0.25, n, v, 9, 0) for t, n, v in notes if t < end]


def arrange(plan_path, out_path):
    plan = json.load(open(plan_path))
    base = os.path.dirname(os.path.abspath(plan_path))
    src = mido.MidiFile(os.path.join(base, plan["source"]))
    tracks, tempos, sigs, length = load_notes(src)
    start = plan.get("start_beat", 0); end = plan.get("end_beat", length)
    loop_start = plan.get("loop_start_beat", start)
    bpb = plan.get("beats_per_bar", sigs[0][1] if sigs else 4)
    bpm = plan.get("tempo_bpm", tempos[0][1] if tempos else 120)
    transpose = plan.get("transpose", 0)
    parts = plan["tracks"]
    if len(parts) > 10: sys.exit("plan has more than 10 tracks; Emerald's music player plays 10")

    out = mido.MidiFile(type=1, ticks_per_beat=OUT_TPB)
    cond = mido.MidiTrack(); out.tracks.append(cond)
    ev = [(0, mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm))),
          (0, mido.MetaMessage("time_signature", numerator=int(bpb if bpb == int(bpb) else bpb*2), denominator=4 if bpb == int(bpb) else 8))]
    for b, t_bpm in plan.get("tempo_map", []):          # [[beat, bpm], ...] tempo changes (ritardando etc.)
        if start < b < end: ev.append((round((b - start) * OUT_TPB), mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(t_bpm))))
    if plan.get("loop", True):
        ev += [(round((loop_start - start) * OUT_TPB), mido.MetaMessage("marker", text="[")),
               (round((end - start) * OUT_TPB), mido.MetaMessage("marker", text="]"))]
    write_track(cond, ev, end - start)

    ds_budget = 0
    for ch, part in enumerate(parts):
        prog = part.get("program", 1)
        if part.get("generate") == "drums":
            notes = drum_pattern(part, start, end, bpb); prog = 0
        elif part.get("generate") == "hats":     # 8th-note hi-hats on the noise chip (saves a sampled voice)
            prog = part.get("program", 127); hn = part.get("hat_note", 84)
            notes = [(start + i * 0.5, start + i * 0.5 + 0.25, hn, 110 if i % 2 == 0 else 80, 0, prog)
                     for i in range(int((end - start) * 2))]
        else:
            sel = part.get("from", [])
            notes = [n for ti in sel for n in tracks.get(ti, [])]
            if "channel" in part: notes = [n for n in notes if n[4] + 1 == part["channel"]]
            notes = [n for n in notes if start <= n[0] < end]
            lo, hi = part.get("note_range", [0, 127])
            notes = [n for n in notes if lo <= n[2] <= hi]
            notes = [n for n in notes if n[1] - n[0] >= part.get("min_len", 0) - 1e-6]
            notes = pick_notes(notes, part.get("pick", "all"), part.get("max_poly", 16))
            shift = 12 * part.get("octave", 0) + (0 if prog == 0 else transpose)
            notes = [(s, min(e, end), p + shift) + tuple(r) for s, e, p, *r in notes]
            if prog == 0: notes = [(s, e, DRUM_FIX.get(p, p)) + tuple(r) for s, e, p, *r in notes]
        k = 1 if prog in CHIP else part.get("max_poly", 16)
        notes = limit_poly(notes, k)
        if prog not in CHIP: ds_budget += min(k, max_poly(notes)) if notes else 0
        vs = part.get("velocity_scale", 1.0); vmin = part.get("velocity_min", 1)
        dyn = plan.get("dynamics")                         # [[beat, velocity], ...] overall loudness curve
        if dyn and not part.get("ignore_dynamics"):
            def curve(b):
                if b <= dyn[0][0]: return dyn[0][1]
                for (b0, v0), (b1, v1) in zip(dyn, dyn[1:]):
                    if b0 <= b <= b1: return v0 + (v1 - v0) * (b - b0) / (b1 - b0)
                return dyn[-1][1]
            notes = [(s_, e_, p_, curve(s_)) + tuple(r[1:]) for s_, e_, p_, *r in notes]
        gate = part.get("staccato", None)
        tr = mido.MidiTrack(); out.tracks.append(tr)
        c = ch if ch != 9 else 10
        e = [(0, mido.MetaMessage("track_name", name=part.get("name", f"part{ch}"))),
             (0, mido.Message("program_change", channel=c, program=prog)),
             (0, mido.Message("control_change", channel=c, control=7, value=part.get("volume", 100))),
             (0, mido.Message("control_change", channel=c, control=10, value=max(0, min(127, 64 + part.get("pan", 0)))))]
        for s, en, p, v, *_ in notes:
            if gate: en = min(en, s + gate)
            if not 0 <= p <= 127: continue
            v = max(vmin, min(127, round(v * vs)))
            e.append((round((s - start) * OUT_TPB), mido.Message("note_on", channel=c, note=p, velocity=v)))
            e.append((max(round((s - start) * OUT_TPB) + 1, round((en - start) * OUT_TPB)), mido.Message("note_off", channel=c, note=p, velocity=0)))
        write_track(tr, e, end - start)
        print(f"  {part.get('name', f'part{ch}'):12} prog {prog:3} ({GM[prog] if prog else 'drum kit'}{', chip '+CHIP[prog] if prog in CHIP else ''}): {len(notes)} notes, max poly {max_poly(notes) if notes else 0}")
    out.save(out_path)
    secs = (end - start) * 60 / bpm
    print(f"wrote {out_path}: {len(parts)} tracks, {end-start:.0f} beats at {bpm} bpm = {secs:.0f} s per loop")
    if ds_budget > 5:
        print(f"  note: sampled parts can stack up to {ds_budget} notes; Emerald mixes 5 at once, extra notes get cut. "
              "Lower max_poly or move a part to a chip instrument (80, 81, 87) if it sounds choppy.")


def write_track(tr, events, length_beats):
    events.sort(key=lambda x: (x[0], 0 if x[1].type == "note_off" else 1))
    last = 0
    for t, m in events:
        tr.append(m.copy(time=t - last)); last = t
    tr.append(mido.MetaMessage("end_of_track", time=max(0, round(length_beats * OUT_TPB) - last)))


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "inspect": inspect(sys.argv[2])
    elif len(sys.argv) >= 4 and sys.argv[1] == "arrange": arrange(sys.argv[2], sys.argv[3])
    else: print(__doc__)

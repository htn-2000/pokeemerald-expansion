"""Small helpers for compose.py scripts: note names -> MIDI, 'N dur|N dur' strings -> note lists, write a multi-track MIDI."""
import mido
SEMI = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def m(n):
    """'C#4' -> 61, 'Bb2' -> 46"""
    acc = n[1:-1]; return 12 * (int(n[-1]) + 1) + SEMI[n[0]] + acc.count('#') - acc.count('b')
def seq(s, t0=0.0, vel=96):
    """'A3 .5|D4 1.5|R 1' -> [(start, end, note, vel)], returns (notes, end_time). 'D4+A4 1' = chord."""
    out, t = [], t0
    for tok in s.replace('\n', '|').split('|'):
        tok = tok.strip()
        if not tok: continue
        p, d = tok.split()[:2]; d = float(d); v = int(tok.split()[2]) if len(tok.split()) > 2 else vel
        if p != 'R':
            for n in p.split('+'): out.append((t, t + d, m(n), v))
        t += d
    return out, t
def write(path, bpm, tracks, end=None):
    """tracks: list of (name, notes). One MIDI channel per track (skipping 9)."""
    mid = mido.MidiFile(type=1, ticks_per_beat=480)
    c = mido.MidiTrack(); mid.tracks.append(c)
    c.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(bpm)))
    chans = [x for x in range(16) if x != 9]
    for i, (name, ns) in enumerate(tracks):
        tr = mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('track_name', name=name))
        ch = 9 if name.startswith('drum') else chans[i]
        ev = []
        for s, e, n, v in ns:
            if end is not None and s >= end: continue
            e = e if end is None else min(e, end)
            ev += [(round(s * 480), 1, mido.Message('note_on', channel=ch, note=n, velocity=max(1, min(127, v)))),
                   (round(e * 480), 0, mido.Message('note_off', channel=ch, note=n, velocity=0))]
        ev.sort(key=lambda x: (x[0], x[1])); last = 0
        for tt, _, mm in ev: tr.append(mm.copy(time=tt - last)); last = tt
    mid.save(path)

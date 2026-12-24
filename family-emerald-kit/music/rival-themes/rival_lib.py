"""rival_lib.py - builder for the seven rival themes. Extends band.Song and writes the game-ready .mid itself (loop marks,
tempo changes, instrument changes inside a part, volume swells, delayed vibrato, swing).
Shared motif, scale degrees:  1 2 5 -- 6 5 2   (a step up, a leap, an ache, then a fall that stops one step above home)."""
import os, sys, collections, mido
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H))
from band import Song, Chord
from compose_lib import seq, m
CHIP = {6:'w',7:'1',80:'1',81:'2',82:'w',83:'w',84:'w',86:'2',87:'w',88:'w',89:'w',90:'w',92:'w',93:'w'} | {i:'n' for i in range(119,128)}
TPB = 96
class Rival(Song):
    def __init__(s, form, beats=4):
        super().__init__(form, beats); s.parts = {}; s.cc = collections.defaultdict(list); s.tempo = []; s.swing = None
    def part(s, name, prog, vol, pan=0, poly=1, vib=0, prio=0): s.parts[name] = dict(prog=prog, vol=vol, pan=pan, poly=poly, vib=vib, prio=prio)
    def at_(s, sec, bar=0, beat=0): return s.at[sec] + bar * s.B + beat
    def prog(s, tr, sec, p, vol=None, bar=0, vib=None):
        t = s.at_(sec, bar); s.cc[tr].append((t, 'p', p))
        if vol is not None: s.cc[tr].append((t, 7, vol))
        if vib is not None: s.cc[tr].append((t, 1, vib))
    def vol(s, tr, sec, v, bar=0): s.cc[tr].append((s.at_(sec, bar), 7, v))
    def swell(s, tr, t0, t1, v0, v1, step=.5):
        n = max(1, round((t1 - t0) / step)); s.cc[tr] += [(t0 + (t1 - t0) * i / n, 7, round(v0 + (v1 - v0) * i / n)) for i in range(n + 1)]
    def pump(s, tr, sec, v, lo=.35, bars=None, bar=0):
        """side-chain feel: the part ducks under every kick and breathes back"""
        for b in range((bars or s.n[sec] - bar) * s.B):
            t = s.at_(sec, bar, b); s.cc[tr] += [(t, 7, round(v * lo)), (t + .25, 7, round(v * (lo + 1) / 2)), (t + .5, 7, v)]
    def pan(s, tr, sec, v, bar=0): s.cc[tr].append((s.at_(sec, bar), 10, 64 + v))
    def each(s, *secs):
        for k, (sec, i, c) in enumerate(s.bars):
            if sec in secs: yield k * s.B, sec, i, c
    # ---- grooves
    def drum(s, t, spec, vel=1.0):
        """'36:0 1.5 2.5|38:1 3|57:0' ; add '*90' after a beat for its velocity"""
        for grp in spec.split('|'):
            n, bs = grp.split(':')
            for b in bs.split():
                b, _, v = b.partition('*'); s.add('drums', t + float(b), .24, int(n), round((int(v) if v else 116) * vel))
    def roll(s, t0, beats, v0, v1, note=38, step=.25):
        n = round(beats / step)
        for j in range(n): s.add('drums', t0 + j * step, step * .9, note, round(v0 + (v1 - v0) * j / max(1, n - 1)))
    def hat(s, t, beats=4, step=.5, on=70, off=104, tr='hats', note=84):
        for j in range(round(beats / step)): s.add(tr, t + j * step, .1, note, off if (j * step) % 1 == .5 else on)
    def gallop(s, tr, t, b, spec, v=112, d=.22):
        """spec: 16 characters per bar. '.' rest, 0-9 semitone steps from the table below, '-' hold"""
        T = {'0':0,'5':7,'8':12,'7':10,'3':3,'4':4,'1':1,'2':2,'9':14,'6':8}; st = s.B / len(spec); j = 0
        while j < len(spec):
            if spec[j] in T:
                k = j + 1
                while k < len(spec) and spec[k] == '-': k += 1
                s.add(tr, t + j * st, (k - j) * st * .9, b + T[spec[j]], v if (j * st) % 1 == 0 else v - 16); j = k
            else: j += 1
    def arp(s, tr, t, c, lo, order, step=.25, v=96, d=.8):
        n = round(s.B / step); bar = round(t / s.B)
        for j in range(n): s.add(tr, t + j * step, step * d, c.tone(order[(bar * n + j) % len(order)], lo), v if j % 4 == 0 else v - 24)
    def pad(s, tr, t, c, ks, lo, v=84, d=None):
        for k in ks: s.add(tr, t, d or s.B, c.tone(k, lo), v)
    # ---- output
    def write(s, path, bpm, loop, title=''):
        sw = (lambda t: t) if not s.swing else s._sw
        mid = mido.MidiFile(type=1, ticks_per_beat=TPB); c = mido.MidiTrack(); mid.tracks.append(c); T = lambda b: round(sw(b) * TPB / 4) * 4
        ev = [(0, 0, mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(bpm))), (0, 0, mido.MetaMessage('time_signature', numerator=s.B, denominator=4))]
        ev += [(T(b), 1, mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(x))) for b, x in s.tempo]
        ev += [(T(loop), 0, mido.MetaMessage('marker', text='[')), (T(s.end), 0, mido.MetaMessage('marker', text=']'))]
        def dump(tr, ev):
            ev.sort(key=lambda e: (e[0], e[1])); last = 0
            for t, _, x in ev: tr.append(x.copy(time=t - last)); last = t
            tr.append(mido.MetaMessage('end_of_track', time=max(0, T(s.end) - last)))
        dump(c, ev); assert len(s.parts) <= 10, len(s.parts); assert set(s.tr) <= set(s.parts), set(s.tr) - set(s.parts)
        chans = [x for x in range(16) if x != 9]; load = collections.Counter(); chip = {}
        for i, (name, P) in enumerate(s.parts.items()):
            ch = chans[i]; e = [(0, 1, mido.MetaMessage('track_name', name=name))]
            def st(t, o, kind, v): e.append((T(t), o, mido.Message('program_change', channel=ch, program=v) if kind == 'p' else mido.Message('control_change', channel=ch, control=kind, value=max(0, min(127, v)))))
            state = {'p':P['prog'], 7:P['vol'], 10:64 + P['pan'], 1:P['vib'], 21:42, 26:14, 33:P['prio']}
            for k in state: st(0, 1, k, state[k])
            cur = dict(state); loopst = dict(state)
            for t, k, v in sorted(s.cc[name], key=lambda x: x[0]):
                if t <= loop: loopst[k] = v
                st(t, 2, k, v); cur[k] = v
            for k, v in loopst.items():                 # the loop must restore every setting it can change
                if cur[k] != v or k in (7,'p'): st(loop, 2, k, v)
            ns = sorted(s.tr.get(name, [])); act = []; res = []
            for a, b, p, v in ns:                       # newest note wins inside a part
                a, b = T(a), T(min(b, s.end)); act = [x for x in act if x[1] > a]
                while len(act) >= P['poly']: old = act.pop(0); old[1] = a
                x = [a, max(b, a + 4), p, v]; act.append(x); res.append(x)
            for a, b, p, v in res:
                if b <= a: continue
                e += [(a, 3, mido.Message('note_on', channel=ch, note=p, velocity=max(1, min(127, v)))), (b, 0, mido.Message('note_off', channel=ch, note=p, velocity=0))]
                pr = [state['p']] + [vv for t, k, vv in sorted(s.cc[name], key=lambda x: x[0]) if k == 'p' and T(t) <= a]
                if pr[-1] not in CHIP:
                    for q in range(a, b, 12): load[q - q % 12] += 1
                elif CHIP[pr[-1]] != 'n':
                    cp = CHIP[pr[-1]]; chip.setdefault(cp, []).append((a, b, name))
            tr = mido.MidiTrack(); mid.tracks.append(tr); dump(tr, e)
        mid.save(path); over = [q for q in load if load[q] > 8]
        clash = {(x[2], y[2]) for v in chip.values() for x, y in zip(sorted(v), sorted(v)[1:]) if y[0] < x[1] and x[2] != y[2]}
        print(f"{os.path.basename(path)}: {len(s.bars)} bars, {len(mid.tracks)-1} parts, most sampled notes {max(load.values())}, over 8 for {len(over)*12/TPB:.1f} beats of {s.end}", 'CHIP CLASH ' + str(clash) if clash else '')
    def _sw(s, t):
        w, f = int(t // 1), t % 1; f = f * 4 / 3 if f <= .5 else 2 / 3 + (f - .5) * 2 / 3
        return w + f if any(a <= t < b for a, b in s.swing) else t
    def secs(s, bpm, t):
        """seconds from the start to beat t"""
        x = 0; pts = [(0, bpm)] + sorted(s.tempo) + [(1e9, 0)]
        for (a, v), (b, _) in zip(pts, pts[1:]):
            if t > a: x += (min(t, b) - a) * 60 / v
        return x
    def lint(s, trs, allow=()):
        N = 'C C# D Eb E F F# G G# A Bb B'.split()
        for tr in trs:
            for a, b, p, v in sorted(s.tr.get(tr, [])):
                sec, i, c = s.bars[int(a // s.B)]
                if b - a >= 1.5 and p % 12 not in c.pcs and min((p - q) % 12 for q in c.pcs) == 1 and (sec, i + 1) not in allow:
                    print('  clash?', tr, sec, 'bar', i + 1, 'beat', a % s.B + 1, 'len', b - a, N[p % 12], 'over', c.name)

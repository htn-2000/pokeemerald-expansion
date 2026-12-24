"""split.py - cut mus_opening_theme.mid at the scene changes into the three songs the game starts: mus_intro (Game Freak logo and bike ride),
mus_intro_battle (the legendaries) and mus_title (title screen). None of them loops: the title screen goes back to the intro when its song stops."""
import os, sys, io, contextlib, mido
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import opening as O
S = O.S; T = lambda b: round(b * 24) * 4
src = mido.MidiFile(H + '/mus_opening_theme.mid'); assert src.ticks_per_beat == 96
for name, a, b in (('mus_intro', 0, S.at['brothers']), ('mus_intro_battle', S.at['brothers'], S.at['title']), ('mus_title', S.at['title'], S.end)):
    A, B = T(a), T(b); out = mido.MidiFile(type=1, ticks_per_beat=96)
    for tr in src.tracks:
        t = 0; state = {}; ev = []; on = set()
        for x in tr:
            t += x.time; key = (x.type, getattr(x, 'control', None))
            if x.type in ('marker', 'end_of_track'): continue                    # no loop marks
            if x.type in ('note_on', 'note_off'):
                if A <= t < B and x.type == 'note_on' and x.velocity: on.add(x.note); ev.append((t - A, x))
                elif A < t <= B and x.note in on: on.discard(x.note); ev.append((t - A, x))
            elif t <= A: state[key] = x
            elif t < B: ev.append((t - A, x))
        ev = [(0, x) for x in state.values()] + ev + [(B - A, mido.Message('note_off', channel=x0, note=n, velocity=0)) for n in on for x0 in [next(m.channel for _, m in ev if m.type == 'note_on')]]
        new = mido.MidiTrack(); out.tracks.append(new); last = 0
        for t, x in ev: new.append(x.copy(time=t - last)); last = t
        new.append(mido.MetaMessage('end_of_track', time=B - A - last))
    out.save(f'{H}/{name}.mid'); print(name, f'{out.length:.2f} s')

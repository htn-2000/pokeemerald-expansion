#!/usr/bin/env python3
"""Rachmaninoff Piano Concerto No. 2, mvt 1 (opening + main theme) for the GBA.
Melody: read from the public-domain 1901 Gutheil violin I part (IMSLP #42043): theme at rehearsal 1 and the
'sul G' continuation up to rehearsal 3. Intro chords, harmony, piano arpeggios, bass and timpani are Claude's own
writing in the style of the original (the piano part wasn't consulted). Units: quarter notes, 4 per bar."""
import mido, os
N = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def p(s):
    acc = s[1:-1]; o = int(s[-1])
    return 12*(o+1) + N[s[0]] + acc.count('#') - acc.count('b')
# melody as (note or 'r', quarters)
INTRO_BARS = 10
A = """C4 3 D4 1 | C4 3 D4 1 | C4 3 Bb3 1 | Ab3 1 Bb3 1 G3 2 | C4 1 D4 1 Eb4 1 D4 1 | Eb4 3 D4 1 |
C4 2 Bb3 2 | Bb3 1 Ab3 1 G3 .5 r .5 r 1 | C4 3 D4 1 | C4 3 D4 1 | C4 3 Bb3 1 | Ab3 1 Bb3 1 G3 2 |
C4 2 Ab4 2 | Ab4 2 G4 2 | F4 1 Eb4 1 D4 2 | C4 3 D4 1 | B3 .5 r 3.5"""
B = """r 1 C4 1 D4 1 Eb4 1 | F4 3 Eb4 1 | D4 2 Eb4 1 F4 1 | G4 4 | G4 2 F4 1 G4 1 | Ab4 1 F4 1 G4 1 Ab4 1 |
Bb4 1 Ab4 1 Bb4 2 | C5 4 | D5 3 C5 1 | Bb4 2 Ab4 1 Bb4 1 | C5 3 Bb4 1 | Ab4 3 G4 1 | F4 1 G4 1 Ab4 1 Bb4 1 |
G4 3 Gb4 1 | Gb4 1 F4 1 G4 1 Ab4 1 | F4 4 | G4 3 F4 1 | F4 1 E4 1 Eb4 2 | Eb4 1 D4 1 Db4 1 B3 1 |
C4 3 Bb3 1 | B3 3 C4 1 | C4 4 | C4 1 r 3"""
# one chord per half bar (root first). Tied notes in the melody are written as repeated notes and merged below.
CH = {'Cm':'C Eb G','Ab':'Ab C Eb','Fm':'F Ab C','G7':'G B D F','Bb':'Bb D F','Eb':'Eb G Bb','Bb7':'Bb D F Ab',
      'Db':'Db F Ab','C7':'C E G Bb','Cm7':'C Eb G Bb','Ebm':'Eb Gb Bb','Bdim7':'B D F Ab'}
A_CH = "Cm Cm|Cm Cm|Ab Ab|Fm G7|Cm Cm|Cm Ab|Fm Fm|G7 G7|Cm Cm|Cm Cm|Ab Ab|Fm G7|Ab Ab|Fm Cm|G7 G7|Cm Cm|G7 G7"
B_CH = ("Cm Cm|Fm Fm|Bb7 Bb7|Eb Eb|Cm Cm|Fm Fm|Bb Eb|Ab Ab|Bb Bb|Eb Eb|Ab Ab|Fm Fm|Bb7 Bb7|Eb Ebm|Fm Fm|Db Db|"
        "G7 G7|C7 Ab|G7 G7|Cm Cm7|G7 Cm|Cm Cm|Cm Cm")
INTRO = [("F3 Ab3 C4 F4",34),("F3 Ab3 Db4 F4",40),("F3 Ab3 C4 F4",48),("F3 Ab3 B3 D4",56),
         ("F4 Ab4 C5 F5",66),("Ab3 Db4 F4 Ab4",78),("Ab3 B3 D4 F4",92),("F3 G3 B3 D4 F4",112)]

def seq(text, t0):
    out = []; t = t0
    for bar in text.replace('\n', ' ').split('|'):
        tok = bar.split()
        for i in range(0, len(tok), 2):
            d = float(tok[i+1])
            if tok[i] != 'r':
                n = p(tok[i])
                if out and out[-1][2] == n and out[-1][1] == t and tok[i] in ('Ab4','G4','C4','Eb4','B3') and False: pass
                out.append([t, t + d, n])
            t += d
    return out, t

def ties(notes, tied_at):
    """merge a note into the previous one when the score ties them (given by start beats)."""
    res = []
    for n in notes:
        if res and n[0] in tied_at and res[-1][2] == n[2] and res[-1][1] == n[0]: res[-1][1] = n[1]
        else: res.append(n)
    return res

t0 = INTRO_BARS * 4
mel_a, t1 = seq(A, t0)
mel_b, t2 = seq(B, t1)
# ties from the score: A bar 7->8 (Bb3), A13->14 (Ab4); B bar 4->5 (G4), B18->19 (Eb4), B22->23 (C4)
mel = ties(mel_a, {t0 + 7*4, t0 + 13*4}) + ties(mel_b, {t1 + 4*4, t1 + 18*4, t1 + 22*4})

def chords(spec, start):
    out = []; t = start
    for bar in spec.split('|'):
        for c in bar.split():
            out.append((t, CH[c].split())); t += 2
    return out
harm = chords(A_CH, t0) + chords(B_CH, t1)

piano, bass, timp = [], [], []
# intro: bell chords on beat 1, low F octave on beat 3
for i, (ch, v) in enumerate(INTRO):
    b = i * 4
    piano += [[b, b + 2, p(x), v] for x in ch.split()]
    bass += [[b + 2, b + 4, p('F1'), v], [b + 2, b + 4, p('F2'), v]]
# bars 9-10: rising G7 arpeggio in 8ths into the theme
arp = ['G2','B2','D3','F3','G3','B3','D4','F4','G4','F4','D4','B3','D4','F4','G4','B4']
piano += [[32 + i*0.5, 32 + i*0.5 + 0.5, p(x), 80 + i*3] for i, x in enumerate(arp)]
bass += [[32, 40, p('G1'), 100]]
timp += [[36 + i*0.25, 36 + i*0.25 + 0.25, p('G2'), 60 + i*4] for i in range(16)]   # timpani roll crescendo

def octave_of(name, base):  # pitch class -> MIDI near base
    pc = p(name + '4') % 12
    n = base - (base % 12) + pc
    return n if n >= base else n + 12
for (t, ch) in harm:
    root = ch[0]
    bass.append([t, t + 2, octave_of(root, p('C2')), 100])
    # piano: 8th-note arpeggio up through two octaves of the chord
    tones = [octave_of(x, p('C3')) for x in ch]
    tones = sorted(tones) + sorted(x + 12 for x in tones)
    pat = tones[:4]
    for k in range(4):
        piano.append([t + k*0.5, t + k*0.5 + 0.5, pat[k % len(pat)], 76])
# timpani on downbeats of the loud bars (theme bars 1-4, 9-12; B bars 8-10)
for bar in list(range(0, 4)) + list(range(8, 12)):
    t = t0 + bar*4; timp.append([t, t + 1, octave_of(harm[bar*2][1][0], p('C2')), 100])
for bar in (7, 8, 9):
    t = t1 + bar*4; timp.append([t, t + 1, octave_of(harm[(17 + bar)*2][1][0], p('C2')), 105])

mid = mido.MidiFile(type=1, ticks_per_beat=480)
c = mido.MidiTrack(); mid.tracks.append(c)
c.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(132)))
c.append(mido.MetaMessage('time_signature', numerator=4, denominator=4))
for ch, (name, notes) in enumerate([('melody', [n + [100] for n in mel]), ('piano', piano), ('bass', bass), ('timpani', timp)]):
    tr = mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('track_name', name=name))
    ev = []
    for s, e, n, v in notes:
        ev += [(round(s*480), 1, mido.Message('note_on', channel=ch, note=n, velocity=int(min(127, v)))),
               (round(e*480), 0, mido.Message('note_off', channel=ch, note=n, velocity=0))]
    ev.sort(key=lambda x: (x[0], x[1])); last = 0
    for tt, _, m in ev: tr.append(m.copy(time=tt - last)); last = tt
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rach2-source.mid')
mid.save(out); print('wrote', out, 'intro ends beat', t0, 'A ends', t1, 'B ends', t2, 'bars', t2/4)

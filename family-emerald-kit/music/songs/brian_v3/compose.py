"""Original Gym 2 theme for Brian, version 3: "Steppe Discipline" (E minor pentatonic, 108 bpm). Hook = a galloping knock and a leap of a fifth.
Shape: a feint. The drums charge and then nothing comes: a bar of silence and one low voice. The army joins it voice by voice with no drums at all,
and the blow lands without warning, at HALF speed. Only then does the gallop break loose. It rides away into the distance."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
HK = "Em Em G D Em Em C Em"
S = Song([("in","E5 E5"), ("H1",HK), ("V","Em Em C C G G D D"), ("H2",HK), ("F","E5 D"), ("Z","E5"), ("L","E5 E5 E5 E5 E5 E5 E5 E5"), ("B","Em C G D"), ("K","Gm Gm Bb F Gm Gm Eb Gm"), ("O","Em Em E5 E5")])
C1 = "E4 .5|E4 .25|E4 .25|G4 .5|E4 .5|B4 1|A4 .5|G4 .5|"; T1 = "A4 .5|A4 .25|A4 .25|G4 .5|D4 .5|E4 2|"
HOOK = C1+T1+"G4 .5|G4 .25|G4 .25|B4 .5|G4 .5|D5 1|B4 .5|A4 .5|A4 .5|A4 .25|A4 .25|G4 .5|E4 .5|D4 2|"+C1+"A4 .5|A4 .25|A4 .25|B4 .5|D5 .5|E5 2|"
E1 = "E5 .5|E5 .25|E5 .25|D5 .5|B4 .5|G4 1|A4 .5|B4 .5|"+T1.rstrip("|"); E2 = "E5 .5|E5 .25|E5 .25|G5 .5|E5 .5|B5 1|A5 .5|G5 .5|A5 .5|A5 .25|A5 .25|G5 .5|D5 .5|E5 2"
S.put("fid","H1",112,HOOK+E1); S.put("fid","H2",116,HOOK+E1); S.put("fidc","H2",100,HOOK+E1,1)
S.put("fid","F",116,"E4 .5|E4 .25|E4 .25|G4 .5|E4 .5|E4 .5|E4 .25|E4 .25|G4 .5|E4 .5|A4 .5|A4 .25|A4 .25|B4 .5|A4 .5|D5 .5|D5 .25|D5 .25|F#5 .5|D5 .5")
S.put("voice","V",124,"""E3 .5|E3 .5|G3 .5|E3 .5|A3 .5|G3 .5|E3 1|D3 .5|D3 .5|E3 .5|G3 .5|E3 2|C3 .5|C3 .5|E3 .5|G3 .5|A3 .5|G3 .5|E3 1|G3 .5|E3 .5|C3 .5|D3 .5|E3 2
G3 .5|G3 .5|B3 .5|G3 .5|D4 .5|B3 .5|G3 1|A3 .5|B3 .5|A3 .5|G3 .5|D3 2|D3 .5|D3 .5|F#3 .5|A3 .5|D4 .5|A3 .5|F#3 1|A3 .5|F#3 .5|D3 .5|E3 .5|D3 1|R 1""")
CH = "E3 .5|E3 .25|E3 .25|G3 .5|E3 .5|B3 1|A3 .5|G3 .5|A3 .5|A3 .25|A3 .25|G3 .5|D3 .5|E3 2"
for r in range(4):                                                        # the hook as a chant: one man, then two, then a crowd, then all
    v = 74 + 17*r; S.put("voice","L",v,CH,bar=2*r,bars=2)
    if r >= 1: S.put("shout","L",v-10,CH,bar=2*r,bars=2,shift=12)
    if r >= 2: S.put("fid","L",v-14,CH,bar=2*r,bars=2,shift=12)
    if r >= 3: S.put("fidc","L",v,CH,bar=2*r,bars=2,shift=24)
B2 = "E4 1|E4 .5|E4 .5|G4 1|E4 1|B4 2|A4 1|G4 1|B4 1|B4 .5|B4 .5|D5 1|B4 1|A4 2|F#4 1|D4 1"
S.put("fid","B",124,B2,1); S.put("fidc","B",116,B2); S.put("voice","B",122,B2,-1)
S.put("fid","K",127,HOOK+E2,shift=3); S.put("fidc","K",118,HOOK+E1,1,shift=3)
S.put("fid","O",92,C1+T1+"R 4|R 4")
for k, (s, i, c) in enumerate(S.bars):
    t = k*4; b = c.bass(40)
    if s in ("H1","H2","K","F") or s == "O" and i < 3:
        for beat in range(4):
            for o, d, v in ((0,.45,120),(.5,.22,92),(.75,.22,100)): S.add("riff", t+beat+o, d, b, v - (24*i+16 if s == "O" else 0))
    elif s in ("in","V"): S.add("riff", t, 1.8, b, 104); S.add("riff", t+2, 1.8, b, 100)
    elif s == "B": S.add("riff", t, 2.8, b, 127); S.add("riff", t+3, .45, b, 116); S.add("riff", t+3.5, .45, b, 116)
    if s in ("in","V","B","O"): S.add("drone", t, 4, c.bass(40), 100 if s != "O" else 84-14*i)
    elif s in ("K","H2"): S.hits("drone", t, c.bass(40), [(j*.5,110) for j in range(8)], .4)
    if s in ("K",): S.add("voice", t, 3.9, c.tone(1, 50), 116)
    if s in ("H2","K"): [S.add("twang", t+j*.25, .2, c.tone((0,2,1,2)[j%4], 64), 100 if j%4==0 else 72) for j in range(16)]
    elif s in ("in","O"): [S.add("twang", t+j*.5, .4, 52+x, 100-(14*i if s == "O" else 0)) for j, x in enumerate((0,12,0,7,12,0,12,7))]
    elif s in ("H1","V"): [S.add("twang", t+j*.5+.25, .2, c.tone((0,1,2,1)[j%4], 64), 76) for j in range(8)]
    pat = {"in":[(0,116),(1.5,88),(2,100)], "H1":[(0,118),(1.5,92),(2,108),(3.5,92)], "V":[(0,122),(1,100),(1.5,92),(2,118),(3,108),(3.5,96)], "H2":[(0,122),(.75,96),(1.5,108),(2,118),(2.75,96),(3.5,108)],
           "F":[(j*.25, 92+4*(j//4)+10*i+(10 if j%4==0 else -4)) for j in range(16)], "Z":[], "L":[], "B":[(0,127),(3,112),(3.5,118)], "O":[(0,100-18*i),(2,86-18*i)] if i < 3 else [],
           "K":[(0,127),(.75,100),(1.5,112),(1.75,96),(2,124),(2.75,100),(3.25,108),(3.5,114),(3.75,118)]}[s]
    S.hits("taiko", t, 56, pat, .5)
    if s in ("H2","V","K"): S.hits("drums", t, 38, [(1,116),(3,116)])
    if s == "K": S.hits("drums", t+.001, 36, [(0,120),(1.5,104),(2,118)])
    if s == "B": S.add("drums", t, .3, 36, 127); S.add("drums", t+2, .3, 38, 127); S.add("drums", t+.001, 1.5, 57, 118); S.add("shout", t+2, .8, 52, 127)
    if i == 0 and s in ("H2","K"): S.add("drums", t, 1, 57, 112)
    if s == "V" and i%2 == 1: S.add("shout", t+3, .8, 52, 120)
    if s in ("H2","K"): S.hits("hats", t, 84, [(j*.5, 104 if j%2 else 76) for j in range(8)], .12)
S.save(H + "/brian3-source.mid", 108, ["fid","fidc","riff","voice","drone","twang","taiko","drums","shout","hats"])

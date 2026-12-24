"""Original theme for Ariz, version 4: "What the Ice Kept" (B minor, 84 bpm). Hook = a leap of a sixth that sighs back down.
Shape: one long climb with no breakdown. Undertones of Indian and Arabic music: a plucked tanpura-style
drone, soft tabla-like hand drums, a reed flute, and the harmonic minor the two traditions share. The two voices answer each other faster and faster until they collide in the climax, which is cut off on
its top note. The low comes AFTER the peak: five beats of silence, a quiet memory in major, then the voices leave one at a time. No drum roll."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/..", H + "/../.."]
from band import *
HK = "Bm Gmaj7 Bm Em D Em F#sus F#"
S = Song([("in","Bm Bm"), ("H1",HK), ("H2",HK), ("V","Em Em G F# Em C D F# Em F#m Bb A"),
          ("K","Dm Bb Gm C F Gm Asus A"), ("M","D Bm G A D F#m G F#"), ("O","Bm Bm Em F#")])
HOOK = """F#4 1|D5 1|C#5 2|B4 1|C#5 .5|B4 .5|F#4 2|F#4 1|D5 1|C#5 2|B4 1|A4 .5|G4 .5|F#4 2
F#4 1|E5 1|D5 2|C#5 1|B4 .5|A4 .5|B4 2|F#4 1|C#5 1|B4 2|A#4 1|B4 .5|C#5 .5|F#4 2"""
S.put("low","H1",112,HOOK,-1); S.put("high","H2",108,HOOK)
S.put("low","H2",88,"B3 2|A3 2|G3 2|B3 2|D4 2|B3 2|E3 2|G3 2|D3 2|F#3 2|G3 2|E3 2|B3 2|C#4 2|F#3 2|A#3 2")
S.put("low","V",116,"""E3 .5|B3 .5|G3 .5|B3 .5|E4 .5|D4 .5|B3 1|R 4|G3 .5|D4 .5|B3 .5|D4 .5|G4 .5|F#4 .5|D4 1|R 4
E3 .5|G3 .5|B3 .5|E4 .5|R 2|C3 .5|E3 .5|G3 .5|C4 .5|R 2|D3 .5|F#3 .5|A3 .5|D4 .5|R 2|F#3 .5|A#3 .5|C#4 .5|F#4 .5|R 2
E4 .5|G4 .5|R 1|G4 .5|B4 .5|R 1|F#4 .5|A4 .5|R 1|A4 .5|C#5 .5|R 1|Bb3 .5|D4 .5|F4 .5|D4 .5|Bb3 1|D4 1|A3 1|C#4 1|E4 2""")
S.put("high","V",116,"""R 4|E5 .5|B4 .5|G4 .5|B4 .5|E5 .5|F#5 .5|G5 1|R 4|C#5 .5|F#4 .5|A#4 .5|C#5 .5|F#5 .5|E5 .5|C#5 1
R 2|E5 .5|D5 .5|B4 .5|G4 .5|R 2|E5 .5|D5 .5|C5 .5|G4 .5|R 2|F#5 .5|D5 .5|A4 .5|D5 .5|R 2|F#5 .5|C#5 .5|A#4 .5|C#5 .5
R 1|B4 .5|D5 .5|R 1|D5 .5|E5 .5|R 1|C#5 .5|E5 .5|R 1|E5 .5|F#5 .5|F5 .5|D5 .5|F5 .5|G5 .5|F5 1|D5 1|E5 .5|F5 .5|G5 1|E5 1|C#5 1""")
S.put("high","K",127,"""A4 1|F5 1|E5 2|D5 1|E5 .5|D5 .5|A4 2|A4 1|A5 1|G5 2|F5 1|E5 .5|D5 .5|E5 2
C5 1|A5 1|G5 2|F5 1|G5 .5|A5 .5|Bb5 2|A5 1|D6 1|D6 2|C#6 1|A5 .5|E5 .5|C#5 2""")
S.put("low","K",120,"""R 4|A3 1|F4 1|E4 2|D4 1|E4 .5|D4 .5|Bb3 2|C4 1|G4 1|E4 2|F4 1|E4 .5|D4 .5|C4 2|D4 1|Bb3 1|G3 2|A3 1|D4 1|E4 2|A3 1|C#4 .5|E4 .5|A4 2""")
S.put("ney","in",96,"B4 2|A#4 1|G4 1|F#4 1.5|G4 .5|A#4 2")
S.put("ney","M",100,"A4 1|F#5 1|E5 2|D5 1|E5 .5|D5 .5|B4 2|B4 1|G5 1|F#5 2|E5 1|F#5 .5|E5 .5|C#5 2",bars=4)
S.put("high","M",92,"A4 1|F#5 1|E5 2|C#5 1|B4 .5|A4 .5|C#5 2|B4 2|G4 2|A#4 2|C#5 2",bar=4,bars=4)
S.put("low","M",84,"D3 2|A3 2|B3 2|F#3 2|G3 2|D4 2|C#4 2|A3 2|F#3 2|D3 2|F#3 2|A3 2|G3 4|F#3 4")
S.put("low","O",96,"F#3 1|D4 1|C#4 2|B3 1|C#4 .5|B3 .5|F#3 2|G3 2|E3 2|F#3 3|R 1"); S.put("ney","O",78,"R 4|R 4|B4 2|G4 2|F#4 3|R 1")
GROW = lambda k: 60 + int(64 * min(1, k / 38))                          # one slope from the first bar to the climax
for k, (s, i, c) in enumerate(S.bars):
    t = k*4; b = c.bass(33); up = [c.tone(j, 50) for j in range(6)]; g = GROW(k)
    if s in ("in","H1","M") or s == "O" and i < 3:                           # tanpura pattern: fifth, home, home, low home
        for j, x in enumerate((54,59,59,47) if s != "M" else (57,62,62,50)): S.add("harp", t+j, 1.9, x if c.name[0] != "E" or x != 54 else 52, (84+k if s in ("in","H1") else 78 if s == "M" else 74-12*i) - (0 if j else 8))
    elif s == "H2":
        for j, x in enumerate((0,2,3,1,4,3,2,1)): S.add("harp", t+j*.5, .5, up[x], 76+k)
    elif s == "V":
        for j in range(8): S.add("harp", t+j*.5, .5, up[(0,2,1,2)[j%4]], 96)
    if s in ("V","K"):
        for j in range(16): S.add("chip", t+j*.25, .24, c.tone((0,1,2,1,3,2,1,2)[j%8], 62 if s != "K" else 65), g - 14 - (0 if j%4==0 else 22))
    if s in ("H2","V","K"): S.add("pad", t, 4, c.tone(1, 55), g)
    if s == "K" or (s == "V" and i >= 4) or (s == "M" and i >= 4): S.add("choir", t, 4, c.tone(2, 57 if s != "K" else 62), g if s != "M" else 58)
    if s == "K": S.add("bass", t, 1.4, b, 124); S.add("bass", t+1.5, .4, b+12, 110); S.add("bass", t+2, 1.4, b, 120); S.add("bass", t+3.5, .4, b+7, 110)
    elif s == "V": [S.add("bass", t+o, .8, b, g) for o in (0,1,2,3)]
    elif s in ("H1","H2"): S.add("bass", t, 2.9, b, 96); S.add("bass", t+3, .9, b, 78)
    P = {"H2":[(0,0),(.5,-26),(2,-14)], "V":[(0,0),(1.5,-14),(2,-6),(3,-10)] if i < 8 else [(0,0),(.75,-16),(1.5,-10),(2,-4),(2.75,-16),(3,-6),(3.5,-12)],
         "K":[(0,0),(.75,-22),(1,-10),(1.75,-26),(2,-3),(3,-6),(3.5,-14)]}.get(s, [(0,-6),(.5,-24)] if s in ("in","H1") else [])
    S.hits("taiko", t, 56, [(o, g+d) for o, d in P], .5)
    if s in ("H2","V","K"):                                                  # a sixteen-beat hand-drum cycle, soft at first
        for o, n, d in ((0,60,0),(.5,64,-20),(1,62,-6),(1.25,64,-22),(1.5,64,-16),(2,60 if i%4 != 2 else 62,-2),(2.5,64,-20),(3,62,-6),(3.5,62,-14),(3.75,64,-18)): S.add("kit", t+o, .25, n, max(30, g-8+d))
    if s == "K" and i in (0,4,6): S.add("kit", t+.001, 2, 57, 112)
e = S.sec("K")[1]; S.cut(e-5, e)                                          # stopped on the top note
S.save(H + "/ariz4-source.mid", 84, ["low","high","harp","chip","pad","choir","bass","taiko","ney","kit"])

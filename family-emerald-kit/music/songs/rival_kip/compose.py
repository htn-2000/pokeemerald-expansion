"""Kip as the rival (2.0, Tate's route): the lighter version of ../boss_kip. Holst, Mars, the Bringer of War (1914-16, public domain in the US).
Holst's are the hammering rhythm and the G, D, D flat war call. The dance beat, the rest of the tune and the tug of war are Claude's.
Character: rough and tumble, blunt, hard-headed, play-fighting with his brother. Holst's five-beat hammer gets three beats added, so
it lands on a dance beat, and those three beats are where the anvil talks back. Shape: a tug of war. After an early strut the key is
dragged up two steps and back one, again and again, until the rope snaps: silence, and he wins, in full. He drops his hammer at the end."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + "/.."]
from light_lib import *
S = Song(4, dict(drums=(0,116,0,2), trumpet=(56,108,10,1), trombone=(57,108,-12,1), lead=(39,88,6,1), bass=(38,78,0,1), guitar=(30,84,-20,1), horn=(60,104,-22,1), piano=(1,100,18,2), chip=(80,100,26,1), hats=(127,70,-10,1)))
OST = ((0,.28),(1/3,.28),(2/3,.28),(1,.7),(2,.7),(3,.4),(3.5,.4),(4,.7))
def ham(t, n, chs, k, who=("bass","guitar"), talk="a 5 6 7", o3=True):
    """n two-bar rounds: the hammer on beats 1-5, the anvil's answer on 6-8"""
    for i in range(n):
        x = t + 8*i; S.hits(x, talk, .62*k)
        for o, d in OST + (((5,.7),(6,.7),(7,.4),(7.5,.4)) if o3 else ()):
            c = C(chs[(2*i + int(o >= 4)) % len(chs)]); v = (114 if o in (0,1,2,4) else 100)*k
            for tr in who:
                p = c.bass(31) if tr == "bass" else c.bass(40) if tr == "guitar" else c.up(55, 1)[0]; S.add(tr, x+o, d, p, v)
CALL = "G4 2.5|D5 1.5|Db5 2|C5 .5|Bb4 .5|C5 .5|D5 .5"
K = CALL + "|C5 1.5|A4 .5|F4 1|A4 1|G4 1|E5 1|D5 .5|C5 .5|G4 1|G4 2.5|D5 1.5|Db5 2|C5 .5|D5 .5|F5 .5|G5 .5|G5 1.5|F5 .5|Eb5 1|Bb4 1|C5 .75|D5 .75|F5 .5|A5 2"
KC = ["G","Eb7","F","C","G","Eb7","Eb","F"]
LOW = "G3 2.5|D4 1.5|Db4 2|Eb4 .5|F4 1.5|F3 1.5|A3 .5|C4 1|F4 1|E4 1|G4 1|E4 1|C4 1|G3 2.5|D4 1.5|Db4 2|Eb4 .5|F4 1.5|Eb4 1.5|G4 .5|Bb4 1|G4 1|A4 .75|Bb4 .75|C5 .5|F4 2"
t = S.sec("hammer", 4)                                                # hammer and anvil, no tune yet
ham(t, 2, ["G"], .92); S.hits(t, "k 0 1 2 3 4 5 6 7|o 1 3", .85); S.hits(t+8, "k 0 1 2 3 4|s 1 3|t 6.5 6.75 7|T 7.25 7.5 7.75", .95); S.hits(t, "c 0", .8); S.hats(t, .5, 32, 56, 98)
S.line("chip", t+4, "R 1|G5 .5|D6 .5|Db6 .5|R 1.5", 104)
t = S.sec("theme", 16)
for r in (0, 1):
    q = t + 32*r; k = .95 + .05*r; ham(q, 4, KC, k); beat(S, q, 8, k, back="o 1 3" if r == 0 else "s 1 3", hat=.5 if r == 0 else .25)
    S.line("trombone" if r == 0 else "trumpet", q, K, 118, -1 if r == 0 else 0); S.line("horn", q, K if r == 0 else LOW, 104, -1 if r == 0 else 0)
    r and S.line("lead", q, K, 100); r and S.line("trombone", q, LOW, 100)
    stabs(S, "piano", q, KC, 88 + 10*r)
    S.line("chip", q+16-4, "R 1.5|C6 .5|G5 .5|C6 .5|E6 .5|R .5", 108)
# the strut, early: bass, claps, anvil, and a tune with its hands in its pockets
t = S.sec("strut", 8)
ST = "R .5|G3 .5|Bb3 .5|C4 .5|D4 1.5|C4 .5|Db4 .75|C4 .75|Bb3 .5|G3 2|R .5|G3 .5|Bb3 .5|C4 .5|D4 1|F4 1|E4 .75|D4 .75|C4 .5|D4 2"
SR = ST[:ST.rindex("|E4")] + "|G4 .75|F4 .75|D4 .5|F4 2"
S.line("trombone", t, ST, 112); S.line("trombone", t+16, SR, 116); S.line("horn", t+16, SR, 96); SC = ["G","G","G","C","G","G","Bb","F"]
for i, n in enumerate(SC):
    lo = C(n).bass(31)
    for o, d, q in ((0,.4,0),(.75,.23,0),(1.5,.4,12),(2.5,.4,0),(3,.23,0),(3.5,.4,12)): S.add("bass", t+4*i+o, d, lo+q, 108)
    S.hits(t+4*i, "k 0 2.5|o 1 3|a 1.5" if i % 2 == 0 else "k 0 2|o 1 3|a 3 3.5", .8); S.hats(t+4*i, .5, 8, 52, 92); stabs(S, "piano", t+4*i, [n], 84, at=(1.5, 3.5))
    if i % 4 == 3: S.line("chip", t+4*i, "R 2|G5 .25|A5 .25|C6 .5|G5 .5|R .5", 108)
# tug of war: two up, one back. He pulls in brass, the brother pulls back on the chip
t = S.sec("tug of war", 12)
for i, r in enumerate((0, 2, 1, 3, 2, 4, 3, 5, 4, 6)):                 # semitones above G
    x = t + 4*i; pull = i % 2 == 1 or i == 0; n = "G Ab A Bb B C C# D".split()[r]; k = .9 + .016*i
    for o, d in ((0,.28),(1/3,.28),(2/3,.28),(1,.7),(2,.7),(3,.4),(3.5,.4)): S.add("bass", x+o, d, C(n).bass(31), 112*k); S.add("guitar", x+o, d, 43+r, 112*k)
    g = [(0,1,67),(1,.95,74),(2,1.6,73)] if pull else [(0,.45,74),(.5,.45,73),(1,.45,70),(1.5,.45,67),(2,.45,70),(2.5,.45,67),(3,.9,65)]
    if pull: [S.add(tr, x+o, d*.95, p + r - w, v*k) for o, d, p in g for tr, v, w in (("trumpet",118,0),("trombone",114,12),("lead",98,0))]
    else: [S.add(tr, x+o, d*.8, p + r + w, v*k) for o, d, p in g for tr, v, w in (("chip",122,0),("piano",112,0),("horn",100,-12))]
    S.hits(x, ("k 0 1 2 3|s 1 3|x 0" if pull else "k 0 1 2 3|o 1 2 3|a .5 1.5") + ("|c 0" if i == 0 else ""), k); S.hats(x, .25, 16, 100*k, 50*k, 2)
x = t + 40                                                            # both heave on one chord, the rope snaps
for o in (0, .75, 1.5, 2.25, 3, 3.5): S.hits(x+o, "k 0|s 0"); [S.add(tr, x+o, .4, p, 122) for tr, p in (("trumpet",74),("trombone",66),("bass",38),("guitar",50),("lead",81),("piano",62),("piano",69))]
S.hits(x+4, "x 0|s 0"); S.hits(x+5.5, "a 0", .8); S.hits(x+7, "t 0 .25|T .5 .75"); S.line("chip", x+4, "A6 .25|F6 .25|D6 .25|B5 .25|G5 .5|R 2.5", 110)
t = S.sec("he wins", 16)
KW = K.replace("|C5 .75|D5 .75|F5 .5|A5 2", "|C5 .75|D5 .75|F5 .5|G5 2")
for r in (0, 1):
    q = t + 32*r; ch = KC if r == 0 else KC[:6] + ["Eb","F"]; ham(q, 4, ch, 1.06, talk="a 5 6 7 7.5"); beat(S, q, 8, 1.06, "0 1 2 2.75 3")
    S.line("trumpet", q, K, 126); S.line("lead", q, K, 116, r); S.line("trombone", q, LOW, 120); S.line("horn", q, LOW, 108); S.line("chip", q, K, 104, 1)
    stabs(S, "piano", q, ch, 112)
S.hits(t, "x 0"); S.hits(t+32, "x 0")
t = S.sec("brag", 8)                                                  # the whole band on his rhythm, in major: G F C G
BC = ["G","G","F","C","G","G","F","D"]
for i in range(4):
    x = t + 8*i
    for o, d in OST + ((5,.7),(6,.7),(7,.4),(7.5,.4)):
        c = C(BC[2*i + int(o >= 4)]); u = c.up(62, 3)
        for tr, p in (("trumpet",u[2]),("trombone",u[0]-0),("horn",u[1]-12),("lead",u[1]+12),("bass",c.bass(31)),("guitar",c.bass(40)),("piano",u[0]),("piano",u[1])): S.add(tr, x+o, d, p, 122 if o in (0,1,2,4) else 108)
    S.hits(x, "a 1 2 4 5 6 7", .7)
beat(S, t, 8, 1.06, "0 1 2 2.75 3")
t = S.sec("drops it", 4)                                              # he tries one more, alone, and the hammer slips
ham(t, 1, ["G"], .84, ("bass",), "a 5", False); S.hits(t, "k 0 1 2 3 4|o 1 3|c 0", .8); S.hats(t, .5, 10, 50, 84)
S.hits(t+6, "a 0 .75 1.25 1.6 1.85 2.05 2.2 2.3", .55); S.line("trombone", t+9, "D4 .5|Db4 .5|C4 .5|B3 1", 100); S.line("chip", t+12, "G5 .5|D6 .5|R 3", 106)
S.hits(t+12, "k 0 .5 1 1.5 2 2.5 3 3.5|s 2 3 3.25 3.5 3.75", .92); [S.add("bass", t+12+o, .4, 43 if o < 3 else 41, 104) for o in (0,.5,1,1.5,2,2.5,3,3.5)]; S.line("piano", t+14, "G3 .25|A3 .25|B3 .25|D4 .25|F4 .25|G4 .25|A4 .25|B4 .25", 104)
S.save(H, "rival_kip", "Kip as the rival: Mars, light", 174, S.at["theme"], "custom_brothers")

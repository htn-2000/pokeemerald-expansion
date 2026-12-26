"""Bike: "No Hands" (E major, 168). Hook: a quick push, a push, then a long coast. Emotion: grinning.
Shape: gears. Pedal, coast (long notes over a chugging guitar), downhill with the tune twice as busy, look Mom no hands (the drums drop out and a whistle carries it), pedal again."""
from vlib import *
A="E E A E C#m F#m B B"; Z="E E A E C#m A B E"
S=Song([("in","E B"),("A",A),("A2",Z),("C","A B G#m C#m A B E E"),("D","C#m G#m A E C#m G#m F# B"),("N",Z),("F",Z),("out","A B")],
 dict(fid=(40,84,12,1),whis=(78,42,18,1),flute=(73,56,24,1),gtr=(25,116,-22,2),mand=(13,66,26,1),horn=(60,60,-12,1),bass=(33,102,0,1),kit=(0,100,0,2),hats=(127,54,10,1)))
h="B4 .5|E5 .5|G#5 1|F#5 .5|E5 1.5|B4 .5|E5 .5|G#5 1|B5 2|C#6 .5|B5 .5|A5 1|E5 .5|C#5 1.5|G#5 1|F#5 .5|E5 .5|B4 2|"
S.put("fid","A",112,h+"C#5 .5|E5 .5|G#5 1|C#6 .5|G#5 1.5|A5 1|F#5 .5|C#5 .5|A4 2|B4 .5|D#5 .5|F#5 1|A5 1|F#5 1|B5 3|R 1"); z=h+"C#5 .5|E5 .5|G#5 1|C#6 .5|B5 1.5|A5 1|E5 .5|A5 .5|C#6 2|B5 1|A5 .5|F#5 .5|D#5 1|F#5 1|E5 3|R 1"
S.put("fid","A2",116,z); S.put("flute","A2",96,z,1) if False else S.put("mand","A2",92,z)
S.put("fid","C",116,"C#5 4|D#5 2|F#5 2|B5 4|G#5 3|E5 1|C#5 4|F#5 2|D#5 2|E5 4|G#5 3|R 1"); S.put("horn","C",100,"E4 4|F#4 4|D#4 4|E4 4|A3 4|B3 4|G#3 4|B3 4")
S.put("fid","D",116,"E5 .5|G#5 .5|C#6 .5|G#5 .5|E5 .5|G#5 .5|C#6 .5|E6 .5|D#6 .5|B5 .5|G#5 .5|B5 .5|D#6 1|B5 1|C#6 .5|A5 .5|E5 .5|A5 .5|C#6 .5|E6 .5|C#6 .5|A5 .5|B5 .5|G#5 .5|E5 .5|G#5 .5|B5 2|E5 .5|G#5 .5|C#6 .5|G#5 .5|E5 .5|G#5 .5|C#6 .5|E6 .5|D#6 .5|B5 .5|G#5 .5|B5 .5|D#6 1|B5 1|C#6 .5|A#5 .5|F#5 .5|A#5 .5|C#6 .5|E6 .5|C#6 .5|A#5 .5|B5 1|F#5 1|D#5 1|B4 1")
S.put("whis","N",108,z); S.put("fid","F",120,z); S.harm("fid","flute","F",104); S.put("mand","F",96,z)
for t,s,i,c in S.each():
    b=c.bass(33); 
    if s=="N":
        S.add("bass",t,3.6,b,84); S.arp("gtr",t,c,57,(0,1,2,1,3,1,2,1),.5,80,8,.45); S.hat(t,8,.5,40,26)
        if i==7: S.drum("kit",t,"38:2*70 2.5*84 3*96 3.5*110")
        continue
    S.line("bass",t,((0,.45,b),(1,.45,b+7 if (b+7)%12 in c.pcs else b),(2,.45,b),(3,.45,b+7 if (b+7)%12 in c.pcs else b),(3.5,.4,b)),98)
    for j in range(8): [S.add("gtr",t+j*.5,.35,c.tone(k,54),88 if j%2 else 66) for k in range(2 if j%2 else 1)]
    S.drum("kit",t,"36:0*96 2*92"+(" 2.5*70" if s in("D","F") else "")+"|38:1*84 3*88"+(" 3.5*66" if i%4==3 else "")); S.hat(t,8,.5,58,40)
S.finish("bike","No Hands",168,2)

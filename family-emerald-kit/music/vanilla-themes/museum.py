"""Oceanic Museum: "Please Do Not Touch" (B flat major waltz sliding to G minor, 112). Hook: a neat little figure down the chord, on a bell.
Emotion: polite calm that is slightly wrong. Mom's battle tune (Handel, Passacaglia HWV 432, 1720) is hidden in the cello. Handel's eight chords go in a circle,
so starting the circle four chords late makes them sound major and harmless. Shape: the waltz alone; the cello slips in under it; a clean sunny room;
then the circle starts where Handel started it and the disguise drops; the guide smiles and carries on."""
from vlib import *
A="Bb Eb Adim D7 Gm Cm F Bb"; G="Gm Cm F Bb Eb Adim D7 Gm"
S=Song([("in","Bb F"),("A",A),("A2",A),("B","Eb F Bb Gm Cm F Bb D7"),("G",G),("G2",G),("A3",A),("out","Eb D7")],
 dict(bell=(9,127,14,1),clar=(71,52,-14,1),pizz=(45,96,-22,2),harp=(46,88,22,1),cello=(42,100,-6,1),trem=(44,56,16,1),flute=(73,44,24,1),bass=(35,120,0,1),kit=(0,64,0,1),pad=(48,42,0,1)),3)
a="F5 1|D5 1|Bb4 1|G5 2|Eb5 1|C5 1|Eb5 1|A5 1|F#5 2|D5 1|Bb5 1|G5 1|D5 1|Eb5 2|C5 1|A4 1|C5 1|Eb5 1|D5 2|R 1"
S.put("bell","A",112,a); S.put("harp","A",112,a); S.put("clar","A2",104,a); S.put("bell","A2",84,a); S.put("bell","A3",108,a); S.put("clar","A3",84,a)
gm=["D3 1.5|Eb3 .5|C3 .5|D3 .5","Eb3 2|D3 .5|Eb3 .5","C3 1.5|F3 .5|Eb3 .5|F3 .5","D3 2|C3 .5|D3 .5","Bb2 2|A2 .5|Bb2 .5","C3 2|Bb2 .5|C3 .5","A2 1.5|D3 .5|C3 .5|D3 .5","Bb2 1|A2 1|G2 1"]
circ="|".join(gm); rot="|".join(gm[3:7]+["Bb2 2|A2 .5|G2 .5"]+gm[1:3]+["D3 2|R 1"])
S.put("cello","A2",92,rot); S.put("cello","G",120,circ); S.put("cello","G2",122,circ); S.put("cello","A3",100,rot)
S.put("clar","B",108,"G5 2|Bb5 1|A5 2|F5 1|D5 1|F5 1|Bb5 1|D5 3|Eb5 2|G5 1|F5 2|C5 1|D5 3|F#5 2|R 1"); S.put("flute","B",92,"R 3|C6 1|A5 1|F5 1|R 3|Bb5 1|G5 1|D5 1|R 3|A5 1|C6 1|A5 1|F5 3|A5 2|R 1")
S.put("bell","G",84,"R 3|R 3|R 3|D6 1|Bb5 1|F5 1|R 3|R 3|R 3|G5 2|R 1"); S.put("flute","G2",84,"D5 1.5|Eb5 .5|C5 .5|D5 .5|Eb5 2|D5 .5|Eb5 .5|C5 1.5|F5 .5|Eb5 .5|F5 .5|D5 2|C5 .5|D5 .5|Bb4 2|A4 .5|Bb4 .5|C5 2|Bb4 .5|C5 .5|A4 1.5|D5 .5|C5 .5|D5 .5|Bb4 1|A4 1|G4 1",1)
S.put("bell","out",84,"R 1|Bb5 1|G5 1|F#5 2|R 1")
for t,s,i,c in S.each():
    b=c.bass(38); dark=s in("G","G2")
    if not dark: S.add("bass",t,.9,b,92); [S.add("pizz",t+o,.4,c.tone(k,55),80 if o==1 else 70) for o in(1,2) for k in(1,2)]
    else:
        S.add("trem",t,2.95,c.tone(2,62 if s=="G" else 65),68+2*i+(8 if s=="G2" else 0)); S.drum("kit",t,"36:0*76 .5*54"); S.add("bass",t,2.7,c.bass(31),86)
        if s=="G2": S.arp("harp",t,c,55,(None,1,2,None,2,1),.5,72)
    if s in("A2","A3"): S.arp("harp",t,c,62,(None,None,None,0,1,2),.5,64)
    if s=="B": S.arp("harp",t,c,55,(0,1,2,3,2,1),.5,80); S.add("pad",t,2.95,c.tone(1,55),76)
S.finish("museum","Please Do Not Touch",112,2)

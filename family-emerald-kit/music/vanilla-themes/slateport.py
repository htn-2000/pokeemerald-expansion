"""Slateport City: "Everything for Sale" (E flat major, 126). Hook: a skipping climb up the chord that lands off the beat, like someone weaving through a crowd.
Emotion: crowded, happy, off guard. It has to be this cheerful because of who you meet in the museum.
Shape: the tune goes from stall to stall; two traders haggle (tuba, then xylophone and muted trumpet) until SOLD; the street opens onto the sea in D flat; everyone at once."""
from vlib import *
A="Eb Eb Ab Bb7 Eb Cm Fm7 Bb7"; A2="Eb Eb7 Ab Abm Eb Bb7 Eb Eb"
S=Song([("in","Eb Bb7"),("A",A),("A2",A2),("H","Cm G7 Cm Ab Fm C7 F7 Bb7"),("C","Ab Ab Eb Eb Db Db Bb Bb7"),("F",A),("F2",A2),("out","Abm Bb7")],
 dict(mute=(59,76,16,1),tpt=(56,70,10,1),vln=(41,88,-10,1),xyl=(13,86,26,1),horn=(60,60,-18,1),acc=(21,58,-24,2),tuba=(58,90,-4,1),gtr=(24,92,20,1),kit=(0,96,0,2),hats=(127,44,12,1)))
b1="Eb5 .5|G5 .5|Bb5 .5|G5 1|Eb5 .5|F5 .5|G5 .5|"; ab="Ab5 .5|G5 .5|Ab5 .5|C6 1|Ab5 .5|Eb5 1|"
h=b1+"Bb4 .5|Eb5 .5|G5 .5|F5 1|Eb5 1|R .5|"+ab+"F5 .5|Ab5 .5|F5 .5|D5 1|Bb4 1.5|"+b1+"C5 .5|Eb5 .5|G5 .5|C6 1|Bb5 .5|G5 1|Ab5 .5|G5 .5|F5 .5|Eb5 1|C5 .5|F5 1|D5 .5|F5 .5|Bb5 2|R 1"
h2=b1+"Bb4 .5|Eb5 .5|G5 .5|Db6 1|Bb5 1|R .5|"+ab+"Ab5 .5|Gb5 .5|Ab5 .5|B5 1|Ab5 .5|Eb5 1|G5 .5|Bb5 .5|Eb6 .5|Bb5 1|G5 .5|Eb5 1|F5 .5|G5 .5|Ab5 .5|F5 1|D5 .5|Bb4 1|Eb5 1.5|G5 .5|Eb5 2|Eb5 .5|R .5|Bb4 .5|Eb5 .5|R 2"
S.put("mute","A",110,h); S.put("vln","A2",112,h2); S.put("xyl","A2",92,h2)
S.put("tuba","H",120,"C3 .5|Eb3 .5|G3 .5|Eb3 .5|C3 1|R 1|G2 1|R 3|C3 .5|Eb3 .5|G3 .5|C4 .5|G3 1|R 1|Ab2 1|R 3|F3 .5|Ab3 .5|C4 .5|Ab3 .5|F3 1|R 1|C3 1|R 3|A2 .5|C3 .5|Eb3 .5|C3 .5|A2 1|R 1|Bb2 .5|R 3.5")
S.put("xyl","H",112,"R 4|R .5|G5 .5|B5 .5|D6 .5|B5 .5|G5 .5|R 1|R 4|R 4|R 4|R .5|E5 .5|G5 .5|C6 .5|Bb5 .5|G5 .5|R 1|R 2|A5 .5|C6 .5|Eb6 .5|C6 .5|Bb5 .5|R 3.5")
S.put("mute","H",112,"R 4|R 4|R 4|R .5|Eb5 .5|Ab5 .5|C6 .5|Ab5 .5|Eb5 .5|R 1|R 4|R 4|R 2|C5 .5|Eb5 .5|A5 .5|Eb5 .5|D5 .5|R 1.5|F5 .5|Ab5 .5|Bb5 1")
sea="C5 3|Eb5 1|Ab5 4|G5 3|Eb5 1|Bb4 4|Db5 3|F5 1|Ab5 2|F5 2|D5 2|F5 2|Bb5 2|Ab5 2"
S.put("vln","C",120,sea); S.put("horn","C",114,sea,-1); S.put("tpt","C",92,"R 4|R 2|C5 .5|Eb5 .5|Ab5 1|R 4|R 2|Bb4 .5|Eb5 .5|G5 1|R 4|R 2|Db5 .5|F5 .5|Ab5 1|R 4|D5 .5|F5 .5|Bb5 1|F5 1|D5 1")
S.put("tpt","F",116,h); S.put("xyl","F",96,h); S.put("vln","F",100,"G5 4|Bb5 4|Ab5 2|C6 2|D5 2|F5 2|G5 4|Eb5 4|F5 2|Ab5 2|D5 2|F5 2")
S.put("tpt","F2",118,h2); S.harm("tpt","vln","F2",108); S.put("xyl","F2",96,h2); S.put("horn","F",104,"Eb4 3|G4 1|Bb3 4|C4 3|Eb4 1|D4 4|Eb4 3|G4 1|Eb4 4|C4 2|Eb4 2|D4 4"); S.put("horn","F2",104,"Eb4 3|G4 1|Db4 4|C4 3|Eb4 1|B3 4|Bb3 2|Eb4 2|D4 2|F4 2|Eb4 3|R 1|R 4")
S.put("mute","out",100,"Eb5 .5|Ab5 .5|B5 1|Ab5 1|Eb5 1|D5 .5|F5 .5|Ab5 1|F5 1|R 1")
for t,s,i,c in S.each():
    b=c.bass(34); five=b+7 if (b+7)%12 in c.pcs else b; full=s in("F","F2")
    if s=="H":
        if i==7: S.drum("kit",t,"62:.5*104|36:0*96|38:1.5*70 2*76 2.5*84 3*92 3.5*100"); continue
        S.drum("kit",t,"36:0*80 2*66|54:1*52 3*58"); [S.add("gtr",t+o,.3,c.tone(1,57),80) for o in(1,3)]; continue
    S.line("tuba",t,((0,.8,b),(2,.8,five)),96 if s!="C" else 104)
    if s=="C": S.arp("gtr",t,c,58,(0,1,2,3,2,1,2,1),.5,84); S.add("acc",t,3.9,c.tone(1,55),76)
    else:
        for o in(1,2.5,3): [S.add("acc",t+o,.35,c.tone(k,57),84) for k in((1,2) if not full else (1,))]
        S.arp("gtr",t,c,57,(None,0,None,1,None,2,None,1),.5,84)
    S.drum("kit",t,"36:0*88 2*80 2.5*56|40:1*58 3*64"+("|54:.5*46 1.5*46 2.5*46 3.5*52" if s!="A" else "")+("|57:0*64" if s in("C","F") and i==0 else "")); S.hat(t,8,.5,50,36)
S.finish("slateport","Everything for Sale",126,2)

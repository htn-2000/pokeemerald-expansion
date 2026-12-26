"""Safari Zone: "Don't Move" (F major, 116). Hook: tiptoe notes that freeze when a twig snaps. Emotion: tiptoeing, trying not to laugh.
Shape: sneak, FREEZE, sneak faster; a big slow animal (tuba) walks through the middle without noticing you; then everyone tiptoes together and still gets heard."""
from vlib import *
A="F F Bb F Gm C F C"
S=Song([("in","F C"),("A",A),("A2",A),("T","Bbm Bbm F F Bbm Bbm C C"),("F",A),("out","Bb C")],
 dict(pizz=(45,120,-10,1),xyl=(13,70,20,1),clar=(71,60,12,1),tuba=(58,92,-6,1),bass=(45,124,-24,1),flute=(73,50,26,1),gtr=(24,84,16,1),kit=(0,88,0,1)))
h="F4 .5|R .5|A4 .5|R .5|C5 .5|D5 .5|C5 1|A4 .5|R .5|F4 .5|R .5|G4 .5|A4 .5|F4 1|D5 .5|R .5|F5 .5|R .5|Bb5 .5|A5 .5|F5 1|C5 1|R 3|G4 .5|R .5|Bb4 .5|R .5|D5 .5|Eb5 .5|D5 1|C5 .5|E5 .5|G5 .5|E5 .5|C5 1|Bb4 1|A4 .5|C5 .5|F5 1|A4 .5|Bb4 .5|B4 .5|C5 .5|C5 .5|R 3.5"
S.put("pizz","A",116,h); S.put("clar","A2",100,h); S.put("pizz","A2",100,h); S.put("xyl","F",104,h,1); S.put("pizz","F",116,h); S.put("clar","F",92,h); 
S.put("tuba","T",120,"Bb2 1.5|Db3 .5|F3 1|Db3 1|Bb2 2|F2 2|A2 1.5|C3 .5|F3 1|C3 1|A2 2|F2 2|Bb2 1.5|Db3 .5|F3 1|Gb3 1|F3 1|Eb3 1|Db3 2|C3 2|G2 2|C3 1|R 3")
S.put("flute","T",92,"R 4|R 2|F5 .5|Db5 .5|R 1|R 4|R 2|C5 .5|A4 .5|R 1|R 4|R 2|Bb5 .5|F5 .5|R 1|R 4|R 1|E5 .5|G5 .5|C6 .5|R 1.5")
for t,s,i,c in S.each():
    b=c.bass(41); frz=s in("A","A2","F") and i in(3,7)
    if s=="T": S.drum("kit",t,"36:0*92 2*76"); [S.add("gtr",t+o,.3,c.tone(1,60),70) for o in(1,3)]; continue
    if frz: S.add("bass",t,.4,b,100); S.drum("kit",t,"62:2.5*66" if i==3 else "64:2*60 2.5*70 3*80 3.5*90"); continue
    S.line("bass",t,((0,.4,b),(1,.4,b+7 if (b+7)%12 in c.pcs else b),(2,.4,b),(3,.4,b+7 if (b+7)%12 in c.pcs else b)),96)
    S.arp("gtr",t,c,57,(None,1,None,2,None,1,None,2),.5,80,0,.3)
    if s!="A": S.drum("kit",t,"64:0*56 1*48 1.5*44 2*56 3*48"+("|54:1*40 3*44" if s=="F" else ""))
S.finish("safari","Don't Move",116,2)

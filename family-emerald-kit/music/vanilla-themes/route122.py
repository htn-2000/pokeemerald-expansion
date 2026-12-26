"""Routes 122 and 123: "Quiet Water" (G minor to B flat, 72). Emotion: the hush before a grave. Hook: a falling third and a pause, on horn over still strings.
Shape: a hymn with holes in it. Twice, from across the water, a music box starts Danny Boy (the Londonderry Air, traditional), the song that plays on Mt. Pyre itself, and does not finish the line."""
from vlib import *
S=Song([("in","Gm Eb"),("A","Gm Eb Bb F Cm Gm Eb D"),("E","Bb Bb7 Eb Eb"),("B","Gm Eb Bb F Cm Eb F Bb"),("E2","Bb Bb7 Eb Ebm"),("out","Bb D")],
 dict(horn=(60,72,-10,1),clar=(71,60,14,1),box=(10,127,20,1),harp=(46,92,-22,1),pad=(48,60,0,2),cello=(42,84,-6,1),bass=(35,127,0,1),bell=(14,64,0,1)))
S.put("horn","A",108,"D5 1.5|Bb4 .5|G4 2|G4 3|R 1|D5 1.5|C5 .5|Bb4 2|A4 3|R 1|Eb5 1.5|D5 .5|C5 2|Bb4 1.5|A4 .5|G4 2|G4 1|Bb4 1|Eb4 2|F#4 3|R 1",0)
S.put("clar","B",108,"D5 1.5|Bb4 .5|G4 2|G4 3|R 1|F5 1.5|Eb5 .5|D5 2|C5 3|R 1|Eb5 1.5|D5 .5|C5 2|G5 1.5|F5 .5|Eb5 2|C5 1|Eb5 1|A4 2|Bb4 3|R 1"); S.put("horn","B",84,"Bb3 4|Bb3 4|D4 4|C4 4|Eb4 4|G4 4|F4 2|C4 2|D4 3|R 1")
S.put("box","E",116,"R 2.5|A4 .5|Bb4 .5|C5 .5|D5 3|C5 .5|D5 .5|G5 1|F5 1|D5 1|C5 .5|Bb4 .5|G4 3|R 1".replace("D5 3|C5 .5|D5 .5","D5 2.5|C5 .5|D5 1"),1)
S.put("box","E2",104,"R 2.5|A4 .5|Bb4 .5|C5 .5|D5 2.5|C5 .5|D5 1|G5 1.5|F5 .5|D5 2|R 4",1)
for t,s,i,c in S.each():
    v={"in":66,"A":72,"E":58,"B":78,"E2":56,"out":62}[s]
    [S.add("pad",t,3.95,c.tone(k,53),v) for k in(1,2)]; S.add("cello",t,3.9,c.bass(38),v+8); 
    if s not in("E","E2"): S.add("bass",t,3.6,c.bass(31),v+10); S.arp("harp",t,c,50,(0,None,2,None,3,None,2,None) if s!="B" else (0,1,2,3,4,3,2,1),.5,v)
    if s in("in","out") or (s=="A" and i in(1,3)) : S.add("bell",t+2,1.9,c.bass(55),56)
S.finish("route122","Quiet Water",72,2)

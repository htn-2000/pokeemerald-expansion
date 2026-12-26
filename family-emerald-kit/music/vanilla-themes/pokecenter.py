"""Pokemon Centers: "Rest a While" (D major, 100). Electric piano, bell and a clarinet that is in no hurry. Hook: a nod down from the third, answered up.
Shape: short on purpose. Two easy verses and one long breath; nothing builds, because you hear it forty times."""
from vlib import *
A="Dmaj7 Bm7 Gmaj7 A Dmaj7 F#m Gmaj7 A"; A2="Dmaj7 Bm7 Gmaj7 A Dmaj7 F#m Em7 D"
S=Song([("in","Gmaj7 A"),("A",A),("A2",A2),("B","Gmaj7 A F#m Bm7 Em7 A Dmaj7 D7"),("B2","Gmaj7 Gm D Bm Em7 A D D"),],
 dict(bell=(9,120,14,1),clar=(71,58,-10,1),vln=(41,64,18,1),ep=(5,84,-20,3),harp=(46,96,24,1),pad=(48,44,8,1),bass=(35,98,0,1),kit=(0,56,0,1),hats=(127,30,10,1)))
v="F#5 1|A5 .5|F#5 .5|E5 1|D5 1|B4 1|D5 .5|E5 .5|F#5 2|D5 1|B4 .5|D5 .5|F#5 1|E5 1|C#5 1|E5 1|A4 2|F#5 1|A5 .5|F#5 .5|E5 1|D5 1|C#5 1|A4 .5|C#5 .5|F#5 2|"
S.put("bell","A",120,v+"G5 1|F#5 .5|D5 .5|B4 1|D5 1|E5 3|R 1"); S.put("harp","A",108,v+"G5 1|F#5 .5|D5 .5|B4 1|D5 1|E5 3|R 1"); S.put("clar","A2",104,v+"G5 1|F#5 .5|E5 .5|B4 1|E5 1|D5 3|R 1")
S.put("vln","B",104,"B4 1.5|D5 .5|G5 2|E5 1.5|C#5 .5|A4 2|A4 1.5|C#5 .5|F#5 2|D5 3|B4 1|G4 1.5|B4 .5|E5 2|C#5 1.5|E5 .5|A5 2|F#5 3|A4 1|C5 3|R 1")
S.put("clar","B2",104,"B4 1.5|D5 .5|G5 2|Bb4 1.5|D5 .5|G5 2|F#5 2|D5 1|A4 1|B4 3|D5 1|E5 1.5|G5 .5|B5 1|G5 1|E5 1.5|D5 .5|C#5 1|E5 1|D5 4|R 4"); S.put("bell","B2",88,"R 4|R 4|R 4|R 2|F#5 1|B5 1|R 4|R 4|A5 1|F#5 .5|D5 .5|A4 2|R 4")
for t,s,i,c in S.each():
    b=c.bass(38)
    for o,d in((0,1.3),(1.5,.9),(2.5,1.3)): [S.add("ep",t+o,d,c.tone(k,54),78 if o==0 else 62) for k in(1,2,3)[:3 if len(c.pcs)>3 else 2]]
    S.line("bass",t,((0,1.3,b),(1.5,.4,b),(2,1.4,b+7 if (b+7)%12 in c.pcs and b<44 else b)),92)
    if s!="in":
        S.drum("kit",t,"36:0*66 2.5*50|64:1*44 3*50"); S.hat(t,8,.5,42,28)
        if s in("B","B2"): S.add("pad",t,3.95,c.tone(1,55),72); S.arp("harp",t,c,62,(None,None,None,None,0,1,2,3),.5,66)
S.finish("pokecenter","Rest a While",100,2)

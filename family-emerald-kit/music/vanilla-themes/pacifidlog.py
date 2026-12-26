"""Pacifidlog Town: "Tied Together" (F major, 88). Hook: a pan flute that rises and sinks like a raft. Emotion: rocked to sleep.
Shape: two wooden mallets rock against each other, never quite landing together, until the middle, where the wind drops and they do. No drums to speak of."""
from vlib import *
A="F Dm Bb C F Dm Gm C"; A2="F Dm Bb C F Dm Gm F"
S=Song([("in","F Dm"),("A",A),("B","Bb Am Gm F Bb Am Gm C"),("A2",A2),("L","Bb F Bb F"),("out","Gm C")],
 dict(pan=(75,96,6,1),mar=(12,104,-26,1),xyl=(13,70,26,1),gtr=(24,96,14,2),bass=(35,118,0,1),pad=(48,46,0,1),clar=(71,48,-12,1),kit=(0,60,0,1)))
a="A4 1|C5 .5|D5 .5|F5 2|D5 1|C5 .5|A4 .5|D5 2|D5 1|F5 .5|G5 .5|F5 1|D5 1|C5 3|R 1|A4 1|C5 .5|D5 .5|F5 2|A5 1|F5 .5|D5 .5|F5 2|"
S.put("pan","A",108,a+"G5 1|F5 .5|D5 .5|Bb4 1|D5 1|C5 3|R 1"); S.put("pan","A2",110,a+"G5 1|F5 .5|D5 .5|Bb4 1|G4 1|F4 3|R 1"); S.put("clar","A2",88,"C4 4|D4 4|F4 4|E4 4|F4 4|D4 4|D4 4|C4 4")
S.put("clar","B",104,"F4 1|Bb4 1|D5 2|C5 1.5|A4 .5|E4 2|G4 1|Bb4 1|D5 1.5|C5 .5|A4 3|R 1|F4 1|Bb4 1|D5 2|E5 1.5|C5 .5|A4 2|Bb4 1|D5 1|G5 2|E5 3|R 1")
S.put("pan","L",92,"D5 2|F5 2|C5 3|R 1|D5 2|Bb5 2|A5 3|R 1")
for t,s,i,c in S.each():
    b=c.bass(38); v=78 if s in("A","A2","in") else 68
    if s=="L": S.arp("mar",t,c,57,(0,2,1,2),1,72); S.arp("xyl",t,c,69,(0,2,1,2),1,64); S.add("bass",t,3.8,b,86); S.add("pad",t,3.95,c.tone(1,55),76); continue
    S.arp("mar",t,c,53,(0,None,2,1,None,2,3,None),.5,v,10,.4)
    if s!="B": S.arp("xyl",t+.25,c,65,(None,0,None,None,2,None,None,1),.5,v-6,0,.4)
    else: S.add("pad",t,3.95,c.tone(1,55),76)
    S.line("bass",t,((0,1.4,b),(2,1.4,b+7 if (b+7)%12 in c.pcs else b)),88); [S.add("gtr",t+1,.8,c.tone(k,57),64) for k in(1,2)]; [S.add("gtr",t+3,.8,c.tone(k,57),70) for k in(1,2)]
    if s in("A2",): S.drum("kit",t,"64:1*44 3*52")
S.finish("pacifidlog","Tied Together",88,2)

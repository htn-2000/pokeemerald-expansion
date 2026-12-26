"""Petalburg Woods and the early caves: "Under the Canopy" (D dorian, 96). Hook: two notes and a bright sixth in the low clarinet; the flute answers from somewhere else.
Shape: a clearing opens in the middle (strings and harp, no marimba), then the ground drops away and only the pulse and the answers are left. No climax: it is a place, not a journey."""
from vlib import *
A="Dm Dm C Dm Dm Dm G Dm"
S=Song([("in","Dm Dm"),("A",A),("A2","Dm Dm C Dm Bb C G A"),("L","F C Dm G Bb F Gm Asus"),("D","Dm Dm Eb Eb Dm Dm Eb Eb"),("A3",A)],
 dict(clar=(71,82,-14,1),flute=(73,64,26,1),vln=(41,74,14,1),mar=(12,92,-22,1),harp=(46,82,20,1),pad=(48,50,0,2),bass=(45,108,0,1),cello=(42,64,-8,1),kit=(0,62,0,1),hats=(127,30,14,1)))
c1="D4 .75|A4 .25|B4 1|A4 2|R 4|G4 .75|E4 .25|D4 1|C4 1|E4 1|D4 2|R 2|D4 .75|A4 .25|B4 1|A4 2|R 4|B4 .75|G4 .25|D4 1|B3 1|D4 1|A3 1|D4 2|R 1"
f1="R 4|D5 .75|A5 .25|B5 1|A5 2|R 4|R 2|F5 .5|E5 .5|D5 1|R 4|D5 .75|A5 .25|C6 1|A5 2|R 4|R 2|A5 .5|G5 .5|D5 1"
for s in("A","A3"): S.put("clar",s,108,c1); S.put("flute",s,96,f1)
S.put("clar","A2",112,"D4 .75|A4 .25|B4 1|A4 1|D5 1|C5 .5|B4 .5|A4 1|F4 2|G4 .75|E4 .25|D4 1|C4 1|E4 1|F4 .5|E4 .5|D4 3|D4 .75|F4 .25|Bb4 1|D5 1|Bb4 1|C5 .75|G4 .25|E4 1|G4 1|C5 1|B4 .5|A4 .5|G4 1|D5 2|C#5 1|A4 1|E4 2")
S.put("vln","L",108,"A5 2.5|G5 .5|F5 1|E5 2|C5 1|E5 1|F5 2.5|E5 .5|D5 1|B4 2|D5 1|G5 1|F5 2.5|D5 .5|Bb4 1|C5 2|F5 1|A5 1|Bb5 2|A5 1|G5 1|A5 2|E5 2")
S.put("flute","D",92,"R 4|R 2|A5 .75|F5 .25|D5 1|R 4|R 2|Bb5 .75|G5 .25|Eb5 1|R 4|D6 .75|A5 .25|F5 1|D5 2|R 4|R 2|G5 .75|Eb5 .25|Bb4 1".replace("Bb4 1","Bb5 1"))
S.put("clar","D",88,"D4 3|R 1|R 4|Eb4 3|R 1|R 4|D4 .75|A4 .25|B4 1|A4 2|R 4|G4 2|Eb4 2|G4 2|Bb4 2")
for t,s,i,c in S.each():
    b=c.bass(38)
    if s!="L": S.arp("mar",t,c,57,(0,2,None,1,2,None,3,2) if i%2==0 else (0,2,1,None,2,3,None,2),.5,70 if s in("in","D") else 82,10,.4)
    if s in("in","A","A2","A3"): S.line("bass",t,((0,.6,b),(1.5,.4,b),(2.5,.6,b+7 if (b+7)%12 in c.pcs else b)),96)
    if s=="L":
        S.arp("harp",t,c,50,(0,1,2,3,4,3,2,1),.5,88); S.add("bass",t,1,b,96); S.add("cello",t,3.9,c.bass(41),88); [S.add("pad",t,3.95,c.tone(k,55),78) for k in(1,2)]
    if s=="D": S.add("cello",t,3.95,38,84); S.add("bass",t,.8,38,84); S.drum("kit",t,"61:0*80" if i%2==0 else "64:2.5*50 3*62")
    if s in("A","A2","A3"):
        S.drum("kit",t,"64:1*58 2.5*48 3*64" + ("|36:0*76" if s!="A" else "")); S.hat(t,8,.5,44,30)
        if s!="A": S.add("pad",t,3.95,c.tone(1,57),66); S.arp("harp",t,c,62,(None,None,None,None,0,1,2,3),.5,68)
S.finish("woods","Under the Canopy",96,2)

"""Routes 101-103: "First Steps Out" (G major, 118). Hook: the tune Heston hums all game (1 2 5, 6 5 2), here in major for the first time, before anything has gone wrong.
Shape: a walk, not a build. The view changes every eight bars; the arrival is the road tune and the hum fitting together."""
from vlib import *
A="G D/F# Em C G/B C Am D"; A2="G D/F# Em C G/B C D G"; B="Em Bm C G Am Em F D"
S=Song([("in","G Cadd9"),("A",A),("A2",A2),("B",B),("Q","C G/B Am G C G/B Am D"),("F",A2),("out","Cadd9 D")],
 dict(mel=(73,62,8,1),vln=(41,80,16,1),clar=(71,78,-14,1),horn=(60,74,-20,1),gtr=(24,112,-24,2),pad=(48,48,22,2),bass=(32,96,0,1),glock=(9,50,28,1),kit=(0,72,0,2),hats=(127,40,10,1)))
h="G4 .5|A4 .5|D5 2|B4 1|E5 1|D5 .5|A4 1.5|R 1|G4 .5|A4 .5|E5 1.5|D5 .5|B4 1|C5 1|B4 .5|G4 2.5|G4 .5|A4 .5|D5 2|G5 1|E5 1|D5 .5|C5 1.5|E5 1|"
e1="C5 1|D5 .5|E5 .5|A4 1|C5 1|B4 .5|A4 2.5|R 1"; e2="A4 1|B4 .5|C5 .5|F#5 1|A4 1|G4 3|R 1"
S.put("clar","A",108,h+e1); S.put("mel","A2",108,h+e2,1)
road="E5 1.5|G5 .5|F#5 1|E5 1|D5 1.5|B4 .5|F#4 2|E5 1.5|G5 .5|A5 1|G5 1|D5 3|R 1|C5 1.5|E5 .5|D5 1|C5 1|B4 1.5|G4 .5|E5 2|F5 1.5|A5 .5|G5 1|F5 1|F#5 2|A5 2"
S.put("vln","B",112,road); S.harm("vln","clar","B",92)
S.put("clar","Q",96,"R 1|G4 .5|A4 .5|D5 .5|E5 1.5|D5 1.5|B4 .5|G4 2|R 1|A4 .5|C5 .5|E5 2|D5 3|R 1|R 1|G4 .5|A4 .5|D5 .5|E5 1.5|G5 1.5|D5 .5|B4 2|C5 1|E5 1|A5 2|F#5 3|R 1")
S.put("mel","F",116,h+e2,1); S.put("vln","F",108,h+e2)
S.put("horn","F",112,"B3 1.5|D4 .5|G4 1|D4 1|F#4 1.5|D4 .5|A3 2|B3 1.5|E4 .5|G4 1|B3 1|E4 1.5|D4 .5|C4 2|D4 1.5|B3 .5|G3 2|C4 1.5|E4 .5|G4 1|E4 1|F#4 1.5|E4 .5|D4 1|C4 1|B3 3|R 1")
S.put("mel","out",96,"R 1|G5 .5|A5 .5|D6 2|R 1|E6 .5|D6 .5|A5 2")
for t,s,i,c in S.each():
    calm=s in("in","Q","out"); b=c.bass(36)
    S.arp("gtr",t,c,52,(0,2,1,3,2,1,3,2),.5,78 if calm else 88)
    if calm:
        S.add("bass",t,3.6,b,80)
        if s=="Q": S.arp("glock",t,c,72,(None,None,2,None,None,None,3,None),.5,78)
    else:
        for o,d,p,v in ((0,1.3,b,104),(1.5,.4,b,84),(2,1.3,b+7 if (b+7-0)%12 in c.pcs else b,96),(3.5,.4,b,82)): S.add("bass",t+o,d,p,v)
        S.drum("kit",t,"36:0*92 2.5*76|40:1*52 3*58" + ("|40:3.5*44 3.75*50" if i%4==3 else "") + ("|65:1*50 3*56" if s in("B","F") else "")); S.hat(t,8,.5,74,46)
    if s in("A2","B","F"):
        for k in(1,2): S.add("pad",t,3.95,c.tone(k,55),80)
S.finish("route101","First Steps Out",118,2)

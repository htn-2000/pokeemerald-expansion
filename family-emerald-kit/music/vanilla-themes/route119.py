"""Routes 119, 129-134 and the east of 118: "Push Through" (G minor, 138). Hook: a dotted climb of a fifth that digs in and holds, on horns.
Emotion: pushing through. Shape: the rain (plucked strings) never stops for one bar. The tune fights it in minor, a long cry goes over the top, then in the MIDDLE the same tune
walks into G major, and rather than winning it goes back to work in minor with everyone beside it. The very last chord of the tune is major."""
from vlib import *
A="Gm Eb Cm Gm Gm Bb F7 D"; Z="Gm Eb Cm Gm Gm Bb F7 G"
S=Song([("in","Gm Gm"),("A",A),("A2",A),("B","Eb F Bb Gm Eb F D D"),("T","G Em C G G Bm C D"),("A3",Z),("out","Eb D")],
 dict(horn=(60,66,-12,1),tpt=(56,66,12,1),vln=(41,94,16,1),pizz=(45,104,-24,1),cello=(42,84,-6,1),pad=(48,48,0,1),bass=(33,96,0,1),timp=(47,116,0,1),kit=(0,108,0,2),hats=(127,46,10,1)))
h="G4 1.5|D5 .5|D5 2|Eb5 1.5|D5 .5|Bb4 2|C5 1.5|D5 .5|Eb5 1|G5 1|D5 3|R 1|G4 1.5|D5 .5|G5 2|F5 1.5|Eb5 .5|D5 2|C5 1|Eb5 1|A4 1|C5 1|"
S.put("horn","A",112,h+"D5 3|R 1"); S.put("horn","A2",104,h+"D5 3|R 1"); S.put("vln","A2",116,h+"D5 3|R 1",1); 
S.put("vln","B",122,"G5 3|Eb5 1|F5 3|C5 1|D5 3|F5 1|Bb5 2|D5 2|G5 3|Bb5 1|A5 2|C6 2|D6 3|C6 1|A5 2|F#5 2"); S.put("tpt","B",100,"R 2|G4 .5|Bb4 .5|Eb5 1|R 2|A4 .5|C5 .5|F5 1|R 2|F4 .5|Bb4 .5|D5 1|R 2|G4 .5|Bb4 .5|D5 1|R 2|G4 .5|Bb4 .5|Eb5 1|R 2|A4 .5|C5 .5|F5 1|D5 4|D5 2|A4 2")
g="G4 1.5|D5 .5|D5 2|E5 1.5|D5 .5|B4 2|C5 1.5|D5 .5|E5 1|G5 1|D5 3|R 1|G4 1.5|D5 .5|G5 2|F#5 1.5|E5 .5|D5 2|C5 1|E5 1|G5 1|C6 1|A5 3|R 1"
S.put("tpt","T",116,g); S.put("vln","T",112,g,0); S.put("horn","T",92,"B3 4|G4 4|E4 4|D4 4|B3 4|F#4 4|E4 4|F#4 4")
S.put("vln","A3",122,h+"B5 3|R 1".replace("B5","G5"),0); S.tr["vln"]=[(a,b,p+12 if a>=S.at["A3"] and p<74 else p,v) for a,b,p,v in S.tr["vln"]]
S.put("tpt","A3",110,h+"B4 3|R 1"); S.put("horn","A3",100,"Bb3 2|D4 2|G4 2|Eb4 2|Eb4 2|C4 2|D4 4|Bb3 2|D4 2|F4 2|D4 2|C4 2|A3 2|B3 4")
for t,s,i,c in S.each():
    b=c.bass(31); full=s in("T","A3"); 
    S.arp("pizz",t,c,55,(0,2,1,2,3,2,1,2),.5,88 if s!="B" else 80,14,.4)
    if s in("in","out"): S.add("bass",t,3.7,b,92); S.drum("kit",t,"36:0*84 2.5*60"); S.hat(t,16,.25,44,28,4); continue
    S.line("bass",t,((0,1.3,b),(1.5,.4,b),(2,1.3,b),(3.5,.4,b+7 if (b+7)%12 in c.pcs else b)),100)
    if s!="T": S.add("cello",t,3.9,c.tone(1,43),88)
    else: S.add("pad",t,3.95,c.tone(1,55),80)
    S.drum("kit",t,"36:0*100 1.5*76 2*84|38:1*78 3*88"+(" 2.5*56 3.5*66" if i%4==3 else "")+("|57:0*76" if i==0 and full else "")); S.hat(t,16,.25,52,32,4)
    if full and i%2==0: S.add("timp",t,.8,c.bass(38),108)
S.finish("route119","Push Through",138,2)

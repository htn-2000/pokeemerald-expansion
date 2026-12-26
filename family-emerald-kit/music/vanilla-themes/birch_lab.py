"""Prof. Birch's lab: "Field Notes" (G major, 100). Hook: a figure that asks (up) and asks again (higher), on marimba and flute.
Emotion: warm curiosity; this is where you are trusted with your first partner. One bar of Goin' Home (Dvorak, 1893) turns up in the middle, because Birch knew you when you were small."""
from vlib import *
S=Song([("in","G C/G"),("A","G Em C D G Em Am D"),("B","C D Bm Em C G/B Am D"),("A2","G Em C D C D G G")],
 dict(fl=(73,54,14,1),ob=(68,62,-14,1),mar=(12,100,-20,1),ep=(5,72,20,2),bass=(35,116,0,1),cello=(42,66,-8,1),kit=(0,58,0,1)))
S.put("fl","A",108,"D5 .5|G5 .5|B5 1|A5 .5|G5 .5|R 1|E5 .5|G5 .5|D6 1|B5 1|R 1|C6 .75|B5 .25|A5 .5|G5 .5|E5 1|G5 1|A5 2.5|R 1.5|D5 .5|G5 .5|B5 1|A5 .5|G5 .5|R 1|E5 .5|G5 .5|D6 1|E6 1|R 1|C6 .5|B5 .5|A5 1|C6 .5|B5 .5|G5 1|A5 3|R 1")
S.put("ob","B",106,"E5 1.5|G5 .5|E5 1|C5 1|F#5 1.5|A5 .5|F#5 1|D5 1|B4 .75|D5 .25|D5 1|B4 .75|A4 .25|F#4 1|G4 3|R 1|E5 1.5|G5 .5|C6 1|G5 1|B5 1.5|A5 .5|G5 1|D5 1|C5 1|E5 1|A5 1|G5 1|F#5 3|R 1")
# Goin' Home, its first phrase, is in the oboe at the end of A2
S.put("fl","A2",112,"D5 .5|G5 .5|B5 1|A5 .5|G5 .5|R 1|E5 .5|G5 .5|D6 1|B5 1|R 1|C6 .75|B5 .25|A5 .5|G5 .5|E5 1|G5 1|A5 2.5|R 1.5|G5 .5|C6 .5|E6 1|D6 .5|C6 .5|R 1|A5 .5|D6 .5|F#6 1|D6 1|R 1|R 8")
S.put("ob","A2",104,"R 16|R 8|B4 .75|D5 .25|D5 1|B4 .75|A4 .25|G4 1|A4 .75|B4 .25|D5 .75|A4 .25|G4 2")
for t,s,i,c in S.each():
    v={"in":78,"A":76,"B":80,"A2":84}[s]; b=c.bass(38)
    S.arp("mar",t,c,55,(0,2,1,3,None,2,1,2) if i%2==0 else (0,2,1,3,None,4,3,None),.5,v)
    if s!="in" or i: S.add("bass",t,1.4,b,v+14); S.add("bass",t+2,1.2,b+7 if (b+7)%12 in c.pcs and b<43 else b,v+4)
    if s!="in": [S.add("ep",t+o,d,c.tone(k,55),v-8) for o,d in((1.5,.8),(3,.8)) for k in(1,2)]
    if s in("B","A2"): S.add("cello",t,3.9,c.tone(1,48),v-6)
    if s!="in": S.drum("kit",t,"36:0*70|54:1*56 3*56" if s!="B" else "36:0*70 2.5*56|40:1*50 3*50")
S.finish("birch_lab","Field Notes",100,2)

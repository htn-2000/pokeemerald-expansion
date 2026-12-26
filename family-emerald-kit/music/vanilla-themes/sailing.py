"""S.S. Tidal and the boats: "Deck Chairs" (B flat major, 150). Hook: a calypso tune with the accents in the wrong places on purpose.
Emotion: someone else is steering for once. Shape: the marimba player starts, accordion and trumpet join, a lazy shady middle, the captain sounds the horn, all together."""
from vlib import *
A="Bb Eb F7 Bb Bb Eb F7 Bb"
S=Song([("in","Bb F7"),("A",A),("A2",A),("B","Eb Eb Bb Bb C7 C7 F7 F7"),("C",A)],
 dict(mar=(12,116,-8,2),acd=(21,64,18,1),tpt=(56,50,10,1),hn=(58,66,-14,1),gt=(24,92,-20,2),bass=(33,116,0,1),kit=(0,110,0,1),hats=(127,40,10,1)))
a="F5 1|Bb5 .5|D6 1|Bb5 .5|F5 1|G5 1|Bb5 .5|Eb6 1|Bb5 .5|G5 1|A5 .5|C6 1|A5 .5|F5 1|Eb5 1|D5 1.5|F5 .5|Bb5 1|R 1|F5 1|Bb5 .5|D6 1|Bb5 .5|F5 1|G5 1|Bb5 .5|Eb6 1|D6 .5|C6 1|A5 .5|C6 1|Eb6 .5|C6 1|A5 1|Bb5 2|R 2"
S.put("mar","A",108,a); S.put("tpt","A2",108,a,-0); S.put("acd","A2",92,"R 3|D5 1|R 3|Eb5 1|R 2|C5 .5|Eb5 .5|A5 1|R 2|D5 .5|F5 .5|Bb5 1|R 3|D5 1|R 3|G5 1|R 2|Eb5 .5|C5 .5|A4 1|D5 .5|F5 .5|D5 1|R 2")
S.put("acd","B",108,"G5 2.5|F5 .5|Eb5 1|G5 1.5|Bb5 .5|G5 2|F5 2.5|Eb5 .5|D5 1|F5 3|R 1|E5 2.5|G5 .5|Bb5 1|A5 1.5|G5 .5|E5 2|F5 2|A5 1|C6 1|Eb6 3|R 1"); S.put("hn","B",104,"R 28|F3 3.5|R .5")
S.put("tpt","C",112,a); S.put("mar","C",96,a); S.put("acd","C",96,"D5 4|Eb5 4|Eb5 4|D5 4|F5 4|G5 4|A5 2|Eb5 2|D5 2|R 2")
for t,s,i,c in S.each():
    v={"in":88,"A":80,"A2":84,"B":78,"C":92}[s]; b=c.bass(34); f=c.tone(2,b)
    S.add("bass",t,1.3,b,v+16); S.add("bass",t+1.5,1.3,f,v+8); S.add("bass",t+3,.8,b,v+10)
    [S.add("gt",t+o,.3,c.tone(k,58),v-6) for o in(1,1.5,3,3.5) for k in(1,2)]
    S.drum("kit",t,"36:0*92 2*88|64:1.5*62 3*70 3.5*60|40:1*48"); S.hat(t,8,.5,52,76)
    if i==7: S.drum("kit",t,"43:3*80|45:3.5*84")
S.finish("sailing","Deck Chairs",150,2)

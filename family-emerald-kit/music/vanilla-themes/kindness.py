"""Pretty Petal flower shop and Mr. Briney's cottage: "For You" (F major waltz, 84). Hook: three notes up, one held, like someone holding something out to you.
Emotion: a small kindness from someone who owes you nothing. Very few notes; music box, clarinet, harp."""
from vlib import *
S=Song([("A","F C/E Dm Bb F Gm C C"),("B","Bb C Am Dm Gm C F F7"),("A2","Bb F/A Gm F Bb C F F")],dict(box=(10,127,10,1),cl=(71,54,-12,1),hp=(46,96,-18,1),cello=(42,68,0,1),bass=(35,104,0,1)),3)
S.put("box","A",104,"C5 .5|F5 .5|A5 2|G5 2|R 1|A5 .5|G5 .5|F5 2|D5 2|R 1|C5 .5|F5 .5|A5 2|Bb5 1|A5 1|G5 1|G5 3|R 3")
S.put("cl","B",106,"D5 .5|F5 .5|Bb5 2|G5 2|E5 1|C5 .5|E5 .5|A5 2|F5 2|D5 1|Bb4 .5|D5 .5|G5 2|E5 1|G5 1|Bb5 1|A5 3|A5 2|R 1")
S.put("cl","A2",104,"D5 .5|F5 .5|Bb5 2|A5 2|R 1|Bb4 .5|D5 .5|G5 2|F5 2|C5 1|D5 .5|F5 .5|G5 2|E5 1|D5 1|E5 1|F5 3|R 3"); S.put("box","A2",88,"R 3|C6 1|A5 1|F5 1|R 3|A5 1|C6 1|A5 1|R 3|R 3|A5 .5|C6 .5|F6 2|R 3")
for t,s,i,c in S.each():
    v={"A":78,"B":82,"A2":78}[s]; S.arp("hp",t,c,53,(0,None,1,None,2,None) if s=="A" else (0,1,2,3,2,1),.5,v,8,1.2); S.add("bass",t,2.7,c.bass(38),v+6)
    if s!="A": S.add("cello",t,2.95,c.tone(1,48),v-4)
S.finish("kindness","For You",84)

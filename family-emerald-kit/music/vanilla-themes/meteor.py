"""Meteor Falls: "Where It Landed" (D Lydian, 80). Hook: a bell falls a wide leap and the cave says it back, softer and lower. Emotion: wonder.
Shape: call and echo. The echo comes from farther away each time (bell, harp, flute); in the middle the roof opens and the strings hold a tune of their own; then the first bell, alone."""
from vlib import *
A="D E D Bm Gmaj7 A D E"
S=Song([("in","D E"),("A",A),("A2",A),("O","Bb F Gm D Bb C D D"),("A3",A),("out","D E")],
 dict(bell=(9,124,8,1),harp=(46,100,-24,1),flute=(73,60,26,1),vln=(41,78,12,1),choir=(52,64,0,1),pad=(48,50,0,1),cello=(42,74,-10,1),bass=(35,127,0,1),low=(12,84,-18,1)))
call="A5 .5|F#5 .5|D5 1|R 2|B5 .5|G#5 .5|E5 1|R 2|A5 .5|F#5 .5|D6 1|R 2|D6 .5|B5 .5|F#5 1|R 2|B5 .5|F#5 .5|G5 1|R 2|C#6 .5|A5 .5|E5 1|R 2|F#5 .5|A5 .5|D6 1|R 2|E6 .5|B5 .5|G#5 1|R 2"
echo="R 2|"+call.rsplit("|",1)[0]
S.put("bell","A",118,call); S.put("harp","A",72,echo,-1); S.put("bell","A2",112,call); S.put("harp","A2",72,echo,-1); S.put("bell","A3",118,call); S.put("flute","A3",84,echo,0)
S.put("flute","A2",96,"D5 3|F#5 1|E5 3|B4 1|A4 4|B4 2|D5 2|F#5 3|G5 1|E5 3|C#5 1|D5 4|B4 3|R 1")
S.put("vln","O",112,"D5 2|F5 1.5|Bb5 .5|A5 3|C5 1|Bb4 1|D5 1|G5 2|F#5 3|A5 1|Bb5 2|F5 1|D5 1|E5 1|G5 1|C6 2|A5 4|F#5 3|R 1")
S.put("bell","out",96,"A5 .5|F#5 .5|D5 1|R 2|B5 .5|G#5 .5|E5 1|R 2")
for t,s,i,c in S.each():
    v={"in":66,"A":68,"A2":76,"O":88,"A3":70,"out":62}[s]
    S.add("pad",t,3.95,c.tone(1,55),v); S.add("bass",t,3.8,38 if s!="O" else c.bass(36),v+14)
    if s in("A2","O","in"): S.add("choir",t,3.95,c.tone(2,60),v-4)
    if s=="O": S.arp("harp",t,c,50,(0,1,2,3,4,3,2,1),.5,82); S.add("cello",t,3.9,c.bass(43),88)
    else: S.arp("low",t,c,50,(0,None,None,2,None,None,1,None),.5,v,8,.45)
S.finish("meteor","Where It Landed",80,2)

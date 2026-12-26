"""Dewford Town: "Nothing to Rush" (G major, 92). Hook: three notes up, then a long nothing while the sea answers.
Emotion: contentment. Brian's lesson here is about what is enough. Shape: the rests are the song. Whistle, then a clarinet talking back in the gaps, one stretch of plain guitar, both together."""
from vlib import *
A="G C G D G C D G"
S=Song([("in","G C"),("A",A),("A2",A),("B","Em C G D Em C Am D"),("A3",A),("out","C D")],
 dict(whis=(78,44,10,1),clar=(71,66,-14,1),gtr=(24,112,-20,2),lead=(24,120,16,1),bass=(35,116,0,1),mar=(12,72,24,1),pad=(48,44,0,1),kit=(0,84,0,1),acc=(21,44,20,1)))
h="B4 .5|D5 .5|G5 1.5|R 1.5|E5 .5|D5 .5|C5 1.5|R 1.5|B4 .5|D5 .5|G5 1|A5 .5|G5 .5|D5 1|A4 2.5|R 1.5|B4 .5|D5 .5|G5 1.5|R 1.5|E5 .5|G5 .5|C6 1.5|R 1.5|B5 .5|A5 .5|F#5 1|D5 1|A4 1|B4 .5|A4 .5|G4 2|R 1"
S.put("whis","A",104,h); S.put("whis","A2",104,h); S.put("whis","A3",108,h)
ans="R 2.5|D5 .5|B4 1|R 2.5|G4 .5|E4 1|R 4|R 2.5|F#4 .5|A4 .5|D5 .5|R 2.5|D5 .5|B4 1|R 2.5|E5 .5|G5 1|R 4|R 3|D5 .5|B4 .5"
S.put("clar","A2",96,ans); S.put("clar","A3",96,ans)
S.put("lead","B",116,"G4 1|B4 1|E5 2|E5 1|D5 1|C5 2|D5 1|B4 1|G4 2|A4 3|R 1|G4 1|B4 1|E5 2|G5 1|E5 1|C5 2|E5 1|C5 1|A4 2|F#4 2|A4 2")
S.put("acc","A3",80,"D5 4|E5 4|D5 4|F#5 4|D5 4|E5 4|F#5 4|D5 4")
S.put("clar","out",84,"R 2|E5 .5|D5 .5|C5 1|A4 2|R 2")
for t,s,i,c in S.each():
    b=c.bass(38)
    if s=="B": S.arp("gtr",t,c,50,(0,None,1,2,None,1,2,1),.5,76); S.add("bass",t,3.5,b,84); S.add("pad",t,3.95,c.tone(1,55),70); continue
    for o,v in((.5,70),(1.5,82),(2.5,70),(3.5,82)): [S.add("gtr",t+o,.35,c.tone(k,55),v) for k in(0,1)]
    S.line("bass",t,((0,1.3,b),(1.5,.4,b),(2.5,1.2,b+7 if (b+7)%12 in c.pcs else b)),94)
    S.drum("kit",t,"64:0*58 1.5*74 2*50 3*70 3.5*56"+("|36:0*70 2.5*56" if s!="in" else ""))
    if s in("A2","A3"): S.arp("mar",t,c,62,(None,None,None,0,None,2,None,1),.5,72)
S.finish("dewford","Nothing to Rush",92,2)

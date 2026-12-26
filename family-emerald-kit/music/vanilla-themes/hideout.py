"""Secret bases and the Safari entrance: "Blanket Fort" (G major, 92). Hook: a whistled five-note tune over a picked guitar.
Emotion: a place that is only yours. Nothing big happens on purpose: the peak is just a second friend whistling along."""
from vlib import *
A="G Em C D G Em C D"; B="C G/B Am G C G/B Am D"
S=Song([("in","G C/G"),("A",A),("B",B),("A2","G Em C D C D G G")],dict(gt=(25,108,-12,1),gt2=(24,84,20,2),wh=(78,40,10,1),pan=(75,96,-18,1),bass=(35,118,0,1),kit=(0,60,0,1),hats=(127,26,12,1)))
S.put("wh","A",100,"B4 .5|D5 .5|G5 1.5|F#5 .5|D5 1|E5 2|R 2|E5 .5|G5 .5|C6 1.5|B5 .5|G5 1|A5 2|R 2|B4 .5|D5 .5|G5 1.5|F#5 .5|D5 1|E5 1|B5 1|G5 2|E5 .5|G5 .5|E5 1|D5 .5|C5 .5|E5 1|D5 3|R 1",0)
S.put("pan","B",108,"E5 1|G5 1|C6 1.5|B5 .5|B5 1|G5 1|D5 2|C5 1|E5 1|A5 1.5|G5 .5|G5 1|B5 1|D5 2|E5 1|G5 1|C6 1.5|D6 .5|B5 1|D6 1|G5 2|A5 1|G5 1|E5 1|C5 1|D5 3|R 1")
a2="B4 .5|D5 .5|G5 1.5|F#5 .5|D5 1|E5 2|R 2|E5 .5|G5 .5|C6 1.5|B5 .5|G5 1|A5 2|R 2|E5 .5|G5 .5|C6 1|B5 .5|G5 .5|E5 1|D5 .5|F#5 .5|A5 1|G5 .5|F#5 .5|D5 1|G5 3|R 1|R 4"
S.put("wh","A2",102,a2); S.harm("wh","pan","A2",100)
for t,s,i,c in S.each():
    v={"in":88,"A":84,"B":84,"A2":90}[s]; b=c.bass(40)
    S.arp("gt",t,c,55,(0,2,1,3,2,1,3,2) if i%2==0 else (0,2,3,1,2,3,None,2),.5,v,8,.9)
    if s!="in": S.add("bass",t,1.8,b,v+8); S.add("bass",t+2.5,1.2,b,v-4)
    if s in("B","A2"): [S.add("gt2",t+o,.6,c.tone(k,57),v-14) for o in(1,3) for k in(1,2)]
    if s!="in": S.drum("kit",t,"36:0*60 2.5*48|54:1*44 3*44"); S.hat(t,8,.5,40,28)
S.finish("hideout","Blanket Fort",92,2)

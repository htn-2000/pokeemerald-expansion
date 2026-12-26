"""Route 111 desert: "Heat and Distance" (A Hijaz, 88). Hook: the narrow step and the wide step of the scale, plucked. Emotion: heat, and being small.
Shape: tune near, tune far (a pan flute finishes its sentences from the horizon), a mirage in F major that is gone after four bars, tune near again with the drum walking."""
from vlib import *
A="A A Bb A A Gm Bb A"
S=Song([("in","A A"),("A",A),("A2",A),("M","Fmaj7 Fmaj7 Gm Bb"),("A3",A),("out","Bb A")],
 dict(oud=(24,124,-8,1),far=(75,80,28,1),cello=(42,70,-16,1),vln=(41,76,12,1),harp=(46,80,22,1),bass=(35,127,0,1),drone=(42,56,0,1),kit=(0,104,0,2)))
h="A3 1.5|Bb3 .5|C#4 2|D4 .5|C#4 .5|Bb3 1|A3 2|Bb3 1|D4 1|F4 1.5|E4 .5|C#4 3|R 1|E4 1.5|F4 .5|E4 2|D4 1|Bb3 1|G3 2|F4 1|D4 1|Bb3 2|A3 3|R 1"
S.put("oud","A",116,h,1); S.put("oud","A2",116,h,1); S.put("oud","A3",118,h,1); S.put("vln","A3",112,h,1); S.put("cello","A3",96,h)
S.put("far","A2",104,"R 4|R 3|E5 .5|F5 .5|R 4|R 1|G5 1|E5 .5|C#5 1.5|R 4|R 2|Bb5 1|G5 1|R 4|R 1|C#5 .5|D5 .5|E5 2")
S.put("oud","in",100,"R 2|E4 .5|F4 .5|E4 1|C#4 1|Bb3 1|A3 2",1); S.put("oud","out",100,"F4 .5|E4 .5|D4 1|Bb3 2|C#4 1|A3 3",1)
S.put("vln","M",96,"A5 3|G5 1|E5 4|D5 2|Bb5 2|A5 2|F5 2")
for t,s,i,c in S.each():
    if s=="M": S.arp("harp",t,c,57,(0,1,2,3,4,3,2,1),.5,82); S.add("bass",t,3.9,c.bass(36),80); continue
    S.add("drone",t,3.95,45 if c.name=="A" else c.bass(43),70); S.add("bass",t,2.6,c.bass(33),90)
    S.drum("kit",t,"36:0*92 2.5*70|64:1*78 1.5*52 3*84 3.5*56"+(" 1.75*44 3.75*50" if s=="A3" else "")+("|54:1*46 3*50" if s=="A3" else ""),.72 if s in("in","out") else 1)
S.finish("desert","Heat and Distance",88,2)

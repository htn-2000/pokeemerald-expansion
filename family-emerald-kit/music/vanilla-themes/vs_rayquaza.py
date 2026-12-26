"""Rayquaza battle: "The Sky Is Testing You" (C sharp minor, 152). Hook: an octave thrown upward and a slow fall, choir and horns. Emotion: awe with your teeth clenched.
Shape: it opens at full height, no introduction. Then altitude: each section sits higher and has less ground under it, until only wind and one voice are left; then the dive, back to the opening at the bottom of the orchestra. Ends circling."""
from vlib import *
A="C#m A E B C#m A F#m G#"
S=Song([("in","C#m A"),("A",A),("A2",A),("H","A B C#m E F#m A B G#"),("W","C#5 A E B"),("D","C#m D C#m D"),("F",A),("out","A G#")],
 dict(choir=(52,120,0,1),horn=(60,62,-12,1),vln=(41,92,14,1),tpt=(56,70,10,1),bone=(57,84,-16,1),bass=(33,102,0,1),timp=(47,116,0,1),flute=(73,60,24,1),kit=(0,120,0,2),hats=(127,56,8,1)))
h="C#4 1|C#5 3|B4 1.5|A4 .5|E4 2|E4 1|E5 3|D#5 1.5|C#5 .5|B4 2|C#4 1|C#5 3|E5 1.5|C#5 .5|A4 2|A4 1|C#5 1|F#5 2|D#5 2|C5 2"
S.put("horn","A",116,h); S.put("choir","A",116,h); S.put("horn","A2",112,h); S.put("vln","A2",120,h,1); S.put("tpt","A2",96,"R 2|G#4 .5|C#5 .5|E5 1|R 2|A4 .5|C#5 .5|E5 1|R 2|G#4 .5|B4 .5|E5 1|R 2|F#4 .5|B4 .5|D#5 1|R 2|G#4 .5|C#5 .5|E5 1|R 2|A4 .5|C#5 .5|E5 1|R 2|A4 .5|C#5 .5|F#5 1|D#5 1|C5 1|G#4 2")
S.put("vln","H",124,"C#5 2|E5 2|F#5 3|D#5 1|G#5 3|E5 1|B5 4|A5 2|C#6 2|E6 3|C#6 1|D#6 2|B5 2|C6 4"); S.put("choir","H",112,"C#5 4|D#5 4|E5 4|G#4 4|A4 4|C#5 4|D#5 4|D#5 4")
S.put("flute","W",108,"G#5 3|E5 .5|G#5 .5|C#6 4|B5 3|G#5 1|F#5 4"); S.put("choir","W",84,"C#5 4|E5 4|E5 4|D#5 4")
S.put("vln","D",122,"C#6 .5|G#5 .5|E5 .5|C#5 .5|G#5 .5|E5 .5|C#5 .5|G#4 .5|D6 .5|A5 .5|F#5 .5|D5 .5|A5 .5|F#5 .5|D5 .5|A4 .5|C#6 .5|G#5 .5|E5 .5|C#5 .5|G#5 .5|E5 .5|C#5 .5|G#4 .5|D5 .5|A4 .5|F#5 .5|D5 .5|A5 .5|F#5 .5|D6 .5|A5 .5")
S.put("bone","F",120,h,-1); S.put("horn","F",112,h); S.put("choir","F",118,h); S.put("vln","F",120,"G#5 4|A5 4|B5 4|B5 4|G#5 4|C#6 4|A5 2|C#6 2|D#6 2|C6 2"); S.put("choir","in",104,"C#5 4|C#5 4"); S.put("horn","out",104,"A4 1|C#5 1|E5 2|D#5 2|C5 2")
for t,s,i,c in S.each():
    b=c.bass(33); last=i%8==7
    if s=="W": S.hat(t,16,.25,30+8*i,18+6*i,4); S.drum("kit",t,"57:0*56") if i==0 else None; i==3 and S.drum("kit",t,"45:2*80 2.5*92 3*104 3.5*116"); continue
    S.line("bass",t,((0,.4,b),(.5,.2,b),(.75,.2,b),(1,.4,b),(1.5,.4,b+12 if b<41 else b),(2,.4,b),(2.5,.2,b),(2.75,.2,b),(3,.4,b),(3.5,.4,b+7 if (b+7)%12 in c.pcs else b)),108)
    if s!="H": S.add("timp",t,.8,c.bass(38),108); s in("D","F","in") and S.add("timp",t+2.5,.5,c.bass(38),92)
    S.drum("kit",t,"36:0*108 1.5*84 2.5*96|38:1*100 3*106"+(" 3.5*90" if last else "")+("|57:0*88" if i==0 or (s=="F" and i==4) else "")); S.hat(t,8,.5,66,44)
    if s in("A","in"): S.add("bone",t,3.8,c.bass(45),96)
S.finish("vs_rayquaza","The Sky Is Testing You",152,2)

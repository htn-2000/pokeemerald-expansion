"""Wild Pokemon battles: "Something in the Grass" (E minor, 172). Hook in the first three seconds: a skipping rhythm (long, long, short) that bounces off the top of the chord.
Shape: pounce first, stalk second. The middle is all holes and low strings; the peak is a sudden open stretch in G major; the last pounce is a half step higher."""
from vlib import *
A="Em Em C D Em Em Am B"
S=Song([("in","Em F"),("A",A),("A2",A),("B","Em F Em F Am Bb Am B"),("C","G D Em C G D B B"),("U","Fm Fm Db Eb Fm Fm Bbm C"),("out","Bb B")],
 dict(lead=(56,84,10,1),vln=(41,84,18,1),chip=(80,48,-20,1),low=(57,84,-14,1),gtr=(30,66,24,1),bass=(33,100,0,1),pad=(48,50,-8,2),timp=(47,104,0,1),kit=(0,120,0,2),hats=(127,60,8,1)))
h="E5 .75|B4 .75|E5 .5|G5 1|F#5 1|E5 .75|D5 .75|B4 2.5|C5 .75|E5 .75|G5 .5|C6 1|B5 1|A5 .75|F#5 .75|D5 2.5|E5 .75|B4 .75|E5 .5|G5 1|F#5 1|E5 .75|G5 .75|B5 2.5|C6 .75|A5 .75|E5 .5|A5 1|C6 1|B5 .75|A5 .75|F#5 .5|D#5 1|B4 1"
S.put("vln","in",120,"E6 .25|D6 .25|B5 .25|G5 .25|E6 .25|D6 .25|B5 .25|G5 .25|E5 .5|G5 .5|B5 1|F6 .25|E6 .25|C6 .25|A5 .25|F6 .25|E6 .25|C6 .25|A5 .25|F5 .5|A5 .5|C6 1")
S.put("vln","A",116,h); S.put("chip","A",96,h,-1); S.put("lead","A2",120,h,-1); S.put("vln","A2",120,h); S.put("chip","A2",104,h,1)
S.put("low","B",116,"E3 .5|R .5|G3 .5|E3 .5|R 1|B3 .5|A3 .5|F3 .5|R .5|A3 .5|F3 .5|R 2|E3 .5|R .5|G3 .5|E3 .5|R 1|B3 .5|D4 .5|F4 .5|R .5|C4 .5|A3 .5|R 2|A3 .5|R .5|C4 .5|A3 .5|R 1|E4 .5|D4 .5|Bb3 .5|R .5|D4 .5|Bb3 .5|R 2|A3 .5|C4 .5|E4 .5|A3 .5|C4 .5|E4 .5|G4 .5|E4 .5|B3 1|D#4 1|F#4 1|B3 1".replace("F4 .5|R .5|C4","F4 .5|R .5|C4"))
S.put("vln","B",104,"R 4|R 2|F5 .25|E5 .25|C5 .5|R 1|R 4|R 2|A5 .25|F5 .25|C5 .5|R 1|R 4|R 2|Bb5 .25|F5 .25|D5 .5|R 1|A5 .5|E5 .5|C5 .5|A5 .5|E5 .5|C5 .5|A5 .5|E5 .5|D#5 1|F#5 1|A5 1|B5 1")
top="G5 2|B5 1|D6 1|A5 3|F#5 1|G5 2|B5 1|E6 1|C6 3|G5 1|B5 2|G5 1|D6 1|A5 2|F#5 1|D5 1|D#5 2|F#5 2|B5 2|A5 1|F#5 1"
S.put("vln","C",124,top); S.put("lead","C",116,top,-1); S.put("chip","C",96,"R 1|G5 .5|B5 .5|D6 .5|B5 .5|G5 1|R 1|F#5 .5|A5 .5|D6 .5|A5 .5|F#5 1|R 1|G5 .5|B5 .5|E6 .5|B5 .5|G5 1|R 1|G5 .5|C6 .5|E6 .5|C6 .5|G5 1|R 1|G5 .5|B5 .5|D6 .5|B5 .5|G5 1|R 1|F#5 .5|A5 .5|D6 .5|A5 .5|F#5 1|B5 .5|F#5 .5|D#5 .5|F#5 .5|B5 .5|F#5 .5|D#5 .5|F#5 .5|B5 .5|F#5 .5|D#5 .5|F#5 .5|B5 1|R 1")
S.put("vln","U",127,h,shift=1); S.put("lead","U",122,h,-1,shift=1); S.put("chip","U",108,h,1,shift=1)
S.put("low","U",112,"F3 4|C4 4|Db4 4|Bb3 4|F3 4|Ab3 4|Bb3 4|E4 4"); S.put("low","C",112,"B3 4|A3 4|G3 4|E4 4|D4 4|A3 4|F#3 4|B3 4")
S.put("vln","out",116,"D5 .75|F5 .75|Bb5 .5|F5 .75|Bb5 .75|D6 .5|D#5 .75|F#5 .75|B5 .5|F#5 .75|B5 .75|D#6 .5")
for t,s,i,c in S.each():
    b=c.bass(31); g=40+(c.b-4)%12; stalk=s=="B" and i<6; last=i%8==7
    if stalk:
        S.add("bass",t,.4,b,112); S.add("bass",t+1.5,.4,b,100); S.drum("kit",t,"36:0*104 1.5*88" + ("|45:3*88 3.5*96" if i%2 else "|64:2*70 2.5*56 3*76")); S.add("timp",t,.5,c.bass(38),104); S.hat(t,8,.5,44,30); continue
    pat=((0,.45,0),(.5,.2,0),(.75,.45,12),(1.25,.2,0),(1.5,.45,0),(2,.45,0),(2.5,.2,0),(2.75,.45,12),(3.25,.2,0),(3.5,.4,0))
    S.line("bass",t,[(o,d,b+x) for o,d,x in pat],112)
    if s in("A2","C","U","in","out"): S.line("gtr",t,((0,.7,g),(.75,.7,g),(1.5,1.2,g),(2.75,1.1,g)),108)
    if s!="in": [S.add("pad",t,3.95,c.tone(k,55),86) for k in(1,2)[:1 if s in("C","U") else 2]]
    S.drum("kit",t,"36:0*118 .75*92 2*104 2.75*92|38:1*108 3*112" + ("|38:3.25*80 3.5*96 3.75*108" if last else "") + ("|57:0*108" if i in(0,4) and s not in("B",) else "")); S.hat(t,16,.25,88,42,4 if s!="C" else 2)
    S.add("timp",t,.5,c.bass(38),112); last and [S.add("timp",t+o,.4,c.bass(38),108) for o in(3,3.5)]
S.finish("vs_wild","Something in the Grass",172,2)

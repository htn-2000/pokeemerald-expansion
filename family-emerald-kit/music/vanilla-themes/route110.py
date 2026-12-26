"""Routes 110, 111, 112, 114, 117: "Keep Walking" (A minor, 144). Hook: three quick steps up the chord, a long look, then down again.
Emotion: keep going even though it hurts. You reach Route 110 minutes after finding out about Mom, so the signals are mixed: fast but minor.
Shape: marching on; the rain part, where the clarinet nearly hums your tune in minor; then the same hook in A major, which holds for sixteen bars and slips back to minor."""
from vlib import *
A="Am F C G Am F Dm E"; A2="Am F C G F G Am Am"
S=Song([("in","Am F"),("A",A),("A2",A2),("R","Am G7 F C Dm Am F E"),("P","Dm F G E"),("M","A D F#m E A D Bm E"),("M2","A D F#m E D E F G"),("out","Am Am F G")],
 dict(tpt=(56,72,12,1),vln=(41,90,-14,1),clar=(71,62,18,1),horn=(60,58,-20,1),gtr=(25,108,-24,2),pno=(1,76,22,1),bass=(33,96,0,1),pad=(48,48,0,1),kit=(0,104,0,2),hats=(127,46,10,1)))
h="A4 .5|C5 .5|E5 1.5|D5 .5|C5 1|A4 1.5|C5 .5|F5 1|E5 1|G5 1.5|E5 .5|C5 2|D5 1|B4 .5|D5 .5|G4 2|"
e1="A4 .5|C5 .5|E5 1.5|D5 .5|C5 1|A4 1.5|C5 .5|F5 1|A5 1|F5 1.5|E5 .5|D5 1|F5 1|E5 2|G#4 1|B4 1"
e2="A4 .5|C5 .5|F5 1.5|E5 .5|C5 1|B4 .5|D5 .5|G5 1.5|F5 .5|D5 1|C5 1.5|B4 .5|A4 2|A4 3|R 1"
S.put("tpt","A",106,h+e1); S.put("vln","A2",114,h+e2); S.put("tpt","A2",96,h+e2)
S.put("horn","A2",100,"E4 4|C4 4|G4 4|D4 4|F4 2|A4 2|G4 2|D4 2|E4 4|C4 4".replace("E4 4|C4 4|G4 4","E4 4|C4 4|E4 4",1))
S.put("clar","R",104,"A4 1|B4 1|E5 2|F5 1.5|E5 .5|B4 2|A4 1|C5 1|F5 2|G5 1.5|F5 .5|E5 2|A5 1|F5 1|D5 2|E5 1.5|D5 .5|C5 2|A4 1|C5 1|F5 1|A5 1|G#5 3|R 1")
S.put("tpt","P",108,"D5 .5|F5 .5|A5 3|C5 .5|F5 .5|A5 3|D5 .5|G5 .5|B5 3|E5 .5|G#5 .5|B5 3"); S.put("horn","P",104,"F4 2|D4 2|A3 2|C4 2|B3 2|D4 2|E4 4")
H="A4 .5|C#5 .5|E5 1.5|D5 .5|C#5 1|A4 1.5|D5 .5|F#5 1|E5 1|F#5 1.5|E5 .5|C#5 2|E5 1|B4 .5|D5 .5|G#4 2|"
S.put("vln","M",120,H+"A4 .5|C#5 .5|E5 1.5|F#5 .5|A5 1|F#5 1.5|A5 .5|D6 1|C#6 1|B5 1.5|A5 .5|F#5 1|D5 1|E5 2|G#5 1|B5 1"); S.put("tpt","M",104,H+"A4 .5|C#5 .5|E5 1.5|F#5 .5|A5 1|F#5 1.5|A5 .5|F#5 1|A5 1|F#5 1.5|D5 .5|B4 1|D5 1|E5 2|G#4 1|B4 1")
T2="F#5 .5|A5 .5|D6 1.5|C#6 .5|A5 1|G#5 .5|B5 .5|E6 1.5|D6 .5|B5 1|C6 2|A5 1|F5 1|B5 2|G5 1|D5 1"
S.put("vln","M2",124,"A5 .5|C#6 .5|E6 1.5|D6 .5|C#6 1|A5 1.5|D5 .5|F#5 1|E5 1|F#5 1.5|A5 .5|C#6 2|B5 1|G#5 .5|B5 .5|E5 2|"+T2)
S.put("tpt","M2",112,H+"D5 .5|F#5 .5|A5 1.5|F#5 .5|D5 1|E5 .5|G#5 .5|B5 1.5|G#5 .5|E5 1|A5 2|F5 1|C5 1|G5 2|D5 1|B4 1")
for s in("M","M2"): S.put("horn",s,104,"C#4 2|E4 2|F#4 2|D4 2|C#4 2|A3 2|B3 2|E4 2|"+("C#4 2|E4 2|F#4 2|A4 2|F#4 2|D4 2|E4 2|D4 2" if s=="M" else "F#4 2|A4 2|G#4 2|E4 2|F4 2|C4 2|D4 2|B3 2"))
S.put("clar","out",92,"A4 1|B4 1|E5 2|C5 1.5|B4 .5|A4 2|F4 1|A4 1|C5 2|B4 2|D5 2")
for t,s,i,c in S.each():
    b=c.bass(33); big=s in("A2","M","M2"); soft=s in("R","out"); fifth=b+7 if (b+7)%12 in c.pcs else b
    if soft:
        S.arp("pno",t,c,57,(0,1,2,3,2,1,2,1),.5,80); S.add("bass",t,3.7,b,86); S.add("pad",t,3.95,c.tone(1,55),76)
        S.drum("kit",t,"36:0*70 2.5*50|40:3*44"); S.hat(t,8,.5,40,26); continue
    for o,x,n in((0,1,2),(1,.7,2),(1.5,.6,1),(2,.95,2),(2.5,.55,1),(3,.8,2),(3.5,.6,1)): [S.add("gtr",t+o,.45,c.tone(k,52),int(88*x)) for k in range(n)]
    S.line("bass",t,((0,.9,b),(1,.4,b),(1.5,.4,b),(2,.9,fifth),(3,.4,b),(3.5,.4,b+12 if b<42 else b)),100)
    if big: S.arp("pno",t,c,69,(0,None,2,1,None,2,1,None),.5,72); 
    else: S.add("pad",t,3.95,c.tone(1,55),76)
    if s=="P": S.drum("kit",t,"36:0*96 1*80 2*96 3*80|38:"+("3*76 3.5*92" if i<3 else "2*76 2.5*84 3*96 3.5*108")); S.hat(t,8,.5,60,40); continue
    S.drum("kit",t,"36:0*104 1.5*78 2*92|38:1*92 3*96"+(" 3.5*70" if i%4==3 else "")+("|57:0*70" if big and i==0 else "")); S.hat(t,8,.5,62,42)
S.finish("route110","Keep Walking",144,2)

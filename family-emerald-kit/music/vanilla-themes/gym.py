"""Pokemon Gyms: "Before the Leader" (F sharp minor, 126). Hook: three repeated notes and a jump, on muted trumpet. Emotion: nerves.
It plays in all eight gyms, so it says nothing about the leader. The home chord never arrives: every line ends leaning forward, so the leader's own theme is the release.
Shape: a warm-up. Heartbeat bass alone; footsteps; the call; a held breath with clock ticks; the call again with a second trumpet a third above, and it still doesn't land."""
from vlib import *
A="Bm D E C#7 Bm D G#dim C#7"
S=Song([("in","C#sus C#sus"),("A","Bm Bm D D E E C#sus C#7"),("H",A),("S","Bm C#7 D C#7"),("H2",A),("C","D E D E Bm C#sus C#7 C#7")],
 dict(mute=(59,84,12,1),tpt=(56,66,-12,1),horn=(60,56,-18,1),chip=(80,42,22,1),pizz=(45,104,18,1),low=(38,84,0,1),bass=(33,104,0,1),pad=(48,48,0,1),kit=(0,116,0,2),hats=(127,54,8,1)))
h="F#5 .5|F#5 .5|F#5 .5|B5 1|A5 .5|F#5 1|A5 .5|A5 .5|A5 .5|F#5 1|E5 .5|D5 1|G#5 .5|G#5 .5|G#5 .5|B5 1|A5 .5|G#5 1|E#5 3|R 1|".replace("E#5","F5")
h+="F#5 .5|F#5 .5|F#5 .5|B5 1|C#6 .5|D6 1|A5 .5|A5 .5|A5 .5|D6 1|C#6 .5|A5 1|B5 1.5|G#5 .5|D5 1|G#5 1|F5 1.5|G#5 .5|C#6 2"
S.put("mute","H",112,h); S.put("mute","H2",112,h); S.harm("mute","tpt","H2",106)
S.put("horn","C",112,"F#4 3|A4 1|G#4 3|B4 1|A4 3|D5 1|B4 2|E5 2|D5 3|B4 1|C#5 4|C#5 2|B4 2|G#4 4"); S.put("mute","C",104,"R 4|R 2|G#5 .5|G#5 .5|B5 1|R 4|R 2|G#5 .5|B5 .5|E6 1|R 4|R 2|F#5 .5|F#5 .5|G#5 1|F5 .5|F5 .5|F5 .5|G#5 2.5|F5 .5|F5 .5|F5 .5|C#6 2.5")
S.put("pizz","S",108,"F#4 .5|R .5|D4 .5|R 2.5|F4 .5|R .5|C#4 .5|R 2.5|A4 .5|R .5|F#4 .5|R 2.5|G#4 .5|F4 .5|C#4 .5|R 2.5")
for t,s,i,c in S.each():
    b=c.bass(33); last=i%8==7
    if s=="S": S.add("bass",t,.5,b,96); S.drum("kit",t,"64:0*70 1*56 2*70 3*56|36:0*84"+("|38:2*70 2.5*80 3*92 3.5*104" if i==3 else "")); continue
    S.line("bass",t,((0,.4,b),(.5,.2,b),(1.5,.4,b),(2,.4,b),(2.5,.2,b),(3.5,.4,b+12 if b<43 else b)),104)
    if s in("in","A"): S.drum("kit",t,"36:0*100 .5*70 2*92 2.5*66"+("|39:3*60" if s=="A" and i%2 else "")); 
    if s=="A": S.arp("pizz",t,c,57,(0,None,2,None,1,None,2,3),.5,72+3*i,10,.35); S.add("pad",t,3.95,c.tone(1,55),58+3*i); i>3 and S.hat(t,8,.5,50,34)
    if s in("H","H2","C"):
        S.drum("kit",t,"36:0*104 1.5*76 2.5*88|38:1*84 3*94"+(" 3.5*76" if i%4==3 else "")+("|57:0*70" if i==0 and s!="H" else "")); S.hat(t,8,.5,62,42)
        S.arp("chip",t,c,66,(0,1,2,1)*2,.5,70,10,.3); S.add("low",t,3.8,c.bass(38),70) if s!="H" else S.add("pad",t,3.95,c.tone(1,55),76)
S.finish("gym","Before the Leader",126,2)

"""Underwater: "No Way to Speak" (G minor to B flat, 66). Mom's tune (Handel, Passacaglia, 1720) at a third of its speed on harp. Emotion: weightless. No drums, no attack anywhere.
Shape: sinking and rising. The harp waves go down in the first half and up in the second; a light from above (glass bell) only in the rising part."""
from vlib import *
G="Gm Cm F Bb Eb Adim D7 Gm"; M="Bb Eb F Gm Cm F Bb Bb7"
S=Song([("in","Gm Eb"),("A",G),("B",M),("A2","Eb Cm F Bb Eb Adim D7 G"),("out","Eb D")],
 dict(harp=(46,76,-14,1),mel=(46,127,14,1),choir=(52,72,0,1),flute=(73,54,20,1),pad=(48,46,0,2),cello=(42,76,-8,1),bass=(35,127,0,1),glass=(9,100,26,1)))
S.put("mel","A",122,"D5 1.5|Eb5 .5|C5 1.5|D5 .5|Eb5 3|D5 .5|Eb5 .5|C5 1.5|F5 .5|Eb5 1.5|F5 .5|D5 3|C5 .5|D5 .5|Bb4 3|A4 .5|Bb4 .5|C5 3|Bb4 .5|C5 .5|A4 1.5|D5 .5|C5 1.5|D5 .5|Bb4 1|A4 1|G4 2")
S.put("choir","B",104,"D5 3|F5 1|Eb5 2|G4 2|A4 3|C5 1|Bb4 4|C5 3|Eb5 1|F5 2|C5 2|D5 4|D5 4"); S.put("glass","B",92,"R 2|F5 1|Bb5 1|R 2|G5 1|Bb5 1|R 2|A5 1|C6 1|R 2|Bb5 1|D6 1|R 2|G5 1|C6 1|R 2|A5 1|F6 1|R 2|Bb5 1|D6 1|R 4")
S.put("flute","A2",96,"G5 3|Bb5 1|G5 2|Eb5 2|F5 3|A5 1|F5 4|G5 3|F5 .5|Eb5 .5|Eb5 3|D5 .5|C5 .5|D5 2|F#5 2|G5 4"); S.put("choir","A2",88,"Bb4 4|C5 4|A4 4|Bb4 4|Bb4 4|C5 4|C5 4|B4 4")
for t,s,i,c in S.each():
    v={"in":72,"A":74,"B":84,"A2":80,"out":66}[s]
    S.arp("harp",t,c,48,(5,4,3,2,4,3,2,1) if s in("in","A") else (0,1,2,3,1,2,3,4),.5,v,6)
    [S.add("pad",t,3.98,c.tone(k,55),v-6) for k in(1,2)]; S.add("cello",t,3.95,c.bass(38),v); S.add("bass",t,3.8,c.bass(31),v+8)
S.finish("underwater","No Way to Speak",66,2)

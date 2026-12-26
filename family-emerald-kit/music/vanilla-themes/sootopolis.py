"""Sootopolis City: "Three Voices" (E flat major waltz, 84). Petalburg's tune (Saturday Night Waltz, 1928) at its slowest; E flat is the major side of Meggie's E flat minor fight.
Emotion: forgiven. Meggie's gym is here and Ariz stood at the Cave of Origin. Shape: flute, clarinet and cello take turns alone, echoing off the crater wall; the tune's second half,
never heard anywhere but Petalburg, opens on violins; then all three old friends finally play one phrase together."""
from vlib import *
HA="Eb Eb Ab Ab Bb F7 Bb Bb7 Eb Eb Ab Ab Eb Bb7 Eb Eb"; HB="Cm Ab Eb Ab Bb7 F7 Bb Bb7 Cm Ab Eb Cm Bb7 Bb7 Eb Eb"
S=Song([("in","Eb Ab Eb Bb"),("A",HA),("B",HB),("T","Eb Eb Ab Ab Eb Bb7 Eb Eb"),("out","Ab Abm Eb Bb")],
 dict(flute=(73,60,18,1),clar=(71,74,-16,1),cello=(42,92,-4,1),vln=(41,80,10,1),harp=(46,104,-22,2),choir=(52,56,0,1),pad=(48,46,0,1),bass=(35,116,0,1),glock=(9,58,26,1)),3)
p1="C#5 1.5|D5 .5|C#5 .5|B4 .5|A4 2|G#4 1|F#4 5|R .5|F#4 .5|G#4 1|A4 .5|A4 .5|G#4 1|F#4 1.5|G#4 .5|E4 1|E4 5|R 1"
p2="C#5 1.5|D5 .5|C#5 .5|B4 .5|A4 2|G#4 1|F#4 5.5|E4 .5|E4 3|C#5 2|B4 .5|B4 .5|A4 5|R 1"
pb="C#6 2|F#5 1|B5 2|A5 1|A5 6|G#5 2|G#5 .5|F#5 3.5|E5 5|E5 1|C#6 2|F#5 1|B5 2|A5 1|A5 6|G#5 1.5|F#5 .5|G#5 .5|A5 .5|B5 3|A5 5|R 1"
S.put("flute","A",104,p1,1,bars=8,shift=-6); S.put("clar","A",108,p2,0,bar=8,shift=-6)
S.put("vln","B",116,pb,0,shift=-6); S.put("cello","B",96,"G3 3|C4 3|Bb3 3|C4 3|D4 3|C4 3|D4 3|F3 3|G3 3|C4 3|Bb3 3|G3 3|Ab3 3|F3 3|G3 3|Eb3 3")
S.put("cello","T",122,p2,-1,shift=-6); S.put("clar","T",104,p2,0,shift=-6); S.put("flute","T",100,p2,1,shift=-6)
S.put("flute","out",84,"R 1|C6 1|Ab5 1|R 1|B5 1|Ab5 1|G5 3|F5 2|R 1")
for t,s,i,c in S.each():
    v={"in":78,"A":76,"B":88,"T":92,"out":74}[s]; b=c.bass(36)
    S.arp("harp",t,c,48,(0,2,3,4,3,2) if i%2==0 else (1,2,4,5,4,2),.5,v); S.add("bass",t,2.9,b,v+12)
    if s in("B","T","in","out"): S.add("choir",t,2.95,c.tone(1,60),v-4)
    if s!="in": S.add("pad",t,2.95,c.tone(1,55),v-12)
    if s=="A" and i in(3,7,11,15) or s=="in": S.add("glock",t+1,.5,c.tone(4,68),60); S.add("glock",t+2,.5,c.tone(3,68),50)
S.finish("sootopolis","Three Voices",84,4)

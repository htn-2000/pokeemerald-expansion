"""Route 113: "Not Snow" (B minor, 76). Hook: a music box that climbs and drifts back down. Emotion: a hush, like snow that isn't.
Shape: density, not loudness. Flakes fall one at a time, thicken until the air is full in the middle, then thin out to single notes again. The strings underneath hardly move."""
from vlib import *
A="Bm G D A Bm G Em F#"; A2="Bm G D A Bm G Em Bm"
S=Song([("in","Bm Gmaj7"),("A",A),("B","G A F#m Bm G D Em F#"),("A2",A2),("out","Gmaj7 F#")],
 dict(box=(10,127,6,1),flake=(9,116,-26,1),harp=(46,92,24,1),pad=(48,46,0,2),cello=(42,80,-10,1),clar=(71,46,12,1),bass=(35,108,0,1)))
a="F#5 1|B5 1|D6 1|C#6 1|B5 2|G5 2|A5 1|F#5 1|D5 2|E5 3|R 1|F#5 1|B5 1|D6 1|F#6 1|E6 1.5|D6 .5|B5 2|G5 1|B5 1|E5 2|"
S.put("box","A",120,a+"F#5 3|R 1"); S.put("harp","A",96,a+"F#5 3|R 1"); S.put("box","A2",120,a+"F#5 3|R 1"); S.put("clar","A2",88,"B4 4|B4 4|A4 4|C#5 4|D5 4|B4 4|G4 4|F#4 4")
S.put("clar","B",108,"B4 1.5|D5 .5|G5 2|E5 1.5|C#5 .5|A4 2|A4 1|C#5 1|F#5 2|D5 3|R 1|B4 1.5|D5 .5|G5 2|F#5 1.5|E5 .5|D5 2|G5 1|E5 1|B4 2|C#5 2|A#4 2")
for t,s,i,c in S.each():
    v={"in":66,"A":72,"B":82,"A2":74,"out":64}[s]
    [S.add("pad",t,3.95,c.tone(k,50),v) for k in(1,2)]; S.add("cello",t,3.9,c.bass(38),v+6)
    if s in("B","A2"): S.add("bass",t,3.7,c.bass(31),v)
    dens={"in":1,"A":1+(i>3),"B":4,"A2":3 if i<3 else 2 if i<6 else 1,"out":1}[s]
    pat={1:(None,None,None,None,None,4,None,None),2:(None,None,None,4,None,None,3,None),3:(None,4,None,3,None,5,None,2),4:(5,4,3,4,2,3,4,3)}[dens]
    S.arp("flake",t,c,66,pat,.5,64,0,.45)
    if dens>=3: S.arp("harp",t+.25,c,59,(None,2,None,1,None,3,None,2),.5,66,0,.45)
S.finish("route113","Not Snow",76,2)

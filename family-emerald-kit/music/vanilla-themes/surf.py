"""Surfing: "The Water Remembers" (B flat major, a wide waltz at 132). Hook: a swell, one step then a leap of a sixth, answered by a sigh.
Emotion: freedom that misses someone. Beating Max is what lets you surf, so Petalburg's tune (Saturday Night Waltz, 1928, see sources.md) comes back:
first as a small memory in a far key, then opened up to the whole orchestra with the hook rolling under it.
Shape: two swells, a memory in G on one fiddle, home by a sudden third into the widest water, then the hook once more and the tide goes out."""
from vlib import *
A="Bb Bb/D Eb Eb Bb Gm Cm F Bb D7 Gm Eb Bb/F F Bb Bb"; P="Bb Bb Eb Eb F C7 F F7 Bb Bb Eb Eb Bb F7 Bb Bb"
S=Song([("in","Bb Eb/Bb Bb F"),("A",A),("A2",A),("M","G G C C D A7 D D7 G G C C G D7 G G"),("C",P),("E",A),("out","Eb Ebm Bb F")],
 dict(vln=(41,94,12,1),fid=(40,84,18,1),clar=(71,68,-16,1),horn=(60,62,-12,1),flute=(73,46,26,1),harp=(46,96,-20,1),pad=(48,50,0,2),cello=(42,74,-6,1),bass=(35,124,0,1),kit=(0,80,0,1)),3)
a="F4 1|D5 2|C5 1|Bb4 2|G4 1|Eb5 2|D5 1|C5 2|F5 2|D5 1|Bb4 2|D5 1|C5 1|Eb5 1|G5 1|F5 3|D5 1|F5 2|A5 2|F#5 1|G5 1|Bb5 2|G5 2|Eb5 1|"
e1="D5 1|F5 1|D5 1|C5 2|A4 1|Bb4 3|Bb4 2|R 1"; e2="D5 1|F5 1|Bb5 1|C6 2|A5 1|Bb5 3|Bb5 2|R 1"
S.put("clar","A",108,a+e1); S.put("vln","A2",112,a+e2); S.put("horn","A2",96,"Bb3 3|D4 3|Eb4 3|G4 3|F4 3|D4 3|Eb4 3|C4 3|D4 3|F#4 3|D4 3|Bb3 3|D4 3|Eb4 3|D4 3|F4 3")
# Petalburg's tune, written in A in the town; graces left out
pet="C#5 1.5|D5 .5|C#5 .5|B4 .5|A4 2|G#4 1|F#4 5|R .5|F#4 .5|G#4 1|A4 .5|A4 .5|G#4 1|F#4 1.5|G#4 .5|E4 1|E4 5|R 1|C#5 1.5|D5 .5|C#5 .5|B4 .5|A4 2|G#4 1|F#4 5.5|E4 .5|E4 3|C#5 2|B4 .5|B4 .5|A4 5|R 1"
S.put("fid","M",112,pet,0,shift=-2)
S.put("vln","C",122,pet,1,shift=1); S.put("fid","C",100,pet,0,shift=1); S.put("flute","C",92,pet,1,shift=1)
S.put("horn","C",114,"F3 1|D4 2|C4 1|Bb3 2|G3 1|Eb4 2|D4 1|C4 2|A3 1|F4 2|E4 1|C4 2|A3 1|C4 1|F4 1|Eb4 3|F3 1|D4 2|F4 2|D4 1|G3 1|Eb4 2|G4 2|Eb4 1|D4 1|F4 2|Eb4 1|C4 2|D4 3|D4 2|R 1")
S.put("vln","E",120,a+e2); S.put("clar","E",100,"R 3|"*8+"F4 1|D5 2|C5 2|A4 1|Bb4 1|D5 2|Bb4 2|G4 1|F4 1|D5 2|Eb5 2|C5 1|D5 3|F5 2|R 1")
S.put("horn","E",100,"Bb3 3|D4 3|Eb4 3|G4 3|F4 3|D4 3|Eb4 3|C4 3|D4 3|F#4 3|D4 3|Bb3 3|D4 3|Eb4 3|D4 3|F4 3")
S.put("clar","out",88,"G4 1|Eb5 2|Gb4 1|Eb5 2|D5 3|C5 2|R 1")
for t,s,i,c in S.each():
    v={"in":78,"A":78,"A2":86,"M":70,"C":96,"E":88,"out":72}[s]; b=c.bass(34)
    S.arp("harp",t,c,50,(0,2,3,4,3,2) if i%2==0 else (1,2,4,5,4,2),.5,v)
    if s!="M": S.add("bass",t,2.9 if s!="C" else 1.9,b,v+14)
    elif i%2==0: S.add("bass",t,5.5,b,74)
    if s=="C": S.add("bass",t+2,.9,b+7 if (b+7)%12 in c.pcs else b,96)
    if s in("A2","C","E"): S.add("cello",t,2.95,c.tone(1,46),v-6)
    if s in("A","in","out"): S.add("pad",t,2.95,c.tone(0,55),v-6)
    if s in("A2","E"): S.add("pad",t,2.95,c.tone(1,57),v-8)
    if s in("C","E"): S.drum("kit",t,"36:0*92"+("|40:1*40 2*52" if s=="C" else "|40:2*44"))
    elif s=="A2": S.drum("kit",t,"36:0*70")
    if s=="M" and i==15: S.drum("kit",t,"61:0*74")
S.finish("surf","The Water Remembers",132,4)

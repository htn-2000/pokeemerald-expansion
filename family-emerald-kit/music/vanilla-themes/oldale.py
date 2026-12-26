"""Oldale Town and Lavaridge Town: "The Porch Light" (F major waltz, 104). Hook: an open sixth climbing to the top of the chord and coming home.
Shape: neighbours sit down one at a time, piano, clarinet, fiddle; the warmest chord (B flat minor) is saved for the middle; then they say good night one by one."""
from vlib import *
A="F F Bb F Dm Gm C C"; A2="F F Bb F Gm C F F"
S=Song([("in","F Dm Bb C"),("A",A),("A2",A2),("B","Bb C Am Dm Gm C F F7"),("B2","Bb Bbm F D7 Gm C F F"),("C",A2),("out","Bb C F C")],
 dict(mel=(1,127,6,1),acc=(1,72,-12,2),clar=(71,66,-16,1),fid=(40,74,18,1),flute=(73,46,24,1),cello=(42,70,-22,1),bass=(45,104,0,1),hats=(127,30,12,1)),3)
a="A4 1|C5 1|A5 1|G5 1|F5 1|C5 1|D5 2|F5 1|C5 3|A4 1|D5 1|F5 1|D5 1|Bb4 1|G4 1|C5 2|D5 1|E5 2|R 1"
a2="A4 1|C5 1|A5 1|G5 1|F5 1|C5 1|D5 2|Bb5 1|A5 2|F5 1|G5 1|F5 .5|D5 .5|Bb4 1|C5 1|D5 1|E5 1|F5 3|F5 2|R 1"
S.put("mel","A",120,a); S.put("clar","A2",106,a2,-1); S.put("mel","A2",84,"R 3|R 1|A5 1|C6 1|R 3|R 1|C6 1|A5 1|R 3|R 1|G5 1|Bb5 1|A5 3|R 3")
S.put("fid","B",106,"D5 1.5|C5 .5|Bb4 1|C5 1.5|Bb4 .5|G4 1|C5 1.5|A4 .5|E5 1|D5 3|Bb4 1.5|D5 .5|G5 1|E5 1.5|D5 .5|C5 1|A4 3|Eb5 2|R 1")
b2="D5 1|F5 1|Bb5 1|Db5 1|F5 1|Bb5 1|A5 2|F5 1|F#5 2|A5 1|G5 1|Bb5 1|G5 1|E5 1|D5 1|C5 1|F5 3|F5 2|R 1"
S.put("fid","B2",112,b2); S.harm("fid","clar","B2",92)
S.put("fid","C",112,a2); S.put("flute","C",100,a2,1); S.put("clar","C",96,"F4 2|E4 1|F4 3|F4 1|D4 1|F4 1|F4 2|A4 1|Bb4 2|G4 1|E4 1|F4 1|G4 1|A4 3|A4 2|R 1")
S.put("clar","out",84,"D5 2|F5 1|E5 2|C5 1|A4 3|R 3"); S.put("mel","out",80,"R 3|R 3|A5 1|C6 1|A5 1|G5 2|R 1")
for t,s,i,c in S.each():
    v={"in":70,"A":70,"A2":76,"B":76,"B2":84,"C":88,"out":66}[s]; b=c.bass(41)
    S.add("bass",t,.9,b if i%2==0 or (b+7)%12 not in c.pcs else b+7-12*(b+7>50),v+18)
    for o in(1,2):
        for k in(1,2): S.add("acc",t+o,.7,c.tone(k,53),v-4*(o-1))
    if s in("B","B2","C"): S.add("cello",t,2.95,c.tone(1,48),v)
    if s in("A2","B","B2","C"): S.add("hats",t+1,.1,84,56); S.add("hats",t+2,.1,84,48)
S.finish("oldale","The Porch Light",104,4)

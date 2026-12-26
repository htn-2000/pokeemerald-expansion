"""Routes 120, 121 and 124-128: "Both of Them" (C minor to C major, 80). Mom's tune (Handel, Passacaglia, 1720) on piano, Dad's (Rachmaninoff, Concerto No. 2, 1901) on cello, both at walking pace.
Emotion: alone with your thoughts, and the thoughts are your parents. It is also what plays around the forgiveness on Route 128. The two tunes are bent to share Handel's circle of chords.
Shape: she speaks; he speaks; they talk at the same time and it finally fits; the same in major, once, quietly. No drums. The big moment is the softest entrance."""
from vlib import *
C1="Cm Fm Bb Eb Ab Ddim G7 Cm"; MJ="C F G C Am Dm G C"
S=Song([("in","Cm Ab"),("M",C1),("D",C1),("T",C1),("F",MJ),("out","Fm C Fm G")],
 dict(pno=(1,112,8,1),lh=(1,84,-6,2),cello=(42,92,-14,1),vln=(41,76,16,1),harp=(46,84,24,1),pad=(48,50,0,1),bass=(35,127,0,1),horn=(60,56,-10,1)))
mom="G5 1.5|Ab5 .5|F5 1.5|G5 .5|Ab5 3|G5 .5|Ab5 .5|F5 1.5|Bb5 .5|Ab5 1.5|Bb5 .5|G5 3|F5 .5|G5 .5|Eb5 3|D5 .5|Eb5 .5|F5 3|Eb5 .5|F5 .5|D5 1.5|G5 .5|F5 1.5|G5 .5|Eb5 1|D5 1|C5 2"
dad="C4 3|D4 1|C4 3|D4 1|D4 3|C4 1|Bb3 1|Ab3 1|G3 2|C4 1|D4 1|Eb4 1|D4 1|F4 3|Eb4 1|D4 2|B3 2|C4 3|R 1"
S.put("pno","M",108,mom); S.put("cello","D",112,dad); S.put("pno","T",104,mom); S.put("cello","T",114,dad)
S.put("vln","F",108,"E5 1.5|F5 .5|D5 1.5|E5 .5|F5 3|E5 .5|F5 .5|D5 1.5|G5 .5|F5 1.5|G5 .5|E5 3|D5 .5|E5 .5|C5 3|B4 .5|C5 .5|D5 3|C5 .5|D5 .5|B4 1.5|D5 .5|C5 1.5|D5 .5|E5 1|D5 1|C5 2")
S.put("cello","F",112,"C4 3|D4 1|C4 3|D4 1|B3 3|C4 1|G3 4|C4 1|D4 1|E4 2|F4 3|E4 1|D4 2|B3 2|C4 3|R 1"); S.put("pno","F",84,"R 4|R 2|A5 1|C6 1|R 4|R 2|G5 1|C6 1|R 4|R 2|A5 1|F5 1|R 4|R 1|G5 1|C6 2")
S.put("horn","F",88,"G3 4|A3 4|G3 4|C4 4|A3 4|A3 4|G3 4|E4 4"); S.put("pno","out",90,"R 1|C6 1|Ab5 2|R 1|C6 1|G5 2|R 1|C6 1|Ab5 2|G5 4")
for t,s,i,c in S.each():
    v={"in":66,"M":68,"D":76,"T":84,"F":76,"out":62}[s]; b=c.bass(36)
    S.arp("lh",t,c,48,(0,1,2,3,2,3,2,1),.5,v); S.add("bass",t,3.8,b,v+14)
    if s!="M": S.add("pad",t,3.95,c.tone(1,60),v)
    if s=="T": S.add("vln",t,3.95,c.tone(2,64),74+2*i)
    if s in("T","F"): S.arp("harp",t,c,60,(None,None,0,1,2,3,4,None),.5,70)
S.finish("route120","Both of Them",80,2)

"""Abandoned Ship: "The Last Dance", version 2 (D minor, a real ballroom waltz at 126). Heston on version 1: off beat, needs a more focused waltz tune.
Now: ONE two-then-one tune that lands on every downbeat, and an oom-pah-pah that never stops, stumbles or leaves a hole. Hook: a fall down the D minor chord.
Emotion: a party that ended long ago and still keeps perfect time. Shape: an old music box alone; the accordion takes the tune; the bright side of the memory in F major, far away; the whole band, violin and accordion together; the box again."""
from vlib import *
A="Dm Dm Gm Gm A7 A7 Dm Dm Dm Dm Gm Gm Dm A7 Dm Dm"; B="F F C7 C7 C7 C7 F F Bb Bb F Dm Gm A7 Dm A7"
S=Song([("in","Dm Dm A7 A7"),("A",A),("B",B),("C",A)],
 dict(acc=(21,96,-8,1),fid=(40,88,16,1),box=(10,112,12,1),cello=(42,76,-14,1),trem=(44,46,0,1),pno=(1,88,-20,2),bass=(35,124,0,1),kit=(0,110,0,1)),3)
a="A5 2|F5 1|D5 2|F5 1|Bb5 2|A5 1|G5 3|G5 2|E5 1|C#5 2|E5 1|A5 2|G5 1|F5 3|A5 2|F5 1|D5 2|F5 1|D6 2|C6 1|Bb5 3|A5 1|G5 1|F5 1|E5 2|C#5 1|D5 3|D5 2|R 1"
S.put("box","in",96,"A5 2|F5 1|D5 3|G5 2|E5 1|C#5 3"); S.put("acc","A",110,a)
S.put("box","B",104,"C6 2|A5 1|F5 2|A5 1|G5 1|A5 1|G5 1|E5 3|G5 2|E5 1|C5 2|E5 1|A5 1|Bb5 1|A5 1|F5 3|D6 2|Bb5 1|F5 2|Bb5 1|C6 2|A5 1|F5 3|Bb5 1|A5 1|G5 1|E5 1|G5 1|C#5 1|D5 3|E5 2|R 1")
S.put("fid","B",80,"A4 3|C5 3|Bb4 3|C5 3|Bb4 3|G4 3|A4 3|A4 3|Bb4 3|D5 3|C5 3|A4 3|D5 3|C#5 3|A4 3|C#5 3")
S.put("fid","C",116,a); S.harm("fid","acc","C",80); S.put("box","C",84,"R 9|D6 1|Bb5 1|G5 1|R 9|A5 1|D6 1|A5 1|R 9|D6 1|G5 1|D6 1|R 9|D6 1|A5 1|D5 1")
for t,s,i,c in S.each():
    v={"in":66,"A":82,"B":70,"C":92}[s]; b=c.bass(36); f=c.tone(2,b)
    if s=="in" and i<2: continue
    S.add("bass",t,.9,b if i%2==0 else (f if f<48 else f-12),v+22); S.chord("pno",t+1,c,(0,1),55,v-4,d=.55)
    if s in("A","C"): S.add("cello",t,2.95,c.tone(1,46),v-8)
    if s=="C": S.add("trem",t,2.95,c.tone(2,62),64); S.drum("kit",t,"36:0*76|40:1*40 2*36")
    elif s=="A": S.drum("kit",t,"36:0*60")
S.finish("ship","The Last Dance",126,4)

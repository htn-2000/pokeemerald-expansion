"""Fallarbor Town: "Ash on the Porch" (A flat major, 76). Hook: a small step up, held, then the same step back down.
Emotion: a loneliness people have got used to. Shape: one clarinet; a piano that remembers something better; the clarinet again, now with one other person humming along, and one minor chord near the end."""
from vlib import *
S=Song([("in","Ab Db"),("A","Ab Db Ab Eb Fm Db Bbm Eb"),("B","Fm Cm Db Ab Bbm Fm Db Eb"),("A2","Ab Db Ab Eb Fm Dbm Ab Ab"),("out","Db Eb")],
 dict(clar=(71,60,-8,1),pno=(1,88,14,2),mel=(1,127,8,1),cello=(42,76,-18,1),vln=(41,64,20,1),bass=(35,112,0,1),pad=(48,44,0,1),glock=(9,56,26,1)))
a="C5 1.5|Db5 .5|Eb5 2|F5 1.5|Eb5 .5|Db5 2|C5 1|Ab4 1|C5 2|Bb4 3|R 1|Ab4 1.5|C5 .5|F5 2|"
S.put("clar","A",108,a+"F5 1|Eb5 1|Db5 2|Db5 1|Bb4 1|F4 1|Ab4 1|G4 3|R 1"); e="Db5 1|E5 1|Ab5 2|Eb5 1.5|Db5 .5|C5 2|Ab4 3|R 1"
S.put("clar","A2",108,a+e); S.put("cello","A2",100,"Ab3 2|C4 2|Ab3 2|F3 2|Eb3 2|Ab3 2|G3 3|R 1|F3 2|C4 2|Ab3 2|E3 2|C4 2|Ab3 2|Eb3 3|R 1")
S.put("mel","B",112,"Ab4 1|C5 1|F5 1.5|Eb5 .5|Eb5 3|C5 1|Db5 1|F5 1|Ab5 1.5|F5 .5|Eb5 3|R 1|Db5 1|F5 1|Bb5 2|Ab5 1.5|F5 .5|C5 2|Db5 1.5|Eb5 .5|F5 1|Ab4 1|Bb4 3|R 1")
S.put("vln","B",88,"R 4|G5 4|R 4|C5 4|R 4|C5 4|Ab4 4|G4 4")
for t,s,i,c in S.each():
    b=c.bass(38); v={"in":60,"A":62,"B":78,"A2":70,"out":58}[s]
    S.add("bass",t,3.8,b,v+16)
    if s=="B": S.arp("pno",t,c,50,(0,1,2,3,2,1,2,1),.5,v)
    else: [S.add("pno",t+o,1.9,c.tone(k,53),v-(6 if o else 0)) for o in(0,2) for k in(1,2)]; S.add("pad",t,3.95,c.tone(1,55),v)
    if s in("in","A","out") and i%2: S.add("glock",t+2.5,.5,c.tone(4,65),54); S.add("glock",t+3.25,.5,c.tone(2,65),46)
S.finish("fallarbor","Ash on the Porch",76,2)

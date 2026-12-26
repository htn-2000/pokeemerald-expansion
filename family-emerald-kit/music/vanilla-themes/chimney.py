"""Mt. Chimney (and, proposed, Jagged Pass): "Footsteps on the Mountain" (C minor, 76). Hook: Dad's bell chords from Rachmaninoff's Second Concerto (1901), very low.
Emotion: dread that turns personal. Heartbeat drum all through, knocks in places you don't expect, and only then his melody, half hidden in one horn, so you know who is up there before you see him.
Shape: bells far off; heat; his tune; everything stops except the heart; then the bells right on top of you with choir and brass; they walk away without resolving."""
from vlib import *
from compose_lib import m
S=Song([("in","Fm Db/F Fm Bdim/F"),("H","Cm Cm Ab Ab Fm Db G G"),("D","Cm Cm Ab Fm Cm Cm Fm G"),("Q","Cm Cm Db Db"),("P","Fm Db/F Fm Bdim/F Cm Ab Fm G"),("out","Fm Db/F Cm G")],
 dict(pno=(1,116,0,3),horn=(60,84,-14,1),bone=(57,78,14,1),trem=(44,66,18,1),choir=(52,60,0,1),cello=(42,86,-20,1),vln=(41,84,10,1),bass=(35,127,0,1),timp=(47,120,-6,1),kit=(0,127,0,2)))
th="C4 3|D4 1|C4 3|D4 1|C4 3|Bb3 1|Ab3 1|Bb3 1|G3 2|C4 1|D4 1|Eb4 1|D4 1|Eb4 3|D4 1|C4 2|Bb3 2|Bb3 1|Ab3 1|G3 2"
S.put("cello","H",104,"C3 3|Db3 1|C3 4|C3 3|Bb2 1|Ab2 4|Ab2 2|C3 1|F3 1|F3 3|Db3 1|D3 4|B2 2|D3 2")
S.put("horn","D",112,th); S.put("cello","D",92,"Eb3 4|G3 4|Eb3 4|C3 2|D3 2|Eb3 4|G3 4|Ab3 4|B2 4")
S.put("horn","Q",80,"R 4|R 4|R 2|C4 1.5|Db4 .5|C4 3|R 1")
S.put("vln","P",124,"C5 3|Db5 1|Db5 3|Eb5 1|F5 3|Eb5 1|D5 2|F5 2|G5 3|F5 1|Eb5 3|C5 1|Ab5 2|F5 2|G5 2|B4 2"); S.put("horn","P",98,"C4 3|Db4 1|Db4 3|Eb4 1|F4 3|Eb4 1|D4 2|F4 2|G4 3|F4 1|Eb4 3|C4 1|Ab4 2|F4 2|G4 2|B3 2")
S.put("horn","out",88,"R 4|R 4|C4 3|D4 1|B3 4")
bell={"Fm":"Ab3 C4 F4","Db/F":"Ab3 Db4 F4","Bdim/F":"Ab3 B3 D4","Cm":"G3 C4 Eb4","G":"G3 B3 D4","Ab":"Ab3 C4 Eb4"}
def toll(t,c,v,d=1.9):
    for p in bell[c.name].split(): S.add("pno",t,d,m(p),v)
    S.add("pno",t+2,d,41 if c.b==5 else c.bass(36),v-4); S.add("bass",t+2,1.9,c.bass(29),min(118,v+6))
for t,s,i,c in S.each():
    k={"in":.62,"H":.8,"D":.86,"Q":.7,"P":1,"out":.66}[s]
    S.drum("kit",t,"36:0*104 .5*72 2*96 2.5*66",k)
    if s in("in","out"): toll(t,c,(80+6*i) if s=="in" else 92-8*i)
    if s=="H":
        S.add("bass",t,3.7,c.bass(31),94); S.add("trem",t,3.95,c.tone(1,60),60+3*i)
        if i in(1,4,6): S.drum("kit",t,{1:"64:2.75*88",4:"62:1.25*60",6:"64:3.25*92"}[i])
    if s=="D":
        turn=i==3; g=Chord("G"); S.add("bass",t,1.8 if turn else 3.7,c.bass(31),96); S.arp("pno",t,c,48,(0,2,3,2) if turn else (0,2,3,2,4,2,3,2),.5,66+2*i)
        if turn: S.add("bass",t+2,1.7,g.bass(31),96); S.arp("pno",t+2,g,48,(0,2,3,2),.5,66); S.add("trem",t,1.9 if turn else 3.95,c.tone(2,63),64+3*i)
        if i in(3,5): S.drum("kit",t,{3:"62:2.75*64",5:"64:1.75*90 2*70"}[i])
    if s=="Q": S.add("cello",t,3.95,m("C3") if i<2 else m("Db3"),58)
    if s=="Q" and i==3: S.add("timp",t+2,.5,43,80); S.add("timp",t+3,.5,43,100); S.add("trem",t,3.95,c.tone(1,60),80)
    if s=="P":
        toll(t,c,118); S.add("bone",t,1.9 if i%2 else 3.9,c.tone(0,48),108); S.add("choir",t,3.95,c.tone(1,60),104); S.add("timp",t+3.5,.4,c.bass(41),92)
        if i in(0,4): S.drum("kit",t,"57:0*92")
S.finish("chimney","Footsteps on the Mountain",76,4)

"""Battle Tents: "Small Arena" (D major, 126). Hook: a fanfare that is slightly too grand for the size of the tent.
Emotion: practice that matters to you. Shape: drums march in, trumpet alone, the crowd joins, a serious middle in B minor, everybody up on their feet, drums march back out."""
from vlib import *
A="D D G A D Bm Em A"; A2="D D G A Bm G A D"
S=Song([("in","D D"),("A",A),("A2",A2),("B","Bm Bm G F# Bm E7 A A7"),("C",A2)],
 dict(tpt=(56,52,8,1),hn=(60,46,-12,1),st=(41,72,-20,1),pic=(73,52,20,1),bass=(58,82,0,1),timp=(47,100,-4,1),kit=(0,108,0,2)))
a="D5 .75|D5 .25|F#5 1|A5 1.5|F#5 .5|D5 .75|D5 .25|F#5 1|A5 2|B5 1.5|A5 .5|G5 1|B5 1|A5 3|R 1|"
S.put("tpt","A",106,a+"F#5 .75|F#5 .25|A5 1|D6 1.5|A5 .5|B5 1.5|F#5 .5|D5 2|E5 .75|F#5 .25|G5 1|B5 1|G5 1|E5 3|R 1")
b="F#5 .75|F#5 .25|B5 1|D6 1.5|B5 .5|G5 .75|A5 .25|B5 1|D6 2|C#6 1.5|B5 .5|A5 1|E5 1|D5 3|R 1"
S.put("tpt","A2",110,a+b); S.harm("tpt","hn","A2",96)
S.put("hn","B",112,"B3 1.5|C#4 .5|D4 1|F#4 1|F#4 1.5|E4 .5|D4 2|G4 1.5|F#4 .5|E4 1|D4 1|C#4 2|A#3 2|B3 1.5|D4 .5|F#4 1|B4 1|B4 1.5|A4 .5|G#4 1|E4 1|A4 4|G4 2|E4 2"); S.put("st","B",92,"R 4|B4 .5|C#5 .5|D5 1|F#5 2|R 4|A#4 .5|B4 .5|C#5 1|F#5 2|R 4|G#4 .5|B4 .5|E5 1|G#5 2|A5 1|E5 1|C#5 1|E5 1|G5 1|A5 1|B5 1|C#6 1")
S.put("tpt","C",116,a+b); S.harm("tpt","hn","C",100); S.put("st","C",108,"F#5 4|A5 4|D6 4|C#6 4|B5 2|D6 2|D6 4|E6 2|C#6 2|D6 4"); S.put("pic","C",96,"R 4|R 2|A5 .5|D6 .5|F#6 1|R 4|A5 .5|C#6 .5|E6 .5|C#6 .5|A5 1|R 1|R 4|R 2|D6 .5|B5 .5|G5 1|R 4|D6 .5|A5 .5|F#5 .5|A5 .5|D6 1|R 1")
for t,s,i,c in S.each():
    b=c.bass(33); k={"in":.8,"A":.8,"A2":.9,"B":.75,"C":1}[s]; f=c.tone(2,b)
    if s!="in": S.add("bass",t,.8,b,int(108*k)+6); S.add("bass",t+2,.8,f,int(100*k)+6)
    S.add("timp",t,.8,c.bass(41),int(108*k)); (i%2 or s=="C") and [S.add("timp",t+o,.4,c.bass(41),int(96*k)) for o in(3,3.5)]
    S.drum("kit",t,"40:0*70 .75*50 1*92 2*70 2.5*56 2.75*60 3*92 3.5*60|36:0*92 2*84",k)
    if s in("A2","C") : [S.add("st",t+o,.4,c.tone(1,60),int(84*k)) for o in(1,3)] if s=="A2" else None
    if s=="C" and i in(0,4): S.drum("kit",t,"57:0*92")
S.finish("tents","Small Arena",126,2)

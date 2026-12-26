"""Trainers' School: "Two Times Table" (C major, a wobbly march at 112). Hook: a tune that trips over one wrong note, stops, and fixes it.
Emotion: trying hard at something new. Shape: the class gets it wrong twice, the teacher shows how it goes, then everyone plays it right and very proud."""
from vlib import *
A="C C F G C Am Dm G"; C="C C F G C F G C"
S=Song([("A",A),("B","F C G C F C D7 G"),("C",C)],dict(rec=(71,58,-10,1),xyl=(13,92,18,1),tpt=(59,54,12,1),acc=(45,84,-22,2),bass=(58,86,0,1),kit=(0,72,0,2)))
S.put("rec","A",106,"G4 .5|G4 .5|C5 1|E5 1|D5 .5|C5 .5|E5 .5|F5 .5|G5 1|F#5 .5|R .5|G5 1|A5 .5|A5 .5|F5 1|C5 1|D5 .5|E5 .5|D5 2|R 2|G4 .5|G4 .5|C5 1|E5 1|D5 .5|C5 .5|E5 .5|F5 .5|G5 1|G#5 .5|R .5|A5 1|F5 .5|F5 .5|D5 1|E5 .5|F5 .5|A5 1|G5 1.5|R 2.5")
S.put("xyl","A",92,"R 12|R 2|B5 .5|G5 .5|B5 .5|R .5|R 12|R 2|D6 .5|B5 .5|G5 .5|R .5")
S.put("tpt","B",104,"A5 1.5|G5 .5|F5 1|A5 1|G5 1.5|E5 .5|C5 2|B4 .5|D5 .5|G5 1|F5 1|D5 1|E5 3|R 1|A5 1.5|G5 .5|F5 1|A5 1|G5 1.5|E5 .5|G5 2|F#5 .5|E5 .5|D5 1|F#5 1|A5 1|G5 3|R 1")
c="G4 .5|G4 .5|C5 1|E5 1|D5 .5|C5 .5|E5 .5|F5 .5|G5 1|G5 1|C6 1|A5 .5|A5 .5|F5 1|A5 1|C6 .5|A5 .5|G5 2|D5 .5|E5 .5|F5 .5|D5 .5|G4 .5|G4 .5|C5 1|E5 1|G5 .5|E5 .5|A5 1.5|G5 .5|F5 1|A5 1|G5 1|B4 .5|C5 .5|D5 1|B4 1|C5 1|G4 .5|G4 .5|C5 1|R 1"
S.put("tpt","C",108,c); S.put("rec","C",92,c); S.put("xyl","C",84,c,1)
for t,s,i,c in S.each():
    v={"A":82,"B":80,"C":90}[s]; S.oom(t,c,v,31,57)
    S.drum("kit",t,"36:0*84 2*76|40:1*64 3*64"+("" if s=="A" else " 3.5*44"),1 if s!="C" else 1.15)
    if s=="A" and i==3 or s=="C" and i==7: S.drum("kit",t,"64:3*96 3.5*80")
S.finish("school","Two Times Table",112)

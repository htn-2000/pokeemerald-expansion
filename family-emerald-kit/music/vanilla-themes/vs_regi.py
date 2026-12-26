"""Regirock, Regice and Registeel: "Seven Taps" (F Phrygian, seven quick beats to the bar, 150). Hook: the 3 + 2 + 2 count from the tomb, now at full weight. Emotion: a machine waking up.
Shape: assembly. Bass, then drums, then brass, each bolted on for four bars; it learns a tune by getting it wrong twice; a full stop where one red light blinks; then it runs perfectly, which is worse."""
from vlib import *
S=Song([("in","F5 F5 F5 F5"),("B","F5 F5 Gb F5 F5 F5 Ebm F5"),("L","Fm Gb Fm Ebm Fm Gb Bbm C"),("X","F5 F5"),("R","Fm Gb Fm Ebm Fm Gb Bbm C"),("R2","Fm Db Ebm Bbm Gb Gb C C"),("out","F5 Gb")],
 dict(bone=(57,92,-12,1),horn=(60,70,12,1),lead=(56,70,16,1),chip=(80,62,22,1),bass=(38,96,0,1),pno=(1,104,-18,2),trem=(44,60,0,1),timp=(47,112,0,1),kit=(0,124,0,2),hats=(127,58,8,1)),3.5)
t1="F3 1.5|C4 1|Ab3 1|Bb3 1.5|Gb3 1|Db4 1|C4 1.5|Ab3 1|F3 1|Eb3 1.5|Gb3 1|Bb3 1|F3 1.5|C4 1|F4 1|Gb4 1.5|Db4 1|Bb3 1|F4 1.5|Db4 1|Bb3 1|C4 1.5|E4 1|G4 1"
S.put("bone","L",112,"F3 1.5|C4 1|R 1|Bb3 1.5|R 2|F3 1.5|C4 1|Ab3 1|Eb3 1.5|Gb3 1|R 1|F3 1.5|C4 1|F4 1|Gb4 1.5|R 2|F4 1.5|Db4 1|Bb3 1|C4 3.5"); S.put("bone","R",118,t1); S.put("horn","R",112,t1,1); 
S.put("lead","R2",120,"C5 1.5|F5 1|Ab5 1|F5 1.5|Db5 1|Ab4 1|Bb4 1.5|Eb5 1|Gb5 1|F5 1.5|Db5 1|Bb4 1|Bb4 1.5|Db5 1|Gb5 1|Bb5 2.5|Gb5 1|G5 1.5|E5 1|C5 1|G5 3.5"); S.put("horn","R2",108,"F4 3.5|Ab4 3.5|Gb4 3.5|F4 3.5|Db4 3.5|Gb4 3.5|E4 3.5|G4 3.5"); S.put("bone","R2",108,"F3 3.5|Db3 3.5|Eb3 3.5|Bb3 3.5|Gb3 3.5|Gb3 3.5|C4 3.5|C4 3.5")
S.put("chip","X",100,"R 1.5|C6 .25|R 1.75|R 1.5|C6 .25|R .75|C6 .25|R .75")
for t,s,i,c in S.each():
    b=c.bass(29)
    if s=="X": S.drum("kit",t,"61:0*100") if i==0 else S.drum("kit",t,"64:0*80 1.5*80 2.5*90"); continue
    S.line("bass",t,((0,.4,b),(.5,.4,b),(1,.4,b),(1.5,.8,b+12),(2.5,.8,b+12)),112)
    if s!="in" or i>1: S.drum("kit",t,"36:0*112 1*84 2.5*100|38:1.5*100"+(" 3*92" if s in("R","R2") else "")+("|62:2.5*70" if s in("L","R") else "")+("|57:0*84" if i==0 and s in("R","R2") else ""))
    if s in("B","L","R","R2"): S.hat(t,7,.5,64,38,7)
    if s in("B","L","R"): [S.add("pno",t+o,.35,c.tone(k,41),x) for o,x in((0,104),(1.5,92),(2.5,96)) for k in(0,1)]
    if s in("B","R2"): S.add("timp",t,.6,c.bass(41),104); S.add("timp",t+2.5,.5,c.bass(41),88)
    if s in("L","R2"): S.add("trem",t,3.4,c.tone(1,65),76)
    if s=="R": S.arp("chip",t,c,65,(0,1,2,3,2,1,2),.5,82,10,.3)
S.finish("vs_regi","Seven Taps",150,0)

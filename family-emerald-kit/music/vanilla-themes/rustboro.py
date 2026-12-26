"""Rustboro City: "Built by Hand" (B flat major, 104). Hook: a horn call that climbs a step at a time and settles, laid like a course of stone.
Shape: the call passes up through the buildings (horn, violins), street noise with a hammer on the anvil, one lit window after hours, then the whole city at once."""
from vlib import *
A="Bb F/A Gm Eb Bb/D Eb Cm F"; A2="Bb F/A Gm Eb Bb/D Cm F Bb"
S=Song([("in","Bb F/A"),("A",A),("A2",A2),("B","Gm Dm Eb Bb Ab Eb F F"),("Q","Eb Bb/D Cm Bb Eb F Gm F"),("F",A2),("out","Ab Eb")],
 dict(horn=(60,86,-12,1),vln=(41,84,16,1),tpt=(56,66,10,1),clar=(71,64,22,1),pno=(1,82,-20,2),pizz=(45,88,20,1),cello=(42,74,-16,1),bass=(33,84,0,1),kit=(0,86,0,2),pad=(48,48,0,1)))
h="F4 1|Bb4 1.5|C5 .5|D5 1|C5 1.5|A4 .5|F4 2|G4 1|Bb4 1.5|D5 .5|F5 1|Eb5 1.5|D5 .5|Bb4 2|F5 1|D5 1.5|Bb4 .5|D5 1|"
e1="Bb4 .5|C5 .5|G4 2|Bb4 1|C5 1|Eb5 1|G5 1|Eb5 1|C5 2|A4 1|R 1"; e2="Eb5 1.5|D5 .5|C5 1|G4 1|A4 1|C5 1|Eb5 1|A4 1|Bb4 3|R 1"
S.put("horn","A",112,h+e1,-1); S.put("vln","A2",110,h+e2)
S.put("clar","B",108,"D5 .5|Bb4 .5|G4 1|R .5|D5 .5|Eb5 .5|D5 .5|A4 1|F4 1|D4 1|R 1|G4 .5|Bb4 .5|Eb5 1|R .5|Eb5 .5|F5 .5|Eb5 .5|D5 1|Bb4 1|F4 1|R 1|C5 .5|Eb5 .5|Ab5 1|R .5|Ab5 .5|G5 .5|Eb5 .5|G5 1|Eb5 1|Bb4 1|R 1|A4 .5|C5 .5|F5 1|A4 .5|C5 .5|G5 1|A5 1|F5 1|C5 1|A4 1")
S.put("clar","Q",92,"G4 1.5|Bb4 .5|Eb5 2|D5 1.5|C5 .5|Bb4 2|C5 1|Eb5 1|G4 2|F4 3|R 1|G4 1.5|Bb4 .5|Eb5 1|G5 1|F5 1.5|Eb5 .5|C5 2|D5 1|Bb4 1|G5 2|F5 2|C5 2")
S.put("vln","F",120,h+e2); S.put("tpt","F",112,h+e2); S.put("horn","F",112,"D4 2|F4 2|C4 2|A3 2|Bb3 2|D4 2|G3 2|Bb3 2|F4 2|D4 2|Eb4 2|C4 2|C4 1|Eb4 1|F4 2|D4 3|R 1")
S.put("horn","out",96,"Eb4 1|Ab3 1.5|Bb3 .5|C4 1|Bb3 3|R 1")
for t,s,i,c in S.each():
    b=c.bass(34); 
    if s=="Q": S.arp("pno",t,c,50,(0,1,2,3,2,1,2,1),.5,70); S.add("bass",t,3.6,b,70); S.add("cello",t,3.95,c.tone(1,46),64); continue
    if s!="B":
        for o in(0,1,2,3): [S.add("pno",t+o,.8,c.tone(k,55),(84,64,76,64)[o]) for k in(0,1)]
        S.line("bass",t,((0,.9,b),(1,.9,b+7 if (b+7)%12 in c.pcs else c.tone(1,b)),(2,.9,c.tone(1,b+1)),(3,.9,b+7 if (b+7)%12 in c.pcs else b)),96)
        if s!="F": S.add("pad",t,3.95,c.tone(2,55),74)
    else:
        S.arp("pizz",t,c,50,(0,None,1,2,None,1,2,None),.5,96,8,.4); S.line("bass",t,((0,.5,b),(1.5,.4,b),(2.5,.5,b)),100)
    if s in("A2","F"): S.add("cello",t,1.95,c.tone(0,43),88); S.add("cello",t+2,1.95,c.tone(1,43),84)
    if s in("A","A2","F"): S.drum("kit",t,"36:0*92 2*80|40:1*52 3*60" + ("|40:3.5*48 3.75*54" if i%4==3 else "") + ("|57:0*80" if s=="F" and i==0 else "") + ("|62:3*44" if s=="F" else ""))
    if s=="B": S.drum("kit",t,"36:0*88 1.5*70|40:2*52|62:%s" % ("3*56" if i%2==0 else "3*50 3.5*40") + "|65:1*40 2.5*40")
S.finish("rustboro","Built by Hand",104,2)

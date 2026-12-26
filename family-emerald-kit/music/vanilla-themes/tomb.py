"""Sealed Chamber and the three Regi tombs: "Do Not Wake It" (F Phrygian, 60). Hook: seven taps on stone, uneven (3 + 2 + 2), the same count the Regi battle hammers. Emotion: you should not be here.
Shape: mostly air. Something very large breathes under the floor; voices enter once, get close to a chord, and stop."""
from vlib import *
S=Song([("in","F5 F5"),("A","F5 F5 F5 Gb F5 F5 Ebm F5"),("V","Fm Gb Fm Ebm Bbm Gb C5 C5"),("A2","F5 F5 Gb F5")],
 dict(bell=(14,96,0,1),choir=(52,92,0,1),low=(53,84,-14,1),cello=(42,92,10,1),pno=(1,116,-8,2),bass=(35,127,0,1),kit=(0,116,0,2),flute=(75,56,22,1),trem=(44,58,14,1)))
S.put("bell","A",96,"R 2|C4 2|R 4|R 2|Db4 2|R 4|R 2|C4 2|R 4|R 2|Bb3 2|R 4"); S.put("flute","A",88,"R 4|R 1|C5 1.5|Db5 .5|C5 1|R 4|R 4|R 4|R 1|C5 1|Eb5 .5|Db5 .5|C5 1|R 4|R 4")
S.put("choir","V",108,"C4 4|Db4 4|F4 4|Eb4 4|F4 3|Gb4 1|Gb4 4|G4 4|R 4"); S.put("low","V",92,"Ab3 4|Bb3 4|Ab3 4|Gb3 4|Db4 4|Bb3 4|C4 4|R 4")
for t,s,i,c in S.each():
    b=c.bass(41)
    S.add("cello",t,3.95,b if s!="V" else c.bass(41),68 if i%2==0 else 56); S.add("bass",t,3.6,c.bass(29),90)
    S.drum("kit",t,"61:0*96" if i%2==0 else "64:.5*78 1.25*56 1.75*56 2.25*60")
    if s!="V" and i%2: [S.add("pno",t+o,.3,29+12*k,x) for o,x in((.5,92),(1.25,70),(1.75,74)) for k in(0,1)]
    if s=="V" and i>3 and i<7: S.add("trem",t,3.95,c.tone(1,60),56+6*i)
S.finish("tomb","Do Not Wake It",60,2)

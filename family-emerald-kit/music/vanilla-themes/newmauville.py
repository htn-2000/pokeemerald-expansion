"""New Mauville: "Live Wire" (C sharp minor, 112). Hook: a three-note chip spark that never lands where the beat is. Emotion: jumpy.
Shape: a machine starting up. One relay clicks, then the pump, then the hum climbs a half step at a time; the power CUTS OUT for two bars; it all comes back at once."""
from vlib import *
A="C#m C#m D C#m C#m C#m A G#"
S=Song([("in","C#5 C#5"),("A",A),("A2",A),("U","C#m D Ebm Em Fm F#m G G#"),("X","C#5 C#5"),("F",A),("out","D C#5")],
 dict(zap=(80,68,22,1),hum=(87,68,-10,1),bass=(39,110,0,1),pno=(1,120,-16,1),mar=(12,88,18,1),trem=(44,56,0,1),cello=(42,78,-12,1),kit=(0,108,0,2),hats=(127,60,16,1)))
spark="R .75|G#5 .25|C#6 .25|E6 .25|R 2.5|R 1.5|G5 .25|C#6 .25|R 2|R .25|A5 .25|D6 .25|F#6 .25|R 1|D6 .25|R 1.75|R 2.75|G#5 .25|C#6 .25|E6 .25|R .5|R .75|G#5 .25|C#6 .25|E6 .25|R 2.5|R 3.25|E6 .25|C#6 .25|G5 .25|R 1.25|A5 .25|C#6 .25|E6 .25|R 2|R .5|G#5 .25|C6 .25|D#6 .25|G#5 .25|R 2.5"
for s in("A","A2","F"): S.put("zap",s,112,spark)
low="C#4 1.5|E4 .5|D4 1|C#4 1|G#3 3|R 1|A3 1.5|D4 .5|F#4 1|D4 1|C#4 3|R 1|C#4 1.5|E4 .5|G4 1|E4 1|D#4 1|C#4 2|R 1|E4 1.5|C#4 .5|A3 2|G#3 1|C4 1|D#4 2"
S.put("pno","A2",110,low); S.put("pno","F",112,low); S.put("cello","F",100,low,0)
S.put("zap","X",96,"R 1.75|C#6 .25|R 2|R 3|G#5 .25|C#6 .25|E6 .25|G#6 .25")
for t,s,i,c in S.each():
    b=c.bass(33)
    if s=="X": S.add("hum",t,3.9,49,70); S.drum("kit",t,"36:0*70") if i==0 else S.drum("kit",t,"62:3.5*70"); continue
    S.add("hum",t,3.95,c.bass(49),84)
    S.line("bass",t,((0,.35,b),(.75,.2,b),(1.5,.35,b),(2,.35,b),(2.75,.2,b),(3.25,.3,b+12)),104 if s!="in" else 80)
    if s!="in": S.drum("kit",t,"36:0*96 1.5*74 2*88|62:1*46 3*52"+("|39:3*56" if s in("U","F") else "")); S.hat(t,16,.25,54,30,4)
    else: S.drum("kit",t,"62:1*50 3*56")
    if s=="U": S.arp("mar",t,c,57,(0,2,1,3)*4,.25,70+4*i,8,.2); S.add("trem",t,3.95,c.tone(1,62),62+6*i)
    if s in("A2","F"): S.arp("mar",t,c,61,(None,0,None,2,None,1,None,2),.5,80,0,.3)
S.finish("newmauville","Live Wire",112,2)

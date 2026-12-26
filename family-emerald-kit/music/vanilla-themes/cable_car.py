"""Mt. Chimney cable car: "One Way Up" (C minor to C major, 112). One line that only ever climbs, over a turning wheel. The ride lasts about ten seconds, so the whole climb happens in the first five bars.
Emotion: no turning back now. It ends hanging on the chord that Mt. Chimney's bells will answer."""
from vlib import *
S=Song([("A","Cm Ab Fm Bb G"),("B","Cm Eb Ab F/A Bb G")],dict(vln=(41,84,12,1),hn=(60,54,-12,1),mar=(12,96,-20,1),hp=(46,88,22,1),trem=(44,60,0,1),bass=(35,124,0,1),kit=(0,80,0,1)))
S.put("vln","A",112,"G4 1|C5 1|D5 1|Eb5 1|Eb5 1.5|F5 .5|G5 1|Ab5 1|Ab5 1.5|Bb5 .5|C6 1|D6 1|D6 2|Eb6 1|F6 1|G6 3.5|R .5"); S.put("hn","A",96,"C4 4|Eb4 4|F4 4|F4 2|Ab4 2|B4 3|R 1")
S.put("vln","B",116,"G5 2|Eb5 1|G5 1|Bb5 2|G5 1|Bb5 1|C6 2|Ab5 1|C6 1|C6 2|Eb6 1|C6 1|D6 2|F6 1|D6 1|B5 2|D6 1|G6 1"); S.put("hn","B",100,"C4 2|G4 2|G4 4|Ab4 4|A4 4|Bb4 4|B4 4")
for t,s,i,c in S.each():
    v=80+3*i; S.arp("mar",t,c,60,(0,1,2,1)*4,.25,v-14,10,.2); S.arp("hp",t,c,55+(i*2 if s=="A" else 5),(0,1,2,3,4,3,2,1),.5,v-6); S.add("bass",t,1.8,c.bass(33),v+18); S.add("bass",t+2,1.8,c.bass(33),v+12); S.add("trem",t,3.95,c.tone(1,60),v-14); S.drum("kit",t,"36:0*84 1*60 2*80 3*60|64:.5*50 1.5*50 2.5*50 3.5*56")
S.finish("cable_car","One Way Up",112)

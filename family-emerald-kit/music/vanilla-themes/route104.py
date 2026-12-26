"""Routes 104-109, 115 and 116: "Salt Wind" (D major, a fast three at 186). A sea shanty for fiddle and accordion. Hook: down the chord like a wave, then a leap back up.
Shape: verse, open water (one long tune, half the rhythm gone), then the crew sings the verse again three half steps higher, and the wind drops."""
from vlib import *
V="D D G D C C G A D D G D C G D D"; U="F F Bb F Eb Eb Bb C F F Bb F Eb Bb F F"
S=Song([("in","D D C D"),("A",V),("W","Bm Bm F#m F#m G G D D Em Em Bm Bm G G A A"),("A2",V),("up","G A Bb C"),("U",U),("out","C C A A D D C A")],
 dict(fid=(40,92,14,1),flute=(73,46,24,1),acc=(21,60,-22,2),horn=(60,74,-10,1),vln=(41,72,18,1),gtr=(25,100,-26,2),bass=(32,100,0,1),kit=(0,104,0,2),pad=(48,44,0,1),hats=(127,36,8,1)),3)
v="F#5 2|E5 1|D5 2|A4 1|B4 1|D5 1|G5 1|F#5 3|E5 2|G5 1|E5 1|D5 1|C5 1|B4 1|D5 1|B4 1|C#5 2|E5 1|F#5 2|E5 1|D5 2|A4 1|B4 1|G5 1|B5 1|A5 3|G5 1|E5 1|C5 1|D5 1|B4 1|G4 1|A4 1|D5 1|E5 1|D5 2|R 1"
S.put("fid","A",112,v); S.put("fid","A2",112,v); S.put("flute","A2",104,v,1)
w="D5 3|F#5 3|C#5 3|A4 3|B4 3|D5 2|B4 1|A4 3|D5 3|G5 3|E5 3|F#5 2|D5 1|B4 3|B4 3|D5 2|G5 1|A5 3|E5 3"
S.put("vln","W",108,w); S.put("horn","W",104,"R 3|B3 1|D4 1|F#4 1|R 3|A3 1|C#4 1|F#4 1|R 3|G3 1|B3 1|D4 1|R 3|F#3 1|A3 1|D4 1|R 3|G3 1|B3 1|E4 1|R 3|B3 1|D4 1|F#4 1|R 3|D4 1|B3 1|G3 1|A3 1|C#4 1|E4 1|A3 3")
S.put("fid","up",112,"B4 1|D5 1|G5 1|C#5 1|E5 1|A5 1|D5 1|F5 1|Bb5 1|E5 1|G5 1|C6 1")
S.put("fid","U",120,v,shift=3); S.put("flute","U",112,v,1,shift=3); S.put("horn","U",108,v,-1,shift=3); S.tr["horn"]=[(a,b,p-12 if p>69 else p,x) for a,b,p,x in S.tr["horn"]]
S.put("fid","out",96,"E5 2|G5 1|E5 1|D5 1|C5 1|C#5 2|E5 1|A4 3|D5 2|A4 1|F#4 3|R 3|R 3"); S.put("horn","out",84,"R 3|R 3|R 3|R 3|R 3|D4 1|F#4 1|A4 1|G4 3|E4 3")
for t,s,i,c in S.each():
    b=c.bass(36); sea=s=="W"; soft=sea or s in("out","in"); full=s in("U","up","A2")
    S.add("bass",t,1.9 if not sea else 2.9,b,100 if not soft else 86)
    if not sea and i%2: S.add("bass",t+2,.8,b+7 if (b+7)%12 in c.pcs else b,88)
    if sea: S.arp("gtr",t,c,52,(0,1,2,3,2,1),.5,72)
    else:
        for o,x in((0,84),(1,60),(2,70)) : [S.add("gtr",t+o,.8,c.tone(k,54),x) for k in(0,1)]
    if s!="in": [S.add("acc",t+o,d,c.tone(k,57),82 if not soft else 66) for k in((1,) if full else (1,2)) for o,d in (((0,2.9),) if soft else ((0,.5),(1,.5),(2,.5)))]
    if sea: S.add("pad",t,2.95,c.tone(0,55),76)
    if not soft: S.drum("kit",t,"36:0*98|64:1*56 2*70" + ("|65:0*56 2*46" if full else "") + ("|40:2.5*56" if i%4==3 else "")); S.hat(t,3,1,58,40,3)
    elif s=="in": S.drum("kit",t,"36:0*84|64:1*50 2*64")
    elif sea and i%2==0: S.drum("kit",t,"36:0*70")
S.finish("route104","Salt Wind",186,4)

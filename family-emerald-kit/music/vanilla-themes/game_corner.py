"""Mauville Game Corner: "One More Coin" (C minor, swing at 164). Hook: a lazy sax riff that always lands a little late.
Emotion: fun that keeps you a bit too long. Shape: walking bass alone, sax, a muted trumpet talks back, the bridge goes bright as if you are about to win, then the lights spin round to the start."""
from vlib import *
A="Cm7 Cm7 Fm7 Cm7 Ab7 G7 Cm7 G7"
S=Song([("in","Cm7 Cm7 Ab7 G7"),("A",A),("A2",A),("B","Fm7 Bb7 Ebmaj7 Ebmaj7 Fm7 Bb7 Dm7 G7"),("A3",A)],
 dict(sax=(66,72,12,1),mute=(59,50,-18,1),pno=(1,84,-20,3),bass=(33,120,0,1),vib=(5,54,22,1),kit=(0,70,0,1),hats=(127,44,8,1)))
L=2/3; K=1/3
def sw(x): return x.replace("L",f"{L:.4f}").replace("K",f"{K:.4f}")
a=sw("R 1|G4 L|C5 K|Eb5 1|D5 L|C5 K|Bb4 1.6667|C5 K|R 2|R 1|Ab4 L|C5 K|F5 1|Eb5 L|C5 K|G4 1.6667|C5 K|R 2|R L|Eb5 K|Gb5 1|Eb5 L|C5 K|Ab4 1|B4 L|D5 K|F5 1|D5 L|Bb4 K|G4 1|C5 2|R 2|R 4")
S.put("sax","A",108,a); S.put("sax","A2",112,a)
S.put("mute","A2",104,sw("R 4|R 2|G5 L|Bb5 K|G5 1|R 4|R 2|Bb5 L|G5 K|Eb5 1|R 4|R 4|R 1|G5 L|Bb5 K|C6 1|Bb5 L|G5 K|F5 1|D5 1|B4 1|R 1"))
S.put("mute","B",106,sw("Ab5 1.6667|G5 K|F5 1|C5 1|D5 1.6667|F5 K|Ab5 2|G5 1.6667|F5 K|Eb5 1|Bb4 1|G5 3|R 1|Ab5 1.6667|G5 K|F5 1|Ab5 1|Bb5 1.6667|Ab5 K|F5 2|A5 1|F5 1|D5 1|A5 1|G5 1|B5 1|D6 1|R 1"))
S.put("sax","B",92,"C4 4|D4 4|Bb3 4|Eb4 4|Ab4 4|F4 4|F4 4|B3 3|R 1")
S.put("sax","A3",114,a); S.put("vib","A3",88,sw("R 4|R 2|G5 L|Bb5 K|C6 1|R 4|R 2|Eb6 L|C6 K|G5 1|R 4|R 4|R 1|C6 L|Bb5 K|G5 1|Eb5 1|D5 L|F5 K|G5 L|B5 K|D6 1|R 1"))
bars=[c for *_,c in S.each()]
for n,(t,s,i,c) in enumerate(S.each()):
    b=c.bass(33); nx=bars[(n+1)%len(bars)].bass(33) if n+1<len(bars) else bars[4].bass(33)
    w=[b,c.tone(1,b+1),c.tone(2,b+1),nx+1 if nx<=b+3 else nx-1]; [S.add("bass",t+j,.85,p,104 if j%2 else 96) for j,p in enumerate(w)]
    for j in range(4):
        S.add("hats",t+j,.12,84,84 if j%2 else 58)
        if j%2: S.add("hats",t+j+L,.08,84,56)
    if s!="in":
        for o,d,v in ((L,.3,76),(2+L,.9,84)) if i%2==0 else ((1,.3,80),(2+L,.3,74)): [S.add("pno",t+o,d,c.tone(k,57),v) for k in(1,2,3)]
        S.drum("kit",t,f"36:0*60|40:{3+L}*46" if i%4!=3 else f"40:1*52 {2+L}*56 3*66|43:{3+L}*70")
S.finish("game_corner","One More Coin",164,4)

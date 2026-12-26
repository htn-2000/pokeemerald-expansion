"""Six win songs, one ladder, so a win always tells you how big it was.
win_wild "Nice One": a small light smile. caught "Welcome Aboard": the same tune, prouder, with the new friend singing along underneath. win_trainer "Told You So": swagger, a strut in B flat.
win_leader "Earned It": full brass, pride you worked for. win_evil "Not Like This": relief with a frown, and it ends on minor, because the people you just beat are your family's.
win_champion "Everything It Took": the biggest, E flat, the six-note hum finally resolving in full brass; Nimrod follows in the same key."""
from vlib import *
W="D5 .5|G5 .5|B5 1|A5 .5|G5 .5|D5 1|E5 .5|G5 .5|C6 1.5|B5 .5|A5 1|D5 .5|F#5 .5|A5 1|G5 .5|F#5 .5|C6 1|B5 2|G5 1|R 1|D5 .5|G5 .5|B5 1|D6 .5|B5 .5|G5 1|C6 .5|E6 .5|D6 .5|C6 .5|B5 1|G5 1|A5 .5|B5 .5|C6 1|B5 .5|A5 .5|F#5 1|G5 2|R 2"
WC="G C D G G C D7 G"
S=Song([("in","D7"),("A",WC)],dict(fl=(73,54,12,1),gl=(9,96,-14,1),acc=(45,96,-20,2),bass=(35,118,0,1),kit=(0,72,0,1),hats=(127,34,10,1)))
S.put("fl","in",112,"D5 .25|E5 .25|F#5 .5|A5 .5|C6 1|A5 .5|R 1"); S.put("fl","A",108,W)
for t,s,i,c in S.each():
    if s=="in": S.add("bass",t,1,38,100); S.drum("kit",t,"36:0*84|38:3*60 3.5*76"); continue
    S.oom(t,c,80,38,57); S.hat(t,8,.5,44,66); S.drum("kit",t,"36:0*78 2*70|40:1*50 3*56"); (i%2) and S.arp("gl",t+2,c,79,(0,1,2,3),.5,76)
S.finish("win_wild","Nice One",140,1)
S=Song([("in","C D"),("A",WC),("A2",WC)],dict(fl=(73,54,14,1),tpt=(56,54,6,1),hn=(60,44,-14,1),gl=(9,100,20,1),acc=(1,80,-20,2),st=(48,50,0,1),bass=(35,120,0,1),kit=(0,92,0,1),hats=(127,44,10,1)))
S.put("tpt","in",112,"G4 .5|C5 .5|E5 .5|G5 1.5|E5 1|F#5 .5|A5 .5|D6 3"); S.put("tpt","A",106,W); S.harm("tpt","hn","A",92); S.put("fl","A2",112,W); S.put("tpt","A2",96,W,-1)
S.put("hn","A2",96,"B3 2|D4 2|E4 2|G4 2|F#4 2|D4 2|D4 4|G4 2|B4 2|C5 2|G4 2|A4 2|F#4 2|G4 4")
for t,s,i,c in S.each():
    if s=="in": S.add("bass",t,3,c.bass(38),104); S.add("st",t,3.9,c.tone(1,60),84); S.drum("kit",t,"57:0*80|38:3*70 3.25*70 3.5*84 3.75*90" if i else "36:0*100 2*80"); continue
    S.oom(t,c,86,38,57); S.hat(t,8,.5,48,74); S.drum("kit",t,"36:0*92 2*84 2.5*60|40:1*72 3*78"); S.arp("gl",t,c,79,(None,2,1,3,None,2,3,4),.5,72); S.add("st",t,3.9,c.tone(1,60),74)
S.finish("caught","Welcome Aboard",140,2)
# --- trainer
C="Bb Bb Eb F Gm Eb F7 Bb"
S=Song([("in","Bb Ab"),("A",C),("A2",C)],dict(tpt=(56,52,10,1),sax=(66,60,-12,1),gt=(30,38,-22,1),pno=(1,84,20,2),bass=(33,120,0,1),kit=(0,104,0,2),hats=(127,46,8,1)))
S.put("tpt","in",114,"F5 .5|F5 .5|R .5|Bb5 1.5|R 1|Eb5 .5|Eb5 .5|R .5|Ab5 1|G5 .5|F5 1")
a="R .5|F5 .5|D5 .5|F5 .5|Ab5 .5|F5 1|D5 .5|Bb4 .5|D5 .5|F5 1.5|R 1.5|R .5|G5 .5|Eb5 .5|G5 .5|Bb5 1|G5 .5|A5 .5|R .5|F5 .5|C5 .5|F5 1|R 1.5|R .5|G5 .5|F5 .5|G5 .5|Bb5 .5|G5 1|F5 .5|Eb5 .5|G5 .5|Bb5 1.5|R 1.5|A5 .5|A5 .5|R .5|C6 1|A5 .5|F5 1|Bb5 1|R .5|Bb5 .5|R 2"
S.put("sax","A",112,a,-1); S.put("tpt","A2",110,a); S.put("sax","A2",100,a,-1)
for t,s,i,c in S.each():
    b=c.bass(33)
    if s=="in": [S.add("bass",t+o,.4,b,108) for o in(0,.5,1.5)]; S.add("gt",t,3.5,b+12,84); S.drum("kit",t,"36:0*100 .5*96 1.5*104|38:3*90 3.5*96"); continue
    for o,p in((0,b),(.75,b),(1.5,b+12),(2,b),(2.75,c.tone(2,b)),(3.5,b+10 if c.name in("Bb","Eb") else b)): S.add("bass",t+o,.4,p,104)
    [S.add("pno",t+o,.3,c.tone(k,60),84) for o in(1,2.5,3) for k in(1,2)]; s=="A2" and S.arp("gt",t,c,45,(0,0,2,0,0,2,0,2),.5,72,10,.35)
    S.drum("kit",t,"36:0*104 .75*70 2*100 2.75*76|38:1*92 3*96|39:1*70 3*74"); S.hat(t,8,.5,76,50)
S.finish("win_trainer","Told You So",132,2)
# --- leader
A="C G/B Am F C F Dm G"; A2="C G/B Am F C G F C"
S=Song([("in","C Bb F G"),("A",A),("A2",A2),("B","Am Em F C Dm Am Bb G"),("C","C G/B Am F C G F C")],
 dict(tpt=(56,58,10,1),hn=(60,54,-12,1),tb=(57,62,-18,1),st=(41,78,16,1),pno=(1,72,22,1),bass=(39,108,0,1),timp=(47,118,-4,1),kit=(0,104,0,2),hats=(127,44,8,1)))
S.put("tpt","in",118,"G4 .5|C5 .5|E5 .5|G5 1.5|E5 1|D5 .5|F5 .5|Bb5 3|A5 .5|A5 .5|C6 1.5|A5 .5|F5 1|B5 1|D6 3"); S.harm("tpt","hn","in",104); S.put("tb","in",108,"C3 4|Bb3 4|F3 4|G3 4")
a="G4 1|E5 1.5|D5 .5|C5 1|D5 1.5|B4 .5|G4 2|A4 1|E5 1.5|D5 .5|C5 1|A4 1.5|C5 .5|F5 2|G5 1.5|E5 .5|C5 1|E5 1|"
S.put("hn","A",112,a+"F5 1.5|E5 .5|D5 .5|C5 .5|A4 1|D5 1.5|E5 .5|F5 1|A5 1|G5 3|R 1",0); S.put("tpt","A2",112,a+"D5 1.5|B4 .5|G4 1|G5 1|A5 1.5|G5 .5|F5 1|D5 1|E5 3|R 1"); S.harm("tpt","hn","A2",98)
S.put("st","B",112,"C5 1|E5 1|A5 1.5|G5 .5|G5 1.5|E5 .5|B4 2|A4 1|C5 1|F5 1.5|E5 .5|E5 3|R 1|F5 1|A5 1|D6 1.5|C6 .5|C6 1.5|A5 .5|E5 2|D5 1|F5 1|Bb5 1|D6 1|D6 2|B5 1|G5 1"); S.put("hn","B",88,"A3 4|G3 4|C4 4|G3 4|D4 4|C4 4|D4 4|B3 2|D4 2")
b="G5 1|E6 1.5|D6 .5|C6 1|D6 1.5|B5 .5|G5 2|A5 1|E6 1.5|D6 .5|C6 1|A5 1.5|C6 .5|F6 2|G6 1.5|E6 .5|C6 1|E6 1|D6 1.5|B5 .5|G5 1|G6 1|A6 1.5|G6 .5|F6 1|D6 1|E6 3|R 1"
S.put("tpt","C",118,b,-1); S.harm("tpt","hn","C",104); S.put("st","C",112,b,0)
for t,s,i,c in S.each():
    b=c.bass(33); k={"in":1,"A":.86,"A2":.95,"B":.82,"C":1.05}[s]
    if s=="in": S.add("bass",t,3.5,b,108); S.add("timp",t,1,c.bass(41),110); S.drum("kit",t,"57:0*96|38:2*70 2.5*76 3*88 3.5*96"+(" 3.25*92 3.75*104" if i==3 else "")); continue
    [S.add("bass",t+j*.5,.42,b if j!=6 else c.tone(2,b),int((108 if j%2==0 else 92)*k)) for j in range(8)]
    S.arp("pno",t,c,60,(0,2,1,2,3,2,1,2),.5,int(80*k)); S.drum("kit",t,"36:0*104 1.5*80 2*100|38:1*96 3*98",k); S.hat(t,8,.5,int(74*k),int(48*k))
    if s in("A2","C"): S.add("tb",t,3.8,c.tone(0,43),int(96*k))
    if s=="C": S.add("timp",t,.9,c.bass(41),104); S.add("timp",t+3.5,.4,c.bass(41),92)
    if i==7: S.drum("kit",t,"43:3*90 3.25*94|45:3.5*98 3.75*104")
    if i==0: S.drum("kit",t,"57:0*90",k)
S.finish("win_leader","Earned It",138,4)
# --- evil teams
S=Song([("in","D A7"),("A","D G Em A Bm G Em F#"),("A2","D G Em A Bm G Em Bm")],dict(hn=(60,62,-10,1),cl=(71,62,14,1),st=(41,76,18,1),cello=(42,80,-18,1),pz=(45,96,22,2),bass=(35,124,0,1),timp=(47,92,0,1),kit=(0,84,0,1)))
S.put("hn","in",114,"A3 .5|D4 .5|F#4 .5|A4 2.5|G4 .5|G4 .5|A4 .5|C#5 1.5|R 1")
a="F#4 1.5|E4 .5|D4 1|A4 1|B4 1.5|A4 .5|G4 2|G4 1.5|F#4 .5|E4 1|G4 1|A4 3|R 1|F#4 1.5|E4 .5|D4 1|F#4 1|B4 1.5|A4 .5|G4 1|D4 1|E4 1|G4 1|B4 1|G4 1|"
S.put("hn","A",106,a+"A#4 2|F#4 2"); S.put("st","A2",112,a+"D5 2|B4 2",1); S.put("hn","A2",88,"D4 4|D4 4|E4 4|C#4 4|D4 4|B3 4|E4 2|G4 2|F#4 4")
# underneath, the first turn of Mom's Handel circle, so the frown has a face
S.put("cello","A",92,"R 16|F#3 2|E3 .5|F#3 .5|D3 1|G3 2|F#3 .5|G3 .5|D3 1|E3 1.5|G3 .5|F#3 .5|G3 .5|B3 1|F#3 2|E3 2"); S.put("cl","A2",100,"R 16|D5 2|C#5 .5|D5 .5|B4 1|B4 2|A4 .5|B4 .5|G4 1|G4 1.5|B4 .5|A4 .5|B4 .5|G4 1|F#4 4")
for t,s,i,c in S.each():
    b=c.bass(35)
    if s=="in": S.add("bass",t,3,b,104); S.add("timp",t,1,c.bass(41),104); S.drum("kit",t,"57:0*70|40:3*70 3.5*76"); continue
    v=88 if i<4 else 80; S.add("bass",t,1.6,b,v+16); S.add("bass",t+2,1.6,c.tone(2,b),v+10); [S.add("pz",t+o,.4,c.tone(k,57),v) for o in(1,3) for k in(1,2)]
    S.drum("kit",t,"36:0*84 2*70|40:1*56 3*60" if i<4 else "36:0*84 2.5*66|40:3*54"); i==7 and S.add("timp",t+2,1.5,c.bass(41),84)
S.finish("win_evil","Not Like This",132,2)
# --- Champion: hum = 1 2 5 / 6 5 2, then 3 2 1
A="Eb Bb/D Cm Ab Eb/G Ab Bb Eb"
S=Song([("in","Ab Bb Cm Bb"),("A",A),("B","Cm Gm Ab Eb Fm Cm Ab Bb"),("C",A),("C2","Eb Bb/D Cm Ab Eb/G Ab Bb Eb"),("out","Ab Eb/G Fm Bb")],
 dict(tpt=(56,60,10,1),hn=(60,56,-12,1),tb=(57,64,-18,1),st=(41,82,18,1),choir=(52,72,0,1),tub=(14,96,14,1),bass=(35,124,0,1),timp=(47,120,-4,1),kit=(0,110,0,1)))
S.put("tpt","in",118,"C5 1|Eb5 1|Ab5 2|D5 1|F5 1|Bb5 2|Eb5 1|G5 1|C6 2|Bb5 1|C6 1|D6 1|F6 1"); S.harm("tpt","hn","in",104)
h="Eb5 1|F5 1|Bb5 2|C6 1.5|Bb5 .5|F5 2|G5 1|F5 1|Eb5 2|C5 1|Eb5 1|Ab5 2|G5 1|Ab5 1|Bb5 2|C6 1.5|Bb5 .5|Ab5 1|C6 1|Bb5 1|G5 1|F5 1|D5 1|Eb5 4"
S.put("hn","A",116,h,-1); S.put("st","A",96,"G5 4|F5 4|Eb5 4|Eb5 4|Eb5 4|C5 4|D5 4|Eb5 4",-0)
S.put("st","B",114,"Eb5 1|G5 1|C6 2|Bb5 1.5|A5 .5|G5 2|Ab5 1|C6 1|Eb6 1.5|D6 .5|Bb5 3|R 1|Ab5 1|C6 1|F6 1.5|Eb6 .5|Eb6 1.5|D6 .5|C6 2|C6 1|Bb5 1|Ab5 1|C6 1|D6 2|F6 2".replace("A5 .5|G5 2|Ab5","Ab5 .5|G5 2|Ab5")); S.put("hn","B",92,"C4 4|D4 4|Eb4 4|Eb4 4|F4 4|G4 4|Ab4 4|F4 2|D4 2")
S.put("tpt","C",118,h); S.put("st","C",114,h,1); S.put("hn","C",104,"Bb4 4|Bb4 4|G4 4|Ab4 4|Bb4 4|Ab4 4|F4 4|G4 4")
S.put("tpt","C2",124,h.replace("Eb5 4","Eb6 4")); S.put("st","C2",118,h.replace("Eb5 4","Eb6 4"),1) ; S.put("hn","C2",112,"G4 2|Bb4 2|D5 2|Bb4 2|C5 2|G4 2|Eb4 2|Ab4 2|Bb4 2|Eb5 2|Eb5 2|C5 2|D5 2|F4 2|G4 4")
S.put("hn","out",96,"Eb4 1|F4 1|C5 2|Bb4 3|G4 1|Ab4 2|G4 1|F4 1|F4 2|D4 2")
for t,s,i,c in S.each():
    b=c.bass(33); k={"in":1,"A":.82,"B":.88,"C":1,"C2":1.1,"out":.8}[s]; big=s in("C","C2")
    S.add("bass",t,1.9,b,int(108*k)); S.add("bass",t+2,1.9,b,int(100*k))
    S.add("tb",t,3.8,c.tone(0,43),int((102 if big else 84)*k)); S.add("timp",t,.9,c.bass(41),int(104*k)); big and [S.add("timp",t+o,.45,c.bass(41),int(92*k)) for o in(3,3.5)]
    if s in("in","B","C2","out"): S.add("choir",t,3.95,c.tone(1,63),int(96*k))
    if (big and i in(0,4)) or s=="in": S.add("tub",t,1,c.tone(0,72),96)
    if s=="in": S.drum("kit",t,"57:0*92|38:2*60 2.5*70 3*84 3.5*94 3.75*100")
    elif s in("A","out"): S.drum("kit",t,"36:0*92|40:2*70 3*50 3.5*60")
    else: S.drum("kit",t,"36:0*108 1.5*84 2*104|38:1*96 3*100|54:0*60 1*66 2*60 3*66"+("|57:0*96" if i in(0,4) else ""),k)
    if i==7: S.drum("kit",t,"43:3*92 3.25*96|45:3.5*100 3.75*106",k)
S.finish("win_champion","Everything It Took",134,4)

"""Seven story moments (contest results and winner are in contest_set.py).
follow_me "Keep Up!": trust, a bouncy walk behind someone who knows the way. help "Get It Off Me!": comic panic. weather "Too Much of Everything": helplessness, Mom's and Dad's tunes at once, each right, together too much.
rayquaza_arrives "Something Older": awe, then wind (plays once). evolution "Becoming": a rising shimmer. roulette "Round and Round": spinning, slightly seedy. the_end "Home by Dark": the hum one last time, and it resolves (plays once)."""
from vlib import *
# follow me
W="G C G D Em C D G"
S=Song([("in","G D"),("A",W),("B","C D G Em C G/B Am D")],dict(wh=(78,38,10,1),cl=(71,60,-12,1),mar=(12,88,20,1),pz=(45,92,-20,2),bass=(35,120,0,1),kit=(0,78,0,1),hats=(127,34,8,1)))
S.put("cl","in",104,"G4 .5|B4 .5|D5 1|G4 .5|B4 .5|D5 1|F#4 .5|A4 .5|D5 1|C5 .5|B4 .5|A4 1")
S.put("cl","A",110,"G4 .5|B4 .5|D5 1|B4 .5|D5 .5|G5 1|E5 .5|G5 .5|E5 1|C5 1|E5 1|D5 .5|B4 .5|G4 1|B4 .5|D5 .5|B4 1|A4 1|D5 1|F#5 1|R 1|G5 .5|F#5 .5|E5 1|B4 .5|E5 .5|G5 1|E5 .5|D5 .5|C5 1|E5 1|G5 1|F#5 .5|E5 .5|D5 1|F#5 1|A5 1|G5 2|G5 1|R 1")
S.put("wh","B",104,"E5 1|G5 1|E5 .5|D5 .5|C5 1|F#5 1|A5 1|F#5 .5|E5 .5|D5 1|B4 1|D5 1|G5 1|B5 1|G5 1|E5 1|B4 2|E5 1|G5 1|C6 1|G5 1|D5 1|G5 1|B5 1|G5 1|A5 1|G5 1|E5 1|C5 1|D5 3|R 1")
for t,s,i,c in S.each():
    S.oom(t,c,82,38,57,"pz"); S.drum("kit",t,"36:0*80 2*72|40:1*54 3*60"); S.hat(t,8,.5,46,62)
    if s!="in": S.arp("mar",t,c,67,(0,None,2,1)*2,.5,70,8,.3)
S.finish("follow_me","Keep Up!",126,2)
# Birch calls for help
S=Song([("in","Dm"),("A","Dm Dm Gm Dm Bb Gm Edim A7")],dict(xyl=(13,82,14,1),cl=(71,60,-12,1),tpt=(59,60,8,1),tu=(58,84,0,1),pz=(45,96,-20,2),kit=(0,92,0,1)))
S.put("xyl","in",112,"|".join(f"{n} .25" for n in "D6 C#6 D6 C#6 D6 A5 F5 D5 E5 F5 G5 A5 Bb5 A5 G#5 A5".split()))
S.put("xyl","A",106,"D6 .5|A5 .5|F5 .5|A5 .5|D6 .5|A5 .5|F5 1|E5 .5|F5 .5|G5 .5|A5 .5|F5 .5|D5 .5|A4 1|D6 .5|Bb5 .5|G5 .5|Bb5 .5|D6 .5|Bb5 .5|G5 1|A5 .5|G5 .5|F5 .5|E5 .5|F5 .5|D5 .5|A4 1|D6 .5|F6 .5|D6 .5|Bb5 .5|F5 .5|Bb5 .5|D6 1|G5 .5|Bb5 .5|D6 .5|G6 .5|D6 .5|Bb5 .5|G5 1|Bb5 .5|G5 .5|E5 .5|G5 .5|Bb5 .5|G5 .5|E5 1|C#5 .5|E5 .5|G5 .5|A5 .5|C#6 .5|E6 .5|A5 1")
S.put("tpt","A",100,"R 6|A4 1|F4 1|R 6|A4 1|F4 1|R 6|Bb4 1|G4 1|R 4|A4 1|C#5 1|E5 1|G5 1")
for t,s,i,c in S.each():
    b=c.bass(33); 
    if s=="in": S.drum("kit",t,"40:0*70 .5*74 1*78 1.5*82 2*86 2.5*90 3*96 3.5*100"); continue
    for j in range(4): S.add("tu",t+j,.45,b if j%2==0 else c.tone(2,b),104)
    S.chord("pz",t,c,(.5,1.5,2.5,3.5),57,86,d=.3); S.drum("kit",t,"36:0*88 1*80 2*88 3*80|40:.5*60 1.5*64 2.5*60 3.5*68")
S.finish("help","Get It Off Me!",150,1)
# weather: Handel's circle in G minor with Rachmaninoff's theme over it
A="Gm Cm F Bb Eb Adim D Gm"
S=Song([("in","Gm D/F#"),("M",A),("D",A),("X",A),("out","Eb D")],
 dict(vln=(41,80,14,1),hn=(60,76,-12,1),ce=(42,84,-18,1),trem=(44,60,10,1),ch=(52,60,0,1),bass=(35,124,0,1),timp=(47,116,0,1),kit=(0,112,0,1),tub=(14,88,10,1),chip=(80,36,24,1)))
mom="D4 1.5|Eb4 .5|C4 1|D4 1|Eb4 2|D4 1|Eb4 1|C4 1.5|F4 .5|Eb4 1|F4 1|D4 2|C4 1|D4 1|Bb3 2|A3 1|Bb3 1|C4 2|Bb3 1|C4 1|A3 1.5|D4 .5|C4 1|D4 1|Bb3 2|A3 1|G3 1"
dad="G3 3|A3 1|G3 3|A3 1|G3 2|F3 1|Eb3 1|F3 1|D3 2|G3 1|A3 1|Bb3 1|A3 1|Bb3 3|A3 1|G3 2|F#3 2|G3 3|R 1".replace("|F3 1|D3 2|G3 1|A3 1|Bb3 1|A3 1|Bb3 3|A3 1|G3 2|F#3 2|G3 3|R 1","|D3 3|F3 1|G3 1|A3 1|Bb3 2|A3 2|C4 1|A3 1|F#3 2|A3 2|G3 4")
S.put("vln","M",108,mom,1); S.put("hn","D",112,dad); S.put("vln","X",122,mom,1); S.put("hn","X",120,dad)
S.put("hn","out",96,"G3 3|Bb3 1|A3 4"); S.put("vln","D",76,"R 12|D5 2|C5 1|D5 1|R 12|G5 3|R 1")
for t,s,i,c in S.each():
    b=c.bass(33); k={"in":.75,"M":.8,"D":.88,"X":1.08,"out":.8}[s]; v=int(100*k)
    S.add("bass",t,3.8,b,v+8); S.add("trem",t,3.95,c.tone(1,58),int(84*k)); S.add("timp",t,.6,c.bass(41),v); S.drum("kit",t,"61:0*104" if s in("in","M","out") else "61:0*108 2.5*88",k)
    S.arp("chip",t,c,62,(0,1,2,1,0,2,1,2)*2,.25,int(72*k),12,.2)                         # rain
    if s in("D","X"): S.arp("ce",t,c,43,(0,2,1,2,0,2,1,2),.5,int(92*k),12,.4); S.drum("kit",t,"40:1*50 1.5*56 3*60 3.5*70",k)
    else: S.add("ce",t,3.9,c.tone(0,43),int(88*k))
    if s=="X": S.add("ch",t,3.95,c.tone(1,60),104); S.hit("timp",t,c.bass(41),[(2,92),(3,96),(3.5,100)],.4); i%2==0 and S.add("tub",t,2,c.tone(0,67),92); i in(0,4) and S.drum("kit",t,"57:0*92")
S.finish("weather","Too Much of Everything",92,2)
# Rayquaza arrives, once
S=Song([("low","Em Em"),("rise","Em C Am B"),("he","E5 C D Em"),("wind","Em Em")],
 dict(ch=(52,92,0,1),hn=(60,70,-12,1),tb=(57,70,12,1),st=(41,88,18,1),trem=(44,60,-16,1),bass=(35,127,0,1),timp=(47,120,0,1),kit=(0,124,0,1),tub=(14,96,0,1),pan=(75,90,14,1)))
S.put("hn","rise",100,"E3 4|G3 4|A3 2|C4 2|B3 2|D#4 2"); S.put("hn","he",124,"E4 3|B4 1|G4 3|E4 1|A4 2|F#4 2|B4 4"); S.put("st","he",122,"B4 1|E5 2|B5 1|C6 3|G5 1|D6 2|A5 2|E6 4")
S.put("pan","wind",92,"B4 1|E5 3|D5 1|B4 3")
for t,s,i,c in S.each():
    b=c.bass(28)
    if s=="wind": S.add("bass",t,3.9,28,80-20*i); S.add("trem",t,3.9,76,56-14*i); continue
    v={"low":70+8*i,"rise":80+9*i,"he":118}[s]; S.add("bass",t,3.95,b,min(122,v+10)); S.add("trem",t,3.95,c.tone(2 if c.name=="E5" else 1,60),v-14)
    n=1 if s=="low" else 2 if s=="rise" and i<2 else 4; [S.add("timp",t+j*4/n,.5,c.bass(41) if s!="low" else 40,v-6+4*(j==0)) for j in range(n)]
    if s=="rise": S.add("ch",t,3.95,c.tone(1,57+2*i),v)
    if s=="he": S.add("ch",t,3.95,c.tone(1,64),118); S.add("tb",t,3.9,c.tone(0,43),116); S.drum("kit",t,"57:0*110|61:0*120 2*104"); S.add("tub",t,3,c.tone(0,67),104)
    elif i%2==0: S.drum("kit",t,"61:0*96")
S.finish("rayquaza_arrives","Something Older",84,0,loop=False)
# evolution
P=["C","D","Em","F","G","A","Bb","B"]
S=Song([("up"," ".join(P)),("L","C G/B Am F C G/B F G")],dict(hp=(46,92,-14,1),gl=(9,100,16,1),pad=(48,48,0,2),ch=(52,60,0,1),fl=(73,48,10,1),bass=(35,112,0,1),arp=(80,40,24,1),timp=(47,92,0,1),kit=(0,72,0,1)))
S.put("fl","L",104,"E5 1.5|G5 .5|C6 2|D6 1.5|B5 .5|G5 2|C6 1.5|B5 .5|A5 1|E5 1|F5 1|A5 1|C6 2|E6 1.5|D6 .5|C6 1|G5 1|D6 1.5|C6 .5|B5 2|A5 1|C6 1|F6 2|D6 3|R 1")
for t,s,i,c in S.each():
    v=66+4*i if s=="up" else 94
    if s=="up": lo=52+i; S.arp("hp",t,c,lo,(0,1,2,3,4,3,2,1) if i<4 else (0,2,1,3,2,4,3,5),.5,v+6)
    else: S.arp("hp",t,c,55,(0,1,2,3,4,3,2,1),.5,90)
    S.arp("arp",t,c,(60+i) if s=="up" else 67,(0,1,2,3)*4,.25,v-14 if s=="up" else 76,10,.2)
    [S.add("pad",t,3.95,c.tone(k,(52+i) if s=="up" else 57),v) for k in(1,2)]; S.add("bass",t,3.8,c.bass(36),v+8)
    if s=="L" or i>3: S.add("ch",t,3.95,c.tone(2,60),v-4); [S.add("gl",t+o,.5,c.tone(k,79),v-10) for o,k in((1,1),(2.5,2),(3.5,0))]
    if s=="up" and i==7: [S.add("timp",t+j*.5,.3,47,70+5*j) for j in range(8)]
    if s=="L": S.drum("kit",t,"36:0*76|54:1*46 2*52 3*46"+("|57:0*76" if i==0 else ""))
S.finish("evolution","Becoming",120,8)
# roulette
S=Song([("in","Gm"),("A","Gm Gm Cm D7 Gm Eb Adim D7")],dict(acd=(21,68,-8,1),xyl=(13,92,16,1),pz=(45,96,-20,2),bass=(33,118,0,1),kit=(0,84,0,1),hats=(127,44,10,1)))
S.put("xyl","in",108,"|".join(f"{n} .5" for n in "D6 Bb5 G5 D5 G5 Bb5 D6 F#6".split()))
S.put("acd","A",108,"D5 .5|C#5 .5|D5 .5|G5 .5|Bb5 .5|A5 .5|G5 1|D5 .5|C#5 .5|D5 .5|G5 .5|Bb5 .5|D6 .5|Bb5 1|C6 .5|B5 .5|C6 .5|G5 .5|Eb5 .5|G5 .5|C6 1|A5 .5|F#5 .5|D5 .5|F#5 .5|A5 .5|C6 .5|A5 1|D5 .5|C#5 .5|D5 .5|G5 .5|Bb5 .5|A5 .5|G5 1|Eb5 .5|G5 .5|Bb5 .5|Eb6 .5|D6 .5|Bb5 .5|G5 1|C6 .5|A5 .5|Eb5 .5|C6 .5|A5 .5|Eb5 .5|A5 1|D5 .5|F#5 .5|A5 .5|C6 .5|D6 1|R 1")
for t,s,i,c in S.each():
    S.oom(t,c,84,36,57,"pz"); S.drum("kit",t,"36:0*84 2*80|40:1*62 3*66 3.5*46"); S.hat(t,8,.5,52,70); s=="A" and i%2 and S.arp("xyl",t+2,c,74,(3,2,1,0),.5,72)
S.finish("roulette","Round and Round",168,1)
# The End, once: hum 1 2 5 6 5 2, then 3 2 1 (E flat)
S=Song([("a","Eb Ab/Eb Eb Bb/D"),("b","Cm Gm Ab Bb"),("c","Eb Bb/D Cm Ab Eb/G Ab Bb Ab/C"),("d","Ab Abm Eb Eb")],
 dict(pno=(1,116,6,1),lh=(1,92,-12,2),st=(41,76,14,1),ce=(42,84,-14,1),hn=(60,38,-6,1),pad=(48,52,0,2),bass=(35,116,0,1),box=(10,104,16,1)))
S.put("pno","a",92,"Eb5 1|F5 1|Bb5 2|C6 1.5|Bb5 .5|F5 2|R 4|R 4"); S.put("pno","b",96,"G5 1|Eb5 1|C5 2|D5 1|Bb4 1|G4 2|C5 1|Eb5 1|Ab5 2|F5 3|R 1")
m="Eb5 1|F5 1|Bb5 2|C6 1.5|Bb5 .5|F5 2|G5 1|F5 1|Eb5 2|C5 1|Eb5 1|Ab5 2|G5 1|Bb5 1|Eb6 2|C6 1.5|Bb5 .5|Ab5 2|F5 1|Bb5 1|D6 2|C6 3|R 1"
S.put("st","c",108,m); S.put("hn","c",96,"G4 4|F4 4|Eb4 4|Eb4 4|G4 4|Ab4 4|F4 4|Eb4 4"); S.put("ce","b",88,"Eb3 4|D3 4|C3 4|D3 4"); S.put("ce","c",96,"Bb3 4|Bb3 4|G3 4|C4 4|Bb3 4|C4 4|Bb3 4|Ab3 4")
S.put("box","d",92,"Eb5 1|F5 1|Bb5 2|B5 1.5|Bb5 .5|F5 2|R 8"); S.put("pno","d",92,"R 8|G5 1.5|F5 1.5|Eb5 5")
for t,s,i,c in S.each():
    v={"a":70,"b":76,"c":88,"d":68}[s]; end=s=="d" and i>1; b=c.bass(36)
    if end:
        if i==2: S.add("bass",t+3,5,39,70); [S.add("lh",t+3,5,p,62) for p in(55,58)]; S.add("pad",t+3,5,55,60); S.add("pad",t+3,5,58,60)
        continue
    S.arp("lh",t,c,50,(0,2,3,4) if s in("a","d") else (0,2,3,4,3,2,3,2),1 if s in("a","d") else .5,v,6,1.4 if s in("a","d") else .8); S.add("bass",t,3.8,b,v+8)
    if s!="a": [S.add("pad",t,3.95,c.tone(k,55),v-4) for k in(1,2)]
S.finish("the_end","Home by Dark",72,0,loop=False)

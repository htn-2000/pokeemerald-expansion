"""Thirteen "a trainer spotted you" jingles. Each one is a person in two seconds: a hit, then a short loop while they talk.
boy, girl, woman, tough, cool, swimmer, hiker, twins, rich, suspicious, reporter, elite_four, family. All original except family (Goin' Home, Dvorak 1893)."""
from vlib import *
def hits(S,t,c,os,lo=33,v=104,tr="bass",d=.4): [S.add(tr,t+o,d,c.bass(lo),v) for o in os]
# Boys: "Hey, You!" cocky whistle, hands in pockets
S=Song([("in","G"),("A","G C G D G C D G")],dict(wh=(78,40,10,1),pz=(45,100,-18,2),bass=(35,118,0,1),kit=(0,88,0,1)))
S.put("wh","in",108,"D5 .5|G5 .5|B5 .5|D6 1|R 1.5"); S.put("wh","A",106,"B4 .5|D5 .5|G5 1|F#5 .5|G5 .5|A5 1|G5 .5|E5 .5|C5 1|R 2|B4 .5|D5 .5|G5 1|B5 .5|A5 .5|G5 1|A5 1.5|F#5 .5|D5 1|R 1|B5 .5|B5 .5|G5 1|D5 .5|G5 .5|B5 1|C6 .5|B5 .5|G5 1|E5 1|R 1|F#5 .5|A5 .5|C6 .5|B5 .5|A5 .5|F#5 .5|D5 1|G5 1|R .5|D5 .5|G5 1|R 1")
for t,s,i,c in S.each():
    if s=="in": hits(S,t,c,(0,1.5),38); S.drum("kit",t,"36:0*90 1.5*90|39:2.5*90 3*90 3.5*90"); continue
    S.oom(t,c,82,38,57,"pz"); S.drum("kit",t,"36:0*84 2*76|39:1*66 3*70")
S.finish("spot_boy","Hey, You!",138,1)
# School girls: "Tag, You're It" skipping bells
S=Song([("in","F"),("A","F Dm Bb C F Dm C7 F")],dict(gl=(9,127,10,1),fl=(73,38,-10,1),pz=(45,96,-20,2),bass=(35,110,0,1),kit=(0,60,0,1)))
S.put("gl","in",112,"C5 .75|D5 .25|F5 .75|G5 .25|A5 1|C6 1"); a="A5 .75|G5 .25|F5 1|C5 .75|F5 .25|A5 1|A5 .75|G5 .25|F5 1|D5 2|Bb5 .75|A5 .25|G5 1|D5 .75|G5 .25|Bb5 1|G5 1|E5 1|C5 1|R 1|A5 .75|G5 .25|F5 1|C5 .75|F5 .25|A5 1|D6 .75|C6 .25|A5 1|F5 2|G5 .75|A5 .25|Bb5 1|G5 .75|E5 .25|C5 1|F5 1|C5 1|F5 1|R 1"
S.put("gl","A",106,a); S.harm("gl","fl","A",92)
for t,s,i,c in S.each(): (S.oom(t,c,78,41,57,"pz"),S.drum("kit",t,"54:0*50 .75*36 1*66 2*50 2.75*36 3*66")) if s=="A" else S.drum("kit",t,"54:0*60 1*60 2*60 3*60 3.5*70")
S.finish("spot_girl","Tag, You're It",144,1)
# Women: "After You" smooth, sure of herself
S=Song([("in","Fm9"),("A","Fm7 Bb7 Ebmaj7 Ab Fm7 G7 Cm7 C7")],dict(cl=(71,56,10,1),ep=(5,80,-18,3),gt=(24,84,20,1),bass=(33,116,0,1),kit=(0,62,0,1),hats=(127,30,10,1)))
S.put("cl","in",96,"C5 .5|Eb5 .5|G5 2.5|R .5"); S.put("cl","A",106,"Ab5 1.5|G5 .5|F5 1|C5 1|D5 1.5|F5 .5|Ab5 2|G5 1.5|F5 .5|Eb5 1|Bb4 1|C5 3|R 1|Ab5 1.5|G5 .5|F5 1|Ab5 1|B5 1.5|Ab5 .5|G5 1|F5 1|Eb5 1|G5 1|Bb5 1.5|G5 .5|E5 3|R 1")
for t,s,i,c in S.each():
    b=c.bass(36); S.add("bass",t,1.3,b,102); S.add("bass",t+1.5,1,c.tone(2,b),90); S.add("bass",t+3,.8,b,92); [S.add("ep",t+o,d,c.tone(k,57),76) for o,d in((.5,1.2),(2.5,1.2)) for k in(1,2,3)]; S.arp("gt",t,c,60,(None,2,None,3,None,1,None,2),.5,70); S.hat(t,8,.5,40,60); S.drum("kit",t,"36:0*70 1.5*50|40:1*44 3*50")
S.finish("spot_woman","After You",100,1)
# Tough guys: "What Are You Looking At" guitar stomp
S=Song([("in","E5"),("A","E5 E5 G5 A5 E5 E5 C5 B5")],dict(gt=(30,56,-14,2),gt2=(30,40,18,1),bass=(39,112,0,1),kit=(0,118,0,2)))
for t,s,i,c in S.each():
    r=c.bass(40)
    if s=="in": S.add("gt",t,3,r,112); S.add("gt",t,3,r+7,108); hits(S,t,c,(0,),28,112,d=3); S.drum("kit",t,"57:0*100|36:0*110|38:2*96 2.5*96 3*104 3.5*110"); continue
    for o,d in((0,.4),(.75,.2),(1.5,.4),(2,.9),(3.5,.4)):
        for q in(0,7): S.add("gt",t+o,d,r+q,106)
        S.add("bass",t+o,d,c.bass(28),110)
    S.drum("kit",t,"36:0*108 .75*88 1.5*96 2*104|62:1*84 3*88|38:1*92 3*98")
S.put("gt2","A",100,"R 3|E5 .5|G5 .5|A5 .5|G5 .5|E5 1|R 2|R 3|D5 .5|G5 .5|A5 1.5|G5 .5|E5 1|D5 1|R 3|E5 .5|G5 .5|A5 .5|Bb5 .5|A5 .5|G5 .5|E5 2|G5 1.5|E5 .5|C5 1|E5 1|F#5 1.5|D#5 .5|B4 2")
S.finish("spot_tough","What Are You Looking At",128,1)
# Cool trainers: "Too Cool" slick bass
S=Song([("in","Bm7"),("A","Bm7 Bm7 G A Bm7 Bm7 G F#7")],dict(ep=(5,84,-18,3),sq=(80,58,14,1),gt=(24,84,22,1),bass=(38,116,0,1),kit=(0,104,0,1),hats=(127,48,10,1)))
rf=((0,0,.4),(.75,0,.2),(1.5,3,.4),(2,2,.4),(2.75,0,.2),(3.25,-1,.2),(3.5,0,.4))
for t,s,i,c in S.each():
    b=c.bass(35)
    for o,k,d in rf: S.add("bass",t+o,d,b-2 if k==-1 else c.tone(k,b) if k<3 else b+12,108)
    if s=="in": S.drum("kit",t,"36:0*96|39:3*90 3.5*96"); continue
    [S.add("ep",t+o,.4,c.tone(k,59),82) for o in(1,2.5) for k in(1,2,3)]; S.drum("kit",t,"36:0*104 .75*70 2.5*92|39:1*88 3*92"); S.hat(t,16,.25,64,38)
S.put("sq","A",96,"R 1|F#5 .5|A5 .5|B5 1.5|A5 .5|F#5 .5|E5 .5|F#5 1.5|D5 .5|B4 1|R 1|B5 .5|A5 .5|G5 1.5|D5 .5|E5 1.5|C#5 .5|A4 2|R 1|F#5 .5|A5 .5|B5 1.5|D6 .5|C#6 .5|B5 .5|A5 1.5|F#5 .5|D5 1|R 1|G5 .5|A5 .5|B5 1|D6 1|C#6 1|A#5 1|F#5 2")
S.finish("spot_cool","Too Cool",124,1)
# Swimmers: "Cannonball" surf rock
S=Song([("in","Em"),("A","Em Em Am Em C D Em B7")],dict(gt=(25,120,12,1),gt2=(30,34,-18,2),sq=(81,40,-10,1),bass=(33,120,0,1),kit=(0,108,0,2),hats=(127,46,10,1)))
S.put("gt","in",116,"|".join(f"{n} .25" for n in "E5 E5 D5 D5 C5 C5 B4 B4 A4 A4 G4 G4 F#4 F#4 E4 E4".split()))
S.put("gt","A",114,"E4 .5|E4 .5|G4 .5|B4 .5|E5 1|D5 .5|B4 .5|G4 .5|G4 .5|A4 .5|B4 .5|G4 .5|F#4 .5|E4 1|A4 .5|A4 .5|C5 .5|E5 .5|A5 1|G5 .5|E5 .5|G5 1.5|E5 .5|B4 2|C5 .5|C5 .5|E5 .5|G5 .5|C6 1|B5 .5|G5 .5|A5 .5|A5 .5|F#5 .5|D5 .5|A5 1|F#5 1|G5 1|F#5 .5|E5 .5|D5 .5|B4 .5|G4 1|A4 .5|B4 .5|D#5 .5|F#5 .5|B4 2")
for t,s,i,c in S.each():
    b=c.bass(33); [S.add("bass",t+j*.5,.42,b if j%4<2 else c.tone(2,b),106) for j in range(8)]; S.arp("sq",t,c,60,(0,1,2,1)*2,.5,66,6,.3)
    if s=="in": S.drum("kit",t,"43:0*96 .5*80 1*96 1.5*80|45:2*100 2.5*88 3*104 3.5*108"); continue
    [S.add("gt2",t+o,.3,c.tone(k,52),80) for o in(1,2.5) for k in(0,2)]; S.drum("kit",t,"36:0*104 1.5*80 2*100|38:1*92 2.5*76 3*96"); S.hat(t,8,.5,72,52)
S.finish("spot_swimmer","Cannonball",152,1)
# Hikers: "Big Boots" tuba
S=Song([("in","F"),("A","F F Bb F C7 F G7 C7")],dict(tu=(58,96,0,1),bn=(71,62,14,1),acd=(21,64,-16,2),kit=(0,96,0,2)))
S.put("tu","in",116,"F2 .5|R .5|F2 .5|R .5|C2 1|F2 1"); S.put("tu","A",112,"F2 1|A2 .5|C3 .5|D3 1|C3 1|F2 1|A2 .5|G2 .5|F2 1|R 1|Bb2 1|D3 .5|F3 .5|G3 1|F3 1|C3 .5|A2 .5|F2 1|C2 1|R 1|C3 1|E3 .5|G3 .5|Bb3 1|G3 1|A3 1|F3 .5|C3 .5|A2 1|F2 1|G2 1|B2 .5|D3 .5|F3 1|D3 1|C3 .5|D3 .5|E3 .5|G3 .5|C3 1|R 1")
S.put("bn","A",96,"R 8|R 4|R 2|C5 .5|D5 .5|F5 1|R 4|R 2|F5 .5|G5 .5|A5 1|R 4|R 2|G5 .5|E5 .5|C5 1")
for t,s,i,c in S.each(): S.drum("kit",t,"61:0*80 2*76|36:0*100 2*96|40:1*60 3*66"+("|64:3.5*80" if i%2 else "")); s=="A" and [S.add("acd",t+o,.4,c.tone(k,57),82) for o in(1,3) for k in(1,2)]
S.finish("spot_hiker","Big Boots",116,1)
# Twins: "Copycat" one voice, then the same a beat later
S=Song([("in","C"),("A","C C F G C C G7 C")],dict(l=(71,68,-34,1),r=(73,54,34,1),mar=(12,88,0,1),bass=(35,112,0,1),kit=(0,66,0,1)))
S.put("l","in",108,"G5 .5|E5 .5|R 1|G5 .5|E5 .5|R 1"); S.put("r","in",108,"R 1|G5 .5|E5 .5|R 1|C6 .5|C6 .5")
f=["E5 .5|G5 .5","C6 .5|G5 .5","E5 .5|D5 .5","C5 .5|E5 .5","A5 .5|C6 .5","F5 .5|A5 .5","B5 .5|A5 .5","G5 .5|D5 .5","E5 .5|G5 .5","C6 .5|G5 .5","E6 .5|D6 .5","C6 .5|G5 .5","F5 .5|G5 .5","B5 .5|D6 .5"]
S.put("l","A",106,"|".join(x+"|R 1" for x in f)+"|E5 .5|G5 .5|C6 1|R 2"); S.put("r","A",106,"|".join("R 1|"+x for x in f)+"|C5 .5|E5 .5|G5 1|R 2")
for t,s,i,c in S.each(): S.arp("mar",t,c,60,(0,2,1,2)*2,.5,72,8,.3); s=="A" and (S.add("bass",t,.6,c.bass(36),96),S.add("bass",t+2,.6,c.tone(2,c.bass(36)),88)); S.drum("kit",t,"36:0*72 2*66|39:1*50 3*50")
S.finish("spot_twins","Copycat",134,1)
# Rich kids: "Do You Know Who I Am" (harp + chip = harpsichord), nose in the air
S=Song([("in","D"),("A","D A/C# Bm F#m G D/F# Em A7"),("B","D A/C# Bm F#m G A7 D D")],dict(hp=(46,112,10,1),sq=(80,40,12,1),lh=(46,96,-16,1),ob=(68,54,-10,1),pz=(45,84,20,2),bass=(42,84,0,1)))
S.put("hp","in",112,"D5 .5|F#5 .5|A5 .5|D6 .5|A5 .5|F#5 .5|D5 1")
a="F#5 .75|E5 .25|D5 .5|F#5 .5|A5 1|A5 1|E5 .75|D5 .25|C#5 .5|E5 .5|A5 1|A5 1|D5 .75|C#5 .25|B4 .5|D5 .5|F#5 1|F#5 1|C#5 .75|B4 .25|A4 .5|C#5 .5|F#5 2|B5 .75|A5 .25|G5 .5|B5 .5|D6 1|B5 1|A5 .75|G5 .25|F#5 .5|A5 .5|D6 1|A5 1|G5 .5|F#5 .5|E5 .5|G5 .5|B5 1|G5 1|E5 1|C#5 1|A4 1|R 1"
b=a[:a.index("|A5 .75|G5 .25|F#5")]+"|C#6 .75|B5 .25|A5 .5|C#6 .5|E6 1|C#6 1|D6 .5|A5 .5|F#5 .5|A5 .5|D5 1|R 1|R 4"
for s,x in(("A",a),("B",b)): S.put("hp",s,110,x); S.put("sq",s,90,x)
S.put("ob","B",100,"A5 2|F#5 1|A5 1|E5 3|R 1|F#5 2|D5 1|F#5 1|C#5 3|R 1|D5 2|B4 1|D5 1|E5 2|G5 1|E5 1|F#5 3|R 1|R 4")
for t,s,i,c in S.each(): s!="in" and (S.arp("lh",t,c,50,(0,1,2,1)*2,.5,76),S.add("bass",t,1.8,c.bass(38),84),S.add("bass",t+2,1.8,c.bass(38),78))
S.finish("spot_rich","Do You Know Who I Am",118,1)
# Suspicious: "Don't Turn Around" creeping
S=Song([("in","Cm"),("A","Cm Cm Db Cm Fm Cm Db G")],dict(pz=(45,118,-12,1),cl=(71,46,16,1),trem=(44,52,0,1),bass=(35,120,0,1),kit=(0,80,0,1)))
S.put("pz","in",116,"C4 .5|R .5|Eb4 .5|R .5|F#4 1|R 1"); S.put("pz","A",110,"C4 .5|R .5|Eb4 .5|R .5|F#4 .5|G4 .5|R 1|C4 .5|R .5|Eb4 .5|R .5|D4 .5|C4 .5|R 1|Db4 .5|R .5|F4 .5|R .5|Ab4 .5|G4 .5|R 1|C4 .5|R .5|G3 .5|R 2.5|F4 .5|R .5|Ab4 .5|R .5|B4 .5|C5 .5|R 1|C4 .5|R .5|Eb4 .5|R .5|F#4 .5|G4 .5|R 1|Ab4 .5|R .5|F4 .5|R .5|Db4 .5|R 1.5|D4 .5|R .5|B3 .5|R 2.5")
S.put("cl","A",92,"R 8|R 3|Ab4 1|G4 3|R 1|R 4|R 3|G4 1|Ab4 3|F4 1|G4 3|R 1",0)
for t,s,i,c in S.each(): S.add("bass",t,.5,c.bass(33),104); s=="A" and (S.add("bass",t+2,.5,c.bass(33),84),S.add("trem",t,3.95,c.tone(2,67),50+2*i)); S.drum("kit",t,"61:0*60|64:1.5*50 3.5*56" if i%2==0 else "61:0*60|64:2.5*62 3*50")
S.finish("spot_suspicious","Don't Turn Around",108,1)
# Reporters: "Live at Five"
S=Song([("in","A"),("A","A F#m D E A F#m D E")],dict(tpt=(56,56,8,1),st=(41,72,-14,1),xyl=(13,64,20,1),bass=(33,116,0,1),timp=(47,92,0,1),kit=(0,92,0,1),hats=(127,50,8,1)))
S.put("tpt","in",116,"E5 .25|E5 .25|E5 .5|A5 1|C#6 .5|B5 .5|A5 1"); S.put("tpt","A",106,"A5 .5|A5 .5|R .5|C#6 1|B5 .5|A5 1|F#5 .5|F#5 .5|R .5|A5 1.5|R 1|D5 .5|F#5 .5|A5 1|D6 .5|C#6 .5|A5 1|B5 2|G#5 1|R 1|A5 .5|A5 .5|R .5|C#6 1|B5 .5|A5 1|C#6 .5|C#6 .5|R .5|A5 1.5|R 1|D6 .5|C#6 .5|A5 1|F#5 .5|A5 .5|D6 1|E6 2|B5 1|R 1")
for t,s,i,c in S.each():
    b=c.bass(33); S.arp("xyl",t,c,72,(0,0,1,0,2,0,1,0,0,0,1,0,2,0,1,0),.25,66,12,.15); [S.add("bass",t+j*.5,.4,b,100) for j in range(8)]; S.hat(t,16,.25,56,34); S.add("st",t,3.9,c.tone(1,62),84); S.drum("kit",t,"36:0*96 2*92|40:1*66 3*70"); s=="in" and [S.add("timp",t+o,.4,45,96) for o in(0,2,3,3.5)]
S.finish("spot_reporter","Live at Five",140,1)
# Elite Four: "Rise" one chord held, one drum
S=Song([("in","Dm"),("A","Dm Dm Bb/D Dm Gm/D Dm Bb/D A/D")],dict(choir=(52,96,0,2),tb=(57,66,-14,1),st=(44,60,14,1),bass=(35,127,0,1),timp=(47,116,0,1),kit=(0,118,0,1),tub=(14,96,0,1)))
for t,s,i,c in S.each():
    S.add("bass",t,3.95,26,112); [S.add("timp",t+o,.5,38,v) for o,v in((0,116),(2.5,84),(3,100))]; S.drum("kit",t,"61:0*110|36:0*100 3*80")
    if s=="A": [S.add("choir",t,3.98,c.tone(k,62),84+4*i) for k in(0,1)]; S.add("st",t,3.98,c.tone(2,62),66+3*i)
    if i%4==0: S.add("tub",t,3,74,100)
S.put("tb","A",104,"R 8|D3 1|F3 1|Bb3 2|A3 4|R 4|D3 1|F3 1|A3 2|Bb3 2|F3 2|C#4 3|R 1")
S.finish("spot_elite_four","Rise",92,1)
# Family walks up: "There You Are", Goin' Home, light and smiling
S=Song([("in","F C/E"),("A","F C F C Bb F Bb C"),("A2","F C F C F C7 F F")],dict(cl=(71,64,-12,1),fl=(73,52,14,1),gt=(25,108,-18,1),pz=(45,92,20,2),bass=(35,116,0,1),kit=(0,72,0,1),hats=(127,32,10,1)))
S.put("fl","in",104,"C5 .5|F5 .5|A5 1|G5 .5|A5 .5|C6 1|G5 3|R 1")
p="A4 .75|C5 .25|C5 1|A4 .75|G4 .25|F4 1|G4 .75|A4 .25|C5 .75|A4 .25|G4 2|"; q=p+"A4 .75|C5 .25|C5 1|A4 .75|G4 .25|F4 1|"
S.put("cl","A",110,p+"A4 .75|C5 .25|C5 1|A4 .75|G4 .25|F4 1|G4 .5|A4 .5|G4 .75|F4 .25|E4 2|D5 .75|F5 .25|F5 1|E5 .5|C5 .5|D5 1|D5 .5|F5 .5|E5 .5|C5 .5|C5 2|D5 .75|F5 .25|F5 1|E5 .5|C5 .5|D5 1|D5 .5|F5 .5|E5 .5|D5 .5|C5 2"); S.put("fl","A",92,"R 3|A5 .5|C6 .5|R 2|E5 .5|G5 .5|C6 1|R 3|A5 .5|C6 .5|R 2|C6 .5|G5 .5|E5 1|R 3|F5 .5|Bb5 .5|R 2|A5 .5|C6 .5|A5 1|R 3|F5 .5|Bb5 .5|R 2|E5 .5|G5 .5|C6 1")
S.put("fl","A2",108,p+"A4 .75|C5 .25|F5 1|A5 .75|G5 .25|F5 1|G5 .75|A5 .25|G5 .5|E5 .5|C5 2|A4 .75|C5 .25|C5 1|F5 .75|G5 .25|A5 1|G5 .75|F5 .25|G5 .5|D5 .5|E5 2|F5 3|R 1|R 4",0); S.put("cl","A2",96,"F4 2|F4 2|E4 2|E4 2|F4 2|C5 2|E4 2|G4 2|F4 2|C5 2|Bb4 2|G4 2|A4 1|C5 .5|A4 .5|F4 2|R 4")
for t,s,i,c in S.each():
    b=c.bass(40); S.arp("gt",t,c,53,(0,2,1,2)*2,.5,82,8,.7); S.add("bass",t,.9,b,98); S.add("bass",t+2,.9,c.tone(2,b)-12 if c.tone(2,b)>48 else c.tone(2,b),90)
    if s!="in": [S.add("pz",t+o,.3,c.tone(k,57),70) for o in(1,3) for k in(1,2)]; S.drum("kit",t,"36:0*76 2*66|40:1*44 3*50"); S.hat(t,8,.5,48,34)
S.finish("spot_family","There You Are",120,2)

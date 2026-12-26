"""Contests: one tune ("Look at Me!", F major) in four moods, so an evening at the contest hall feels like one story.
contest_lobby "Butterflies": the tune in nervous little pieces, plucked, a clarinet that can't finish its sentence. Emotion: nerves in a good outfit.
contest "Look at Me!": lights on, disco bass, claps, trumpets, the whole tune. Emotion: showtime.
contest_results "Hold Your Breath": only the first three notes, climbing by half steps over a drum roll. Emotion: held breath.
contest_winner "Confetti": the tune in B flat, everyone at once. Emotion: they picked you."""
from vlib import *
T1="C5 .5|F5 .5|A5 1.5|G5 .5|F5 1|D5 .5|F5 .5|A5 2|F5 1|D5 .5|F5 .5|Bb5 1.5|A5 .5|F5 1|G5 3|R 1|"; T2="C5 .5|F5 .5|A5 1.5|G5 .5|F5 1|A5 .5|C6 .5|D6 2|C6 1|Bb5 1|A5 .5|G5 .5|A5 1|G5 1|F5 3|R 1"
TC="F Dm Bb C F Dm C7 F"
# --- lobby
S=Song([("in","F Bb/F"),("A",TC),("B","Gm C Am Dm Gm Bb C C7"),("A2",TC)],dict(cl=(71,60,-12,1),fl=(73,48,16,1),mar=(12,92,22,1),acc=(45,96,-22,2),box=(10,92,10,1),bass=(35,116,0,1),kit=(0,56,0,1),hats=(127,30,10,1)))
S.put("cl","A",104,"C5 .5|F5 .5|A5 1|R 1|G5 .5|F5 .5|D5 .5|F5 .5|A5 1|R 2|D5 .5|F5 .5|Bb5 1|R 1|A5 .5|F5 .5|G5 1|R .5|G5 .5|E5 1|R 1|C5 .5|F5 .5|A5 1|R 1|G5 .5|F5 .5|A5 .5|C6 .5|D6 1|R 2|Bb5 1|A5 .5|G5 .5|E5 .5|R .5|G5 1|F5 1|R 3")
S.put("fl","B",106,"D5 1.5|G5 .5|Bb5 1|A5 .5|G5 .5|E5 1.5|G5 .5|C6 2|C5 1.5|E5 .5|A5 1|G5 .5|E5 .5|F5 3|R 1|G5 1.5|Bb5 .5|D6 1|C6 .5|Bb5 .5|D6 1.5|C6 .5|Bb5 1|D6 1|C6 2|E6 1|D6 .5|C6 .5|Bb5 .5|R .5|G5 .5|R .5|E5 1|R 1")
S.put("cl","A2",108,T1+T2); S.put("box","A2",84,"R 4|R 3|C6 1|R 4|R 2|C6 1|E6 1|R 4|R 3|F6 1|R 4|A5 1|C6 1|F6 1|R 1")
for t,s,i,c in S.each():
    v={"in":80,"A":76,"B":78,"A2":84}[s]; b=c.bass(38); S.add("bass",t,.5,b,v+14); S.add("bass",t+1.5,.4,b,v); (s!="A") and S.add("bass",t+3,.5,c.tone(2,b),v+4)
    S.arp("mar",t,c,60,(0,1,0,2,0,1,0,2),.5,v-14,8,.3); [S.add("acc",t+o,.3,c.tone(k,57),v-4) for o in(1,2.5) for k in(1,2)]
    S.hat(t,8,.5,60,36)
    S.drum("kit",t,"36:0*64 .5*44"+(" 2*60 2.5*44" if s=="B" else ""))
S.finish("contest_lobby","Butterflies",122,2)
# --- contest
S=Song([("A",TC),("A2",TC),("B","Dm Bb F C Dm Bb Gm C"),("C",TC),("out","F Db Eb C7")],dict(tpt=(56,56,10,1),tb=(57,42,-12,1),st=(41,72,-18,1),pno=(1,82,20,2),sq=(80,44,-20,1),bass=(38,112,0,1),kit=(0,104,0,2),hats=(127,50,8,1)))
S.put("tpt","A",106,T1+T2); S.put("tpt","A2",108,T1+T2); S.harm("tpt","tb","A2",94)
S.put("st","B",112,"D5 1.5|F5 .5|A5 2|Bb5 1|A5 1|F5 1|D5 1|C5 1.5|F5 .5|A5 1|C6 1|G5 3|R 1|D5 1.5|F5 .5|A5 2|Bb5 1|D6 1|C6 1|Bb5 1|D6 1.5|C6 .5|Bb5 1|G5 1|C6 1|D6 1|E6 1|G6 1")
S.put("tpt","B",88,"R 8|R 12|C5 .5|C5 .5|E5 1|G5 1|R 1|R 8|Bb4 .5|Bb4 .5|D5 1|G5 1|R 1|C5 .5|C5 .5|E5 .5|E5 .5|G5 1|R 1".replace("R 8|R 12","R 12",1))
S.put("tpt","C",114,T1+T2); S.harm("tpt","tb","C",100); S.put("st","C",104,"C6 4|D6 4|D6 4|E6 4|F6 4|F6 2|E6 1|D6 1|E6 2|C6 1|Bb5 1|A5 4")
S.put("tpt","out",106,"A5 .5|A5 .5|R .5|A5 1|R 1.5|Ab5 .5|Ab5 .5|R .5|Ab5 1|R 1.5|Bb5 .5|Bb5 .5|R .5|Bb5 1|R 1.5|C6 2|R 2")
for t,s,i,c in S.each():
    v={"A":86,"A2":88,"B":84,"C":96,"out":92}[s]; b=c.bass(33); o8=b+12
    [S.add("bass",t+j*.5,.4,b if j%2==0 else o8,v+(14 if j%2==0 else 4)) for j in range(8)]
    [S.add("pno",t+o,.3,c.tone(k,60),v-4) for o in(.5,1.5,2.5,3.5) for k in(1,2)]
    if s in("A2","C","B"): S.arp("sq",t,c,60,(0,1,2,3)*4,.25,60,8,.2)
    if s!="out" or i<3: S.drum("kit",t,"36:0*100 1*92 2*100 3*92|39:1*92 3*96"); S.hat(t,8,.5,44,88)
    else: S.drum("kit",t,"57:0*90|43:2*90 2.5*96|45:3*102|38:3.25*90 3.5*100 3.75*108")
    if i==7 and s!="C": S.drum("kit",t,"38:3.5*88 3.75*100")
S.finish("contest","Look at Me!",130)
# --- results
S=Song([("in","F"),("A","F F#dim Gm G#dim Am Bb Bdim C7")],dict(pz=(45,112,-14,1),fl=(73,48,14,1),trem=(44,70,0,2),bass=(35,116,0,1),timp=(47,92,-6,1),kit=(0,70,0,2)))
for t,s,i,c in S.each():
    v=78 if s=="in" else 76+4*i; b=c.bass(36)
    if s=="A":
        S.add("trem",t,3.95,c.tone(1,60),v-10); S.add("trem",t,3.95,c.tone(2,60),v-10)
        [S.add("pz",t+o,.4,c.tone(k,60),v+16) for o,k in((.0,0),(.5,1),(1,2))]; (i%2) and [S.add("fl",t+o,.4,c.tone(k,72),v+10) for o,k in((2,0),(2.5,1),(3,2))]
        S.add("timp",t,3.5,b+(12 if b<41 else 0),v-6)
    S.add("bass",t,.6,b,v+10)
    [S.add("kit",t+j*.25,.2,40,int(26+3*(i if s=="A" else 0)+(12 if j%4==0 else 0))) for j in range(16)]
S.finish("contest_results","Hold Your Breath",128,1)
# --- winner
S=Song([("in","Bb Gb Ab F7"),("A","Bb Gm Eb F Bb Gm F7 Bb"),("A2","Bb Gm Eb F Bb Gm F7 Bb")],dict(tpt=(56,54,10,1),tb=(57,44,-12,1),st=(41,72,-18,1),glk=(9,104,22,1),pno=(1,78,20,2),bass=(39,108,0,1),timp=(47,96,0,1),kit=(0,100,0,2),hats=(127,46,8,1)))
S.put("tpt","in",116,"F4 .5|Bb4 .5|D5 .5|F5 1.5|D5 1|Db5 .5|Gb5 1.5|Bb5 2|Ab5 .5|Ab5 .5|C6 1.5|Bb5 .5|Ab5 1|A5 3|R 1"); S.harm("tpt","tb","in",100)
for s in("A","A2"): S.put("tpt",s,112,T1+T2,-1,shift=5); S.harm("tpt","tb",s,98)
S.put("st","A2",110,"D5 4|D5 4|G5 4|A5 4|Bb5 4|Bb5 2|A5 1|G5 1|A5 2|F5 1|Eb5 1|D5 4",1)
for t,s,i,c in S.each():
    b=c.bass(36); 
    if s=="in": S.add("bass",t,3,b,100); S.add("timp",t,1,b+(12 if b<41 else 0),104); S.drum("kit",t,"57:0*90|38:2*70 2.5*80 3*88 3.25*88 3.5*96 3.75*104"); continue
    [S.add("bass",t+j,.6,b if j%2==0 else (c.tone(2,b)),104) for j in range(4)]; [S.add("pno",t+o,.3,c.tone(k,60),84) for o in(.5,1.5,2.5,3.5) for k in(1,2)]
    S.arp("glk",t,c,79,(0,2,1,3,2,1,0,2) if s=="A" else (3,2,1,0,3,2,1,0),.5,80,6)
    S.drum("kit",t,"36:0*100 2*96|40:1*92 3*96|54:0*60 1*76 2*60 3*76"); S.hat(t,8,.5,84,56)
S.finish("contest_winner","Confetti",146,4)
